"""Põe em pé (1080x1920) um trecho de vídeo deitado: segue o rosto, corta para quem fala ou divide a tela.

Uso: python shorts/enquadrar.py <entrada> <saida.mp4> [--de 754.2 --dur 41.3]
                               [--modo auto|rosto|quem-fala|dividida|inteiro] [--relatorio enquadramento.json]

Duas passadas:
  1. análise: quadros cinza a 10/s (troca de plano e movimento da boca) e coloridos a 2/s (rostos, rostos.py);
     as pessoas de cada plano são agrupadas pela posição (na grade de reunião, uma em cima da outra também conta);
  2. render a 30 quadros/s: o recorte de cada quadro, montado em numpy e mandado ao ffmpeg.

Modos (auto escolhe por plano):
  rosto     uma pessoa (ou um grupo que cabe junto): a câmera segue o rosto devagar, com zona morta (sem tremer)
  quem-fala duas ou mais pessoas: corte seco para quem está falando, pelo movimento da boca; no mínimo 1 s em cada
  dividida  duas pessoas empilhadas, quem fala em cima (só quando pedido)
  inteiro   ninguém no quadro (slide, tela compartilhada, palco de longe): o quadro inteiro no meio, fundo desfocado
O recorte acompanha o tamanho do rosto (pessoa pequena na grade é aproximada, até 2x) e deixa o rosto no terço de
cima. Vídeo que já está em pé só é redimensionado.

Linha do tempo de quem fala (normaliza, suaviza, histerese de 15%, permanência mínima de 1 s) e a ideia da tela
dividida com quem fala em cima: analyze.py e SKILL.md do Clipify (Louise de Sadeleer, MIT,
licencas/LICENSE-clipify.txt), reescritos aqui com a caixa da boca tirada do rosto achado e o fps real.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "scripts"))
sys.path.insert(0, str(AQUI))
from comum import FPS, H, W, grava_json, info_video, tamanho_na_tela  # noqa: E402
from rostos import detecta  # noqa: E402

LA, FA = 640, 10            # largura e quadros/s da análise
FR = 2                      # quadros/s em cor para achar rosto (um a cada 5 da análise)
TROCA_PLANO = 28.0          # diferença média (0-255) que conta como troca de plano
MARGEM, PERMANENCIA = 1.15, 1.0
ROSTO_NA_ALTURA = 0.20      # o rosto ocupa ~20% da altura do quadro em pé
APROXIMA_MAX = 2.0          # recorte com no mínimo metade da altura do quadro original
ROSTO_MENOR = 0.45          # rosto com menos de 45% da altura do maior do plano não conta (miniatura, fundo)
ROSTO_MINIMO = 0.07         # nem rosto com menos de 7% da altura do quadro
ROSTO_SOZINHO = 0.12        # uma pessoa só, com rosto abaixo de 12% da altura: é câmera sobre conteúdo (modo inteiro)
MODOS = ("auto", "rosto", "quem-fala", "dividida", "inteiro")


def par(x):
    return int(round(x / 2)) * 2


def le_quadros(entrada, de, dur, largura, altura, fps, formato="gray"):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", f"{de:.3f}"] if de else []) + ["-i", str(entrada)]
    cmd += (["-t", f"{dur:.3f}"] if dur else []) + ["-vf", f"fps={fps},scale={largura}:{altura}", "-f", "rawvideo",
                                                    "-pix_fmt", formato, "-"]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0:
        sys.exit(f"✖ não consegui ler {entrada}: {r.stderr.decode()[-400:]}")
    forma = (-1, altura, largura) if formato == "gray" else (-1, altura, largura, 3)
    return np.frombuffer(r.stdout, np.uint8).reshape(forma)


def planos(q):
    """Índices (da análise) onde cada plano começa e termina, pela diferença entre quadros pequenos."""
    if len(q) < 2:
        return [(0, len(q))]
    peq = np.array([cv2.resize(f, (64, 36), interpolation=cv2.INTER_AREA) for f in q], np.float32)
    dif = np.abs(np.diff(peq, axis=0)).mean(axis=(1, 2))
    lim = max(TROCA_PLANO, 4 * float(np.median(dif)))
    cortes = [0]
    for i, d in enumerate(dif):
        if d > lim and i + 1 - cortes[-1] >= FA * 0.6:
            cortes.append(i + 1)
    if len(q) - cortes[-1] < FA * 0.6 and len(cortes) > 1:
        cortes.pop()
    cortes.append(len(q))
    return list(zip(cortes, cortes[1:]))


def pessoas(cores, a, b, la):
    """Pessoas fixas do plano: rostos dos quadros coloridos (2/s) agrupados pela posição do centro."""
    ks = [k for k in range(len(cores)) if a <= k * (FA // FR) < b] or [min(len(cores) - 1, a // (FA // FR))]
    grupos = []
    for k in ks:
        for c in detecta(cores[k], minimo=0.02):
            cx, cy = c[0] + c[2] / 2, c[1] + c[3] / 2
            perto = [g for g in grupos if np.hypot(cx - g["cx"], cy - g["cy"]) < max(0.06 * la, 0.8 * g["w"])]
            if perto:
                g = perto[0]
                g["achados"].append((k * (FA // FR), c))
                n = len(g["achados"])
                g["cx"] += (cx - g["cx"]) / n
                g["cy"] += (cy - g["cy"]) / n
                g["w"] += (c[2] - g["w"]) / n
            else:
                grupos.append({"cx": cx, "cy": cy, "w": c[2], "achados": [(k * (FA // FR), c)]})
    saida = []
    for g in grupos:
        presenca = len({i for i, _ in g["achados"]}) / len(ks)
        if presenca < 0.3:
            continue
        caixas = np.array([c for _, c in g["achados"]], float)
        saida.append({"caixa": np.median(caixas, axis=0).tolist(), "presenca": round(presenca, 2),
                      "trilha": [(i, c[0] + c[2] / 2) for i, c in g["achados"]]})
    # fica de fora: miniatura de reunião e gente ao fundo (bem menor que o maior rosto do plano), e rosto minúsculo
    # (tela compartilhada com as câmeras na lateral: aí o plano é "inteiro")
    ha = cores.shape[1]
    maior = max((p["caixa"][3] for p in saida), default=0)
    saida = [p for p in saida if p["caixa"][3] >= ROSTO_MENOR * maior and p["caixa"][3] >= ROSTO_MINIMO * ha]
    return sorted(saida, key=lambda p: (round(p["caixa"][1] / (0.25 * la)), p["caixa"][0]))


def atividade_da_boca(q, a, b, pessoa):
    """Movimento médio na caixa da boca e do queixo, quadro a quadro (diferença entre quadros vizinhos)."""
    x, y, w, h = pessoa["caixa"]
    hq, wq = q.shape[1:3]
    x0, x1 = int(max(0, x - 0.1 * w)), int(min(wq, x + 1.1 * w))
    y0, y1 = int(max(0, y + 0.55 * h)), int(min(hq, y + 1.3 * h))
    roi = q[a:b, y0:y1, x0:x1].astype(np.int16)
    if len(roi) < 2 or roi.size == 0:
        return np.zeros(b - a)
    d = np.abs(np.diff(roi, axis=0)).mean(axis=(1, 2))
    return np.concatenate([d[:1], d])


def quem_fala(atividades, fps=FA, margem=MARGEM, permanencia=PERMANENCIA):
    """Quem fala em cada quadro: [(ini, fim, pessoa)] em quadros. Lógica do analyze.py do Clipify (MIT)."""
    n = min(len(x) for x in atividades)
    janela = max(1, int(fps * 0.5))
    s = np.array([np.convolve(np.asarray(x[:n], float) / (np.mean(x[:n]) + 1e-9), np.ones(janela) / janela, mode="same")
                  for x in atividades])
    atual = int(np.argmax(s[:, 0]))
    fala = []
    for i in range(n):
        melhor = int(np.argmax(s[:, i]))
        if melhor != atual and s[melhor, i] > s[atual, i] * margem:
            atual = melhor
        fala.append(atual)
    trechos = []
    for i, p in enumerate(fala):
        if trechos and trechos[-1][2] == p:
            trechos[-1][1] = i + 1
        else:
            trechos.append([i, i + 1, p])
    juntos = []
    for t in trechos:                       # trecho curto entra no anterior
        if juntos and t[1] - t[0] < permanencia * fps:
            juntos[-1][1] = t[1]
        elif juntos and juntos[-1][2] == t[2]:
            juntos[-1][1] = t[1]
        else:
            juntos.append(t)
    return [tuple(t) for t in juntos]


def camera_que_segue(alvo, zona, suave=10):
    """Segue o alvo devagar e só anda quando ele sai da zona morta (nada de câmera tremendo)."""
    n = len(alvo)
    liso = np.convolve(np.pad(alvo, suave, mode="edge"), np.ones(2 * suave + 1) / (2 * suave + 1), mode="same")[suave:-suave]
    cam, c = np.empty(n), liso[0]
    for i in range(n):
        fora = liso[i] - c
        if abs(fora) > zona:
            c += (fora - np.sign(fora) * zona) * 0.12
        cam[i] = c
    return cam


def janela_do_rosto(caixa, hn, wn):
    """Altura do recorte 9:16 para um rosto (em pixels do quadro de trabalho) e a altura do centro dele."""
    x, y, w, h = caixa
    ch = float(np.clip(h / ROSTO_NA_ALTURA, hn / APROXIMA_MAX, hn))
    ch = min(ch, wn * 16 / 9)
    return ch, y + h / 2


def analisa(entrada, de, dur, ws, hs, modo):
    ha = par(LA * hs / ws)
    q = le_quadros(entrada, de, dur, LA, ha, FA)
    cores = le_quadros(entrada, de, dur, LA, ha, FR, "bgr24")
    if len(q) == 0:
        sys.exit("✖ trecho vazio")
    resultado = []
    for a, b in planos(q):
        ps = pessoas(cores, a, b, LA)
        m, grupo = modo, False
        if modo == "auto":
            if not ps or (len(ps) == 1 and ps[0]["caixa"][3] < ROSTO_SOZINHO * ha):
                m = "inteiro"           # ninguém, ou só a câmera pequena sobre uma tela compartilhada
            elif len(ps) == 1:
                m = "rosto"
            else:
                xs = [p["caixa"][0] for p in ps] + [p["caixa"][0] + p["caixa"][2] for p in ps]
                ys = [p["caixa"][1] for p in ps]
                grupo = max(xs) - min(xs) <= 0.7 * ha * 9 / 16 and max(ys) - min(ys) <= 0.15 * ha
                m = "rosto" if grupo else "quem-fala"
        elif modo != "inteiro" and not ps:
            m = "inteiro"
        elif modo in ("quem-fala", "dividida") and len(ps) < 2:
            m = "rosto"
        plano = {"a": a, "b": b, "modo": m, "pessoas": ps, "grupo": grupo,
                 "segue": int(np.argmax([p["presenca"] for p in ps])) if ps else 0}
        if m in ("quem-fala", "dividida"):
            plano["fala"] = quem_fala([atividade_da_boca(q, a, b, p) for p in ps])
        resultado.append(plano)
    return resultado, ha


def falante(plano, rel):
    return next((f[2] for f in plano["fala"] if f[0] <= rel < f[1]), plano["fala"][-1][2])


def janelas(planos_, n, escala, hn, wn):
    """Para cada quadro de saída: modo, plano e janela (centro x, centro y, altura) em pixels do quadro de trabalho."""
    modo_q, plano_q = ["inteiro"] * n, [None] * n
    cx, cy, ch = np.full(n, wn / 2), np.full(n, hn / 2), np.full(n, float(hn))
    for p in planos_:
        i0, i1 = int(round(p["a"] / FA * FPS)), min(n, int(round(p["b"] / FA * FPS)))
        if i1 <= i0:
            continue
        modo_q[i0:i1], plano_q[i0:i1] = [p["modo"]] * (i1 - i0), [p] * (i1 - i0)
        t = (np.arange(i0, i1)) / FPS * FA      # tempo em quadros da análise
        ps = p["pessoas"]
        if p["modo"] == "rosto":
            if p["grupo"]:
                xs = [v * escala for q in ps for v in (q["caixa"][0], q["caixa"][0] + q["caixa"][2])]
                caixa = [min(xs) / escala, min(q["caixa"][1] for q in ps), (max(xs) - min(xs)) / escala,
                         max(q["caixa"][3] for q in ps)]
                alvo = np.full(i1 - i0, (min(xs) + max(xs)) / 2)
            else:
                pe = ps[p["segue"]]
                caixa = pe["caixa"]
                ts = np.array([a for a, _ in pe["trilha"]], float)
                xs = np.array([x for _, x in pe["trilha"]], float) * escala
                o = np.argsort(ts)
                alvo = np.interp(t, ts[o], xs[o])
            altura, centro_y = janela_do_rosto([v * escala for v in caixa], hn, wn)
            cx[i0:i1] = camera_que_segue(alvo, zona=0.08 * altura * 9 / 16)
            ch[i0:i1] = altura
            cy[i0:i1] = centro_y + altura * (0.5 - 0.38)
        elif p["modo"] == "quem-fala":
            for k, tt in enumerate(t):
                caixa = [v * escala for v in ps[falante(p, int(tt) - p["a"])]["caixa"]]
                altura, centro_y = janela_do_rosto(caixa, hn, wn)
                cx[i0 + k] = caixa[0] + caixa[2] / 2
                ch[i0 + k] = altura
                cy[i0 + k] = centro_y + altura * (0.5 - 0.38)
    return modo_q, plano_q, cx, cy, ch


def recorta(f, cx, cy, ch, hn, wn):
    cw = ch * 9 / 16
    x0 = int(round(np.clip(cx - cw / 2, 0, wn - cw)))
    y0 = int(round(np.clip(cy - ch / 2, 0, hn - ch)))
    return cv2.resize(f[y0:y0 + int(round(ch)), x0:x0 + int(round(cw))], (W, H), interpolation=cv2.INTER_CUBIC)


def dividida(f, plano, i, escala, hn, wn):
    """Duas pessoas empilhadas (1080x960 cada): quem fala em cima; embaixo, quem mais fala no plano."""
    ps = plano["pessoas"]
    agora = falante(plano, int(i / FPS * FA) - plano["a"])
    tempo = {k: 0 for k in range(len(ps))}
    for t in plano["fala"]:
        tempo[t[2]] += t[1] - t[0]
    outro = next(k for k in sorted(tempo, key=lambda k: -tempo[k]) if k != agora)
    blocos = []
    for p in (agora, outro):
        x, y, w, h = [v * escala for v in ps[p]["caixa"]]
        ch_ = float(np.clip(h / 0.35, hn / (2 * APROXIMA_MAX), hn))
        cw_ = ch_ * W / (H / 2)
        if cw_ > wn:
            cw_, ch_ = wn, wn * (H / 2) / W
        x0 = int(np.clip(x + w / 2 - cw_ / 2, 0, wn - cw_))
        y0 = int(np.clip(y + h / 2 - 0.42 * ch_, 0, hn - ch_))
        blocos.append(cv2.resize(f[y0:y0 + int(ch_), x0:x0 + int(cw_)], (W, H // 2), interpolation=cv2.INTER_CUBIC))
    return np.vstack(blocos)


def inteiro(f):
    """O quadro inteiro na largura da tela, no meio, sobre ele mesmo ampliado, desfocado e escurecido."""
    hn, wn = f.shape[:2]
    fundo = cv2.resize(f, (max(W // 8, int(wn * H / hn / 8)), H // 8), interpolation=cv2.INTER_AREA)
    x0 = (fundo.shape[1] - W // 8) // 2
    fundo = cv2.GaussianBlur(fundo[:, x0:x0 + W // 8], (0, 0), 6)
    fundo = (cv2.resize(fundo, (W, H), interpolation=cv2.INTER_LINEAR) * 0.45).astype(np.uint8)
    fw, fh = W, par(hn * W / wn)
    if fh > H:                                  # mais alto que 9:16: cabe pela altura
        fw, fh = par(wn * H / hn), H
    frente = cv2.resize(f, (fw, fh), interpolation=cv2.INTER_AREA)
    y0, x0 = (H - fh) // 2, (W - fw) // 2
    fundo[y0:y0 + fh, x0:x0 + fw] = frente
    return fundo


def trilha_de_audio(entrada):
    """Primeira trilha de áudio que o ffmpeg consegue ler (iPhone grava também uma trilha espacial apac, que não lê)."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index,codec_name",
                        "-of", "csv=p=0", str(entrada)], capture_output=True, text=True)
    for k, linha in enumerate(r.stdout.split()):
        if "apac" not in linha:
            return f"0:a:{k}"
    return None


def monta(entrada, saida, de, dur, ws, hs, planos_):
    hn = par(min(hs, 1440))
    wn = par(hn * ws / hs)
    escala = wn / LA
    n = int(round((dur if dur else info_video(entrada)["dur"] - de) * FPS))
    modo_q, plano_q, cx, cy, ch = janelas(planos_, n, escala, hn, wn)

    corte = (["-ss", f"{de:.3f}"] if de else [])
    dec = subprocess.Popen(["ffmpeg", "-v", "error"] + corte + ["-i", str(entrada)] + (["-t", f"{dur:.3f}"] if dur else []) +
                           ["-vf", f"fps={FPS},scale={wn}:{hn}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                           stdout=subprocess.PIPE)
    audio = trilha_de_audio(entrada)
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error"] + corte + ["-i", str(entrada)] +
                           ["-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-map", "1:v"] + (["-map", audio] if audio else []) +
                           (["-t", f"{dur:.3f}"] if dur else []) +
                           ["-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", str(saida)],
                           stdin=subprocess.PIPE)
    tam = wn * hn * 3
    trocas, antes, feitos = 0, None, 0
    for i in range(n):
        b = dec.stdout.read(tam)
        if len(b) < tam:
            break
        f = np.frombuffer(b, np.uint8).reshape(hn, wn, 3)
        m = modo_q[i]
        if m in ("rosto", "quem-fala"):
            quadro = recorta(f, cx[i], cy[i], ch[i], hn, wn)
        elif m == "dividida":
            quadro = dividida(f, plano_q[i], i, escala, hn, wn)
        else:
            quadro = inteiro(f)
        agora = (round(cx[i]), round(ch[i])) if m == "quem-fala" else None
        if agora and antes and agora != antes:
            trocas += 1
        antes = agora
        enc.stdin.write(np.ascontiguousarray(quadro).tobytes())
        feitos += 1
    dec.stdout.close()
    dec.wait()
    enc.stdin.close()
    if enc.wait() != 0:
        sys.exit("✖ o ffmpeg não conseguiu gravar o vídeo enquadrado")
    return {"trocas_quem_fala": trocas, "quadros": feitos, "trabalho": [wn, hn],
            "aproximacao_max": round(float(hn / ch.min()), 2) if n else 1.0}


def enquadra(entrada, saida, de=0.0, dur=None, modo="auto"):
    ws, hs = tamanho_na_tela(entrada)
    if abs((ws / hs) / (W / H) - 1) <= 0.02:
        audio = trilha_de_audio(entrada)
        cmd = ["ffmpeg", "-y", "-v", "error"] + (["-ss", f"{de:.3f}"] if de else []) + ["-i", str(entrada)]
        cmd += (["-t", f"{dur:.3f}"] if dur else []) + ["-map", "0:v:0"] + (["-map", audio] if audio else [])
        cmd += ["-vf", f"fps={FPS},scale={W}:{H}:flags=lanczos", "-c:v", "libx264", "-preset", "fast", "-crf", "16",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(saida)]
        subprocess.run(cmd, check=True)
        return {"modo": "vertical", "planos": []}
    planos_, ha = analisa(entrada, de, dur, ws, hs, modo)
    info = monta(entrada, saida, de, dur, ws, hs, planos_)
    resumo = []
    for p in planos_:
        r = {"de": round(p["a"] / FA, 2), "ate": round(p["b"] / FA, 2), "modo": p["modo"], "pessoas": len(p["pessoas"])}
        if "fala" in p:
            r["quem_fala"] = [[round(a / FA, 2), round(b / FA, 2), k] for a, b, k in p["fala"]]
        resumo.append(r)
    return {"modo": modo, "planos": resumo, **info}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada")
    ap.add_argument("saida")
    ap.add_argument("--de", type=float, default=0.0)
    ap.add_argument("--dur", type=float)
    ap.add_argument("--modo", choices=MODOS, default="auto")
    ap.add_argument("--relatorio")
    a = ap.parse_args()
    r = enquadra(a.entrada, a.saida, a.de, a.dur, a.modo)
    if a.relatorio:
        grava_json(a.relatorio, r)
    modos = {}
    for p in r["planos"]:
        modos[p["modo"]] = modos.get(p["modo"], 0) + 1
    print(f"✓ {a.saida}: {r['modo']}; {len(r['planos'])} plano(s) {json.dumps(modos, ensure_ascii=False)}"
          + (f", {r['trocas_quem_fala']} troca(s) de quem fala" if r.get("trocas_quem_fala") else ""))


if __name__ == "__main__":
    main()
