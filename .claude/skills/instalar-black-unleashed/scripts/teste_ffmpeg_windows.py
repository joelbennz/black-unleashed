#!/usr/bin/env python3
"""Teste da instalação direta do ffmpeg no Windows (#2303): o que sai do zip e o endereço fixo.
Uso: python3 .claude/skills/instalar-black-unleashed/scripts/teste_ffmpeg_windows.py [zip-real-ja-baixado]"""
import hashlib
import sys
import tempfile
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import instalar  # noqa: E402

with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    z = t / "f.zip"
    with zipfile.ZipFile(z, "w") as f:
        f.writestr("ffmpeg-9.1-full_build/bin/ffmpeg.exe", b"A")
        f.writestr("ffmpeg-9.1-full_build/bin/ffprobe.exe", b"B")
        f.writestr("ffmpeg-9.1-full_build/bin/ffplay.exe", b"C")
        f.writestr("ffmpeg-9.1-full_build/doc/ffmpeg.exe", b"X")        # fora da bin: não entra
        f.writestr("ffmpeg-9.1-full_build/bin/../../../fora/ffmpeg.exe", b"Y")  # caminho com ..: grava só pelo nome, dentro do destino
        f.writestr("ffmpeg-9.1-full_build/README.txt", b"-")
    d = t / "destino" / "bin"
    assert instalar._extrair_ffmpeg(z, d) == ["ffmpeg.exe", "ffprobe.exe"]
    assert sorted(p.name for p in d.iterdir()) == ["ffmpeg.exe", "ffprobe.exe"], list(d.iterdir())
    assert (d / "ffmpeg.exe").read_bytes() == b"A" and (d / "ffprobe.exe").read_bytes() == b"B"
    assert not (t / "fora").exists()
    vazio = t / "v.zip"
    with zipfile.ZipFile(vazio, "w") as f:
        f.writestr("x/bin/ffmpeg.exe", b"A")
    assert instalar._extrair_ffmpeg(vazio, t / "d2") == ["ffmpeg.exe"]   # incompleto: quem chama recusa, antes de tocar na pasta do usuário
    assert instalar._mesmo_disco(t / "a", t / "b")

c = instalar.FFMPEG_WINDOWS
url = c["url"].format(v=c["v"])
assert url.startswith("https://github.com/GyanD/codexffmpeg/releases/download/") and url.endswith("-full_build.zip") and len(c["sha"]) == 64
if len(sys.argv) > 1:   # confere o zip real: sha256 e as duas peças
    real = Path(sys.argv[1])
    h = hashlib.sha256()
    with open(real, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    assert h.hexdigest() == c["sha"], h.hexdigest()
    with tempfile.TemporaryDirectory() as t:
        assert instalar._extrair_ffmpeg(real, t) == ["ffmpeg.exe", "ffprobe.exe"]
        print("zip real: sha256 confere;", {p.name: p.stat().st_size for p in Path(t).iterdir()})
print("ok")
