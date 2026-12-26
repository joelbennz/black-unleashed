# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Ensaio do lote 3 da Unleashed v3: painel-de-numeros e foco-no-titulo sobre brutos reais de teste.

Uso (com o Python do motor, que tem cv2, numpy e PIL):
  $PY teste_lote3.py [--marcas prumo black-unleashed teste-aurora] [--folha] [--check]

Para cada marca, monta um projeto em efeitos/_teste/lote3-<marca>/ com 4 cenas:
  painel_medio  painel-de-numeros no c04 (plano médio, câmera parada: os 3 cartões cabem)
  painel_close  painel-de-numeros no c02 (close na mão: a janela fica alta e o efeito corta cartões)
  foco_medio    foco-no-titulo no c04 (título acima da cabeça ou abaixo do queixo)
  foco_close    foco-no-titulo no c01 (close: confere o espaço)
Rosto e trilha saem do mesmo detector do scripts/rosto.py, medidos aqui. Roda o lint de cada projeto (e o check com
--check). Com --folha, faz a folha de quadros da Prumo (_base/folha.py: quadros + conferência das bordas).
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import cv2

AQUI = Path(__file__).resolve().parent
EFEITOS = AQUI.parent
sys.path.insert(0, str(AQUI))
sys.path.append(str(EFEITOS.parent / "scripts"))   # depois do _base: o scripts/ também tem um montar.py
import montar  # noqa: E402
import rosto as motor_rosto  # noqa: E402
import caminhos  # noqa: E402
ENSAIO = caminhos.ensaio()   # efeitos/_teste no acervo (gêmea); sem acervo, na skill

BRUTOS = ENSAIO / "checa-bruto" / "brutos"
MARCAS = {"prumo": EFEITOS / "exemplos" / "marca-ficticia-prumo.json",
          "black-unleashed": EFEITOS / "exemplos" / "marca-black-unleashed.json",
          "teste-aurora": EFEITOS / "exemplos" / "marca-teste-aurora.json"}
CENAS = [("painel_medio", "painel-de-numeros", "c04"), ("painel_close", "painel-de-numeros", "c02"),
         ("foco_medio", "foco-no-titulo", "c04"), ("foco_close", "foco-no-titulo", "c01")]


def mede_rosto(video, dur, passo=1 / 15):
    """rosto.json do trecho (caixa típica, zona, olhos_boca, queixo, topo) + trilha [[t, cx, cy, w], ...]."""
    cap = cv2.VideoCapture(str(video))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    medidas, trilha, q, prox = [], [], 0, 0.0
    while q / fps <= dur:
        ok, img = cap.read()
        if not ok:
            break
        t = q / fps
        q += 1
        if t + 1e-6 < prox:
            continue
        prox += passo
        img = cv2.resize(img, (1080, 1920))
        r = motor_rosto.mede(img)
        if r:
            medidas.append(r)
            x, y, w, h = r["caixa"]
            trilha.append([round(t, 3), round(x + w / 2, 1), round(y + h / 2, 1), round(w, 1)])
    cap.release()
    return motor_rosto.resume(medidas), trilha


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--marcas", nargs="*", default=list(MARCAS))
    ap.add_argument("--folha", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    cache = {}
    falhas = 0
    for nome in a.marcas:
        marca = json.loads(MARCAS[nome].read_text(encoding="utf-8"))
        proj = ENSAIO / f"lote3-{nome}"
        for cid, chave, caso in CENAS:
            p = json.loads((EFEITOS / chave / "parametros.json").read_text(encoding="utf-8"))
            bruto = BRUTOS / f"{caso}.mp4"
            if caso not in cache:
                cache[caso] = mede_rosto(bruto, p["duracao"])
            rosto, trilha = cache[caso]
            p["midia"]["bruto"]["src"] = str(bruto)
            p["rosto"] = rosto
            if "trilha_rosto" in p:
                p["trilha_rosto"] = trilha
            montar.monta(chave, p, marca, proj, cid)
            print(f"  ✓ {proj.name}: {cid} ({chave} sobre {caso}, rosto {rosto['caixa']})")
        r = subprocess.run(["npx", "hyperframes", "lint"], cwd=proj, capture_output=True, text=True)
        saida = (r.stdout + r.stderr).strip()
        print(f"── lint {proj.name} ──\n" + "\n".join(l for l in saida.splitlines() if "skills" not in l and "Run: npx" not in l)[-3000:])
        falhas += r.returncode != 0
        if a.check:
            r = subprocess.run(["npx", "hyperframes", "check"], cwd=proj, capture_output=True, text=True)
            print(f"── check {proj.name} ──\n" + (r.stdout + r.stderr)[-3000:])
            falhas += r.returncode != 0
        if a.folha and nome == "prumo":
            r = subprocess.run([sys.executable, str(AQUI / "folha.py"), str(proj)])
            falhas += r.returncode != 0
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
