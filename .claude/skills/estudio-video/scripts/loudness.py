"""Loudness (BS.1770): integrado com portões, de janela e pico real, em 48 kHz. Escrito para a skill (sem dependência).

  integrado(x)     LUFS integrado (blocos de 400 ms com 75% de sobreposição, portão absoluto -70 e relativo -10)
  janela_max(x, s) maior loudness numa janela de s segundos (sem portão)
  pico_real(x)     pico em dBTP (amostrado 4x)
x é um array (amostras, canais) em float, a 48 kHz.
"""
import numpy as np
from scipy.signal import lfilter, resample_poly

SR = 48000


def k_ponderado(x):
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
    return lfilter(b2, a2, lfilter(b1, a1, x, axis=0), axis=0)


def _blocos(x, dur, passo):
    k = k_ponderado(np.asarray(x, dtype=np.float64).reshape(len(x), -1))
    n, h = int(dur * SR), int(passo * SR)
    if len(k) < n:
        return np.array([(k ** 2).mean(axis=0).sum()]) if len(k) else np.array([0.0])
    e = np.concatenate([np.zeros((1, k.shape[1])), np.cumsum(k ** 2, axis=0)])
    idx = np.arange(0, len(k) - n + 1, h)
    return ((e[idx + n] - e[idx]) / n).sum(axis=1)


def _lufs(ms):
    return -0.691 + 10 * np.log10(np.maximum(ms, 1e-20))


def integrado(x):
    ms = _blocos(x, 0.4, 0.1)
    ms = ms[_lufs(ms) > -70]
    if not len(ms):
        return -70.0
    rel = _lufs(ms.mean()) - 10
    ms = ms[_lufs(ms) > rel]
    return float(_lufs(ms.mean())) if len(ms) else -70.0


def janela_max(x, janela):
    return float(_lufs(_blocos(x, janela, 0.05).max()))


def pico_real(x):
    return float(20 * np.log10(np.abs(resample_poly(np.asarray(x, dtype=np.float64), 4, 1, axis=0)).max() + 1e-20))
