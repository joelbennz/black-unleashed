"""Transcreve o vídeo com tempo por palavra.

Uso: python transcrever.py <video> <pasta-do-projeto> [--idioma pt] [--dica "Sua Marca, Claude"] [--fonte b]
Grava <projeto>/transcricao.json: {"texto", "palavras": [{"w","ini","fim"}], "provedor", "dica"}
Com --fonte b (segundo arquivo de um corte com várias tomadas) grava transcricao-b.json.
Provedores em ordem: Groq (GROQ_API_KEY, grátis) e OpenAI (OPENAI_API_KEY, pago); por último o Whisper local
(faster-whisper, modelo "small", no próprio computador, grátis e sem internet depois de baixar o modelo uma vez).
Nos modos intermediário e básico (modo.py) o OpenAI pago fica DESLIGADO: Groq, senão Whisper local (custo zero).
Com ESTUDIO_SO_GRATIS=1 no ambiente, os pagos são pulados (a transcrição para se o Groq e o local falharem).
ESTUDIO_WHISPER_LOCAL=<modelo> troca o modelo local (tiny, base, small, medium).

Dica: os nomes de marca do vídeo vão sempre para o Whisper (--dica ou <projeto>/dica.txt), junto com as
muletas comuns, para que ele escreva o nome certo e não esconda o "né" que o corte precisa ver.
Avisa quando sai pouca fala para a duração (o Whisper pode ter pulado um pedaço ou inventado texto).
"""
import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import requests

sys.path.insert(0, str(Path(__file__).parent))
from comum import JANELA, confere_vertical, energia_db, grava_json, le_onda, piso_de_ruido, roda, tem_video  # noqa: E402

PROVEDORES = [
    ("Groq", "GROQ_API_KEY", "https://api.groq.com/openai/v1/audio/transcriptions", "whisper-large-v3-turbo", False),
    ("OpenAI", "OPENAI_API_KEY", "https://api.openai.com/v1/audio/transcriptions", "whisper-1", True),
]
SO_GRATIS = os.environ.get("ESTUDIO_SO_GRATIS") == "1"
MULETAS = "Hum, ahn, né, tipo, então, assim, é, tá, olha."
POUCA_FALA = 1.2        # palavras por segundo de fala abaixo disso: aviso
BURACO = 1.5            # segundos com voz e sem nenhuma palavra: aviso


def pede(url, chave, modelo, audio, idioma, prompt=None):
    dados = [("model", modelo), ("language", idioma), ("response_format", "verbose_json"),
             ("timestamp_granularities[]", "word"), ("timestamp_granularities[]", "segment"), ("temperature", "0")]
    if prompt:
        dados.append(("prompt", prompt))
    with open(audio, "rb") as f:
        r = requests.post(url, headers={"Authorization": f"Bearer {chave}"},
                          files={"file": ("audio.mp3", f, "audio/mpeg")}, data=dados, timeout=300)
    if r.status_code != 200:
        raise RuntimeError(f"{r.status_code}: {r.text[:300]}")
    return r.json()


def le_dica(proj, dica=None):
    if dica:
        return dica.strip()
    arq = Path(proj) / "dica.txt"
    return arq.read_text(encoding="utf-8").strip() if arq.exists() else ""


def local(audio, idioma, prompt, modelo):
    """Whisper no computador (faster-whisper, CPU, int8). Mesmo formato de resposta do Groq."""
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        raise RuntimeError("faster-whisper não instalado (rode scripts/preparar_ambiente.sh)")
    m = WhisperModel(modelo, device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4,
                     download_root=str(Path(os.environ.get("ESTUDIO_VIDEO_HOME", Path.home() / ".estudio-video")) / "whisper"))
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(audio), "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True, check=True).stdout          # ffmpeg decodifica (o PyAV do faster-whisper varia por versão)
    segs, _ = m.transcribe(np.frombuffer(pcm, np.int16).astype(np.float32) / 32768.0, language=idioma, initial_prompt=prompt, word_timestamps=True, temperature=0.0,
                           vad_filter=False, condition_on_previous_text=False)
    words, textos = [], []
    for sg in segs:
        textos.append(sg.text)
        words += [{"word": w.word, "start": w.start, "end": w.end} for w in (sg.words or [])]
    return {"text": "".join(textos), "words": words}


def provedores():
    """Ordem dos provedores pelo modo: completo = Groq, OpenAI, local; intermediário/básico = Groq, local, OpenAI."""
    from modo import perfil
    global SO_GRATIS
    p = perfil()
    if p["modo"] != "completo":
        SO_GRATIS = True                     # produto (intermediário/básico): custo zero, nunca cai no OpenAI pago
    loc = ("Whisper local", None, None, os.environ.get("ESTUDIO_WHISPER_LOCAL") or p["whisper_local"], False)
    return PROVEDORES + [loc] if p["modo"] == "completo" else [PROVEDORES[0], loc, PROVEDORES[1]]


def transcreve(arquivo, idioma="pt", dica=""):
    """Transcreve um arquivo de áudio ou vídeo. Devolve {texto, palavras, provedor}; para tudo se nenhum provedor deu."""
    prompt = f"{dica.rstrip('.')}. {MULETAS}" if dica else MULETAS
    with tempfile.TemporaryDirectory() as tmp:
        audio = Path(tmp) / "audio.mp3"
        roda(["ffmpeg", "-y", "-v", "error", "-i", str(arquivo), "-vn", "-ac", "1", "-ar", "16000", "-b:a", "64k", str(audio)])
        erros = []
        for nome, var, url, modelo, pago in provedores():
            if pago and SO_GRATIS:
                erros.append(f"{nome}: pulado (ESTUDIO_SO_GRATIS=1)")
                continue
            chave = os.environ.get(var) if var else None
            if var and not chave:
                erros.append(f"{nome}: sem {var}")
                continue
            try:
                d = pede(url, chave, modelo, audio, idioma, prompt) if var else local(audio, idioma, prompt, modelo)
            except Exception as e:  # tenta o próximo provedor
                erros.append(f"{nome}: {e}")
                continue
            palavras = [{"w": p["word"].strip(), "ini": round(p["start"], 3), "fim": round(p["end"], 3)}
                        for p in d.get("words", []) if p["word"].strip()]
            if not palavras:
                erros.append(f"{nome}: resposta sem palavras")
                continue
            return {"texto": d.get("text", "").strip(), "palavras": palavras, "provedor": f"{nome} {modelo}"}
    sys.exit("✖ transcrição falhou: " + " | ".join(erros) + "\n  Veja CHAVES.md da skill video-to-text para criar a chave grátis do Groq.")


def avisos_de_fala(arquivo, palavras):
    """Pouca fala para a duração e trechos com voz sem nenhuma palavra transcrita."""
    db = energia_db(le_onda(arquivo))
    ruido, fala = piso_de_ruido(db)
    voz = db > max(ruido + 14.0, fala - 28.0)
    seg_fala = float(voz.sum() * JANELA)
    avisos = []
    if seg_fala > 2 and len(palavras) / seg_fala < POUCA_FALA:
        avisos.append(f"pouca fala: {len(palavras)} palavras em {seg_fala:.1f} s de voz "
                      f"({len(palavras) / seg_fala:.1f}/s). O Whisper pode ter pulado um pedaço")
    marcas = np.zeros(len(db), bool)
    for p in palavras:
        marcas[int(p["ini"] / JANELA):int(p["fim"] / JANELA) + 1] = True
    livre, ini = [], None
    for i in range(len(db)):
        if not marcas[i] and ini is None:
            ini = i
        elif marcas[i] and ini is not None:
            livre.append((ini, i)); ini = None
    if ini is not None:
        livre.append((ini, len(db)))
    for i0, i1 in livre:
        if voz[i0:i1].sum() * JANELA >= BURACO:
            avisos.append(f"voz sem palavra de {i0 * JANELA:.1f} a {i1 * JANELA:.1f} s: confira se falta texto")
    return avisos


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("projeto")
    ap.add_argument("--idioma", default="pt")
    ap.add_argument("--dica", help="nomes de marca e termos do vídeo, separados por vírgula")
    ap.add_argument("--fonte", help="chave de um arquivo extra (grava transcricao-<fonte>.json)")
    a = ap.parse_args()
    proj = Path(a.projeto)
    if tem_video(a.video):
        confere_vertical(a.video)   # antes de gastar a chamada de transcrição
    proj.mkdir(parents=True, exist_ok=True)
    dica = le_dica(proj, a.dica)
    d = transcreve(a.video, a.idioma, dica)
    saida = proj / (f"transcricao-{a.fonte}.json" if a.fonte else "transcricao.json")
    avisos = avisos_de_fala(a.video, d["palavras"])
    grava_json(saida, {**d, "idioma": a.idioma, "dica": dica, "avisos": avisos})
    print(f"✓ {len(d['palavras'])} palavras ({d['provedor']}) → {saida}" + (f" · dica: {dica}" if dica else " · sem dica de nomes"))
    for av in avisos:
        print("  ⚠", av)


if __name__ == "__main__":
    main()
