"""Recorte da pessoa SÓ na janela de uma cena: para as peças `camada: atras` e para os efeitos da
biblioteca que pedem recorte (efeitos/README.md). Usa o recorte.py (MediaPipe selfie multiclass, Apache 2.0, roda no computador).

Uso:  PY recorte_cena.py <P> --cena <id>                 de/ate da cena em P/saida/plano-de-cenas.json
      PY recorte_cena.py <P> --de 3.7 --ate 5.2 [--nome <pasta>]
      [--png]   grava também a sequência RGBA (q00001.png…) em vez de só o webm

Lê P/corte.mp4 e P/rosto.json (limpeza pelo rosto do trecho, se houver). Grava em P/pecas/recorte/<cena>/:
  pessoa.webm      VP9 com alfa (yuva420p), 1080x1920, 30 q/s, começa no quadro de `de` (0 s do arquivo = `de` do vídeo)
  quadros/         os quadros RGBA do recorte (webp, cache: quadro já feito não é refeito)
  png/             só com --png: a mesma sequência em PNG (HyperFrames, ferramenta que não lê webm com alfa)
Para encaixar no direcao.py: clipe(P / "pecas/recorte/<cena>/pessoa.webm", de, ate, alfa=True).
Imprime `recorte_s=<segundos>` e `quadros=<n>`.
"""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))

from comum import FPS, H, W  # noqa: E402


def janela(proj, args):
    if args.cena:
        arq = proj / "saida" / "plano-de-cenas.json"
        if not arq.exists():
            sys.exit(f"✖ não achei o plano de cenas: {arq}")
        c = next((c for c in json.loads(arq.read_text(encoding="utf-8")).get("cenas") or [] if c.get("id") == args.cena), None)
        if not c or not isinstance(c.get("de"), (int, float)) or not isinstance(c.get("ate"), (int, float)):
            sys.exit(f"✖ cena '{args.cena}' sem de/ate no {arq.name}")
        return args.cena, float(c["de"]), float(c["ate"])
    if args.de is None or args.ate is None:
        sys.exit("✖ passe --cena <id> ou --de e --ate")
    return args.nome or f"janela-{args.de:.2f}-{args.ate:.2f}", args.de, args.ate


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("proj")
    ap.add_argument("--cena")
    ap.add_argument("--de", type=float)
    ap.add_argument("--ate", type=float)
    ap.add_argument("--nome")
    ap.add_argument("--png", action="store_true")
    args = ap.parse_args()
    proj = Path(args.proj).expanduser().resolve()
    video = proj / "corte.mp4"
    if not video.exists():
        sys.exit(f"✖ não achei {video}")
    nome, de, ate = janela(proj, args)
    if ate <= de:
        sys.exit(f"✖ janela vazia: de {de} até {ate}")

    import cv2
    import numpy as np
    from recorte import recorta

    q0, q1 = int(round(de * FPS)), int(round(ate * FPS)) - 1
    pasta = proj / "pecas" / "recorte" / nome
    quadros = pasta / "quadros"
    rj = proj / "rosto.json"
    rostos = json.loads(rj.read_text(encoding="utf-8")).get("trechos", []) if rj.exists() else []
    t0 = time.time()
    recorta(video, [[q0, q1]], quadros, rostos)
    feitos = [quadros / f"q{q + 1:05d}.webp" for q in range(q0, q1 + 1) if (quadros / f"q{q + 1:05d}.webp").exists()]
    if not feitos:
        sys.exit("✖ o recorte não gravou nenhum quadro (janela fora do vídeo?)")

    saida = pasta / "pessoa.webm"
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "24", "-row-mt", "1", "-auto-alt-ref", "0",
                           str(saida)], stdin=subprocess.PIPE)
    png = pasta / "png"
    if args.png:
        png.mkdir(parents=True, exist_ok=True)
    for n, q in enumerate(feitos, 1):
        img = cv2.imread(str(q), cv2.IMREAD_UNCHANGED)
        if img is None or img.ndim != 3 or img.shape[2] != 4:
            ff.stdin.close(); ff.wait()
            sys.exit(f"✖ quadro sem transparência: {q}")
        ff.stdin.write(np.ascontiguousarray(img).tobytes())
        if args.png:
            cv2.imwrite(str(png / f"q{n:05d}.png"), img)
    ff.stdin.close()
    if ff.wait() != 0 or not saida.exists():
        sys.exit("✖ ffmpeg não gravou o webm")
    if len(feitos) < q1 - q0 + 1:
        print(f"⚠ {q1 - q0 + 1 - len(feitos)} quadros a menos que a janela (o vídeo acabou antes)")
    print(f"✓ {saida}  ({de:.2f}–{ate:.2f} s)")
    print(f"quadros={len(feitos)}  recorte_s={time.time() - t0:.1f}")


if __name__ == "__main__":
    main()
