# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Pré-render do contorno-de-giz (ESPEC §37): o contorno do recorte da pessoa, quadro a quadro, como traço SVG.

Uso (com o Python do motor, que tem cv2 e numpy):
  $PY giz_prerender.py <pessoa.webm> --saida <giz.json> [--de 0] [--dur 5] [--passo 3] [--semente 37]

O que faz:
  1. decodifica o recorte (VP9 com alfa) pelo ffmpeg e fica só com o canal alfa, em 1/4 da resolução (270 x 480);
  2. a cada `passo` quadros (padrão 3 = 10 por segundo, "animação de 3 em 3") acha o contorno da pessoa com OpenCV
     (cv2.findContours, BSD/Apache), tira os trechos que correm pela borda do quadro (a pessoa é cortada pelo
     quadro: a borda do quadro não é contorno), reamostra a distâncias iguais e suaviza;
  3. "ferve": cada passo ganha um deslocamento nosso (ruído suave ao longo do traço, semente fixa por passo),
     então o traço treme de leve mesmo com a pessoa parada;
  4. grava {"passo", "fps", "w", "h", "faixa", "ocupa" (extensão x da pessoa em cada faixa de altura, de todos os passos),
     "quadros": [{"t", "d"}...], "avisos": [...]} com o traço de cada passo em
     coordenadas 1080 x 1920 (um único atributo `d`, comprimento normalizado no efeito por pathLength).

Determinístico: mesma entrada e mesma semente dão o mesmo arquivo, byte a byte (duas rodadas iguais).
Aviso "pula": o contorno mudou de área mais de 30% entre dois passos seguidos (recorte tremido: o efeito não entra).
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

W, H, ESC = 1080, 1920, 4
SW, SH = W // ESC, H // ESC


def decodifica(src, de, dur):
    """Gera o canal alfa de cada quadro (SH x SW, uint8) do recorte, de `de` a `de + dur`, a 30 q/s."""
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{de}", "-t", f"{dur}", "-c:v", "libvpx-vp9", "-i", str(src),
           "-vf", f"fps=30,scale={SW}:{SH}:flags=area", "-pix_fmt", "rgba", "-f", "rawvideo", "-"]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode:
        sys.exit("✗ ffmpeg: " + r.stderr.decode()[-400:])
    buf = np.frombuffer(r.stdout, np.uint8)
    n = buf.size // (SW * SH * 4)
    return buf[: n * SW * SH * 4].reshape(n, SH, SW, 4)[..., 3]


def reamostra(pts, passo):
    """Reamostra uma polilinha aberta a distâncias iguais."""
    if len(pts) < 3:
        return pts
    seg = np.hypot(*np.diff(pts, axis=0).T)
    s = np.concatenate([[0], np.cumsum(seg)])
    if s[-1] < passo * 2:
        return pts
    n = max(int(s[-1] / passo), 3)
    alvo = np.linspace(0, s[-1], n)
    return np.stack([np.interp(alvo, s, pts[:, 0]), np.interp(alvo, s, pts[:, 1])], axis=1)


def suaviza(pts, fechada, k=3):
    """Média móvel sobre o traço (nas pontas de um traço aberto, repete o extremo)."""
    modo = "wrap" if fechada else "edge"
    out = pts.copy()
    for eixo in (0, 1):
        v = np.pad(pts[:, eixo], k, mode=modo)
        out[:, eixo] = np.convolve(v, np.ones(2 * k + 1) / (2 * k + 1), mode="valid")
    return out


def trechos(mask):
    """Contornos da pessoa (os maiores), cada um cortado nos pontos que correm pela borda do quadro.
    Devolve lista de polilinhas (N, 2) em coordenadas de 1080 x 1920 e a área total."""
    m = (mask > 127).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    area_total = float(m.sum())
    cs = [c for c in cs if cv2.contourArea(c) > 0.012 * SW * SH]
    cs.sort(key=lambda c: -cv2.contourArea(c))
    saida = []
    for c in cs[:3]:
        p = c[:, 0, :].astype(np.float32)
        na_borda = (p[:, 0] <= 1) | (p[:, 0] >= SW - 2) | (p[:, 1] <= 1) | (p[:, 1] >= SH - 2)
        if na_borda.all():
            continue
        if na_borda.any():                               # gira para começar logo depois de um trecho de borda
            fim_borda = np.where(na_borda & ~np.roll(na_borda, -1))[0][0] + 1
            p, na_borda = np.roll(p, -fim_borda, axis=0), np.roll(na_borda, -fim_borda)
            parte, atual = [], []
            for q, b in zip(p, na_borda):
                if b:
                    if len(atual) > 8:
                        parte.append(np.array(atual))
                    atual = []
                else:
                    atual.append(q)
            if len(atual) > 8:
                parte.append(np.array(atual))
            fechada = False
        else:
            # contorno fechado: começa no ponto mais alto (a cabeça) e fecha de volta nele
            i = int(np.argmin(p[:, 1] * SW + p[:, 0]))
            p = np.roll(p, -i, axis=0)
            parte, fechada = [np.vstack([p, p[:1]])], True
        for q in parte:
            q = q * ESC + ESC / 2
            q = reamostra(q, 16.0)
            if len(q) < 4:
                continue
            saida.append(suaviza(q, fechada and False, 2))
    return saida, area_total


def ferve(trecho, rng, amp):
    """Ruído suave ao longo do traço (soma de duas ondas de fase aleatória) na direção normal e na tangente."""
    n = len(trecho)
    u = np.linspace(0, 1, n)
    dx = np.zeros(n)
    dy = np.zeros(n)
    for f in (3.0, 7.0):
        for eixo in (0, 1):
            fase = rng.uniform(0, 2 * np.pi)
            v = np.sin(2 * np.pi * f * u * (1 + 0.3 * rng.rand()) + fase) * amp / (f ** 0.35)
            if eixo == 0:
                dx += v
            else:
                dy += v
    return trecho + np.stack([dx, dy], axis=1)


def caminho(trechos_):
    """Polilinha -> `d` com curvas (pontos médios, quadráticas): sai suave e curto."""
    d = []
    for q in trechos_:
        q = np.round(q).astype(int)
        d.append(f"M{q[0][0]} {q[0][1]}")
        for i in range(1, len(q) - 1):
            mx, my = (q[i][0] + q[i + 1][0]) // 2, (q[i][1] + q[i + 1][1]) // 2
            d.append(f"Q{q[i][0]} {q[i][1]} {mx} {my}")
        d.append(f"L{q[-1][0]} {q[-1][1]}")
    return "".join(d)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("recorte")
    ap.add_argument("--saida", required=True)
    ap.add_argument("--de", type=float, default=0.0)
    ap.add_argument("--dur", type=float, default=5.0)
    ap.add_argument("--passo", type=int, default=3)
    ap.add_argument("--semente", type=int, default=37)
    ap.add_argument("--amp", type=float, default=4.5, help="quanto o traço ferve, em px do quadro de 1080")
    a = ap.parse_args()
    alfa = decodifica(a.recorte, a.de, a.dur + 0.1)
    quadros, avisos, area_ant, vazios = [], [], None, 0
    ultimo = None
    uniao = np.zeros((SH, SW), bool)                    # onde a pessoa já esteve, em qualquer passo (para achar espaço livre)
    for i in range(0, len(alfa), a.passo):
        uniao |= alfa[i] > 127
        ts, area = trechos(alfa[i])
        if not ts:                                       # sem pessoa neste passo: repete o último traço bom
            vazios += 1
            if ultimo is not None:
                quadros.append({"t": round(i / 30, 3), "d": ultimo})
            continue
        if area_ant and abs(area - area_ant) / area_ant > 0.30:
            avisos.append(f"pula: a área da pessoa mudou {abs(area - area_ant) / area_ant:.0%} em t={i / 30:.2f}s")
        area_ant = area
        rng = np.random.RandomState(a.semente * 1000 + i // a.passo)
        d = caminho([ferve(t, rng, a.amp) for t in ts])
        ultimo = d
        quadros.append({"t": round(i / 30, 3), "d": d})
    if vazios > len(alfa) / a.passo * 0.2:
        avisos.append(f"recorte sem pessoa em {vazios} passos de {len(alfa) // a.passo}: o efeito não entra")
    FAIXA = 40                                           # px do quadro de 1080: extensão x de cada faixa de altura
    ocupa = []
    for y in range(0, H, FAIXA):
        cols = np.where(uniao[y // ESC:(y + FAIXA) // ESC].any(axis=0))[0]
        ocupa.append([int(cols[0] * ESC), int(cols[-1] * ESC + ESC)] if len(cols) else None)
    Path(a.saida).parent.mkdir(parents=True, exist_ok=True)
    Path(a.saida).write_text(json.dumps({"passo": a.passo, "fps": 30, "w": W, "h": H, "semente": a.semente,
                                         "faixa": FAIXA, "ocupa": ocupa, "quadros": quadros, "avisos": avisos[:8]}, separators=(",", ":")), encoding="utf-8")
    kb = Path(a.saida).stat().st_size / 1024
    print(f"✓ {len(quadros)} traços ({kb:.0f} KB) -> {a.saida}" + (f" · avisos: {avisos[:3]}" if avisos else ""))


if __name__ == "__main__":
    main()
