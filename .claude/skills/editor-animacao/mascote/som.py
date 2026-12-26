#!/usr/bin/env python3
"""Efeitos sonoros do formato "animado com mascote", gerados por conta (sem banco de sons, sem biblioteca extra).
Uso: python3 som.py <pasta-do-video> <video-de-entrada.mp4> <video-de-saida.mp4> [volume=1.0] [trilha.wav] [nivel_da_trilha_dB=-32]
Lê <pasta>/plano.js e põe: um sopro em cada troca de cena, um "pop" em cada objeto que entra, um toque curto em cada
troca de pose dentro da cena e um sininho em cada "check". Grava <pasta>/efeitos.wav e mistura com a narração.
Com trilha: ela entra por baixo no nível médio pedido (a fala fica uns 15 dB acima), com subida de 0,3 s e descida de 1 s."""
import json, math, pathlib, random, re, struct, subprocess, sys, wave
P = pathlib.Path(sys.argv[1]); ent, sai = sys.argv[2], sys.argv[3]; vol = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
trilha = sys.argv[5] if len(sys.argv) > 5 else None; nivel = float(sys.argv[6]) if len(sys.argv) > 6 else -32.0
t = (P / "plano.js").read_text(encoding="utf-8"); pl = json.loads(t[t.index("{"):t.rindex("}") + 1])
SR = 48000; N = int(pl["dur"] * SR) + SR; buf = [0.0] * N; rnd = random.Random(7)
def poe(t0, amostras):
    i0 = int(t0 * SR)
    for i, v in enumerate(amostras):
        if 0 <= i0 + i < N: buf[i0 + i] += v
def pop(g=.22): return [g * math.sin(2 * math.pi * (360 + 2400 * (i / SR)) * (i / SR)) * math.exp(-30 * i / SR) for i in range(int(.12 * SR))]
def toque(g=.10): return [g * math.sin(2 * math.pi * 1500 * i / SR) * math.exp(-70 * i / SR) for i in range(int(.05 * SR))]
def sino(g=.13): return [g * (math.sin(2 * math.pi * 1320 * i / SR) + .5 * math.sin(2 * math.pi * 1980 * i / SR)) * math.exp(-10 * i / SR) for i in range(int(.32 * SR))]
def sopro(g=.30):
    n = int(.24 * SR); s, y1, y2 = [], 0.0, 0.0
    for i in range(n):
        x = rnd.uniform(-1, 1); k = .08 + .35 * (i / n)            # filtro que vai abrindo: o sopro "sobe"
        y1 += k * (x - y1); y2 += .5 * (y1 - y2)
        env = math.sin(math.pi * i / n) ** 2
        s.append(g * (y1 - .6 * y2) * env)
    return s
ev = []
for i, c in enumerate(pl["cenas"]):
    if i: ev.append((c["ini"], "sopro"))
    for p in c["poses"][1:]: ev.append((p["t"], "toque"))
    for o in c.get("objetos", []):
        ev.append((o["t"], "pop"))
        for k in ("check", "acende", "clique", "play"):
            if o.get(k) is not None: ev.append((o[k], "sino" if k == "check" else "toque"))
ev.sort(); ult = {}; usados = []
for tt, k in ev:
    if tt - ult.get(k, -9) < .14: continue                           # não empilha o mesmo som
    ult[k] = tt; usados.append(k); poe(tt, {"pop": pop, "toque": toque, "sino": sino, "sopro": sopro}[k]())
with wave.open(str(P / "efeitos.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, v * vol)) * 32767)) for v in buf))
cmd = ["ffmpeg", "-v", "error", "-y", "-i", ent, "-i", str(P / "efeitos.wav")]; fc = "[0:a][1:a]amix=inputs=2:duration=first:normalize=0[a]"
if trilha:
    m = re.search(r"mean_volume: (-?[0-9.]+)", subprocess.run(["ffmpeg", "-hide_banner", "-t", str(pl["dur"]), "-i", trilha, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr)
    g = nivel - float(m.group(1)); d = pl["dur"]
    cmd += ["-i", trilha]; fc = f"[2:a]atrim=0:{d},volume={g:.1f}dB,afade=t=in:d=0.3,afade=t=out:st={d - 1:.2f}:d=1[m];[0:a][1:a][m]amix=inputs=3:duration=first:normalize=0[a]"
subprocess.run(cmd + ["-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sai], check=True)
print("ok", sai, {k: usados.count(k) for k in set(usados)})
