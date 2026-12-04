#!/usr/bin/env python3
"""Aponta o que, num rascunho de chat, foge do estilo do Everton (references/estilo-everton.md).

Uso: python3 checar_chat.py rascunho.txt   |   echo "texto" | python3 checar_chat.py -
Cada linha não vazia é um balão. Saída: um aviso por linha; código 1 se houver aviso forte.
Só lê; não reescreve.
"""
import re
import sys
import unicodedata

PRONTO = ['gostaria', 'informar', 'por gentileza', 'fico à disposição', 'fico a disposição', 'qualquer dúvida',
          'prezad', 'atenciosamente', 'segue ', 'conforme', 'realizar', 'disponibiliz', 'posteriormente',
          'sem problema', 'perfeito', 'ótimo', 'certamente', 'com certeza', 'espero que', 'não hesite']
TROCAS = {r'\bvocê\b': 'vc', r'\bvoce\b': 'vc', r'\bporque\b': 'pq', r'\btambém\b': 'tb', r'\btbm\b': 'tb',
          r'\bestou\b': 'to', r'\bestá\b': 'ta', r'\btá\b': 'ta', r'\bné\b': 'ne', r'\bhaha\w*': 'kkk ou rs',
          r'\brsrs\b': 'rs', r'\bdps\b': 'depois', r'\bobg\b': 'obrigado'}
EMOJI = re.compile('[\U0001F300-\U0001FAFF☀-➿]')
SAUDACAO = re.compile(r'^(fala|opa|oi|ola|olá|paz|bom dia|boa tarde|boa noite)\b', re.I)


def checar(texto: str) -> list[tuple[str, str, str]]:
    avisos = []
    baloes = [b.strip() for b in texto.splitlines() if b.strip()]
    if not baloes:
        return [('forte', '-', 'texto vazio')]
    for i, b in enumerate(baloes, 1):
        rot = f'balão {i}'
        so_url = re.fullmatch(r'https?://\S+', b)
        palavras = len(b.split())
        if not so_url and palavras > 15:
            avisos.append(('forte', rot, f'{palavras} palavras: quebre em balões (90% das dele têm até 10)'))
        elif not so_url and palavras > 10:
            avisos.append(('fraco', rot, f'{palavras} palavras: dá para quebrar?'))
        if not so_url and b[0].isupper() and not (i == 1 and SAUDACAO.match(b)):
            avisos.append(('fraco', rot, 'começa com maiúscula (90% das dele começam minúsculas)'))
        if b.endswith('.') and not b.endswith('..'):
            avisos.append(('forte', rot, 'ponto final: ele quase nunca usa (4%)'))
        if b.count('!') >= 2 or (b.endswith('!') and i > 1):
            avisos.append(('fraco', rot, 'exclamação demais'))
        if '—' in b or '–' in b:
            avisos.append(('forte', rot, 'travessão: ele não usa'))
        if re.match(r'^\s*([-*•]|\d+[.)])\s', b):
            avisos.append(('forte', rot, 'lista: chat dele não tem lista'))
        if '**' in b or re.search(r'(^|\s)\*[^*\s][^*]*\*(\s|$)', b):
            avisos.append(('forte', rot, 'negrito'))
        if len(EMOJI.findall(b)) > 0:
            avisos.append(('fraco', rot, 'emoji: ele quase não usa'))
        baixo = b.lower()
        for p in PRONTO:
            if p in baixo:
                avisos.append(('forte', rot, f'"{p.strip()}" soa texto pronto'))
        for pad, sug in TROCAS.items():
            if re.search(pad, baixo):
                avisos.append(('fraco', rot, f'"{re.search(pad, baixo).group(0)}" → ele escreve "{sug}"'))
    if len(baloes) > 6:
        avisos.append(('fraco', '-', f'{len(baloes)} balões: dá para dizer com menos?'))
    return avisos


def main() -> int:
    if len(sys.argv) == 1 and not sys.stdin.isatty():
        sys.argv.append('-')
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    texto = sys.stdin.read() if sys.argv[1] == '-' else open(sys.argv[1], encoding='utf-8').read()
    texto = unicodedata.normalize('NFC', texto)
    avisos = checar(texto)
    for nivel, onde, msg in avisos:
        print(f'[{nivel}] {onde}: {msg}')
    if not avisos:
        print('ok: dentro do estilo')
    return 1 if any(a[0] == 'forte' for a in avisos) else 0


if __name__ == '__main__':
    sys.exit(main())
