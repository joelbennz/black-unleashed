# BLACK UNLEASHED · biblioteca de efeitos · código original
"""checa-bruto: mede o bruto uma vez e diz, para cada efeito da biblioteca, ENTRA, OLHAR ou FORA (ESPEC, seção T).

Uso (com o Python do motor, $PY = ~/.estudio-video/venv/bin/python):
  $PY checa_bruto.py <bruto.mp4> [--saida <pasta>] [--de <s>] [--ate <s>] [--so <efeito> ...] [--sem-recorte]

O que mede (tudo local, nada de rede, nada pago):
  - cortes: onde o plano troca (histograma de cor entre quadros, comparado com a vizinhança);
  - por trecho entre cortes:
      enquadramento  aberto · medio · close · colado, pela altura da caixa do rosto (scripts/rosto.py, YuNet);
      camera         parada · balanca · anda, pelo movimento do FUNDO (fora da pessoa) entre quadros;
      parede         faixas calmas dentro da zona segura: acima da cabeça, à esquerda, à direita;
      texto_sob_queixo  cabe uma linha de texto entre o queixo e o fim da zona segura;
      recorte        limpo ou tremido: a borda do recorte (MediaPipe, o mesmo do scripts/recorte.py) tremendo.
De onde lê o que cada efeito precisa: o bloco "precisa" do parametros.json de cada efeito (efeitos/<chave>/).
Efeito sem bloco "precisa" sai na lista "sem dado" (o dono do efeito ainda não escreveu).

Saída em <pasta> (padrão: <pasta do bruto>/checa-bruto/<nome do bruto>/):
  checa-bruto.json   medidas + veredito de cada efeito
  checa-bruto.md     o mesmo em português simples, para o editor
  provas/trecho-N.jpg  3 quadros de prova de cada trecho (só quando algum efeito deu OLHAR): zona segura em
                       branco, rosto em vermelho, faixas calmas em verde. O editor olha e decide.
"""
import argparse
import json
import re
import sys
from pathlib import Path

import cv2
import numpy as np

AQUI = Path(__file__).resolve().parent
EFEITOS = AQUI.parent
SCRIPTS = EFEITOS.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

W, H = 1080, 1920
ZONA = (140, 230, 940, 1530)          # zona segura do DNA Editorial
PASSO = 0.1                            # amostra de movimento e corte (s)
PASSO_ROSTO = 0.5                      # amostra do rosto (s)
PEQ = 4                                # quadro pequeno = 1/4 (270 x 480)

# Réguas próprias (medidas nos 10 brutos de _teste/checa-bruto/, não vêm de nenhum original).
REGUA = {
    "rosto_aberto": 0.16,      # altura do rosto / altura do quadro: abaixo disto é aberto
    "rosto_medio": 0.36,       # abaixo disto é médio
    "rosto_close": 0.52,       # abaixo disto é close; acima, colado
    "rosto_colado_larg": 0.75, # largura do rosto / largura do quadro: acima disto é colado
    "corte": 0.42,             # distância de histograma (Bhattacharyya) para ser corte...
    "corte_vizinhos": 3.0,     # ...e tantas vezes a mediana da vizinhança
    "balanca": 4.0,            # tremor do fundo (px por 0,1 s, quadro 1080) para deixar de ser parada
    "balanca_deriva": 25.0,    # ou deriva em 2 s (px) acima disto
    "anda": 150.0,             # deriva do fundo em 2 s (px) acima disto: a câmera anda
    "anda_zoom": 0.12,         # ou o fundo cresce/encolhe mais que isto
    "calmo_grad": 9.0,         # textura média (gradiente) de um ponto calmo
    "calmo_tempo": 12.0,       # variação no tempo de um ponto calmo
    "faixa_calma": 0.62,       # fração calma de uma linha/coluna para contar
    "acima_min": 150,          # altura mínima (px) da faixa calma acima da cabeça
    "lado_min": 190,           # largura mínima (px) da faixa calma ao lado
    "sob_queixo": 260,         # espaço (px) entre o queixo e o fim da zona para caber texto
    "acima_texto": 200,        # espaço (px) entre o topo da zona e o topo da cabeça para caber um título
    "recorte_treme": 6.0,      # tremor da borda do recorte (0-255) acima disto: tremido
}
NOMES = {"aberto": "plano aberto", "medio": "plano médio", "close": "close", "colado": "rosto colado na tela",
         "parada": "câmera parada", "balanca": "câmera na mão (balança)", "anda": "a câmera anda",
         "sem-rosto": "sem rosto"}


def cobre(img):
    """Quadro no sistema do motor: 1080 x 1920, preenchendo e cortando o excesso (como o montador faz)."""
    h0, w0 = img.shape[:2]
    k = max(W / w0, H / h0)
    r = cv2.resize(img, (round(w0 * k), round(h0 * k)), interpolation=cv2.INTER_AREA)
    y0, x0 = (r.shape[0] - H) // 2, (r.shape[1] - W) // 2
    return r[y0:y0 + H, x0:x0 + W]


# ---------------------------------------------------------------- leitura
def le_amostras(video, de, ate, rec=None):
    """Uma passada no vídeo: quadro pequeno (cinza + histograma + máscara da pessoa, se há recorte) a cada PASSO e o
    rosto a cada PASSO_ROSTO."""
    cap = cv2.VideoCapture(str(video))
    if not cap.isOpened():
        sys.exit(f"✗ não abri o bruto: {video}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    total = cap.get(cv2.CAP_PROP_FRAME_COUNT) / fps
    ate = min(ate or total, total)
    cap.set(cv2.CAP_PROP_POS_MSEC, de * 1000)
    peq, rostos, prox, prox_r = [], [], de, de
    import rosto as motor_rosto
    while True:
        ok, img = cap.read()
        if not ok:
            break
        t = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000 - 1 / fps
        if t > ate:
            break
        if t + 1e-6 < prox:
            continue
        prox += PASSO
        q = cobre(img)
        p = cv2.resize(q, (W // PEQ, H // PEQ), interpolation=cv2.INTER_AREA)
        hsv = cv2.cvtColor(p, cv2.COLOR_BGR2HSV)
        hist = cv2.calcHist([hsv], [0, 1], None, [32, 16], [0, 180, 0, 256])
        cv2.normalize(hist, hist)
        pessoa = None
        if rec is not None:                                  # máscara da pessoa em 1/8 (só para separar o fundo)
            a = rec.r._mascara(rec.it, rec.ii, rec.oo, p)
            pessoa = (cv2.resize(a, (W // 8, H // 8), interpolation=cv2.INTER_AREA) > 0.3).astype(np.uint8)
        peq.append({"t": round(t, 3), "cinza": cv2.cvtColor(p, cv2.COLOR_BGR2GRAY), "hist": hist, "pessoa": pessoa})
        if t + 1e-6 >= prox_r:
            prox_r += PASSO_ROSTO
            r = motor_rosto.mede(q)
            colado = False
            if r is None:                                   # rosto grande demais para o detector? tenta com o quadro reduzido
                pad = cv2.copyMakeBorder(q, H // 2, H // 2, W // 2, W // 2, cv2.BORDER_CONSTANT, value=(0, 0, 0))
                r2 = motor_rosto.mede(pad)
                if r2:
                    x, y, w, h = r2["caixa"]                # no quadro de 2160 de largura, já reduzido para 1080
                    r = {"caixa": [(x * 2) - W // 2, (y * 2) - H // 2, w * 2, h * 2]}
                    colado = True
            rostos.append({"t": round(t, 3), "caixa": [float(v) for v in r["caixa"]] if r else None, "colado": colado})
    cap.release()
    return peq, rostos, fps, ate


# ---------------------------------------------------------------- cortes
def acha_cortes(peq):
    d = np.array([cv2.compareHist(a["hist"], b["hist"], cv2.HISTCMP_BHATTACHARYYA) for a, b in zip(peq, peq[1:])])
    cortes = []
    for i, v in enumerate(d):
        viz = np.concatenate([d[max(0, i - 10):i], d[i + 1:i + 11]])
        base = float(np.median(viz)) if len(viz) else 0.0
        if v > REGUA["corte"] and v > REGUA["corte_vizinhos"] * max(base, 0.03):
            t = peq[i + 1]["t"]
            if not cortes or t - cortes[-1] > 0.5:
                cortes.append(t)
    return cortes


# ---------------------------------------------------------------- pessoa
def rosto_em(rostos, t):
    achados = [r for r in rostos if r["caixa"]]
    if not achados:
        return None
    return min(achados, key=lambda r: abs(r["t"] - t))["caixa"]


def mascara_corpo(caixa, escala=1):
    """Onde a pessoa pode estar, só pela caixa do rosto (sem recorte): cabeça, ombros e tronco até embaixo."""
    m = np.zeros((H // escala, W // escala), np.uint8)
    if caixa is None:
        return m
    x, y, w, h = caixa
    cab = np.array([[x - 0.25 * w, y - 0.45 * h], [x + 1.25 * w, y - 0.45 * h], [x + 1.25 * w, y + 1.15 * h],
                    [x + 2.0 * w, y + 1.6 * h], [x + 2.4 * w, H], [x - 1.4 * w, H], [x - 1.0 * w, y + 1.6 * h],
                    [x - 0.25 * w, y + 1.15 * h]]) / escala
    cv2.fillPoly(m, [cab.astype(np.int32)], 1)
    return m


class Recorte:
    """O mesmo modelo do scripts/recorte.py (MediaPipe selfie multiclass, Apache 2.0), rodado aqui só para medir."""

    def __init__(self):
        import recorte as r
        from ai_edge_litert.interpreter import Interpreter
        self.r = r
        self.it = Interpreter(model_path=str(r.MODELO))
        self.it.allocate_tensors()
        self.ii = self.it.get_input_details()[0]["index"]
        self.oo = self.it.get_output_details()[0]["index"]

    def alfa(self, q, anterior=None):
        a = self.r._mascara(self.it, self.ii, self.oo, q)
        if anterior is not None:
            a = self.r.MEMORIA * a + (1 - self.r.MEMORIA) * anterior
        return a, self.r._limpa(a)


def le_quadros(video, ts, seguidos=1, fps=30.0):
    """Quadros inteiros (1080 x 1920) nos tempos pedidos; com seguidos > 1, os quadros seguintes também."""
    cap = cv2.VideoCapture(str(video))
    out = []
    for t in ts:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
        grupo = []
        for _ in range(seguidos):
            ok, img = cap.read()
            if not ok:
                break
            grupo.append(cobre(img))
        out.append(grupo)
    cap.release()
    return out


# ---------------------------------------------------------------- medidas de um trecho
def mede_camera(peq, rostos, t0, t1):
    """Movimento do FUNDO (pontos fora da pessoa), sem somar erro de quadro a quadro:
    deriva = quanto o fundo anda entre quadros a 2 s de distância (mediana; pontos perdidos em 2 s = a cena mudou);
    tremor = quanto o fundo pula de uma amostra para a seguinte (0,1 s, percentil 75)."""
    am = [p for p in peq if t0 + 0.05 <= p["t"] <= t1 - 0.05]
    if len(am) < 6:
        return {"camera": "parada", "tremor": 0.0, "deriva": 0.0, "zoom": 0.0, "confianca": "baixa"}
    lisos = [cv2.GaussianBlur(p["cinza"], (3, 3), 0) for p in am]
    c0 = np.array([W / PEQ / 2, H / PEQ / 2, 1.0])
    PERDIDO = 10 * REGUA["anda"]
    fracos = [0]

    def fundo_de(a):
        """Fora da pessoa: o recorte da amostra (alargado) ou, sem recorte, o corpo estimado pela caixa do rosto."""
        if a["pessoa"] is not None:
            m = cv2.resize(a["pessoa"], (W // PEQ, H // PEQ), interpolation=cv2.INTER_NEAREST)
            m = cv2.dilate(m, np.ones((9, 9), np.uint8))
        else:
            m = mascara_corpo(rosto_em(rostos, a["t"]), PEQ)
        return ((1 - m) * 255).astype(np.uint8)

    def entre(i, j):
        """(deslocamento do centro em px de 1080, |zoom|) do fundo entre as amostras i e j; None se perdeu."""
        fundo = fundo_de(am[i])
        pts = cv2.goodFeaturesToTrack(lisos[i], 300, 0.02, 6, mask=fundo)
        if pts is None or len(pts) < 12:
            fracos[0] += 1
            (px, py), resp = cv2.phaseCorrelate(lisos[i].astype(np.float32), lisos[j].astype(np.float32))
            return (float(np.hypot(px, py)) * PEQ, 0.0) if resp > 0.1 else None
        nov, st, _ = cv2.calcOpticalFlowPyrLK(lisos[i], lisos[j], pts, None, winSize=(25, 25), maxLevel=4)
        bons = st.ravel() == 1
        if bons.sum() < 10:
            return None
        Mx, inl = cv2.estimateAffinePartial2D(pts[bons], nov[bons], method=cv2.RANSAC, ransacReprojThreshold=2.0)
        if Mx is None or inl is None or inl.sum() < max(6, 0.3 * bons.sum()):
            return None
        d = Mx @ c0 - c0[:2]
        return float(np.hypot(*d)) * PEQ, abs(float(np.log(np.hypot(Mx[0, 0], Mx[1, 0]))))

    L = max(2, min(int(round(2.0 / PASSO)), len(am) - 1))
    passos = [entre(i, i + 1) for i in range(0, len(am) - 1, 2)]
    longes = [entre(i, i + L) for i in range(0, len(am) - L, 3)]
    tremor = float(np.percentile([p[0] if p else PERDIDO for p in passos], 75))
    deriva = float(np.median([p[0] if p else PERDIDO for p in longes]))
    zoom = float(np.median([p[1] if p else 1.0 for p in longes]))
    if deriva > REGUA["anda"] or zoom > REGUA["anda_zoom"]:
        cam = "anda"
    elif tremor > REGUA["balanca"] or deriva > REGUA["balanca_deriva"]:
        cam = "balanca"
    else:
        cam = "parada"
    conf = "baixa" if fracos[0] > 0.5 * (len(passos) + len(longes)) else "boa"
    return {"camera": cam, "tremor": round(tremor, 2), "deriva": round(deriva, 1), "zoom": round(zoom, 3), "confianca": conf}


def mede_enquadramento(rostos, t0, t1):
    rs = [r for r in rostos if t0 <= r["t"] < t1]
    if not rs:
        return {"enquadramento": "sem-rosto", "achado": 0.0, "caixa": None}
    achados = [r for r in rs if r["caixa"]]
    frac = len(achados) / len(rs)
    if frac < 0.4:
        return {"enquadramento": "sem-rosto", "achado": round(frac, 2), "caixa": None}
    cx = np.median(np.array([r["caixa"] for r in achados]), axis=0)
    colado = sum(r["colado"] for r in achados) > 0.5 * len(achados)
    alt, larg = cx[3] / H, cx[2] / W
    if colado or alt >= REGUA["rosto_close"] or larg >= REGUA["rosto_colado_larg"]:
        e = "colado"
    elif alt >= REGUA["rosto_medio"]:
        e = "close"
    elif alt >= REGUA["rosto_aberto"]:
        e = "medio"
    else:
        e = "aberto"
    return {"enquadramento": e, "achado": round(frac, 2), "caixa": [round(float(v)) for v in cx],
            "altura_rosto": round(float(alt), 3)}


def mapa_calmo(quadros, pessoa):
    """Pontos calmos (pouca textura e pouca mudança no tempo) fora da pessoa, em meia resolução."""
    cinzas = [cv2.cvtColor(cv2.resize(q, (W // 2, H // 2), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32)
              for q in quadros]
    grads = []
    for g in cinzas:
        gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3)
        grads.append(cv2.GaussianBlur(np.hypot(gx, gy), (0, 0), 6))
    grad = np.median(np.array(grads), axis=0)
    tempo = np.std(np.array([cv2.GaussianBlur(g, (0, 0), 4) for g in cinzas]), axis=0)
    calmo = (grad < REGUA["calmo_grad"] * 4) & (tempo < REGUA["calmo_tempo"])
    fora = cv2.erode((1 - pessoa).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
    return calmo & fora


def mede_parede(calmo, caixa):
    """Parede livre em volta da cabeça, dentro da zona segura (meia resolução no mapa, px de 1080 na saída):
    acima = faixa inteira entre o topo da zona e o topo da cabeça; esq / dir = faixa ao lado da cabeça, do topo da
    zona até o queixo (é ali que título, neon e texto atrás moram). 'livre' = parede livre em qualquer um dos três."""
    z = [v // 2 for v in ZONA]
    out = {"acima": False, "esq": False, "dir": False, "livre": False, "acima_px": 0, "esq_px": 0, "dir_px": 0}
    if caixa is None:
        return out
    x, y, w, h = [v / 2 for v in caixa]
    topo = int(max(z[1], y - 0.4 * h))
    queixo = int(min(z[3], y + 1.07 * h))
    if topo > z[1]:
        linhas = calmo[z[1]:topo, z[0]:z[2]].mean(axis=1) >= REGUA["faixa_calma"]
        out["acima_px"] = int(maior_seguido(linhas) * 2)
    if queixo - z[1] > 20:
        x0, x1 = int(max(z[0], x - 0.15 * w)), int(min(z[2], x + 1.15 * w))
        if x0 > z[0]:
            cols = calmo[z[1]:queixo, z[0]:x0].mean(axis=0) >= REGUA["faixa_calma"]
            out["esq_px"] = int(maior_seguido(cols) * 2)
        if x1 < z[2]:
            cols = calmo[z[1]:queixo, x1:z[2]].mean(axis=0) >= REGUA["faixa_calma"]
            out["dir_px"] = int(maior_seguido(cols) * 2)
    out["acima"] = out["acima_px"] >= REGUA["acima_min"]
    out["esq"] = out["esq_px"] >= REGUA["lado_min"]
    out["dir"] = out["dir_px"] >= REGUA["lado_min"]
    out["livre"] = out["acima"] or out["esq"] or out["dir"]
    return out


def maior_seguido(v):
    best = cur = 0
    for b in v:
        cur = cur + 1 if b else 0
        best = max(best, cur)
    return best


def mede_trecho(video, peq, rostos, t0, t1, fps, rec):
    m = {"de": round(t0, 2), "ate": round(t1, 2)}
    m.update(mede_enquadramento(rostos, t0, t1))
    m.update(mede_camera(peq, rostos, t0, t1))
    caixa = m.get("caixa")
    # quadros de prova e da parede: 5 espalhados no trecho
    ts = list(np.linspace(t0 + 0.1 * (t1 - t0), t1 - 0.1 * (t1 - t0), 5))
    quadros = [g[0] for g in le_quadros(video, ts) if g]
    pessoa = np.zeros((H // 2, W // 2), np.uint8)
    rec_info = {"recorte": "nao-medido"}
    if rec is not None and quadros:
        for q in quadros:
            _, al = rec.alfa(q)
            pessoa |= (cv2.resize(al, (W // 2, H // 2)) > 0.3).astype(np.uint8)
        # tremor da borda: segunda diferença do alfa em 9 quadros seguidos no meio do trecho (movimento suave dá ~0)
        seq = le_quadros(video, [(t0 + t1) / 2 - 4 / fps], seguidos=9)[0]
        als, ant = [], None
        for q in seq:
            ant, al = rec.alfa(q, ant)
            als.append(cv2.resize(al, (W // 2, H // 2)))
        if len(als) >= 5:
            A = np.array(als)
            borda = ((A > 0.12) & (A < 0.88)).any(axis=0)
            borda = cv2.dilate(borda.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
            d2 = np.abs(A[2:] - 2 * A[1:-1] + A[:-2]).mean(axis=0)
            treme = float(d2[borda].mean() * 255) if borda.any() else 0.0
            rec_info = {"recorte": "tremido" if treme > REGUA["recorte_treme"] else "limpo", "tremor_borda": round(treme, 2)}
    else:
        for q in quadros:
            pessoa |= mascara_corpo(rosto_em(rostos, (t0 + t1) / 2), 2)
    if caixa is not None and quadros:
        pessoa |= mascara_corpo(caixa, 2) * (rec is None)
        calmo = mapa_calmo(quadros, pessoa)
        m["parede"] = mede_parede(calmo, caixa)
    else:
        calmo = None
        m["parede"] = {"acima": False, "esq": False, "dir": False}
    m.update(rec_info)
    if caixa is not None and m["enquadramento"] != "colado":
        queixo = caixa[1] + 1.07 * caixa[3]
        m["espaco_sob_queixo"] = int(ZONA[3] - queixo)
        m["texto_sob_queixo"] = m["espaco_sob_queixo"] >= REGUA["sob_queixo"]
        m["espaco_acima"] = int(caixa[1] - 0.35 * caixa[3] - ZONA[1])
    else:
        m["espaco_sob_queixo"], m["texto_sob_queixo"], m["espaco_acima"] = 0, False, 0
    return m, quadros, calmo


# ---------------------------------------------------------------- veredito
ORDEM = {"ENTRA": 0, "OLHAR": 1, "FORA": 2}


def julga(precisa, tr):
    """Veredito de um efeito num trecho: o pior entre os critérios do bloco precisa. Devolve (veredito, motivos)."""
    mot = precisa.get("motivos", {})
    pior, motivos = "ENTRA", []

    def marca(v, chave, padrao):
        nonlocal pior
        if ORDEM[v] > ORDEM[pior]:
            pior = v
        if v != "ENTRA":
            motivos.append((v, mot.get(chave, padrao)))

    enq = tr["enquadramento"]
    if precisa.get("rosto", True) and enq == "sem-rosto":
        marca("FORA", "rosto", "não achei rosto no trecho: o efeito se apoia na caixa do rosto")
    for crit in ("enquadramento", "camera"):
        regra = precisa.get(crit)
        if not regra or (crit == "enquadramento" and enq == "sem-rosto"):
            continue
        v = tr[crit]
        if v in regra.get("entra", []):
            continue
        res = "OLHAR" if v in regra.get("olhar", []) else "FORA"
        marca(res, f"{crit}:{v}", f"{NOMES.get(v, v)}: o efeito pede {' ou '.join(NOMES.get(x, x) for x in regra.get('entra', []))}")
    par = precisa.get("parede")
    if par:
        lados = [l for l in par.get("lados", ["acima", "esq", "dir"]) if tr["parede"].get(l)]
        if len(lados) < par.get("minimo", 1):
            marca(par.get("sem", "OLHAR"), "parede", "não achei parede livre " + " nem ".join(
                {"acima": "acima da cabeça", "esq": "à esquerda", "dir": "à direita"}[l] for l in par.get("lados", ["acima", "esq", "dir"])))
    if precisa.get("texto_fora_do_rosto") and not (tr["texto_sob_queixo"] or tr.get("espaco_acima", 0) >= REGUA["acima_texto"]):
        marca(precisa["texto_fora_do_rosto"], "texto_fora_do_rosto", "não sobra faixa acima da cabeça nem abaixo do queixo")
    if precisa.get("texto_sob_queixo") and not tr["texto_sob_queixo"]:
        marca(precisa["texto_sob_queixo"], "texto_sob_queixo", "não cabe texto embaixo do queixo")
    if precisa.get("recorte"):
        if tr["recorte"] == "tremido":
            marca("OLHAR", "recorte:tremido", "a borda do recorte treme entre quadros")
        elif tr["recorte"] == "nao-medido":
            marca("OLHAR", "recorte:nao-medido", "não deu para medir o recorte (sem o modelo MediaPipe aqui)")
    if tr.get("confianca") == "baixa" and precisa.get("camera") and pior == "ENTRA" and tr["camera"] == "parada":
        motivos.append(("ENTRA", "fundo liso: a câmera foi medida no quadro todo (confira se ela anda)"))
    return pior, motivos


def efeitos_do_catalogo(so=None):
    cat = (EFEITOS / "CATALOGO.md").read_text(encoding="utf-8") if (EFEITOS / "CATALOGO.md").exists() else ""
    ids = re.findall(r"^\|[^|]*\|\s*`([a-z0-9-]+)`", cat, re.M)
    ids += [p.parent.name for p in sorted(EFEITOS.glob("*/parametros.json")) if p.parent.name not in ids]
    if so:
        ids = [i for i in ids if i in so]
    out = []
    for i in dict.fromkeys(ids):
        pj = EFEITOS / i / "parametros.json"
        precisa = None
        if pj.exists():
            try:
                precisa = json.loads(pj.read_text(encoding="utf-8")).get("precisa")
            except json.JSONDecodeError:
                precisa = None
        out.append((i, precisa))
        # modo com Riscos próprios (ex. apagao raios): uma linha a mais, com o bloco do efeito + o do modo
        for modo, extra in ((precisa or {}).get("modos") or {}).items():
            base = {k: v for k, v in precisa.items() if k != "modos"}
            mot = {**base.get("motivos", {}), **extra.get("motivos", {})}
            out.append((f"{i} ({modo})", {**base, **extra, "motivos": mot}))
    return out


# ---------------------------------------------------------------- provas
def provas(trechos, quadros_por_trecho, calmos, pasta):
    from PIL import Image, ImageDraw
    pasta.mkdir(parents=True, exist_ok=True)
    feitos = []
    for n, (tr, qs, calmo) in enumerate(zip(trechos, quadros_por_trecho, calmos), 1):
        escolha = [qs[i] for i in (1, 2, 3) if i < len(qs)] or qs[:3]
        imgs = []
        for q in escolha:
            im = Image.fromarray(cv2.cvtColor(q, cv2.COLOR_BGR2RGB)).convert("RGBA")
            if calmo is not None:
                verde = np.zeros((H, W, 4), np.uint8)
                c = cv2.resize(calmo.astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST) > 0
                verde[c] = (60, 220, 120, 70)
                im = Image.alpha_composite(im, Image.fromarray(verde))
            d = ImageDraw.Draw(im)
            d.rectangle(ZONA, outline=(255, 255, 255, 200), width=4)
            if tr.get("caixa"):
                x, y, w, h = tr["caixa"]
                d.rectangle((x, y, x + w, y + h), outline=(255, 70, 70, 230), width=5)
            imgs.append(im.convert("RGB").resize((360, 640)))
        folha = Image.new("RGB", (360 * len(imgs), 640), (20, 20, 20))
        for i, im in enumerate(imgs):
            folha.paste(im, (360 * i, 0))
        alvo = pasta / f"trecho-{n}.jpg"
        folha.save(alvo, quality=85)
        feitos.append(alvo)
    return feitos


# ---------------------------------------------------------------- tudo
def mede(video, de=0.0, ate=None, com_recorte=True):
    video = Path(video)
    rec = None
    if com_recorte:
        try:
            rec = Recorte()
        except Exception as e:  # noqa: BLE001  (sem o modelo ou o LiteRT: mede sem recorte e avisa)
            print(f"  ! recorte não medido: {e}", file=sys.stderr)
    peq, rostos, fps, ate = le_amostras(video, de, ate, rec)
    if len(peq) < 3:
        sys.exit("✗ bruto curto demais para medir")
    cortes = acha_cortes(peq)
    limites = [peq[0]["t"]] + cortes + [ate]
    trechos, quadros, calmos = [], [], []
    for t0, t1 in zip(limites, limites[1:]):
        if t1 - t0 < 1.0:
            continue
        m, qs, calmo = mede_trecho(video, peq, rostos, t0, t1, fps, rec)
        trechos.append(m)
        quadros.append(qs)
        calmos.append(calmo)
    return {"bruto": str(video), "de": de, "ate": round(ate, 2), "cortes": cortes, "trechos": trechos}, quadros, calmos


def conclui(medidas, so=None):
    vered = []
    sem = []
    for chave, precisa in efeitos_do_catalogo(so):
        if not precisa:
            sem.append(chave)
            continue
        por = [julga(precisa, tr) for tr in medidas["trechos"]]
        if not por:
            vered.append({"efeito": chave, "veredito": "FORA", "motivo": "nenhum trecho com mais de 1 s", "trechos": []})
            continue
        melhor = min(range(len(por)), key=lambda i: ORDEM[por[i][0]])
        v, mot = por[melhor]
        linha = "; ".join(m for _, m in mot) or "o bruto tem o que o efeito pede"
        if len(por) > 1:
            tr = medidas["trechos"][melhor]
            linha += f" (no trecho {tr['de']:.1f}-{tr['ate']:.1f} s)"
        vered.append({"efeito": chave, "veredito": v, "motivo": linha, "material": precisa.get("material", []),
                      "trechos": [p[0] for p in por]})
    return vered, sem


def escreve_md(medidas, vered, sem, provas_feitas, alvo):
    L = [f"<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->", "", f"# checa-bruto · {Path(medidas['bruto']).name}", ""]
    cortes = ", ".join(f"{c:.1f} s" for c in medidas["cortes"]) or "nenhum"
    L.append(f"**Cortes:** {cortes}.")
    L.append("")
    for i, tr in enumerate(medidas["trechos"], 1):
        p = tr["parede"]
        livres = [n for k, n in (("acima", "acima da cabeça"), ("esq", "à esquerda"), ("dir", "à direita")) if p.get(k)]
        L.append(f"**Trecho {i} ({tr['de']:.1f}-{tr['ate']:.1f} s):** {NOMES.get(tr['enquadramento'])}, {NOMES.get(tr['camera'])}; "
                 f"parede livre {', '.join(livres) if livres else 'nenhuma'}; "
                 f"{'cabe' if tr['texto_sob_queixo'] else 'não cabe'} texto embaixo do queixo; "
                 f"recorte {tr['recorte'].replace('nao-medido', 'não medido')}.")
    L += ["", "| Efeito | Veredito | Por quê | Material do cliente |", "|---|---|---|---|"]
    for v in sorted(vered, key=lambda v: (ORDEM[v["veredito"]], v["efeito"])):
        L.append(f"| `{v['efeito']}` | {v['veredito']} | {v['motivo']} | {'; '.join(v.get('material', [])) or '—'} |")
    if provas_feitas:
        L += ["", "**OLHAR:** o editor olha os quadros de prova e decide: " + " · ".join(f"`provas/{p.name}`" for p in provas_feitas)]
    if sem:
        L += ["", f"**Sem dado** (efeito sem o bloco `precisa` no parametros.json; o dono do efeito escreve): {', '.join(sem)}."]
    alvo.write_text("\n".join(L) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description="checa-bruto: ENTRA, OLHAR ou FORA para cada efeito, medindo o bruto")
    ap.add_argument("bruto")
    ap.add_argument("--saida")
    ap.add_argument("--de", type=float, default=0.0)
    ap.add_argument("--ate", type=float)
    ap.add_argument("--so", nargs="*", help="só estes efeitos")
    ap.add_argument("--sem-recorte", action="store_true", help="não roda o MediaPipe (mais rápido; recorte fica 'não medido')")
    a = ap.parse_args()
    bruto = Path(a.bruto).expanduser().resolve()
    saida = Path(a.saida) if a.saida else bruto.parent / "checa-bruto" / bruto.stem
    saida.mkdir(parents=True, exist_ok=True)
    medidas, quadros, calmos = mede(bruto, a.de, a.ate, not a.sem_recorte)
    vered, sem = conclui(medidas, a.so)
    feitas = provas(medidas["trechos"], quadros, calmos, saida / "provas") if any(v["veredito"] == "OLHAR" for v in vered) else []
    (saida / "checa-bruto.json").write_text(json.dumps({"medidas": medidas, "efeitos": vered, "sem_dado": sem,
                                                        "provas": [str(p) for p in feitas]}, ensure_ascii=False, indent=2), encoding="utf-8")
    escreve_md(medidas, vered, sem, feitas, saida / "checa-bruto.md")
    for v in sorted(vered, key=lambda v: (ORDEM[v["veredito"]], v["efeito"])):
        print(f"  {v['veredito']:5}  {v['efeito']}: {v['motivo']}")
    print(f"✓ {saida / 'checa-bruto.md'}")


if __name__ == "__main__":
    main()
