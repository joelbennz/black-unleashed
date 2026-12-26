"""Recorte da pessoa (troca de fundo): quadros do corte com transparência onde não é a pessoa.

Uso pelo montar.py (cena "fundo"): recorta(corte.mp4, faixas_de_quadros, pasta) grava pasta/q00001.webp… (RGBA, 1080x1920)
só para os quadros pedidos, com cache (quadro já feito não é refeito).
Modelo: MediaPipe selfie multiclass 256x256 (Google, Apache 2.0; modelos/ORIGEM.txt), rodado no computador (LiteRT).
Máscara: tudo que não é fundo (cabelo, pele, rosto, roupa, acessório como óculos); fica o maior pedaço, buracos
tapados, curva suave entre 0,35 e 0,8 e média com o quadro anterior (a borda não treme).
Limpeza pelo rosto do trecho (rosto.json): nada acima do topo da cabeça nem longe dela para os lados, na altura dela.
Limite conhecido: fundo escuro encostado no cabelo escuro ainda pode deixar um fio de borda.
"""
import platform
import sys
from pathlib import Path

import cv2
import numpy as np

from comum import SKILL, H, W

import caminhos  # noqa: E402
MODELO = caminhos.ativo("modelos/selfie_multiclass_256x256.tflite")   # acervo (gêmea) primeiro, skill depois
MEMORIA = 0.55          # peso do quadro atual na média com o anterior


def _suave(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def _mascara(it, ii, oo, img):
    x = cv2.resize(cv2.cvtColor(img, cv2.COLOR_BGR2RGB), (256, 256)).astype(np.float32) / 127.5 - 1
    it.set_tensor(ii, x[None])
    it.invoke()
    o = it.get_tensor(oo)[0]
    p = np.exp(o - o.max(-1, keepdims=True))
    p /= p.sum(-1, keepdims=True)
    return cv2.resize(1 - p[..., 0], (W, H), interpolation=cv2.INTER_LINEAR)


def _limpa(a):
    b = (a > 0.5).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(b)
    if n <= 1:
        return a * 0
    m = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
    inv = 1 - m
    cv2.floodFill(inv, np.zeros((H + 2, W + 2), np.uint8), (0, 0), 0)     # tapa os buracos (óculos, boca)
    m = np.maximum(m, inv)
    m = cv2.dilate(m, np.ones((9, 9), np.uint8))
    s = _suave(a, 0.35, 0.8) * m
    s = np.maximum(s, cv2.erode(m, np.ones((25, 25), np.uint8)).astype(np.float32))
    return cv2.GaussianBlur(s.astype(np.float32), (5, 5), 0)


def _dentro_da_pessoa(r):
    """Área onde a pessoa pode estar, pelo rosto do trecho: nada acima do topo da cabeça (com folga) e, na altura da
    cabeça, nada longe do rosto para os lados. Do queixo para baixo, livre (ombro, braço, mão)."""
    x, y, w, h = r["caixa"]
    lim = np.ones((H, W), np.float32)
    topo = int(max(0, r["topo_cabeca"] - 0.12 * h))
    lim[:topo] = 0
    queixo = int(min(H, r["queixo"]))
    x0, x1 = int(max(0, x - 0.45 * w)), int(min(W, x + 1.45 * w))
    lim[topo:queixo, :x0] = 0
    lim[topo:queixo, x1:] = 0
    return cv2.GaussianBlur(lim, (61, 61), 0)


def recorta(video, faixas, pasta, rostos=None):
    """faixas: [[q0, q1], ...] índices de quadro (0 = primeiro) a recortar, inclusive. rostos: os trechos do rosto.json
    (de, ate, caixa, topo_cabeca, queixo), para limpar o que gruda longe da cabeça (cadeira, objeto atrás)."""
    try:
        from ai_edge_litert.interpreter import Interpreter
    except ModuleNotFoundError as e:
        # #2163: o ai-edge-litert não tem versão para Mac com processador Intel. Só o pacote ausente cai aqui: um pacote
        # instalado mas quebrado (DLL que falta no Windows) segue com o erro real, que é o que o suporte precisa ver.
        if not (e.name or "").startswith("ai_edge_litert"):
            raise
        if platform.system() == "Darwin" and getattr(platform, "mac" + "hine")() == "x86_64":
            sys.exit("✖ este efeito recorta a pessoa do fundo e precisa de um componente que não existe para Mac com processador "
                     "Intel. A edição parou aqui: troque, no plano, o efeito das cenas de fundo por outro e rode a edição de novo.")
        sys.exit("✖ este efeito recorta a pessoa do fundo e o componente que faz o recorte não está instalado. A edição parou aqui: "
                 "peça ao Claude para preparar o editor de vídeo de novo, ou troque o efeito das cenas de fundo por outro.")
    pasta = Path(pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    pedidos = sorted({q for a, b in faixas for q in range(a, b + 1)})
    faltam = [q for q in pedidos if not (pasta / f"q{q + 1:05d}.webp").exists()]
    if not faltam:
        return len(pedidos)
    it = Interpreter(model_path=str(MODELO))
    it.allocate_tensors()
    ii, oo = it.get_input_details()[0]["index"], it.get_output_details()[0]["index"]
    cap = cv2.VideoCapture(str(video))
    anterior, ultimo = None, -2
    for q in faltam:
        if q != ultimo + 1:
            cap.set(cv2.CAP_PROP_POS_FRAMES, q)
            anterior = None
        ok, img = cap.read()
        ultimo = q
        if not ok:
            break
        img = cv2.resize(img, (W, H), interpolation=cv2.INTER_AREA)
        a = _mascara(it, ii, oo, img)
        if anterior is not None:
            a = MEMORIA * a + (1 - MEMORIA) * anterior
        anterior = a
        al = _limpa(a)
        r = next((r for r in (rostos or []) if r.get("caixa") and r["de"] - 1e-3 <= q / 30 < r["ate"]), None)
        if r:
            al = al * _dentro_da_pessoa(r)
        alfa = (al * 255).astype(np.uint8)
        cv2.imwrite(str(pasta / f"q{q + 1:05d}.webp"), np.dstack([img, alfa]), [cv2.IMWRITE_WEBP_QUALITY, 92])
    return len(pedidos)
