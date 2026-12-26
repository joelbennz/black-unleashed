#!/usr/bin/env python3
"""Afina a borda branca das poses e grava o adesivo final (sombra + brilho), pronto para o motor.
Uso: python3 borda.py <poses-originais> <saida> [come_px=13]
O gerador de imagem entrega a borda com uns 20 px (em 1200 de altura). A referência do formato usa borda fina: sobram ~7 px."""
import os, pathlib, subprocess, sys, tempfile
E, S = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); N = int(sys.argv[3]) if len(sys.argv) > 3 else 13
tmp = pathlib.Path(tempfile.mkdtemp())
for f in sorted(E.glob("*.png")):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-filter_complex",
                    "format=rgba,split[c][a];[a]alphaextract," + ",".join(["erosion"] * N) + ",gblur=sigma=0.7[m];[c][m]alphamerge", str(tmp / f.name)], check=True)
subprocess.run(["node", str(pathlib.Path(__file__).parent / "motor/adesivo.mjs"), str(tmp), str(S), "0"], check=True, env=os.environ)
print("ok", len(list(S.glob("*.png"))), "poses com borda fina em", S)
