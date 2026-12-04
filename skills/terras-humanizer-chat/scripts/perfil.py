#!/usr/bin/env python3
"""Recalcula as métricas de estilo a partir do corpus local e compara com o último perfil salvo.

Lê ~/.local/share/terras-humanizer-chat/corpus.json; grava perfil.json ao lado.
Os números servem para atualizar references/estilo-everton.md. Não imprime mensagens.
"""
import collections
import json
import pathlib
import re
import statistics
import sys

PASTA = pathlib.Path.home() / '.local/share/terras-humanizer-chat'
PALAVRAS = ['vc', 'você', 'nao', 'não', 'q', 'que', 'pq', 'porque', 'ta', 'tá', 'está', 'to', 'estou', 'eh', 'é',
            'pra', 'para', 'tb', 'também', 'qdo', 'quando', 'hj', 'hoje', 'ne', 'né', 'mano', 'blz', 'fds', 'dps', 'depois',
            'rs', 'kkk', 'kkkk', 'haha', 'obrigado', 'valeu']


def medir(corpus: list[dict]) -> dict:
    unicas = list({m['t']: m for m in corpus}.values())
    txt = [m['t'] for m in unicas if not re.fullmatch(r'https?://\S+', m['t'])]
    tam = sorted(len(t) for t in txt)
    pal = sorted(len(t.split()) for t in txt)
    iniciais = [t[0] for t in txt if t[0].isalpha()]
    fim = collections.Counter(t.rstrip()[-1] if t.rstrip()[-1] in '.!?' else 'nada' for t in txt)
    toks = collections.Counter(re.findall(r'[a-zà-ú]+', ' '.join(txt).lower()))
    ordem = sorted(corpus, key=lambda m: (m['c'], m['ts']))
    pares = [(a, b) for a, b in zip(ordem, ordem[1:]) if a['c'] == b['c']]
    pct = lambda n: round(100 * n / max(len(txt), 1))
    return {
        'mensagens_unicas': len(unicas),
        'em_grupo': sum(m.get('g', False) for m in unicas),
        'caracteres_mediana': statistics.median(tam), 'caracteres_p90': tam[int(.9 * len(tam))],
        'palavras_mediana': statistics.median(pal), 'palavras_p90': pal[int(.9 * len(pal))],
        'comeca_minuscula_pct': round(100 * sum(c.islower() for c in iniciais) / max(len(iniciais), 1)),
        'termina_sem_pontuacao_pct': pct(fim['nada']), 'termina_ponto_pct': pct(fim['.']),
        'termina_interrogacao_pct': pct(fim['?']), 'termina_exclamacao_pct': pct(fim['!']),
        'multilinha_pct': pct(sum('\n' in t for t in txt)),
        'rajada_menos_60s_pct': round(100 * sum(b['ts'] - a['ts'] < 60 for a, b in pares) / max(len(pares), 1)),
        'vocabulario': {w: toks[w] for w in PALAVRAS},
    }


def main() -> int:
    arq = PASTA / 'corpus.json'
    if not arq.exists():
        print('sem corpus: rode scripts/coletar.py antes', file=sys.stderr)
        return 2
    novo = medir(json.loads(arq.read_text()))
    salvo = PASTA / 'perfil.json'
    antigo = json.loads(salvo.read_text()) if salvo.exists() else {}
    for k, v in novo.items():
        if k == 'vocabulario':
            continue
        marca = '' if antigo.get(k) in (None, v) else f'   (antes {antigo[k]})'
        print(f'{k}: {v}{marca}')
    print('vocabulario:', ', '.join(f'{w}={n}' for w, n in novo['vocabulario'].items()))
    salvo.write_text(json.dumps(novo, ensure_ascii=False, indent=1))
    salvo.chmod(0o600)
    return 0


if __name__ == '__main__':
    sys.exit(main())
