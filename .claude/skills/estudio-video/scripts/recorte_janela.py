"""Recorte da pessoa (RobustVideoMatting) SÓ da janela em que há texto atrás dela, com a borda limpa.

Uso (rode com o Python do editor, com onnxruntime e scipy):
  PYS recorte_janela.py <projeto> --de 3.7 --ate 13.5 [--saida <projeto>/recorte/pessoa.mov] [--ratio 0.375]

Lê <projeto>/corte.mp4 (SDR BT.709) e grava um ProRes 4444 com alfa (1080x1920, 30 quadros/s, começa no quadro --de).
Por que só a janela: o recorte do vídeo inteiro leva ~36 s por segundo de vídeo na CPU; aqui roda na GPU/Neural Engine
(CoreML, RVM_PROVIDER=auto, padrão) e só nos quadros em que a pessoa fica na frente de um texto.

Limpeza da borda (o "halo cinza no cabelo"): o RVM deixa nos pixels de borda a cor do FUNDO misturada (céu claro no cabelo
escuro). Aqui: (1) a transparência passa por uma curva que derruba a névoa fraca (<0,10) e firma o miolo; (2) a cor dos pixels
de borda é trocada pela cor do pixel SÓLIDO mais próximo (a do cabelo, não a do céu); (3) ilhas soltas pequenas saem.
Imprime `recorte_s=<segundos>` e `halo=<índice>` (mede quanto de claro sobrou na borda; o portão reprova acima de 0,12).
"""
import argparse
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import recorte_env  # noqa: E402

W, H, FPS = 1080, 1920, 30
WARM = 12


def sessao(onnx_path, threads):
    import onnxruntime as ort
    so = ort.SessionOptions()
    so.intra_op_num_threads = threads
    want = os.environ.get("RVM_PROVIDER", "auto").strip().lower()
    avail = ort.get_available_providers()
    if want in ("auto", "coreml") and "CoreMLExecutionProvider" in avail:
        try:
            s = ort.InferenceSession(onnx_path, so, providers=[("CoreMLExecutionProvider", {"MLComputeUnits": "ALL"}), "CPUExecutionProvider"])
            print(f"provider: {s.get_providers()[0]}", flush=True)
            return s
        except Exception as e:  # noqa: BLE001
            print(f"provider: CoreML falhou ({str(e)[:100]}); CPU", flush=True)
    print("provider: CPUExecutionProvider", flush=True)
    return ort.InferenceSession(onnx_path, so, providers=["CPUExecutionProvider"])


def refina(rgb, a, fgr, H=H):
    """Alfa com névoa derrubada e cor de borda trocada pela do sólido mais próximo. Devolve (rgb, alfa uint8, halo)."""
    from scipy import ndimage
    a = np.clip(a, 0, 1)
    small = a[::2, ::2] > 0.1                             # ilhas soltas
    lab, cnt = ndimage.label(small)
    if cnt > 1:
        areas = np.bincount(lab.ravel())[1:]
        drop = [i + 1 for i, ar in enumerate(areas) if ar < areas.max() * 0.015]
        if drop:
            m = ndimage.binary_dilation(np.isin(lab, drop), iterations=2)
            a = a.copy()
            a[np.repeat(np.repeat(m, 2, axis=0), 2, axis=1)[:H, :W]] = 0
    a = np.clip((a - 0.10) / 0.80, 0, 1)                  # derruba a névoa fraca e firma o miolo
    a = a * a * (3 - 2 * a) * 0.35 + a * 0.65             # curva suave (borda sem serrilhado)
    # buraco no meio da pessoa (lente de óculos, boca): o RVM deixa meio transparente; fecha o que está CERCADO por pessoa
    preenchido = ndimage.binary_fill_holes(ndimage.binary_closing(a > 0.5, iterations=3))
    a = np.where(preenchido, 1.0, a)
    solido = ndimage.binary_erosion(a > 0.97, iterations=2)
    borda = (a > 0.01) & ~solido
    if borda.any() and solido.any():
        ys, xs = np.where(borda)
        y0, y1, x0, x1 = max(0, ys.min() - 40), min(H, ys.max() + 40), max(0, xs.min() - 40), min(W, xs.max() + 40)
        sub = ~solido[y0:y1, x0:x1]
        _, idx = ndimage.distance_transform_edt(sub, return_indices=True)
        cor = rgb[y0:y1, x0:x1][idx[0], idx[1]]
        out = rgb.copy()
        bsub = borda[y0:y1, x0:x1]
        # franja de céu: pixel de borda muito mais CLARO que o sólido vizinho (cabelo escuro) é fundo que o RVM deixou passar
        lum_px = rgb[y0:y1, x0:x1].astype(np.float32).mean(-1)
        lum_sol = cor.astype(np.float32).mean(-1)
        mata = np.clip((75.0 - (lum_px - lum_sol)) / 45.0, 0.0, 1.0)
        px = rgb[y0:y1, x0:x1].astype(np.float32)
        azulado = (px[..., 2] - px[..., 0]) > 4.0                       # céu é azulado; cabelo e pele são avermelhados
        mata = np.where(azulado & ((lum_px - lum_sol) > 15.0), 0.0, mata)
        asub = a[y0:y1, x0:x1]
        asub[bsub] = (asub[bsub] * mata[bsub])
        asub[bsub] = np.clip((asub[bsub] - 0.30) / 0.60, 0.0, 1.0)        # borda: o que é meio-transparente em área clara é fundo
        a[y0:y1, x0:x1] = ndimage.gaussian_filter(asub, 0.8)
        blk = out[y0:y1, x0:x1]
        blk[bsub] = cor[bsub]
        # meio-termo: onde o RVM decontaminou a cor (fgr), mistura 50% com a do sólido (evita degrau de cor)
        f = (np.clip(fgr, 0, 1) * 255).astype(np.uint8)
        miolo = bsub & (a[y0:y1, x0:x1] > 0.5)
        blk[miolo] = ((blk[miolo].astype(np.uint16) + f[y0:y1, x0:x1][miolo].astype(np.uint16)) // 2).astype(np.uint8)
        rgb = out
    # halo: fração dos pixels de borda bem mais CLAROS que o sólido vizinho (o céu que vazou)
    b2 = (a > 0.05) & (a < 0.9)
    halo = 0.0
    if b2.any():
        lum = rgb.astype(np.float32).mean(-1)
        ref = ndimage.uniform_filter(np.where(solido, lum, np.nan_to_num(lum.mean())), 15)
        halo = float(np.mean((lum[b2] - ref[b2]) > 45))
    return rgb, (a * 255).astype(np.uint8), halo


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("projeto")
    ap.add_argument("--de", type=float, required=True)
    ap.add_argument("--ate", type=float, required=True)
    ap.add_argument("--saida")
    ap.add_argument("--ratio", type=float, default=0.375)
    ap.add_argument("--altura", type=int, default=1100, help="só as linhas de cima (0 a ALTURA) entram no recorte: o texto fica no alto; metade do custo")
    a = ap.parse_args()
    AL = a.altura // 2 * 2
    proj = Path(a.projeto).resolve()
    saida = Path(a.saida) if a.saida else proj / "recorte" / "pessoa.mov"
    saida.parent.mkdir(parents=True, exist_ok=True)
    model = recorte_env.modelo_rvm()
    if not os.path.isfile(model):
        sys.exit(f"✖ falta o modelo do recorte ({model}). Instale o recorte: recorte_env.py --baixar")
    t0 = time.time()
    sess = sessao(model, int(os.environ.get("RVM_THREADS", str(max(2, (os.cpu_count() or 4) - 2)))))
    ds = np.array([a.ratio], np.float32)
    dur = a.ate - a.de
    dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", f"{a.de:.3f}", "-t", f"{dur:.3f}", "-i", str(proj / "corte.mp4"),
                            "-vf", f"scale={W}:{H},fps={FPS},crop={W}:{AL}:0:0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{AL}", "-r", str(FPS),
                            "-i", "-", "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", "-vendor", "apl0",
                            "-qscale:v", "9", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(saida)],
                           stdin=subprocess.PIPE)

    def run(rgb, rec):
        x = rgb.astype(np.float32).transpose(2, 0, 1)[None] / 255.0
        fgr, pha, *rec = sess.run(None, {"src": x, "r1i": rec[0], "r2i": rec[1], "r3i": rec[2], "r4i": rec[3], "downsample_ratio": ds})
        return fgr, pha, rec

    n, rec, halos = 0, None, []
    size = W * AL * 3
    while True:
        buf = dec.stdout.read(size)
        if len(buf) < size:
            break
        rgb = np.frombuffer(buf, np.uint8).reshape(AL, W, 3)
        if rec is None:
            rec = [np.zeros((1, 1, 1, 1), np.float32)] * 4
            for _ in range(WARM):
                _, _, rec = run(rgb, rec)
        fgr, pha, rec = run(rgb, rec)
        col, alfa, halo = refina(rgb, pha[0, 0], fgr[0].transpose(1, 2, 0), AL)
        halos.append(halo)
        enc.stdin.write(np.dstack([col, alfa]).tobytes())
        n += 1
    enc.stdin.close()
    enc.wait()
    dec.wait()
    seg = time.time() - t0
    print(f"✓ recorte da janela {a.de:.2f}–{a.ate:.2f} s: {n} quadros em {seg:.0f}s ({seg / max(n, 1):.2f} s/quadro) → {saida}")
    print(f"· recorte_s={seg:.1f} halo={float(np.mean(halos)) if halos else 0:.3f}")


if __name__ == "__main__":
    main()
