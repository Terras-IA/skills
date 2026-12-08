#!/usr/bin/env python3
"""Baixa do TerrasIA Chat (Chatwoot) as mensagens que o Everton digitou no celular.

Variáveis: CHATWOOT_URL (ex.: https://wpp.terrasia.app), CHATWOOT_TOKEN (token de acesso do próprio usuário,
em Perfil > Token de acesso), CHATWOOT_CONTA (padrão 1), DIAS (padrão 90).
Grava ~/.local/share/terras-humanizer-chat/corpus.json (permissão 600). Só lê a API.
"""
import json
import os
import pathlib
import sys
import time
import urllib.request

MARCA = '📲 Enviado pelo aparelho:'
DESTINO = pathlib.Path.home() / '.local/share/terras-humanizer-chat'


def api(caminho: str) -> dict:
    req = urllib.request.Request(os.environ['CHATWOOT_URL'].rstrip('/') + caminho,
                                 headers={'api_access_token': os.environ['CHATWOOT_TOKEN'], 'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def limpar(texto: str) -> tuple[str, bool]:
    t = texto.replace(MARCA, '', 1).lstrip('\n ')
    grupo = t.startswith('*') and '(você)*:' in t.split('\n', 1)[0]
    if grupo:
        t = t.split('\n', 1)[1] if '\n' in t else ''
    return t.strip(), grupo


def main() -> int:
    for v in ('CHATWOOT_URL', 'CHATWOOT_TOKEN'):
        if not os.environ.get(v):
            print(f'falta {v}', file=sys.stderr)
            return 2
    conta = os.environ.get('CHATWOOT_CONTA', '1')
    corte = time.time() - int(os.environ.get('DIAS', '90')) * 86400
    conversas = []
    for pagina in range(1, 40):
        lote = api(f'/api/v1/accounts/{conta}/conversations?status=all&sort_by=last_activity_at_desc&page={pagina}')['data']['payload']
        if not lote:
            break
        conversas += [c for c in lote if c['last_activity_at'] >= corte]
        if lote[-1]['last_activity_at'] < corte:
            break
    saida = []
    for c in conversas:
        antes = None
        for _ in range(10):
            q = f'/api/v1/accounts/{conta}/conversations/{c["id"]}/messages' + (f'?before={antes}' if antes else '')
            msgs = api(q).get('payload') or []
            if not msgs:
                break
            for m in msgs:
                t = m.get('content') or ''
                if m.get('message_type') == 1 and t.startswith(MARCA) and m['created_at'] >= corte:
                    texto, grupo = limpar(t)
                    if texto:
                        saida.append({'c': c['id'], 'g': grupo, 't': texto, 'ts': m['created_at']})
            antes = min(m['id'] for m in msgs)
            if msgs[0]['created_at'] < corte:
                break
    DESTINO.mkdir(parents=True, exist_ok=True)
    DESTINO.chmod(0o700)
    arq = DESTINO / 'corpus.json'
    arq.write_text(json.dumps(saida, ensure_ascii=False))
    arq.chmod(0o600)
    print(f'{len(saida)} mensagens de {len(conversas)} conversas → {arq}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
