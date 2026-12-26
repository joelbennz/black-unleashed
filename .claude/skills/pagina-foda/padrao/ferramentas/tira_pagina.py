#!/usr/bin/env python3
"""Transforma o print de página inteira (até cerca de 55 mil px de altura) numa
"tira": a página reduzida e cortada em colunas lado a lado, numa imagem só de
até cerca de 1900 x 1400 px. Serve para uma IA ver de uma vez a sequência de
seções, a hierarquia visual e onde entra cada prova, sem abrir 30 prints.

Uso:
  python3 tira_pagina.py <print_mobile.png> [saida.jpg]

Se existir <nome>_mobile_revelada.png ao lado (bloco oculto até o pitch
aberto), use esse arquivo. Requer Pillow (pip install pillow, de preferência
dentro de um ambiente virtual).
"""
import os
import sys

from PIL import Image

Image.MAX_IMAGE_PIXELS = None


def tira(src, dest, larg_col=190, alt_col=1350, max_cols=10):
    im = Image.open(src).convert("RGB")
    alt_total = round(im.height * larg_col / im.width)
    cols = max(1, -(-alt_total // alt_col))
    if cols > max_cols:  # página muito longa: estreita a coluna para caber em 10
        larg_col = max(110, round(larg_col * max_cols / cols))
        alt_total = round(im.height * larg_col / im.width)
        cols = min(max_cols, -(-alt_total // alt_col))
        alt_col = -(-alt_total // cols)
    im = im.resize((larg_col, alt_total), Image.LANCZOS)
    out = Image.new("RGB", (cols * (larg_col + 6) - 6, min(alt_col, alt_total)), (255, 255, 255))
    for i in range(cols):
        out.paste(im.crop((0, i * alt_col, larg_col, min((i + 1) * alt_col, alt_total))), (i * (larg_col + 6), 0))
    out.save(dest, quality=72)
    return cols


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    src = sys.argv[1]
    dest = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(src)[0] + "_tira.jpg"
    c = tira(src, dest)
    print(f"{dest} ({c} colunas)")
