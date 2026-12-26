"""Formato 100% animado · passo 1: prepara o projeto a partir do áudio (pipeline do Motion Studio).

Uso: python preparar.py <audio> <projeto> [--marca <marca.json>] [--idioma pt] [--sem-transcrever] [--sem-apertar]
     (--sem-apertar: para narração gerada pelo voz.py, que já vem com as pausas planejadas)
     (--marca: o marca.json do cliente; sem a opção, usa <projeto>/marca.json. Cores e fontes do sistema.js e da cena.html
      saem dele. Sem marca.json o preparo para; --paleta-de-fabrica só quando o usuário pedir o visual de fábrica)

Faz, nesta ordem (o mesmo processo do vídeo aprovado "HyperFrames · animado"):
  1. audio/raw.wav       voz crua, mono, 48 kHz
  2. audio/words_raw.json palavras com tempo (transcrição Groq ou OpenAI, a mesma do formato falado)
  3. audio/voz.wav       voz apertada: pausa de 0,24 s ou mais vira 0,16 s (silêncio = 38 dB abaixo do pico)
     audio/words.json    palavras no tempo da voz apertada (é daqui que saem os tempos do telas.js)
  4. audio/env.js        envelope da voz por quadro (30 fps): RMS dividido pelo percentil 98, até 1
  5. kit do Motion Studio (motion.js, render.mjs, fonts.mjs, sound.py), sistema.js, final.js, cena.html e fontes
Depois disso, escreva <projeto>/telas.js (veja animado/exemplos/hyperframes/telas.js e o SKILL.md) e rode o finalizar.py.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile

AQUI = Path(__file__).resolve().parent
SKILL = AQUI.parent
sys.path.insert(0, str(SKILL / "scripts"))
sys.path.insert(0, str(AQUI))
from comum import AMBIENTE, roda  # noqa: E402

MIN_PAUSA, MANTER = 0.24, 0.08           # pausa >= 0,24 s vira 0,16 s (0,08 s de cada lado)


def apertar(x, sr):
    """Aperta as pausas longas e devolve (voz, trechos mantidos)."""
    win = int(sr * 0.01)
    n = len(x) // win
    db = 20 * np.log10(np.sqrt((x[:n * win].reshape(n, win) ** 2).mean(1) + 1e-12))
    silencio = db < db.max() - 38
    runs, i = [], 0
    while i < n:
        if silencio[i]:
            j = i
            while j < n and silencio[j]:
                j += 1
            runs.append((i * 0.01, j * 0.01)); i = j
        else:
            i += 1
    primeiro = next(b for a, b in runs if a == 0) if runs and runs[0][0] == 0 else 0
    ultimo = runs[-1][0] if runs and runs[-1][1] >= n * 0.01 - 0.01 else n * 0.01
    manter, cur = [], max(0, primeiro - 0.12)
    for a, b in runs:
        if a <= primeiro or a >= ultimo:
            continue
        if b - a >= MIN_PAUSA:
            manter.append((cur, a + MANTER)); cur = b - MANTER
    manter.append((cur, min(n * 0.01, ultimo + 0.35)))
    fade, partes = int(sr * 0.008), []
    for a, b in manter:
        seg = x[int(a * sr):int(b * sr)].copy()
        seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
        partes.append(seg)
    return np.concatenate(partes), manter


def mapa(t, manter):
    acc = 0.0
    for a, b in manter:
        if t < a:
            return acc
        if t <= b:
            return acc + t - a
        acc += b - a
    return acc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("audio")
    ap.add_argument("projeto")
    ap.add_argument("--idioma", default="pt")
    ap.add_argument("--sem-transcrever", action="store_true", help="usa audio/words_raw.json que já existe")
    ap.add_argument("--sem-apertar", action="store_true", help="mantém as pausas (narração gerada por texto)")
    ap.add_argument("--marca", help="marca.json do cliente (padrão: <projeto>/marca.json)")
    ap.add_argument("--paleta-de-fabrica", action="store_true", help="só a pedido do usuário: segue com as cores e fontes de fábrica")
    a = ap.parse_args()
    proj = Path(a.projeto).resolve()
    marca = Path(a.marca).expanduser().resolve() if a.marca else proj / "marca.json"
    if not a.paleta_de_fabrica and not marca.is_file():
        sys.exit(f"✖ sem a marca do cliente: não achei {marca}. O vídeo animado sai com as cores e as fontes do marca.json "
                 "(o mesmo dos efeitos: efeitos/marca.schema.json, exemplo em efeitos/exemplos/). Crie o arquivo a partir do "
                 "Brand-Book do cliente e rode de novo, ou passe --marca <arquivo>. Só se o usuário pedir o visual de fábrica: "
                 "--paleta-de-fabrica.")
    au = proj / "audio"
    au.mkdir(parents=True, exist_ok=True)
    (proj / "assets").mkdir(exist_ok=True)
    (proj / "saida").mkdir(exist_ok=True)

    roda(["ffmpeg", "-y", "-v", "error", "-i", a.audio, "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", str(au / "raw.wav")])
    if not a.sem_transcrever:
        roda([sys.executable, str(SKILL / "scripts" / "transcrever.py"), str(au / "raw.wav"), str(au), "--idioma", a.idioma])
        tr = json.loads((au / "transcricao.json").read_text(encoding="utf-8"))
        (au / "words_raw.json").write_text(json.dumps({"words": [{"text": p["w"], "start": p["ini"], "end": p["fim"]} for p in tr["palavras"]],
                                                       "provedor": tr["provedor"]}, ensure_ascii=False, indent=0), encoding="utf-8")

    sr, x = wavfile.read(au / "raw.wav")
    x = x.astype(np.float32) / 32768.0
    y, manter = (x, [(0.0, round(len(x) / sr, 3))]) if a.sem_apertar else apertar(x, sr)
    wavfile.write(au / "voz.wav", sr, (y * 32767).astype(np.int16))
    W = json.loads((au / "words_raw.json").read_text(encoding="utf-8"))["words"]
    words = [{"w": w["text"], "s": round(mapa(w["start"], manter), 3), "e": round(mapa(w["end"], manter), 3)} for w in W]
    dur = round(len(y) / sr, 3)
    (au / "words.json").write_text(json.dumps({"dur": dur, "keep": manter, "words": words}, ensure_ascii=False, indent=0), encoding="utf-8")

    n = int(sr / 30); k = len(y) // n
    rms = np.sqrt((y[:k * n].reshape(k, n) ** 2).mean(1))
    env = np.clip(rms / (np.percentile(rms, 98) + 1e-9), 0, 1)
    (au / "env.js").write_text("const ENV=[" + ", ".join(f"{v:.3f}".rstrip("0").rstrip(".") if v else "0" for v in env) + "];\n", encoding="utf-8")

    kit = SKILL / "motion-studio" / "kit"
    for f in ("motion.js", "render.mjs", "fonts.mjs", "sound.py"):
        shutil.copy(kit / f, proj / f)
    for f in ("sistema.js", "final.js", "cena.html"):
        shutil.copy(AQUI / f, proj / f)
    specs, pasta_fontes = ["Montserrat:600,800,900", "JetBrains Mono:400,500,700"], "fontes-animado"
    if not a.paleta_de_fabrica:
        from marca_tokens import aplica
        try:
            specs, cores, fams = aplica(proj, marca)
        except (ValueError, OSError) as e:
            sys.exit(f"✖ {marca}: {e}")
        pasta_fontes = "fontes-animado-" + re.sub(r"[^a-z0-9]+", "-", "-".join(s.lower() for s in specs)).strip("-")[:80]
        print(f"✓ marca aplicada ({marca.name}): fundo {cores['bg']}, degradê {cores['g1']} → {cores['g2']} → {cores['g3']}, "
              f"fontes {', '.join(f for f in fams if f)}")
    fontes = AMBIENTE / pasta_fontes
    completo = fontes / "download-completo.txt"          # o fonts.mjs grava o fonts.css mesmo se uma família falha: só esta marca vale
    if not ((fontes / "fonts.css").exists() and (completo.exists() or a.paleta_de_fabrica)):
        r = subprocess.run(["node", str(kit / "fonts.mjs"), *specs, "--out", str(fontes)], cwd=AMBIENTE, capture_output=True, text=True)
        if r.returncode != 0:
            sys.exit("✖ não baixei todas as fontes da marca (o fonts.mjs só acha família do Google Fonts):\n" + (r.stderr or r.stdout)[-800:]
                     + "\n  Confira o nome da família em fontes.titulo, fontes.rotulo e fontes.apoio do marca.json, ou troque por uma do Google Fonts.")
        completo.write_text("ok\n", encoding="utf-8")
    if (proj / "fonts").exists():
        shutil.rmtree(proj / "fonts")
    shutil.copytree(fontes, proj / "fonts")

    print(f"✓ voz apertada: {len(x) / sr:.1f} s → {dur:.2f} s em {len(manter)} trechos · {len(words)} palavras")
    print("  palavras (tempo na voz apertada):")
    print("  " + " ".join(f"{w['w']}@{w['s']:.2f}" for w in words))
    print(f"\nAgora escreva {proj / 'telas.js'} (const DUR = ~{dur + 1.1:.1f}; add(de, ate, ...) por tela).")


if __name__ == "__main__":
    main()
