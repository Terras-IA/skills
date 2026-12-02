#!/usr/bin/env python3
"""PNG fiel às fontes: SVG pela CLI do draw.io, rasterizado pelo Chrome sem tela.

O PNG direto da CLI do draw.io (32.x no Linux) ignora as fontes instaladas e cai
em serifa genérica; o SVG que ela gera referencia as fontes certas e o Chrome as
aplica. Arquivo local da casa (não vem do upstream).

  python3 png_via_chrome.py <arquivo.drawio> <saida.png> [--scale 2] [--page N]
"""
import argparse, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path


def achar(*nomes):
    for n in nomes:
        p = shutil.which(n)
        if p:
            return p
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('entrada')
    ap.add_argument('saida')
    ap.add_argument('--scale', type=float, default=1.0)
    ap.add_argument('--page', type=int, default=1)
    a = ap.parse_args()

    drawio = os.environ.get('DRAWIO') or achar('drawio', 'draw.io')
    chrome = os.environ.get('CHROME') or achar('google-chrome', 'chromium', 'chromium-browser')
    if not drawio or not chrome:
        sys.exit('falta ' + ('drawio' if not drawio else 'google-chrome/chromium'))

    with tempfile.TemporaryDirectory() as tmp:
        svg = Path(tmp) / 'p.svg'
        subprocess.run([drawio, '--no-sandbox', '-x', '-f', 'svg', '-p', str(a.page), '-o', str(svg), a.entrada],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
        if not svg.exists():
            sys.exit('a CLI do draw.io não gerou o SVG')
        cab = svg.read_text(encoding='utf-8')[:2000]
        w = re.search(r'\bwidth="([\d.]+)px"', cab) or re.search(r'\bwidth="([\d.]+)"', cab)
        h = re.search(r'\bheight="([\d.]+)px"', cab) or re.search(r'\bheight="([\d.]+)"', cab)
        if not (w and h):
            sys.exit('SVG sem largura/altura legíveis')
        html = Path(tmp) / 'p.html'
        html.write_text('<!doctype html><style>html,body{margin:0;background:transparent}</style>'
                        f'<img src="p.svg" width="{w.group(1)}" height="{h.group(1)}">', encoding='utf-8')
        saida = Path(a.saida).resolve()
        subprocess.run([chrome, '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars',
                        f'--force-device-scale-factor={a.scale}', f'--screenshot={saida}',
                        f'--window-size={int(float(w.group(1)) + 0.999)},{int(float(h.group(1)) + 0.999)}',
                        html.as_uri()], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    if not saida.exists():
        sys.exit('o Chrome não gerou o PNG')
    print(saida)


if __name__ == '__main__':
    main()
