#!/usr/bin/env python3
"""Compara duas capturas de copy da mesma página (c1 e c2, tiradas com horas de
intervalo) e mostra se a página mudou: similaridade da copy e as linhas que só
aparecem numa das duas. É assim que um teste A/B ou uma troca de versão aparece.

Uso:
  python3 compara_capturas.py <pagina_c1_copy.md> <pagina_c2_copy.md>
  python3 compara_capturas.py --pasta <pasta>      (pareia todo *_c1_copy.md com o *_c2_copy.md de mesmo nome)
  ... [--saida relatorio.md]

Os arquivos *_copy.md saem do captura_pagina.js (rode duas vezes, com nomes
terminando em _c1 e _c2). Similaridade perto de 1,00 = mesma página; abaixo de
0,80 vale abrir os dois prints lado a lado. Só biblioteca padrão.
"""
import argparse
import difflib
import glob
import os
import sys


def linhas(caminho):
    with open(caminho, encoding="utf-8") as f:
        # ignora o cabeçalho de metadados (data da captura muda sempre)
        return [l.strip() for l in f if l.strip() and not l.startswith("- Capturada em")]


def compara(c1, c2):
    a, b = linhas(c1), linhas(c2)
    r = difflib.SequenceMatcher(None, "\n".join(a), "\n".join(b)).ratio()
    sb, sa = set(b), set(a)
    return r, [l for l in a if l not in sb], [l for l in b if l not in sa]


def main():
    ap = argparse.ArgumentParser(description="Compara as capturas c1 e c2 de uma página.")
    ap.add_argument("arquivos", nargs="*", help="c1_copy.md e c2_copy.md")
    ap.add_argument("--pasta", help="pasta com pares *_c1_copy.md e *_c2_copy.md")
    ap.add_argument("--saida", help="grava o relatório em Markdown neste arquivo")
    args = ap.parse_args()

    pares = []
    if args.pasta:
        for c1 in sorted(glob.glob(os.path.join(args.pasta, "**", "*_c1_copy.md"), recursive=True)):
            c2 = c1.replace("_c1_copy.md", "_c2_copy.md")
            if os.path.exists(c2):
                pares.append((c1, c2))
    elif len(args.arquivos) == 2:
        pares.append(tuple(args.arquivos))
    else:
        ap.print_help()
        sys.exit(1)
    if not pares:
        print("nenhum par c1/c2 encontrado")
        sys.exit(1)

    tabela = ["| Página | Similaridade da copy | Linhas só na c1 | Linhas só na c2 |", "|---|---|---|---|"]
    detalhes = []
    for c1, c2 in pares:
        r, so1, so2 = compara(c1, c2)
        nome = os.path.basename(c1).replace("_c1_copy.md", "")
        tabela.append(f"| {nome} | {r:.2f} | {len(so1)} | {len(so2)} |")
        if so1 or so2:
            detalhes += [f"## {nome} (similaridade {r:.2f})", "", "Só na c1:"] + [f"- {l[:200]}" for l in so1[:15]]
            detalhes += ["", "Só na c2:"] + [f"- {l[:200]}" for l in so2[:15]] + [""]
    texto = "\n".join(["# Variantes entre a captura c1 e a c2", ""] + tabela + [""] + detalhes)
    if args.saida:
        with open(args.saida, "w", encoding="utf-8") as f:
            f.write(texto)
    print(texto)


if __name__ == "__main__":
    main()
