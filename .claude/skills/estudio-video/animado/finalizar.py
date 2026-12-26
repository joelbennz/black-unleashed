"""Formato 100% animado · passo 2: cues → som do Motion Studio → mixagem → render → conferência.

Uso: python finalizar.py <projeto> [--clima tech] [--rascunho] [--folha]

  1. render.mjs --cues     exporta audio/cues.json (cada M.cue registrado pelas telas)
  2. sound.py              sintetiza audio/trilha.wav (trilha + efeitos no instante de cada cue), no clima escolhido
  3. mixagem               voz + trilha, com a trilha 13,6 dB abaixo da voz (medido no vídeo aprovado)
  4. render.mjs            saida/video.mp4 em 1080x1920, -14 LUFS (com motion blur do kit nos trechos marcados)
  5. conferência           grava nota.json (o exportar.py só exporta se passar)
Com --folha: folha de contato (um quadro por tela) + TABELA DE TELAS para o usuário aprovar.
Com --aprovar: grava o ok do usuário para este telas.js. O render completo só roda com esse ok
(ou com --automatico, quando o usuário pediu para não parar).
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile

AQUI = Path(__file__).resolve().parent
SKILL = AQUI.parent
sys.path.insert(0, str(SKILL / "scripts"))
from comum import AMBIENTE, grava_json, le_json, roda  # noqa: E402

TRILHA_ABAIXO_DB = 13.6          # trilha + efeitos abaixo da voz (RMS), como no vídeo aprovado
SONS_POR_SEGUNDO = (2.0, 3.2)    # densidade do Motion Studio (~2,5/s)


def node(args, proj):
    r = subprocess.run(["node", str(proj / "render.mjs"), str(proj / "cena.html"), *args], cwd=AMBIENTE)
    if r.returncode != 0:
        sys.exit("✖ render.mjs falhou")


def db(x):
    return 20 * np.log10(np.sqrt(np.mean(x.astype(np.float64) ** 2)) + 1e-12)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("projeto")
    ap.add_argument("--clima", default="tech", help="grave | epico | tech | clean | ambient | pop (sound.py)")
    ap.add_argument("--rascunho", action="store_true")
    ap.add_argument("--folha", action="store_true")
    ap.add_argument("--aprovar", action="store_true")
    ap.add_argument("--automatico", action="store_true", help="pula a aprovação da tabela (só quando o usuário pediu)")
    a = ap.parse_args()
    proj = Path(a.projeto).resolve()
    au, out = proj / "audio", proj / "saida"
    out.mkdir(exist_ok=True)

    import hashlib
    telas = (proj / "telas.js").read_text(encoding="utf-8")
    assin = hashlib.sha1(telas.encode()).hexdigest()[:16]
    apr = out / "aprovacao.json"
    if a.aprovar:
        grava_json(apr, {"assinatura": assin, "aprovado": True})
        print("✓ tabela de telas aprovada para este telas.js; pode finalizar")
        return
    if not (a.folha or a.rascunho or a.automatico) and not (apr.exists() and le_json(apr).get("assinatura") == assin):
        sys.exit("✖ falta o ok do usuário para ESTE telas.js. Rode --folha, mostre a folha e a tabela de telas, "
                 "e depois do ok rode --aprovar (ou --automatico, se o usuário pediu para não parar).")
    node(["--size", "1080x1920", "--cues", str(au / "cues.json")], proj)
    info = le_json(au / "cues.json")
    dur, cues = info["dur"], info["cues"]
    if a.folha:
        starts = sorted({float(x) for x in re.findall(r"^add\(\s*([\d.]+)", (proj / "telas.js").read_text(), re.M)})
        tempos = ",".join(f"{s + 0.6:.2f}" for s in starts)
        node(["--size", "1080x1920", "--stills", tempos, "--outdir", str(out), "--cols", "6"], proj)
        # tabela: uma linha por tela (o comentário que precede cada add() é o nome da tela)
        linhas = ["| # | Segundo | Tela | Sons |", "|---|---|---|---|"]
        blocos = re.findall(r"((?:^//[^\n]*\n)*)^add\(\s*([\d.]+)\s*,\s*([\w.]+)", telas, re.M)
        for k, (com, de, ate) in enumerate(blocos):
            fim = dur if ate == "DUR" else float(ate)
            nome = (com.strip().splitlines() or [""])[-1].lstrip("/ ").strip()
            sons = sum(1 for c in cues if float(de) <= c["t"] < fim)
            linhas.append(f"| {k + 1} | {float(de):.2f} a {fim:.2f} s | {nome.replace('|', '/')} | {sons} |")
        tab = "\n".join(linhas)
        (out / "tabela-telas.md").write_text(tab + "\n", encoding="utf-8")
        print(f"\nTABELA DE TELAS ({len(cues)} sons, {len(cues) / dur:.1f}/s). Mostre ao usuário com a folha e espere o ok:\n" + tab)
        return

    roda([sys.executable, str(proj / "sound.py"), str(au / "cues.json"), str(au / "trilha.wav"), "--mood", a.clima, "--dur", str(dur)])
    sr, voz = wavfile.read(au / "voz.wav")
    voz = voz.astype(np.float32) / 32768
    _, tri = wavfile.read(au / "trilha.wav")
    tri = tri.astype(np.float32)
    if tri.dtype != np.float32 or np.abs(tri).max() > 2:
        tri = tri / 32768
    n = int(round(dur * sr))
    v2 = np.zeros((n, 2), np.float32); v2[:min(n, len(voz))] = voz[:n, None]
    t2 = np.zeros((n, 2), np.float32); t2[:min(n, len(tri))] = (tri if tri.ndim == 2 else tri[:, None])[:n]
    g = 10 ** ((db(voz) - TRILHA_ABAIXO_DB - db(t2[:len(voz)].mean(1))) / 20)
    mix = v2 + t2 * g
    mix *= 0.97 / max(1e-9, float(np.abs(mix).max()))
    wavfile.write(au / "mix.wav", sr, (mix * 32767).astype(np.int16))

    video = out / ("rascunho.mp4" if a.rascunho else "video.mp4")
    node(["--size", "1080x1920", "--audio", str(au / "mix.wav"), "--out", str(video), "--lufs", "-14"] + (["--draft"] if a.rascunho else []), proj)

    # conferência
    itens = {}
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    s = r.stderr[r.stderr.rfind("Summary:"):]
    lufs, pico = float(re.search(r"I:\s+(-?[\d.]+) LUFS", s).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", s).group(1))
    itens["volume"] = (abs(lufs + 14) <= 1 and pico <= -1.0, f"{lufs} LUFS, pico {pico} dBFS")
    r = roda(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "json", str(video)])
    d = {x["codec_type"]: float(x["duration"]) for x in json.loads(r.stdout)["streams"]}
    itens["duracao"] = (abs(d["video"] - d.get("audio", 0)) <= 1 / 30, f"imagem {d['video']:.3f} s, som {d.get('audio', 0):.3f} s")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-vf", "blackdetect=d=0.2:pix_th=0.02", "-an", "-f", "null", "-"], capture_output=True, text=True)
    itens["preto"] = ("black_start" not in r.stderr, "sem quadro preto" if "black_start" not in r.stderr else "tem quadro preto")
    taxa = len(cues) / dur
    itens["sons"] = (SONS_POR_SEGUNDO[0] <= taxa <= SONS_POR_SEGUNDO[1], f"{len(cues)} sons, {taxa:.1f}/s (alvo ~2,5/s, como o Motion Studio)")
    ts = sorted(c["t"] for c in cues) + [dur]
    vao = max(b - a for a, b in zip([0.0] + ts, ts))
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vf", "fps=10,scale=108:192,format=gray", "-f", "rawvideo", "-"], capture_output=True)
    q = np.frombuffer(r.stdout, np.uint8).reshape(-1, 192, 108).astype(np.float32)
    dif = np.abs(np.diff(q, axis=0)).mean(axis=(1, 2))
    corrida = maior = 0
    for x in dif < 0.35:
        corrida = corrida + 1 if x else 0; maior = max(maior, corrida)
    itens["ritmo"] = (maior / 10 <= 0.7, f"maior trecho parado {maior / 10:.1f} s, {100 * float((dif < 0.35).mean()):.0f}% quadros parados; maior vão entre sons {vao:.2f} s")
    nota = round(100 * sum(1 for ok, _ in itens.values() if ok) / len(itens))
    passou = all(ok for ok, _ in itens.values())
    grava_json(proj / "nota.json", {"nota": nota, "piso": 100, "passou": passou, "video": str(video), "formato": "animado",
                                    "itens": {k: {"ok": ok, "detalhe": det} for k, (ok, det) in itens.items()}})
    print(f"{'✓' if passou else '✖'} conferência {nota}/100")
    for k, (ok, det) in itens.items():
        print(f"  {'✓' if ok else '✖'} {k:<8} {det}")
    sys.exit(0 if passou else 1)


if __name__ == "__main__":
    main()
