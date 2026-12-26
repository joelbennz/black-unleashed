"""Acha o rosto em cada trecho do vídeo cortado (para pôr legenda e peças fora dele e centrar a câmera).

Uso: python rosto.py <projeto>
Lê <projeto>/corte.mp4 e corte.json. Grava <projeto>/rosto.json, tudo no quadro 1080x1920:
  "trechos": um por pedaço do corte (o rosto muda de uma tomada para outra), cada um com
     "de"/"ate" (segundos do corte), "id" (o do agente), "caixa" [x, y, w, h] (rosto típico = mediana),
     "zona" [x0, y0, x1, y1] (zona proibida = união das caixas, + 8% da altura do rosto acima e 7% abaixo),
     "topo_cabeca" (topo da caixa - 35% da altura do rosto), "queixo" (base da zona),
     "olhos_boca" [x0, y0, x1, y1] (olhos e boca, com folga), "achado" (fração das amostras com rosto);
     sem rosto no trecho: "caixa": null.
  "caixa": a mediana do vídeo todo (para quem ainda usa um rosto só).
Detector: YuNet (shorts/modelos, MIT), confiança mínima 0,7, quadro reduzido a 540 px de lado curto, uma amostra
a cada 0,25 s (de 3 a 40 por trecho). Rosto com menos de 6% da altura do quadro não conta (gente ao fundo).
"""
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent.parent / "shorts"))
from comum import H, W, grava_json, le_json  # noqa: E402
from rostos import detecta_com_marcos  # noqa: E402

PASSO, MIN_AMOSTRAS, MAX_AMOSTRAS = 0.25, 3, 40
CONFIANCA = 0.7
LADO_CURTO = 540
ROSTO_MINIMO = 0.06          # da altura do quadro
ACIMA, ABAIXO = 0.08, 0.07   # margem da zona proibida, em altura do rosto
CABECA = 0.35                # topo da cabeça acima do topo da caixa, em altura do rosto


def quadro(cap, t):
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
    ok, img = cap.read()
    return img if ok else None


def mede(img):
    """Maior rosto do quadro, no sistema 1080x1920, ou None."""
    h0, w0 = img.shape[:2]
    k = LADO_CURTO / min(h0, w0)
    peq = cv2.resize(img, (round(w0 * k), round(h0 * k)), interpolation=cv2.INTER_AREA) if k < 1 else img
    k = peq.shape[1] / w0
    achados = [r for r in detecta_com_marcos(peq, CONFIANCA) if r["caixa"][3] / peq.shape[0] >= ROSTO_MINIMO]
    if not achados:
        return None
    r = max(achados, key=lambda r: r["caixa"][2] * r["caixa"][3])
    e = W / (w0 * k)                                   # de volta para 1080x1920
    return {"caixa": [v * e for v in r["caixa"]], "pontos": [[x * e, y * e] for x, y in r["olhos"] + r["boca"]]}


def resume(medidas):
    caixas = np.array([m["caixa"] for m in medidas])
    x, y, w, h = np.median(caixas, axis=0)
    x0, y0 = caixas[:, 0].min(), caixas[:, 1].min()
    x1, y1 = (caixas[:, 0] + caixas[:, 2]).max(), (caixas[:, 1] + caixas[:, 3]).max()
    zona = [x0, y0 - ACIMA * h, x1, y1 + ABAIXO * h]
    pts = np.array([p for m in medidas for p in m["pontos"]])
    folga = 0.12 * w
    olhos_boca = [pts[:, 0].min() - folga, pts[:, 1].min() - folga, pts[:, 0].max() + folga, pts[:, 1].max() + folga]
    return {"caixa": [round(float(v)) for v in (x, y, w, h)], "zona": [round(float(v)) for v in zona],
            "topo_cabeca": round(float(y - CABECA * h)), "queixo": round(float(zona[3])),
            "olhos_boca": [round(float(v)) for v in olhos_boca]}


def main():
    proj = Path(sys.argv[1])
    cap = cv2.VideoCapture(str(proj / "corte.mp4"))
    corte = le_json(proj / "corte.json")
    trechos = corte.get("trechos") or [{"corte_ini": 0.0, "orig_ini": 0.0, "orig_fim": corte["dur_corte"]}]
    saida, todas, amostras = [], [], 0
    # leitura SEQUENCIAL (grab pula sem decodificar a imagem inteira): o seek por tempo a cada amostra custava ~1 s cada
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    plano_amostras = []
    for k, m in enumerate(trechos):
        de = m["corte_ini"]
        dur = m["orig_fim"] - m["orig_ini"]
        n = int(min(MAX_AMOSTRAS, max(MIN_AMOSTRAS, round(dur / PASSO))))
        plano_amostras.append((n, [de + dur * (j + 0.5) / n for j in range(n)]))
    alvo = sorted({int(round(t * fps)) for _, ts in plano_amostras for t in ts})
    quadros, pos = {}, -1
    for idx in alvo:
        while pos < idx - 1:
            if not cap.grab():
                break
            pos += 1
        ok, img = cap.read()
        pos += 1
        if ok:
            quadros[idx] = mede(img)
    for k, m in enumerate(trechos):
        de = m["corte_ini"]
        dur = m["orig_fim"] - m["orig_ini"]
        n, tempos = plano_amostras[k]
        medidas = []
        for t in tempos:
            amostras += 1
            r = quadros.get(int(round(t * fps)))
            if r:
                medidas.append(r)
        item = {"id": m.get("id", f"t{k + 1}"), "parte": m.get("parte", 1), "de": round(de, 3), "ate": round(de + dur, 3),
                "achado": round(len(medidas) / n, 2)}
        item.update(resume(medidas) if medidas else {"caixa": None})
        saida.append(item)
        todas += medidas
    if todas:
        caixa = [round(float(v)) for v in np.median(np.array([m["caixa"] for m in todas]), axis=0)]
    else:
        caixa = [round(W * 0.3), round(H * 0.25), round(W * 0.4), round(W * 0.4)]   # palpite: rosto no terço de cima
        print("⚠ nenhum rosto achado; usando posição padrão")
    sem = [t["id"] for t in saida if t["caixa"] is None]
    grava_json(proj / "rosto.json", {"caixa": caixa, "amostras": amostras, "achado": round(len(todas) / max(1, amostras), 2),
                                     "detector": "YuNet 0,7", "trechos": saida})
    print(f"✓ rosto em {len(saida) - len(sem)} de {len(saida)} trechos ({len(todas)}/{amostras} amostras) · mediana {caixa}")
    if sem:
        print(f"  ⚠ sem rosto em: {', '.join(sem)} (peças e legenda usam a posição sem rosto ali)")


if __name__ == "__main__":
    main()
