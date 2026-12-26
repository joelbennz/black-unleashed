"""Formato 3 · passo 1: analisa o vídeo longo (aula, evento, podcast) para achar os cortes.

Uso: python shorts/analisar.py <video> <projeto> [--idioma pt] [--pedaco 600] [--provedor groq|openai]
Grava em <projeto>/fonte/:
  analise.json      duração, tamanho na tela, fps e tipo de vídeo (uma-pessoa, varias-pessoas, sem-rosto)
  transcricao.json  {"texto", "palavras": [{w, ini, fim}], "frases": [{ini, fim, texto}], "provedor", "idioma"}
  energia.npy       energia do áudio em dB a cada 10 ms (é nela que se acha o silêncio onde partir o áudio)
  texto.md          a fala em frases com o tempo, para o agente ler e escolher os cortes
  partes/           um JSON por pedaço já transcrito: rodar de novo retoma de onde parou

Transcrição em pedaços de ~10 min (--pedaco, em segundos), cada um cortado no trecho mais quieto perto da marca
para nenhuma palavra ficar partida, sem sobreposição. Limites conferidos na documentação do Groq em 22/10/2027
(console.groq.com/docs/speech-to-text e /docs/rate-limits): arquivo de até 25 MB no plano grátis (um pedaço de
10 min em mp3 de 64 kbps tem ~5 MB); quem passa do limite por hora ou por dia recebe 429 com o cabeçalho
retry-after. Espera curta: o script espera e segue. Espera longa (limite do dia): para e diz quando rodar de novo.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np
import requests

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "scripts"))
sys.path.insert(0, str(AQUI))
from comum import JANELA, SR, grava_json, info_video, le_json, tamanho_na_tela  # noqa: E402
from enquadrar import ROSTO_MENOR, ROSTO_MINIMO, ROSTO_SOZINHO  # noqa: E402
from rostos import detecta  # noqa: E402
from transcrever import PROVEDORES, SO_GRATIS  # noqa: E402

LIMITE_MB = 24            # o plano grátis do Groq aceita 25 MB; fica uma folga
ESPERA_MAXIMA = 15 * 60   # acima disso (limite do dia), para e pede para rodar de novo depois


def energia_longa(video):
    """Energia RMS em dB por janela de 10 ms, lendo o áudio aos poucos (2 h de áudio não cabem inteiros na memória)."""
    n = int(SR * JANELA)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(video), "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         stdout=subprocess.PIPE)
    blocos, resto = [], np.zeros(0, np.float32)
    while True:
        b = p.stdout.read(n * 4 * 1000)
        if not b:
            break
        x = np.concatenate([resto, np.frombuffer(b, np.float32)])
        k = len(x) // n
        rms = np.sqrt(np.mean(x[: k * n].reshape(k, n) ** 2, axis=1) + 1e-12)
        blocos.append(20 * np.log10(rms + 1e-9))
        resto = x[k * n:]
    p.wait()
    if p.returncode != 0 or not blocos:
        sys.exit(f"✖ não consegui ler o áudio de {video}")
    return np.concatenate(blocos).astype(np.float32)


def pontos_de_corte(db, dur, pedaco, busca=30.0):
    """Onde partir o áudio: perto de cada marca de `pedaco` s, no meio do trecho mais quieto (média de 0,3 s)."""
    if dur <= pedaco * 1.25:
        return [0.0, dur]
    liso = np.convolve(db, np.ones(30) / 30, mode="same")
    busca = min(busca, pedaco * 0.25)
    pontos, marca = [0.0], pedaco
    while marca < dur - pedaco * 0.25:
        i0, i1 = int((marca - busca) / JANELA), int(min(dur, marca + busca) / JANELA)
        perto = np.abs(np.arange(i0, i1) * JANELA - marca) * 0.01       # no empate, o mais perto da marca
        i = i0 + int(np.argmin(liso[i0:i1] + perto))
        pontos.append(round(i * JANELA, 2))
        marca = pontos[-1] + pedaco
    pontos.append(dur)
    return pontos


def pede(provedor, audio, idioma, espera=time.sleep):
    """Um pedido de transcrição, esperando quando o serviço pede (429) e tentando de novo em erro do servidor."""
    nome, var, url, modelo = provedor[:4]
    for tentativa in range(8):
        with open(audio, "rb") as f:
            r = requests.post(url, headers={"Authorization": f"Bearer {os.environ[var]}"},
                              files={"file": (Path(audio).name, f, "audio/mpeg")},
                              data=[("model", modelo), ("language", idioma), ("response_format", "verbose_json"),
                                    ("timestamp_granularities[]", "word"), ("timestamp_granularities[]", "segment"),
                                    ("temperature", "0")], timeout=600)
        if r.status_code == 200:
            return r.json()
        if r.status_code == 429:
            s = float(r.headers.get("retry-after") or 60)
            if s > ESPERA_MAXIMA:
                raise LimiteDoDia(s)
            print(f"  … limite do {nome} por hora (429): espero {s:.0f} s e continuo")
            espera(s + 1)
            continue
        if r.status_code >= 500:
            espera(5 * (tentativa + 1))
            continue
        raise RuntimeError(f"{nome} {r.status_code}: {r.text[:300]}")
    raise RuntimeError(f"{nome}: muitas tentativas sem resposta")


class LimiteDoDia(Exception):
    def __init__(self, segundos):
        self.segundos = segundos


def escolhe_provedor(forcado):
    for p in PROVEDORES:
        if forcado and p[0].lower() != forcado:
            continue
        if p[4] and SO_GRATIS:
            continue
        if os.environ.get(p[1]):
            return p
    sys.exit("✖ sem chave: defina GROQ_API_KEY (grátis) ou OPENAI_API_KEY. Veja CHAVES.md da skill video-to-text.")


def transcreve(video, fonte, db, dur, idioma, pedaco, provedor):
    pontos = pontos_de_corte(db, dur, pedaco)
    st = Path(video).stat()
    ident = hashlib.sha1(f"{Path(video).resolve()}|{st.st_size}|{int(st.st_mtime)}".encode()).hexdigest()[:12]
    partes = fonte / "partes"
    partes.mkdir(parents=True, exist_ok=True)
    palavras, frases, textos = [], [], []
    print(f"· transcrição em {len(pontos) - 1} pedaço(s) com {provedor[0]} {provedor[3]}")
    for k, (a, b) in enumerate(zip(pontos, pontos[1:]), 1):
        arq = partes / f"{k:03d}.json"
        chave = {"video": ident, "ini": a, "fim": b, "idioma": idioma, "provedor": provedor[0]}
        if arq.exists() and le_json(arq).get("chave") == chave:
            d = le_json(arq)["resposta"]
            print(f"  ✓ pedaço {k} ({a / 60:.1f}–{b / 60:.1f} min) já transcrito")
        else:
            with tempfile.TemporaryDirectory() as tmp:
                mp3 = Path(tmp) / f"pedaco-{k:03d}.mp3"
                subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", str(video),
                                "-vn", "-ac", "1", "-ar", "16000", "-b:a", "64k", str(mp3)], check=True)
                mb = mp3.stat().st_size / 1e6
                if mb > LIMITE_MB:
                    sys.exit(f"✖ pedaço {k} tem {mb:.1f} MB (limite {LIMITE_MB}); rode com --pedaco menor")
                try:
                    d = pede(provedor, mp3, idioma)
                except LimiteDoDia as e:
                    h = e.segundos / 3600
                    sys.exit(f"✖ o {provedor[0]} pediu {h:.1f} h de espera (limite do dia). {k - 1} pedaço(s) ficaram salvos;\n"
                             f"  rode o mesmo comando depois desse tempo e ele continua do pedaço {k}.")
            grava_json(arq, {"chave": chave, "resposta": d})
            print(f"  ✓ pedaço {k} ({a / 60:.1f}–{b / 60:.1f} min, {mb:.1f} MB)")
        for p in d.get("words", []):
            w = p["word"].strip()
            if w:
                palavras.append({"w": w, "ini": round(a + p["start"], 3), "fim": round(a + p["end"], 3)})
        # o texto da frase sai das palavras dela: o Groq às vezes devolve o texto da frase com as palavras
        # acentuadas cortadas ("neg mudou v vezes"), mas a lista de palavras vem inteira e pontuada
        pw = [p for p in d.get("words", []) if p["word"].strip()]
        for s in d.get("segments", []):
            dentro = [p["word"].strip() for p in pw if s["start"] - 0.05 <= p["start"] < s["end"]]
            t = " ".join(dentro) or s["text"].strip()
            if t:
                frases.append({"ini": round(a + s["start"], 3), "fim": round(min(b, a + s["end"]), 3), "texto": t})
        textos.append(" ".join(p["word"].strip() for p in pw) or d.get("text", "").strip())
    palavras.sort(key=lambda p: p["ini"])
    frases.sort(key=lambda f: f["ini"])
    return {"texto": " ".join(textos), "palavras": palavras, "frases": frases,
            "provedor": f"{provedor[0]} {provedor[3]}", "idioma": idioma, "pedacos": pontos}


def tipo_de_video(video, dur, amostras=30):
    """Conta rostos em quadros espalhados pelo vídeo: uma-pessoa, varias-pessoas ou sem-rosto (tela, palco de longe)."""
    contagem, tamanhos = [], []
    for k in range(amostras):
        t = dur * (0.02 + 0.96 * k / max(1, amostras - 1))
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(video), "-frames:v", "1",
                            "-vf", "scale=640:-2", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"], capture_output=True)
        if not r.stdout:
            continue
        h = len(r.stdout) // (640 * 3)
        img = np.frombuffer(r.stdout[: 640 * h * 3], np.uint8).reshape(h, 640, 3)
        cx = detecta(img)
        maior = max((c[3] for c in cx), default=0)       # mesmos filtros do enquadrar.py: miniatura e fundo não contam
        cx = [c for c in cx if c[3] >= ROSTO_MENOR * maior and c[3] >= ROSTO_MINIMO * h]
        if len(cx) == 1 and cx[0][3] < ROSTO_SOZINHO * h:
            cx = []
        contagem.append(len(cx))
        tamanhos += [c[3] / h for c in cx]
    if not contagem:
        return {"tipo": "sem-rosto", "media_rostos": 0, "com_rosto": 0, "amostras": 0}
    media = float(np.mean(contagem))
    com = float(np.mean([c > 0 for c in contagem]))
    tipo = "sem-rosto" if com < 0.4 else "varias-pessoas" if media >= 1.6 else "uma-pessoa"
    return {"tipo": tipo, "media_rostos": round(media, 2), "com_rosto": round(com, 2), "amostras": len(contagem),
            "rosto_na_altura": round(float(np.mean(tamanhos)), 3) if tamanhos else 0}


def mmss(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60:02d}:{t % 60:02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("projeto")
    ap.add_argument("--idioma", default="pt")
    ap.add_argument("--pedaco", type=float, default=600, help="tamanho de cada pedaço da transcrição, em segundos")
    ap.add_argument("--provedor", choices=["groq", "openai"], help="padrão: o primeiro com chave (Groq, depois OpenAI)")
    a = ap.parse_args()
    video = Path(a.video).expanduser().resolve()
    fonte = Path(a.projeto).expanduser().resolve() / "fonte"
    fonte.mkdir(parents=True, exist_ok=True)
    provedor = escolhe_provedor(a.provedor)

    v = info_video(video)
    w, h = tamanho_na_tela(video)
    print(f"· {video.name}: {mmss(v['dur'])}, {w}×{h}, {v['fps']:.2f} fps")
    print("· medindo o áudio")
    db = energia_longa(video)
    np.save(fonte / "energia.npy", db)
    tr = transcreve(video, fonte, db, v["dur"], a.idioma, a.pedaco, provedor)
    grava_json(fonte / "transcricao.json", tr)

    print("· procurando rostos")
    tipo = tipo_de_video(video, v["dur"])
    vertical = abs((w / h) / (9 / 16) - 1) <= 0.02
    grava_json(fonte / "analise.json", {"origem": str(video), "dur": round(v["dur"], 3), "w": w, "h": h, "fps": v["fps"],
                                        "vertical": vertical, **tipo, "palavras": len(tr["palavras"])})

    linhas = [f"# {video.name}", "",
              f"Duração {mmss(v['dur'])} · {len(tr['palavras'])} palavras · {w}×{h} · tipo: {tipo['tipo']}"
              f" · transcrição {tr['provedor']}", "",
              "Cada linha: [início] frase. Use os tempos para escrever fonte/candidatos.json (ver shorts/rubrica.md).", ""]
    linhas += [f"[{mmss(f['ini'])}] {f['texto']}" for f in tr["frases"]]
    (fonte / "texto.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(f"✓ {len(tr['palavras'])} palavras em {len(tr['frases'])} frases; tipo {tipo['tipo']} "
          f"(média {tipo['media_rostos']} rosto(s), rosto em {tipo['com_rosto']:.0%} das amostras)")
    print(f"  leia {fonte / 'texto.md'} e a shorts/rubrica.md, e escreva {fonte / 'candidatos.json'}")


if __name__ == "__main__":
    main()
