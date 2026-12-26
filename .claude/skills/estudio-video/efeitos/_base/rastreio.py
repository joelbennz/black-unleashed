# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Rastreio do rosto quadro a quadro, suavizado, para a etiqueta-que-segue e a pilha-de-palavras (Unleashed v3 lote 5).

Uso (com o Python do motor, que tem cv2 e numpy):
  $PY rastreio.py <corte.mp4> --de <s> --dur <s> [--fps 30] > rastro.json

Mesmo detector do scripts/rosto.py (YuNet, MIT). Mede o maior rosto em TODO quadro da janela (1080 x 1920), preenche
os quadros sem rosto ligando os vizinhos e suaviza nos dois sentidos (filtro gaussiano de fase zero: o rastro não
atrasa nem treme). A inclinação sai da linha dos olhos. Grava, em tempo DA CENA (o quadro 0 é o `de`):
  {"fps": 30, "q": [[cx, cy, w, h, ang_graus], ...], "achado": 0..1, "buraco_max": s}
Cole em P.rastro. Sem dependência nova: só cv2 e numpy do motor.
"""
import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import cv2  # noqa: E402
import rosto as motor_rosto  # noqa: E402

SIGMA_S = 0.14        # suavização (s). Tira o tremor do detector sem atrasar (fase zero)


def gauss(v, sigma_q):
    """Suavização gaussiana de fase zero numa série 1D (bordas espelhadas)."""
    n = int(max(1, round(sigma_q * 3)))
    k = np.exp(-0.5 * (np.arange(-n, n + 1) / sigma_q) ** 2)
    k /= k.sum()
    p = np.pad(v, n, mode="reflect") if len(v) > n else np.pad(v, n, mode="edge")
    return np.convolve(p, k, mode="valid")


def mede_janela(video, de, dur, fps=30):
    cap = cv2.VideoCapture(str(video))
    f0 = cap.get(cv2.CAP_PROP_FPS) or 30.0
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(de * f0)))
    n = int(round(dur * fps))
    cru = np.full((n, 5), np.nan)
    for i in range(n):
        # lê pelo tempo desejado (vídeo em outro fps: pula/repete quadros em vez de deslizar)
        alvo = int(round((de + i / fps) * f0))
        pos = int(cap.get(cv2.CAP_PROP_POS_FRAMES))
        while pos < alvo:
            cap.grab()
            pos += 1
        ok, img = cap.read()
        if not ok:
            break
        img = cv2.resize(img, (1080, 1920))
        r = motor_rosto.mede(img)
        if not r:
            continue
        x, y, w, h = r["caixa"]
        pts = r["pontos"]
        e = sorted(pts[:2], key=lambda p: p[0])
        ang = math.degrees(math.atan2(e[1][1] - e[0][1], e[1][0] - e[0][0]))
        cru[i] = [x + w / 2, y + h / 2, w, h, ang]
    cap.release()
    return cru


def rastro(video, de, dur, fps=30):
    cru = mede_janela(video, de, dur, fps)
    n = len(cru)
    ok = ~np.isnan(cru[:, 0])
    if ok.sum() < 3:
        raise SystemExit("✗ rastreio: menos de 3 quadros com rosto na janela (sem rosto, a etiqueta não entra)")
    idx = np.arange(n)
    liga = np.stack([np.interp(idx, idx[ok], cru[ok, j]) for j in range(5)], axis=1)
    # ponto fora da curva (o detector pula): mediana móvel curta antes da gaussiana
    med = liga.copy()
    for j in range(5):
        p = np.pad(liga[:, j], 2, mode="edge")
        med[:, j] = np.median(np.stack([p[k:k + n] for k in range(5)]), axis=0)
    suave = np.stack([gauss(med[:, j], SIGMA_S * fps) for j in range(5)], axis=1)
    # buraco máximo (s) sem rosto medido
    mx = cur = 0
    for v in ok:
        cur = 0 if v else cur + 1
        mx = max(mx, cur)
    return {"fps": fps, "q": [[round(float(v), 1) if j < 4 else round(float(v), 2) for j, v in enumerate(l)] for l in suave],
            "achado": round(float(ok.mean()), 3), "buraco_max": round(mx / fps, 2)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--de", type=float, default=0.0)
    ap.add_argument("--dur", type=float, required=True)
    ap.add_argument("--fps", type=int, default=30)
    a = ap.parse_args()
    r = rastro(a.video, a.de, a.dur, a.fps)
    json.dump(r, sys.stdout)
    print(f"\n✓ {len(r['q'])} quadros, rosto em {r['achado']:.0%}, maior buraco {r['buraco_max']} s", file=sys.stderr)


if __name__ == "__main__":
    main()
