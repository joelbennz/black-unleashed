"""Selo de canto da marca sobre o vídeo inteiro (Brand-Book §7, kit da marca, em Marca/Logo/ do negócio).

Uso: python selo.py <projeto> --selo <selo-video-escuro.png> [--video saida/video.mp4] [--altura 90] [--margem 64] [--opacidade 0.95] [--canto se]
Grava o selo por cima de <projeto>/<video> e guarda o original em <video>-sem-selo.mp4. Rodar de novo parte do original
(não empilha selo). O áudio é copiado sem mexer (o volume já saiu medido do render). Medidas em 1080 de largura;
em outra largura escalam juntas. Vertical: margem 64 px; horizontal: use --margem 48.
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from comum import grava_json, le_json  # noqa: E402
from modo import codec_h264  # noqa: E402

CANTOS = {"se": ("{m}", "{m}"), "sd": ("W-w-{m}", "{m}"), "ie": ("{m}", "H-h-{m}"), "id": ("W-w-{m}", "H-h-{m}")}


def assinatura(p):
    st = Path(p).stat()
    return [st.st_size, int(st.st_mtime)]


def _hash(p):
    """O mesmo hash do protocolo.assinatura_video (sha1 do arquivo, 16 letras)."""
    import hashlib
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()[:16]


def acompanha_direcao(proj, orig, video):
    """O vídeo da direção ganhou selo: o saida/direcao.json (que o nota.py confere pela assinatura do vídeo) passa a apontar
    para o vídeo com selo. Só quando ele descrevia o vídeo sem selo; qualquer outro caso fica como está."""
    dj = proj / "saida" / "direcao.json"
    try:
        if not dj.exists() or video.resolve() != (proj / "saida" / "video.mp4").resolve():
            return
        d = le_json(dj)
        h0 = _hash(orig)                                 # o vídeo sem selo tem de ser o que a direção montou
        if d.get("video") and (d["video"] == h0 or (d["video"] == d.get("video_com_selo") and d.get("video_sem_selo") == h0)):
            d["video_sem_selo"] = h0
            d["video"] = d["video_com_selo"] = _hash(video)
            grava_json(dj, d)
    except Exception:  # noqa: BLE001
        pass


def largura(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width",
                        "-of", "csv=p=0", str(video)], capture_output=True, text=True)
    return int(r.stdout.strip() or 1080)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("projeto")
    ap.add_argument("--selo", required=True)
    ap.add_argument("--video", default="saida/video.mp4")
    ap.add_argument("--altura", type=float, default=90, help="px em 1080 de largura (Marca: 80 a 100)")
    ap.add_argument("--margem", type=float, default=64, help="px das bordas em 1080 (vertical 64, horizontal 48)")
    ap.add_argument("--opacidade", type=float, default=0.95, help="0.90 a 1.00")
    ap.add_argument("--canto", choices=list(CANTOS), default="se", help="se = superior esquerdo (padrão da Marca)")
    a = ap.parse_args()

    proj = Path(a.projeto).resolve()
    video = proj / a.video
    selo = Path(a.selo).expanduser().resolve()
    if not selo.exists():
        sys.exit(f"✖ selo não encontrado: {selo}")
    orig = video.with_name(video.stem + "-sem-selo" + video.suffix)
    if not video.exists():
        sys.exit(f"✖ vídeo não encontrado: {video}")
    feito = le_json(proj / "saida" / "selo.json") if (proj / "saida" / "selo.json").exists() else {}
    if not (orig.exists() and feito.get("assinatura") == assinatura(video)):   # vídeo novo (render refeito): ele vira o original
        shutil.copy2(video, orig)

    k = largura(orig) / 1080
    h, m = round(a.altura * k), round(a.margem * k)
    x, y = (s.format(m=m) for s in CANTOS[a.canto])
    fc = (f"[1:v]scale=-1:{h}:flags=lanczos,format=rgba,colorchannelmixer=aa={a.opacidade:.2f}[s];"
          f"[0:v][s]overlay={x}:{y}:format=auto,setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv[v]")
    tmp = video.with_name(video.stem + ".selo-tmp" + video.suffix)

    def roda(cod):
        return subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(orig), "-i", str(selo), "-filter_complex", fc,
                               "-map", "[v]", "-map", "0:a?", *cod, "-pix_fmt", "yuv420p", "-colorspace", "bt709",
                               "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "copy", "-movflags", "+faststart",
                               str(tmp)], capture_output=True, text=True)

    cod = codec_h264()
    r = roda(cod)
    if r.returncode != 0 and "videotoolbox" in cod[1]:
        r = roda(["-c:v", "libx264", "-preset", "veryfast", "-crf", "18"])
    if r.returncode != 0:
        sys.exit("✖ selo falhou:\n" + r.stderr[-1500:])
    tmp.replace(video)
    acompanha_direcao(proj, orig, video)
    grava_json(proj / "saida" / "selo.json", {"selo": str(selo), "altura_px": h, "margem_px": m, "opacidade": a.opacidade,
                                               "canto": a.canto, "original": str(orig),
                                               "assinatura": assinatura(video)})
    print(f"✓ selo {selo.name} em {video.name}: {h} px de altura, {m} px das bordas, opacidade {a.opacidade:.2f}, canto {a.canto}")


if __name__ == "__main__":
    main()
