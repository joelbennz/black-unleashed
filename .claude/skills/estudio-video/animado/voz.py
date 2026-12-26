"""Narração gerada a partir de TEXTO (sem gravar), com narrador e personagens.

Uso: python voz.py <roteiro.txt> <projeto> [--elenco elenco.json] [--provedor gemini|openai] [--so-elenco]

Roteiro: uma frase ou bloco por linha. Fala entre aspas ("..." ou “...”) é de um PERSONAGEM: o último nome do
elenco citado antes das aspas na mesma linha (ex.: O Espião abre o anúncio. "Esse aqui tá vendendo." → Espião).
O resto é do NARRADOR.

Elenco (<projeto>/elenco.json; com --so-elenco o script só cria um modelo para o usuário aprovar):
  {"provedor": "gemini",
   "narrador":    {"voz": "Charon", "estilo": "narrador calmo, um toque de mistério", "voz_openai": "cedar"},
   "personagens": {"Espião": {"voz": "Algenib", "estilo": "...", "voz_openai": "ash"}},
   "pronuncia":   {"CTA": "cê tê á"},        (só muda o que a voz fala; a tela continua com "CTA")
   "pausa_frase": 0.35, "pausa_linha": 0.7}

Provedores (um pedido por fala, então cabe qualquer número de vozes):
  gemini  GEMINI_API_KEY · modelo gemini-3.8-flash-tts (API Interactions) · 30 vozes prontas · estilo por texto.
          Um pedido aceita no máximo 2 vozes, por isso cada fala vai separada.
  openai  OPENAI_API_KEY · modelo gpt-4o-mini-tts · estilo por "instructions". Alternativa se faltar o Gemini.
Grava <projeto>/voz/narracao.wav (48 kHz, mono) e <projeto>/voz/falas.json (quem, voz, texto, início e fim de cada fala).
Depois: python preparar.py <projeto>/voz/narracao.wav <projeto> --sem-apertar
"""
import argparse
import base64
import hashlib
import json
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

import numpy as np
import requests
from scipy.io import wavfile

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "scripts"))
from comum import AMBIENTE, grava_json  # noqa: E402

SR = 48000
GEMINI_MODELO = "gemini-3.8-flash-tts"
OPENAI_MODELO = "gpt-4o-mini-tts"
ELENCO_MODELO = {
    "provedor": "gemini",
    "narrador": {"voz": "Charon", "estilo": "narrador em português do Brasil, calmo e envolvente, ritmo de trailer, frases curtas com pausa", "voz_openai": "cedar"},
    "personagens": {},
    "pronuncia": {},
    "pausa_frase": 0.35,
    "pausa_linha": 0.7,
}


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c))


def falas(roteiro, elenco):
    """Divide o roteiro em falas [(linha, quem, texto)]."""
    nomes = list(elenco.get("personagens", {}))
    out = []
    for n, linha in enumerate(l.strip() for l in roteiro.splitlines()):
        if not linha:
            continue
        pos = 0
        for m in re.finditer(r'["“]([^"”]+)["”]', linha):
            antes = linha[pos:m.start()].strip()
            if antes:
                out.append((n, "narrador", antes))
            contexto = sem_acento(linha[:m.start()])
            quem = max(nomes, key=lambda x: contexto.rfind(sem_acento(x)), default=None)
            if quem is None or contexto.rfind(sem_acento(quem)) < 0:
                sys.exit(f"✖ fala entre aspas sem personagem do elenco antes dela: {linha}")
            out.append((n, quem, m.group(1).strip()))
            pos = m.end()
        resto = linha[pos:].strip()
        if resto:
            out.append((n, "narrador", resto))
    return out


def falado(texto, pron):
    for k, v in pron.items():
        texto = re.sub(rf"\b{re.escape(k)}\b", v, texto)
    return texto


def gemini(texto, voz, estilo):
    corpo = {"model": GEMINI_MODELO,
             "input": [{"type": "user_input", "content": [{"type": "text", "text": texto,
                                                           "annotations": [{"type": "speech_metadata", "style": estilo}]}]}],
             "response_format": {"type": "audio"}, "generation_config": {"speech_config": [{"voice": voz}]}}
    r = requests.post("https://generativelanguage.googleapis.com/v1beta/interactions", json=corpo, timeout=120,
                      headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]})
    if r.status_code != 200:
        raise RuntimeError(f"Gemini {r.status_code}: {r.text[:300]}")
    for passo in r.json().get("steps", []):
        for c in passo.get("content", []):
            if c.get("type") == "audio" and c.get("data"):
                return base64.b64decode(c["data"])
    raise RuntimeError("Gemini respondeu sem áudio")


def openai(texto, voz, estilo):
    r = requests.post("https://api.openai.com/v1/audio/speech", timeout=120,
                      headers={"Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}"},
                      json={"model": OPENAI_MODELO, "voice": voz, "input": texto, "instructions": estilo, "response_format": "wav"})
    if r.status_code != 200:
        raise RuntimeError(f"OpenAI {r.status_code}: {r.text[:300]}")
    return r.content


def gera(texto, papel, provedor):
    voz = papel["voz"] if provedor == "gemini" else papel.get("voz_openai", "cedar")
    chave = hashlib.sha1(json.dumps([provedor, voz, papel.get("estilo"), texto]).encode()).hexdigest()[:16]
    cache = AMBIENTE / "cache" / "tts" / f"{chave}.wav"
    if not cache.exists():
        cache.parent.mkdir(parents=True, exist_ok=True)
        dados = (gemini if provedor == "gemini" else openai)(texto, voz, papel.get("estilo", ""))
        bruto = cache.with_suffix(".bruto.wav")
        bruto.write_bytes(dados)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(bruto), "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", str(cache)], check=True)
        bruto.unlink()
    _, x = wavfile.read(cache)
    x = x.astype(np.float32) / 32768
    # apara silêncio das pontas (o TTS costuma deixar um respiro no começo e no fim)
    e = np.abs(x) > 10 ** (-40 / 20)
    if e.any():
        i0, i1 = np.argmax(e), len(x) - np.argmax(e[::-1])
        x = x[max(0, i0 - int(0.03 * SR)):min(len(x), i1 + int(0.06 * SR))]
    return x, voz


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("roteiro")
    ap.add_argument("projeto")
    ap.add_argument("--elenco")
    ap.add_argument("--provedor", choices=["gemini", "openai"])
    ap.add_argument("--so-elenco", action="store_true", help="só cria elenco.json (modelo) para aprovar")
    a = ap.parse_args()
    proj = Path(a.projeto).resolve()
    proj.mkdir(parents=True, exist_ok=True)
    arq = Path(a.elenco) if a.elenco else proj / "elenco.json"
    if a.so_elenco or not arq.exists():
        if not arq.exists():
            grava_json(arq, ELENCO_MODELO)
        print(f"Elenco em {arq}: confira vozes e estilos (e aprove com o usuário) antes de gerar.")
        return
    elenco = {**ELENCO_MODELO, **json.loads(arq.read_text(encoding="utf-8"))}
    provedor = a.provedor or elenco.get("provedor", "gemini")
    if provedor == "gemini" and not os.environ.get("GEMINI_API_KEY"):
        provedor = "openai"
    if provedor == "openai" and not os.environ.get("OPENAI_API_KEY"):
        sys.exit("✖ sem GEMINI_API_KEY e sem OPENAI_API_KEY (veja CHAVES.md da video-to-text)")

    texto = Path(a.roteiro).read_text(encoding="utf-8")
    lista = falas(texto, elenco)
    partes, registro, t, linha_ant = [], [], 0.2, None
    partes.append(np.zeros(int(0.2 * SR), np.float32))
    for n, quem, tx in lista:
        if linha_ant is not None:
            pausa = elenco["pausa_linha"] if n != linha_ant else elenco["pausa_frase"]
            partes.append(np.zeros(int(pausa * SR), np.float32)); t += pausa
        papel = elenco["narrador"] if quem == "narrador" else elenco["personagens"][quem]
        x, voz = gera(falado(tx, elenco.get("pronuncia", {})), papel, provedor)
        partes.append(x)
        registro.append({"linha": n, "quem": quem, "voz": voz, "texto": tx, "ini": round(t, 3), "fim": round(t + len(x) / SR, 3)})
        t += len(x) / SR
        linha_ant = n
        print(f"  {registro[-1]['ini']:6.2f}s  {quem:<12} ({voz}) {tx}")
    partes.append(np.zeros(int(0.4 * SR), np.float32))
    y = np.concatenate(partes)
    y *= 0.89 / max(1e-9, float(np.abs(y).max()))
    (proj / "voz").mkdir(exist_ok=True)
    wavfile.write(proj / "voz" / "narracao.wav", SR, (y * 32767).astype(np.int16))
    grava_json(proj / "voz" / "falas.json", {"provedor": provedor, "modelo": GEMINI_MODELO if provedor == "gemini" else OPENAI_MODELO,
                                             "duracao": round(len(y) / SR, 3), "falas": registro})
    print(f"✓ narração: {len(y) / SR:.1f} s, {len(registro)} falas, {len({r['quem'] for r in registro})} vozes ({provedor}) → {proj / 'voz' / 'narracao.wav'}")


if __name__ == "__main__":
    main()
