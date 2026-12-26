#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Voz gratuita para o editor · edge-tts com fallback para a voz do Windows.

    python voz.py --texto "O canal do Panama liga dois oceanos." --saida narracao.mp3
    python voz.py --texto-file roteiro.txt --voz pt-BR-AntonioNeural --saida narracao.mp3
    python voz.py --listar
    python voz.py --motor sapi --texto "..." --saida narracao.wav   (Windows, offline)

edge-tts e open source e gratis:  pipx install edge-tts   (ou: uv tool install edge-tts)
"""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile

VOZES = {
    "pt-BR-AntonioNeural": "Homem, Brasil (recomendada para documentario)",
    "pt-BR-FranciscaNeural": "Mulher, Brasil",
    "pt-BR-ThalitaMultilingualNeural": "Mulher jovem, Brasil",
    "pt-PT-DuarteNeural": "Homem, Portugal",
    "pt-PT-RaquelNeural": "Mulher, Portugal",
    "en-US-GuyNeural": "Homem, EUA",
    "en-US-AriaNeural": "Mulher, EUA",
    "es-ES-AlvaroNeural": "Homem, Espanha",
}


def correr(cmd):
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")


def edge_tts_disponivel():
    if shutil.which("edge-tts"):
        return [shutil.which("edge-tts")]
    try:
        r = correr([sys.executable, "-m", "edge_tts", "--version"])
        if r.returncode == 0:
            return [sys.executable, "-m", "edge_tts"]
    except Exception:
        pass
    return None


def gerar_edge(texto, voz, saida, velocidade, volume, tom, ficheiro_texto=None):
    base = edge_tts_disponivel()
    if not base:
        return False, "edge-tts nao instalado. Corre: pipx install edge-tts (ou uv tool install edge-tts)."
    cmd = base + ["--voice", voz, "--rate", velocidade, "--volume", volume, "--pitch", tom, "--write-media", saida]
    if ficheiro_texto:
        cmd += ["--file", ficheiro_texto]
    else:
        cmd += ["--text", texto]
    r = correr(cmd)
    if r.returncode != 0:
        return False, (r.stderr or r.stdout or "erro edge-tts")[-600:]
    return True, ""


def gerar_sapi(texto, saida):
    """Voz offline do Windows (System.Speech). Saida .wav."""
    script = r"""
Add-Type -AssemblyName System.Speech
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$s.Rate = 0
$s.SetOutputToWaveFile($env:BU_SAIDA_WAV)
$s.Speak($env:BU_TEXTO_VOZ)
$s.Dispose()
"""
    with tempfile.NamedTemporaryFile("w", suffix=".ps1", delete=False, encoding="utf-8") as f:
        f.write(script)
        ps1 = f.name
    env = os.environ.copy()
    env["BU_TEXTO_VOZ"] = texto
    env["BU_SAIDA_WAV"] = os.path.abspath(saida)
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps1], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0 or not os.path.isfile(saida):
            return False, (r.stderr or r.stdout or "erro SAPI")[-400:]
        return True, ""
    finally:
        try:
            os.remove(ps1)
        except OSError:
            pass


def main():
    for fluxo in (sys.stdout, sys.stderr):
        try:
            fluxo.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Voz gratuita (edge-tts / Windows SAPI)")
    ap.add_argument("--texto", default="")
    ap.add_argument("--texto-file", default="")
    ap.add_argument("--voz", default="pt-BR-AntonioNeural")
    ap.add_argument("--saida", default="narracao.mp3")
    ap.add_argument("--velocidade", default="+0%")
    ap.add_argument("--volume", default="+0%")
    ap.add_argument("--tom", default="+0Hz")
    ap.add_argument("--motor", choices=["edge", "sapi"], default="edge")
    ap.add_argument("--listar", action="store_true")
    a = ap.parse_args()
    if a.listar:
        for k, v in VOZES.items():
            print(f"{k:34} {v}")
        return 0
    texto = a.texto
    if a.texto_file:
        texto = open(a.texto_file, encoding="utf-8").read().strip()
    if not texto:
        print("Diz o texto com --texto ou --texto-file.")
        return 1
    if a.motor == "sapi":
        if not a.saida.lower().endswith(".wav"):
            a.saida = os.path.splitext(a.saida)[0] + ".wav"
        ok, erro = gerar_sapi(texto, a.saida)
    else:
        ok, erro = gerar_edge(texto, a.voz, a.saida, a.velocidade, a.volume, a.tom, a.texto_file or None)
    if not ok:
        print("BLACK UNLEASHED: " + erro)
        return 2
    tam = os.path.getsize(a.saida) if os.path.isfile(a.saida) else 0
    print(f"Voz pronta: {a.saida} ({tam/1024:.0f} KB) · motor: {a.motor} · voz: {a.voz}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
