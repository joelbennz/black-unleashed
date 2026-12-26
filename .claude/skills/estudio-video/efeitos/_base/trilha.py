# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Trilha do rosto quadro a quadro numa cena, para o pointer-callout (a ponta da linha segue a pessoa).

Uso (com o Python do motor, $PY = ~/.estudio-video/venv/bin/python): $PY trilha.py <corte.mp4> --de <s> --ate <s> [--passo 0.0667] > trilha.json

Usa o mesmo detector do scripts/rosto.py (mede: maior rosto, quadro 1080 x 1920). Grava, em tempo DA CENA:
  {"trilha_rosto": [[t, cx, cy, w], ...]}   centro e largura da caixa do rosto
Cole em P.trilha_rosto: o efeito desloca cada ponto do corpo (cabeça, ombro, peito) junto com o rosto.
Quadro sem rosto fica de fora (o efeito liga os vizinhos). Mão não é medida: ancore na cabeça ou no ombro,
ou passe uma trilha própria do cartão (cartoes[i].trilha = [[t, x, y], ...]).
"""
import argparse
import json
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import cv2  # noqa: E402
import rosto  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--de", type=float, required=True)
    ap.add_argument("--ate", type=float, required=True)
    ap.add_argument("--passo", type=float, default=1 / 15)
    a = ap.parse_args()
    cap = cv2.VideoCapture(a.video)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(a.de * fps))
    pos, prox, out = int(a.de * fps), a.de, []
    while pos / fps <= a.ate:
        ok, img = cap.read()
        if not ok:
            break
        t = pos / fps
        pos += 1
        if t + 1e-6 < prox:
            continue
        prox += a.passo
        r = rosto.mede(img)
        if r:
            x, y, w, h = r["caixa"]
            out.append([round(t - a.de, 3), round(x + w / 2, 1), round(y + h / 2, 1), round(w, 1)])
    json.dump({"trilha_rosto": out}, sys.stdout)
    print(f"\n✓ {len(out)} pontos de trilha", file=sys.stderr)


if __name__ == "__main__":
    main()
