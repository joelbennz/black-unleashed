#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Trilha e efeitos compostos por codigo, so com numpy: nenhum som de terceiro, nenhum servico pago.
Normalmente quem chama e o film.py. Sozinho: score.py filme.json pasta_de_saida -> music.wav, fx.wav e medidas."""
import json, os, re, sys, wave
import numpy as np
SR = 48000; TAU = 2 * np.pi
# quanto toca em cada clima: base, piano, cordas curtas, metais, tambores
PARTS = {'silence': (0, 0, 0, 0, 0), 'calm': (.50, .55, 0, 0, 0), 'warm': (.65, .75, .25, .1, .25), 'drive': (.75, .55, .80, .35, .60), 'full': (.95, .60, .95, .75, .80), 'wide': (1., .30, 0, .70, 0)}
# acordes em semitons a partir do tom: (baixo, notas)
MOODS = {'cinema': [(0, (7, 12, 15, 19, 26)), (-4, (8, 12, 15, 19, 24)), (3, (7, 10, 15, 17, 22)), (-2, (5, 10, 14, 17, 24))],
         'bright': [(0, (7, 12, 16, 19, 26)), (-5, (7, 11, 14, 19, 23)), (-3, (7, 12, 16, 21, 24)), (5, (9, 12, 17, 21, 24))],
         'tense': [(0, (7, 12, 15, 19, 24)), (0, (8, 12, 15, 20, 24)), (-2, (5, 10, 14, 17, 22)), (-5, (7, 11, 14, 19, 23))]}
KEYS = {n: i for i, n in enumerate(('C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'))}
FX = ('drop', 'water', 'metal', 'stone', 'tick', 'click', 'whoosh', 'rise', 'boom', 'chime', 'sparkle', 'fire', 'wind', 'sea', 'keys', 'clock')

def when(x, marks, _n=0):
    """'ouro+0.4', 'fim-1' ou numero -> segundos."""
    if isinstance(x, (int, float)): return float(x)
    m = re.fullmatch(r'\s*([^\W\d]\w*)?\s*([+-]?\s*\d*\.?\d+)?\s*', x if not re.fullmatch(r'[\d.]+s', x.strip()) else x.strip()[:-1])
    if not m or not (m[1] or m[2]): raise SystemExit(f'Tempo que nao entendi: {x!r}. Use um numero, uma marca, ou marca+0.5.')
    if m[1] and m[1] not in marks: raise SystemExit(f'A marca {m[1]!r} nao existe em "marks". Existem: {", ".join(marks)}')
    base = marks.get(m[1]) if m[1] else 0.
    if isinstance(base, str):   # marca definida por outra marca
        if _n > 20: raise SystemExit(f'As marcas se definem em circulo: {m[1]}')
        base = when(base, marks, _n + 1)
    return float(base) + (float(m[2].replace(' ', '')) if m[2] else 0.)

def filt(x, lo=None, hi=None, o=2):
    n = x.shape[-1]; p = n + 4096; f = np.maximum(np.fft.rfftfreq(p, 1 / SR), 1e-3); g = np.ones_like(f)
    if lo: g = g / np.sqrt(1 + (lo / f) ** (2 * o))
    if hi: g = g / np.sqrt(1 + (f / hi) ** (2 * o))
    return np.fft.irfft(np.fft.rfft(x, p, axis=-1) * g, p, axis=-1)[..., :n]

def fade_out(v, end):
    """Segundos de saida suave no fim. Sem pedido, curta em video curto: o botao final nao fica mudo."""
    return max(.05, min(1.4, end / 8) if v is None else min(float(v), end))

class Score:
    def __init__(s, spec, marks, end):
        s.p, s.k, s.end = spec, marks, end; s.n = int(end * SR); s.out = fade_out(spec.get('end_fade'), end); s.rng = np.random.default_rng(int(spec.get('seed', 4))); s.memo = {}
        s.bt = 60 / float(spec.get('bpm', 96)); t = str(spec.get('key', 'D')).upper()
        if t not in KEYS: raise SystemExit(f'Tom desconhecido: {t}. Use {", ".join(KEYS)}.')
        s.root = 36 + KEYS[t]; mood = spec.get('mood', 'cinema')
        if mood not in MOODS: raise SystemExit(f'Clima de harmonia desconhecido: {mood}. Use {", ".join(MOODS)}.')
        s.ch = MOODS[mood]; parts = spec.get('parts') or [[0, 'warm']]
        for _, c in parts:
            if c not in PARTS: raise SystemExit(f'Trecho de trilha desconhecido: {c}. Use {", ".join(PARTS)}.')
        s.parts = sorted((when(a, marks), PARTS[c]) for a, c in parts)
        r = s.rng.normal(0, 1, (2, 3 * SR)); t = np.arange(3 * SR) / SR; r = filt(r * np.exp(-t * 2.4), 140, 4600); r[:, :int(.012 * SR)] *= .1; s.ir = r / np.sqrt((r ** 2).sum(1, keepdims=True))
    def new(s): return np.zeros((2, s.n))
    def put(s, b, x, t, g=1., pan=0.):
        i = int(t * SR); x = np.broadcast_to(np.atleast_2d(x), (2, np.shape(x)[-1])); j = max(0, -i); m = min(x.shape[1], s.n - i)
        if m <= j: return
        a = (pan + 1) * np.pi / 4; b[0, i + j:i + m] += x[0, j:m] * g * np.cos(a) * 1.414; b[1, i + j:i + m] += x[1, j:m] * g * np.sin(a) * 1.414
    def room(s, b, w):
        p = s.n + s.ir.shape[1]; return b + w * np.fft.irfft(np.fft.rfft(b, p, axis=1) * np.fft.rfft(s.ir, p, axis=1), p, axis=1)[:, :s.n]
    def level(s, t):
        v = PARTS['silence']
        for a, f in s.parts:
            if t + .03 >= a: v = f
        return v
    @staticmethod
    def env(n, a, r):
        e = np.ones(n); na, nr = max(1, min(n, int(a * SR))), max(1, min(n, int(r * SR))); e[:na] = np.sin(np.linspace(0, np.pi / 2, na)) ** 2; e[-nr:] *= np.cos(np.linspace(0, np.pi / 2, nr)) ** 2; return e
    @staticmethod
    def hz(m): return 440 * 2 ** ((m - 69) / 12)
    def noise(s, d, lo, hi, two=False): return filt(s.rng.normal(0, 1, (2, int(d * SR)) if two else int(d * SR)), lo, hi)
    # ---- instrumentos
    def piano(s, m, v):
        k = ('p', m, round(v, 1))
        if k not in s.memo:
            n = int(2.9 * SR); t = np.arange(n) / SR; f = s.hz(m); x = np.zeros(n)
            for q in range(1, 13):
                fq = f * q * np.sqrt(1 + 3.5e-4 * q * q)
                if fq > 9000: break
                for d in (-.0006, .0007): x += v ** (q * .1) / q * np.sin(TAU * fq * (1 + d) * t + s.rng.random() * 6) * (.72 * np.exp(-t * (1.5 + .5 * q + f / 700)) + .28 * np.exp(-t * (.45 + .16 * q)))
            s.memo[k] = (x + s.noise(2.9, 300, 2400) * np.exp(-t * 90) * .2 * v) * s.env(n, .004, .35) * v * .3
        return s.memo[k]
    def strings(s, m, d, bright, a, r, players=5):
        k = ('s', m, round(d, 2), round(bright, 1), a, players)
        if k not in s.memo:
            n = int(d * SR); t = np.arange(n) / SR; out = np.zeros((2, n)); f = s.hz(m)
            for _ in range(players):
                fv = f * 2 ** (s.rng.normal(0, 5) / 1200); vib = .0028 * np.sin(TAU * s.rng.uniform(4.6, 5.8) * t + s.rng.random() * 6) * np.minimum(1, t / 1.2); ph = TAU * np.cumsum(fv * (1 + vib)) / SR + s.rng.random() * 6
                x = sum(np.sin(q * ph) / q * np.exp(-(f * q / (1500 + 2600 * bright)) ** 1.1) for q in range(1, 15) if f * q < 6500); p = (s.rng.uniform(-.8, .8) + 1) * np.pi / 4; out += np.stack([x * np.cos(p), x * np.sin(p)])
            s.memo[k] = out * s.env(n, a, r) / players
        return s.memo[k]
    def drum(s, hi=120, lo=44, d=1.1, v=1.):
        n = int(d * SR); t = np.arange(n) / SR; ph = TAU * np.cumsum(lo + (hi - lo) * np.exp(-t * 26)) / SR; return np.tanh(1.5 * (np.sin(ph) * np.exp(-t * 4.2) + .35 * np.sin(2 * ph) * np.exp(-t * 7) + s.noise(d, 160, 1100) * np.exp(-t * 38) * .5)) * v * .8 * s.env(n, .001, .05)
    def bell(s, m, d=3.5, v=.5):
        n = int(d * SR); t = np.arange(n) / SR; f = s.hz(m); return sum(a * np.sin(TAU * f * r * t + p) * np.exp(-t * q) for r, a, q, p in ((1, 1, 1.3, 0), (2.76, .5, 2.4, 1), (5.4, .25, 4.2, 2), (8.9, .1, 7, 3))) * v * .28 * s.env(n, .002, .05)
    def air(s, d, f0, f1, shape):   # ruido cujo filtro anda
        n = int(d * SR); u = np.linspace(0, 1, n); x = np.zeros((2, n)); r = s.rng.normal(0, 1, (2, n))
        for b in range(9): c = f0 * (f1 / f0) ** (b / 8); x += filt(r, c * .8, c * 1.25) * np.exp(-((u * 8 - b) / 1.1) ** 2)
        return x * (u ** 2.2 * np.minimum(1, (1 - u) / .03) if shape == 'rise' else np.sin(np.pi * u) ** 2)
    def gaps(s):
        g = s.p.get('gaps', []); return [g] if g and not isinstance(g[0], list) else g
    # ---- a musica
    def music(s):
        bt, bar = s.bt, 4 * s.bt; land = when(s.p.get('land', 0), s.k); k0 = int(np.ceil(land / bar)); t0 = land - k0 * bar   # a batida 1 cai na marca "land"
        pad, pia, sho, tam, low = (s.new() for _ in range(5)); b = 0
        while t0 + b * bar < s.end:
            t = t0 + b * bar; base, notes = s.ch[(b - k0) % len(s.ch)]; notes = [s.root + 12 + q for q in notes]; r = s.root + base; f = s.level(max(0, t)); d = bar + 1.1
            if f[0]:
                for m in notes[:4]: s.put(pad, s.strings(m, d, f[0] * .8, .75, 1.1), t - .1, .135 * f[0] ** 1.5)
                s.put(pad, s.strings(r + 12, d, .5, .5, 1.1), t - .1, .17 * f[0] ** 1.5); n = int(d * SR); tt = np.arange(n) / SR; h = s.hz(r); s.put(low, (np.sin(TAU * h * tt) + .55 * np.sin(2 * TAU * h * tt) + .22 * np.sin(3 * TAU * h * tt)) * s.env(n, .06, 1.), t, .13 * f[0] ** 1.4)
            for q in range(8):
                u = t + q * bt / 2; g = s.level(u)[1]; i = (0, 2, 1, 3, 2, 4, 3, 1)[q]
                if u >= 0 and g and (g > .6 or q % 2 == 0): s.put(pia, s.piano(notes[i], .55 if q == 0 else .4), u + s.rng.normal(0, .006), .8 * g, (i - 2) * .22)
            for q in range(16):
                u = t + q * bt / 4; g = s.level(u)
                if u < 0: continue
                if g[2]: a = (1., .45, .62, .45)[q % 4]; s.put(sho, s.strings(notes[(0, 2, 1, 2, 3, 2, 1, 2)[q % 8]], .24, .9, .012, .16, 3), u, .6 * g[2] * a, -.35 if q % 2 else .35)
                if g[3] and q % 4 == 0: s.put(sho, s.strings(notes[(q // 4) % 3] - 12, .5, 1.6, .03, .3, 4), u, .26 * g[3])
                if g[4]:
                    if q in (0, 6, 10): s.put(tam, s.drum(v=.9 if q == 0 else .5), u, .6 * g[4], (0, .2, -.2)[(0, 6, 10).index(q)])
                    x = s.noise(.07, 5200, 11000); s.put(tam, x * np.exp(-np.arange(len(x)) / SR * 60), u, .06 * g[4] * (1 if q % 4 == 2 else .5), .4 if q % 2 else -.4)
            b += 1
        for h in s.p.get('hits', []):
            h, v = h if isinstance(h, list) else (h, .8); t = when(h, s.k); s.put(tam, s.drum(95, 38, 2.2), t, .85 * v); s.put(pia, sum(s.bell(s.root + 12 + q, 3.8) for q in s.ch[0][1][1:4]), t, .13 * v)
        m = s.room(pad, .38) + s.room(pia, .34) + s.room(sho, .28) + s.room(tam, .22) + low; t = np.arange(s.n) / SR
        for a, d in s.gaps():   # silencio curto antes de uma cena grande
            a = when(a, s.k); m *= 1 - .95 * np.clip(np.minimum((t - a) / .05, (a + d - t) / .02), 0, 1)
        m = filt(m * np.minimum(1, t / .6) * np.clip((s.end - t) / s.out, 0, 1), 34)
        f = np.fft.rfftfreq(s.n, 1 / SR); f[0] = 1; eq = -4.5 * np.exp(-(np.log2(f / 210) / .9) ** 2) + 4.5 / (1 + (1700 / f) ** 2) + 4.5 / (1 + (5200 / f) ** 2); m = np.fft.irfft(np.fft.rfft(m, axis=1) * 10 ** (eq / 20), s.n, axis=1)
        e = np.sqrt(np.maximum(filt((m ** 2).mean(0), hi=1.5), 1e-9)); ref = max(np.percentile(e, 88), 1e-4); m = np.tanh(m * np.minimum(1, (ref / e) ** .22) / ref * .2); return m * .8 / max(np.abs(m).max(), 1e-6)
    # ---- efeitos: ["nome", quando, volume 0-1, duracao]
    def effects(s):
        wet, dry = s.new(), s.new(); R = s.rng
        def exp(d, k): return np.exp(-np.arange(int(d * SR)) / SR * k)
        def drop(v, f): t = np.arange(int(.42 * SR)) / SR; return np.sin(TAU * (f * t + 1500 * t * t)) * np.exp(-14 * t) * v * np.minimum(1, t / .001)
        def tick(f=3100): t = np.arange(int(.06 * SR)) / SR; return np.sin(TAU * f * t) * np.exp(-t * 190) + .7 * np.sin(TAU * f * 1.71 * t) * np.exp(-t * 260) + s.noise(.06, 2500, 9000) * np.exp(-t * 420) * .8
        for e in s.p.get('fx', []):
            nm, t = e[0], when(e[1], s.k); v = float(e[2]) if len(e) > 2 else .5; d = float(e[3]) if len(e) > 3 else 1.
            if nm not in FX: raise SystemExit(f'Efeito desconhecido: {nm}. Use {", ".join(FX)}.')
            if nm == 'drop': s.put(wet, drop(v, 420), t); s.put(wet, drop(v * .4, 620), t + .19)
            elif nm == 'water':
                s.put(wet, s.air(d + .4, 900, 380, 'pass'), t - .2, .35 * v)
                for _ in range(int(9 * d)): s.put(wet, drop(.2 * v * R.random(), 700 + 900 * R.random()), t + d * R.random(), 1, R.uniform(-.7, .7))
            elif nm == 'metal': u = np.arange(int(.7 * SR)) / SR; s.put(wet, sum(a * np.sin(TAU * f * u) * np.exp(-u * q) for f, a, q in ((1240, 1, 9), (2710, .7, 12), (4380, .5, 16), (6620, .3, 24))) * .3, t, v)
            elif nm == 'stone': s.put(dry, s.drum(300, 90, .4), t, .7 * v); s.put(wet, s.noise(.3, 400, 1600) * exp(.3, 16), t, .3 * v)
            elif nm in ('tick', 'click'): s.put(dry, tick(), t, v); (s.put(dry, s.drum(210, 80, .25), t, .5 * v) if nm == 'click' else None)
            elif nm == 'whoosh': s.put(wet, s.air(d, 350, 2600, 'pass'), t - d / 2, .3 * v)   # o centro cai na marca
            elif nm == 'rise': s.put(wet, s.air(d, 280, 7000, 'rise'), t - d, .35 * v)          # termina na marca
            elif nm == 'boom': s.put(wet, s.drum(95, 34, 2.4), t, v)
            elif nm == 'chime': s.put(wet, sum(s.bell(s.root + 36 + q % 12, 2.5) for q in s.ch[0][1][:3]), t, .5 * v)
            elif nm == 'sparkle':
                for _ in range(int(45 * d)): s.put(wet, s.bell(s.root + 48 + int(R.choice([q % 12 for q in s.ch[0][1]])), .9, .1), t + d * R.random() ** .6, v, R.uniform(-.95, .95))
            elif nm == 'fire':
                for _ in range(int(35 * d)): L = R.uniform(.004, .02); x = s.noise(L, 900, 6000); s.put(dry, x * np.exp(-np.linspace(0, 6, len(x))), t + d * R.random(), v * R.uniform(.1, .5), R.uniform(-.4, .4))
            elif nm in ('wind', 'sea'): x = s.noise(d, *((380, 760) if nm == 'wind' else (120, 900)), True); n = x.shape[1]; s.put(wet, x * (.55 + .45 * np.sin(np.linspace(0, 3 * d, n))) * s.env(n, min(.4, d / 3), min(.5, d / 3)), t, .35 * v)
            elif nm == 'keys':
                u = t
                while u < t + d: x = s.noise(.03, 1400, 5200); s.put(dry, x * np.exp(-np.arange(len(x)) / SR * 190), u, v * R.uniform(.35, .7), R.uniform(-.2, .2)); u += R.uniform(.045, .095)
            elif nm == 'clock':   # acelera ate o fim
                u = t; i = 0
                while u < t + d: s.put(dry, tick(3900 if i % 2 else 3100), u, .5 * v, .25); u += .275 * (1 - .62 * ((u - t) / d) ** 1.4); i += 1
        x = s.room(wet, .35) + s.room(dry, .1); p = np.abs(x).max(); return x * min(1, .7 / p) if p else x

def save(path, x):
    with wave.open(path, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x.T, -1, 1) * 32767).astype('<i2').tobytes())

def measure(name, x):
    X = np.abs(np.fft.rfft(x.mean(0))) ** 2; f = np.fft.rfftfreq(x.shape[1], 1 / SR); tot = X.sum() + 1e-12; return f'{name}: pico {np.abs(x).max():.2f} · ' + ' · '.join(f'{n} {100 * X[(f >= a) & (f < b)].sum() / tot:.0f}%' for n, a, b in (('grave', 0, 150), ('medio-grave', 150, 500), ('medio', 500, 2500), ('agudo', 2500, 24000)))

def build(spec, marks, end, out):
    os.makedirs(out, exist_ok=True); s = Score(spec, marks, end); m = s.music() if spec.get('music', True) else s.new(); f = s.effects(); save(os.path.join(out, 'music.wav'), m); save(os.path.join(out, 'fx.wav'), f); return [measure('trilha', m), measure('efeitos', f)]

if __name__ == '__main__':
    if len(sys.argv) != 3: raise SystemExit(__doc__)
    j = json.load(open(sys.argv[1], encoding='utf-8')); mk = j.get('marks', {}); print('\n'.join(build(j.get('score', {}), mk, when(j['end'], mk), sys.argv[2])))
