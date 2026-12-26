#!/usr/bin/env python3
"""Recorta o fundo das poses no próprio computador, sem serviço pago. Vale para pose gerada em fundo liso de uma cor só
(o molde do criar-mascote.md pede verde-menta) e com a borda branca de adesivo em volta do boneco.
Lê a cor do canto, e apaga só o fundo que está ligado à beirada da imagem: o que tem cor parecida DENTRO do boneco
(um tênis claro, um metal) fica. A sombra do adesivo, que é o fundo mais escuro, sai junto.
Uso: python3 recortar.py <pasta-das-imagens-geradas> <pasta-de-saida> [parecido=0.985]
Depois rode o borda.py: ele come a beirada, que é onde sobra um resto da cor do fundo."""
import math, pathlib, subprocess, sys
E, S = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); LIM = float(sys.argv[3]) if len(sys.argv) > 3 else .985; S.mkdir(parents=True, exist_ok=True)
H = 1200; n = 0
for f in sorted(p for p in E.iterdir() if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp")):
    dim = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(f)], capture_output=True, text=True, check=True).stdout.strip().split(",")
    W = int(round(int(dim[0]) * H / int(dim[1]) / 2)) * 2
    px = bytearray(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-vf", f"scale={W}:{H}", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout)
    cr, cg, cb = px[3 * (10 * W + 10):3 * (10 * W + 10) + 3]; cn = math.sqrt(cr * cr + cg * cg + cb * cb) or 1
    def fundo(i):                                              # mesma "direção" de cor do fundo, em qualquer brilho (pega a sombra)
        r, g, b = px[3 * i], px[3 * i + 1], px[3 * i + 2]; m = math.sqrt(r * r + g * g + b * b)
        return m > 40 and (r * cr + g * cg + b * cb) / (m * cn) >= LIM
    visto = bytearray(W * H); pilha = [i for i in list(range(W)) + list(range(W * (H - 1), W * H)) + list(range(0, W * H, W)) + list(range(W - 1, W * H, W))]
    while pilha:
        i = pilha.pop()
        if visto[i] or not fundo(i): continue
        visto[i] = 1; x = i % W
        if x: pilha.append(i - 1)
        if x < W - 1: pilha.append(i + 1)
        if i >= W: pilha.append(i - W)
        if i < W * (H - 1): pilha.append(i + W)
    for i in range(W * H):                                     # ilhas de fundo presas dentro do boneco (entre o braço e o corpo): só a cor exata do fundo
        if not visto[i]:
            r, g, b = px[3 * i], px[3 * i + 1], px[3 * i + 2]; m = math.sqrt(r * r + g * g + b * b)
            if abs(m - cn) < .08 * cn and (r * cr + g * cg + b * cb) / (m * cn) >= .997: visto[i] = 2
    rgba = bytearray(W * H * 4)
    rgba[0::4] = px[0::3]; rgba[1::4] = px[1::3]; rgba[2::4] = px[2::3]; rgba[3::4] = bytes(0 if v else 255 for v in visto)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-i", "-", str(S / (f.stem + ".png"))], input=bytes(rgba), check=True)
    n += 1; print("ok", f.name, f"fundo #{cr:02x}{cg:02x}{cb:02x}", f"{100 * sum(1 for v in visto if v) / (W * H):.0f}% de fundo, {sum(1 for v in visto if v == 2)} px em ilhas")
print(n, "poses recortadas em", S)
