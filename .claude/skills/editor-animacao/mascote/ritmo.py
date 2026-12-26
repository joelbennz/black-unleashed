#!/usr/bin/env python3
"""Aperta a narração: corta as pausas e os respiros pela onda do áudio (mesma regra do editor-cortes) e acerta todos
os tempos do plano para a narração nova. Rode depois do preparar.py e antes do render.
Uso: python3 ritmo.py <pasta-do-video> [pausa_que_fica=0.12] [limiar_dB=-38]
Guarda os originais em <pasta>/_antes-do-ritmo/ (narracao.wav e plano.js)."""
import array, json, pathlib, re, shutil, subprocess, sys, wave
P = pathlib.Path(sys.argv[1]); FICA = float(sys.argv[2]) if len(sys.argv) > 2 else .12; LIM = sys.argv[3] if len(sys.argv) > 3 else "-38"
bk = P / "_antes-do-ritmo"; bk.mkdir(exist_ok=True)
for f in ("narracao.wav", "plano.js"):
    if not (bk / f).exists(): shutil.copy(P / f, bk / f)
t = (bk / "plano.js").read_text(encoding="utf-8"); pl = json.loads(t[t.index("{"):t.rindex("}") + 1]); dur = pl["dur"]
log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(bk / "narracao.wav"), "-af", f"silencedetect=n={LIM}dB:d=0.1", "-f", "null", "-"], capture_output=True, text=True).stderr
ini = [float(x) for x in re.findall(r"silence_start: (-?[0-9.]+)", log)]; fim = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", log)]
if len(fim) < len(ini): fim.append(dur)
cortes = []                                                      # trechos jogados fora (a, b)
for a, b in zip(ini, fim):
    a = max(0, a); fica = .06 if a <= .01 else (.3 if b >= dur - .02 else FICA)
    if b - a > fica + .04:
        if a <= .01: cortes.append((a, b - fica))               # começo: fica só a folga antes da primeira palavra
        elif b >= dur - .02: cortes.append((a + fica, b))        # fim: fica a cauda
        else: cortes.append((a + fica * .5, b - fica * .5))      # meio: metade da folga de cada lado
def novo(x):
    fora = 0.0
    for a, b in cortes:
        if x >= b: fora += b - a
        elif x > a: fora += x - a
    return round(x - fora, 3)
TEMPOS = {"t", "ate", "check", "acende", "play", "clique", "espera", "pulso", "de", "abre", "ini", "fim"}
def anda(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in TEMPOS and isinstance(v, (int, float)): o[k] = novo(v)
            elif k in ("linhas", "trotulos") and isinstance(v, list): o[k] = [novo(x) for x in v]
            else: anda(v)
    elif isinstance(o, list):
        for v in o: anda(v)
anda(pl["cenas"]); anda(pl["palavras"]); pl["dur"] = novo(dur)
(P / "plano.js").write_text("const PLANO = " + json.dumps(pl, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
with wave.open(str(bk / "narracao.wav")) as w: sr, ch, n = w.getframerate(), w.getnchannels(), w.getnframes(); s = array.array("h", w.readframes(n))
assert ch == 1 and s.itemsize == 2, "a narração precisa ser mono 16 bits (é como o preparar.py grava)"
sai = array.array("h"); pos = 0; F = int(.004 * sr)
def junta(tr):
    for i in range(min(F, len(tr))): tr[i] = int(tr[i] * i / F); tr[-1 - i] = int(tr[-1 - i] * i / F)   # 4 ms de rampa em cada emenda
    sai.extend(tr)
for a, b in cortes:
    junta(s[pos:int(a * sr)]); pos = int(b * sr)
junta(s[pos:])
with wave.open(str(P / "narracao.wav"), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(sai.tobytes())
print(f"ok: {len(cortes)} cortes, {dur:.1f} s -> {pl['dur']:.1f} s (saíram {dur - pl['dur']:.1f} s de pausa); áudio novo {len(sai) / sr:.2f} s")
