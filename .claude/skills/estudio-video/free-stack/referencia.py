#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Baixa video, transcricao (VTT) e metadados de uma referencia com yt-dlp.

    python referencia.py --url "https://youtu.be/..." --pasta refs/nome
    python referencia.py --url "..." --pasta refs/nome --video --max-altura 720

Se o yt-dlp nao estiver instalado, baixa o executavel oficial do GitHub (Windows)
ou instala com pipx/uv (Mac/Linux) sem pedir nada ao dono.
"""
import argparse
import os
import platform
import shutil
import subprocess
import sys
import urllib.request
import zipfile

RELEASE = "https://github.com/yt-dlp/yt-dlp/releases/latest/download/"


def casa_bin():
    return os.path.join(os.path.expanduser("~"), ".black-unleashed", "bin")


def achar_ytdlp():
    for nome in ("yt-dlp", "yt-dlp.exe", "yt-dlp_linux", "yt-dlp_macos"):
        p = shutil.which(nome)
        if p:
            return p
    local = os.path.join(casa_bin(), "yt-dlp.exe" if os.name == "nt" else "yt-dlp")
    return local if os.path.isfile(local) else None


def obter_ytdlp():
    p = achar_ytdlp()
    if p:
        return p
    os.makedirs(casa_bin(), exist_ok=True)
    if os.name == "nt":
        dest = os.path.join(casa_bin(), "yt-dlp.exe")
        print("A instalar yt-dlp do GitHub (release oficial)...")
        urllib.request.urlretrieve(RELEASE + "yt-dlp.exe", dest)
        return dest
    arq = "yt-dlp_macos" if platform.system() == "Darwin" else "yt-dlp_linux"
    dest = os.path.join(casa_bin(), "yt-dlp")
    urllib.request.urlretrieve(RELEASE + arq, dest)
    os.chmod(dest, 0o755)
    return dest


def main():
    for fluxo in (sys.stdout, sys.stderr):
        try:
            fluxo.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Referencia com yt-dlp (video, transcricao, metadados)")
    ap.add_argument("--url", required=True)
    ap.add_argument("--pasta", default="refs")
    ap.add_argument("--video", action="store_true", help="tambem baixa o video")
    ap.add_argument("--max-altura", default="720")
    ap.add_argument("--idiomas", default="pt-orig,en-orig,pt.*,en.*")
    a = ap.parse_args()
    os.makedirs(a.pasta, exist_ok=True)
    yt = obter_ytdlp()
    base = [yt, "--no-playlist", "--write-info-json", "--write-subs", "--write-auto-subs",
            "--sub-langs", a.idiomas, "--sub-format", "vtt", "--convert-subs", "vtt",
            "--write-description", "-o", os.path.join(a.pasta, "ref.%(ext)s")]
    if a.video:
        base += ["-f", f"bv*[height<={a.max_altura}]+ba/b[height<={a.max_altura}]", "--merge-output-format", "mp4"]
    else:
        base += ["--skip-download"]
    base.append(a.url)
    r = subprocess.run(base)
    ficheiros = os.listdir(a.pasta)
    tem_legenda = any(f.endswith((".vtt", ".srt")) for f in ficheiros)
    if r.returncode != 0 and not tem_legenda:
        print("Falhou o yt-dlp. Tenta: atualizar (yt-dlp -U) ou passar cookies do browser (--cookies-from-browser chrome).")
        return r.returncode
    if r.returncode != 0 and tem_legenda:
        print("Aviso: uma das legendas falhou (limite do YouTube), mas a transcricao foi guardada. Segue com ela.")
    print("Guardado em:", os.path.abspath(a.pasta))
    for f in sorted(os.listdir(a.pasta)):
        print("  ", f)
    print("Transcricao (VTT) e metadados prontos. Para timestamps por palavra: faster-whisper ou o VTT.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
