# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Ensaio do lote 4 da Unleashed v3: os efeitos Via A com recorte, sobre brutos reais de teste.

Uso (com o Python do motor, que tem cv2, numpy, PIL e o LiteRT do recorte):
  $PY teste_lote4.py [--marcas prumo black-unleashed teste-aurora] [--so <efeito> ...] [--folha] [--check]

1. Recorta a pessoa de cada bruto usado (scripts/recorte_cena.py, MediaPipe) em efeitos/_teste/lote4-midia/<caso>/
   (cache: recorte já feito não é refeito).
2. Faz o material de ensaio do "cliente" com ffmpeg: capas de reels (quadros dos outros brutos, em 9:16) e um b-roll.
3. Para cada marca, monta um projeto em efeitos/_teste/lote4-<marca>/ com as cenas abaixo e roda o lint (e o check
   com --check). Com --folha, faz a folha de quadros da Prumo (_base/folha.py: quadros + conferência das bordas).
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
EFEITOS = AQUI.parent
SKILL = EFEITOS.parent
sys.path.insert(0, str(AQUI))
import montar  # noqa: E402
from teste_lote3 import BRUTOS, MARCAS, mede_rosto  # noqa: E402

sys.path.append(str(EFEITOS.parent / "scripts"))   # caminhos.py; depois do _base, que também tem montar.py
import caminhos  # noqa: E402
ENSAIO = caminhos.ensaio()   # efeitos/_teste mora no acervo (gêmea); sem acervo, na skill como antes
MIDIA = ENSAIO / "lote4-midia"
# (id da cena, efeito, bruto)
CENAS = [("vidro_medio", "paineis-de-vidro", "c03"), ("vidro_aberto", "paineis-de-vidro", "c09"),
         ("orbita_medio", "orbita-de-reels", "c03"), ("orbita_aberto", "orbita-de-reels", "c09"), ("neon_medio", "neon-na-parede", "c03"), ("neon_aberto", "neon-na-parede", "c09"),
         ("papel_medio", "recorte-de-papel", "c03"), ("papel_aberto", "recorte-de-papel", "c09"), ("janela_medio", "corpo-janela", "c03"),
         # parte 2: §31 apagao raios, §27 parede-de-reels (9 capas e o mínimo de 4), §32 texto-atras papel-de-parede
         ("raios_medio", "apagao", "c03"), ("raios_aberto", "apagao", "c09"),
         ("reels_medio", "parede-de-reels", "c03"), ("reels_aberto", "parede-de-reels", "c09"), ("reels_minimo", "parede-de-reels", "c04"),
         ("estampa_medio", "texto-atras", "c04"), ("estampa_aberto", "texto-atras", "c09"),
         # clone (cópias atrasadas da pessoa recortada)
         ("clone_medio", "clone", "c03"), ("clone_aberto", "clone", "c09")]
CAPAS = ["c01", "c02", "c05", "c06", "c07", "c10"]      # "reels do cliente" de ensaio: um quadro de cada bruto
CAPAS_PAREDE = CAPAS + ["c03", "c04", "c08"]           # parede-de-reels: 9 capas (a orbita segue com as 6)
BROLL = "c09"                                          # o bruto aberto (horizontal com faixas)
BROLL_JANELA = "c01"                                   # b-roll de ensaio do corpo-janela: estúdio vermelho, bem diferente do c03


def ff(*args):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *map(str, args)], check=True)


def recorte(caso, dur):
    """pessoa.webm do bruto inteiro (0 a dur), pelo motor: scripts/recorte_cena.py num projeto de ensaio."""
    proj = MIDIA / caso
    alvo = proj / "pecas" / "recorte" / "pessoa" / "pessoa.webm"
    if alvo.exists():
        return alvo
    proj.mkdir(parents=True, exist_ok=True)
    corte = proj / "corte.mp4"
    if not corte.exists():
        os.symlink(BRUTOS / f"{caso}.mp4", corte)
    subprocess.run([sys.executable, str(SKILL / "scripts" / "recorte_cena.py"), str(proj), "--de", "0", "--ate", f"{dur:.2f}",
                    "--nome", "pessoa"], check=True)
    return alvo


def capas(lista=None):
    pasta = MIDIA / "capas"
    pasta.mkdir(parents=True, exist_ok=True)
    out = []
    for i, c in enumerate(lista or CAPAS, 1):
        alvo = pasta / f"capa{i}.jpg"
        if not alvo.exists():
            ff("-ss", 2 + i * 0.4, "-i", BRUTOS / f"{c}.mp4", "-frames:v", 1, "-vf", "scale=360:640", "-q:v", 3, alvo)
        out.append(alvo)
    return out


def broll():
    alvo = MIDIA / "broll-janela.mp4"
    if not alvo.exists():
        ff("-i", BRUTOS / f"{BROLL_JANELA}.mp4", "-t", 8, "-vf", "hflip,eq=saturation=1.3",
           "-an", "-c:v", "libx264", "-crf", 18, "-pix_fmt", "yuv420p", alvo)
    return alvo


def prepara(chave, p, caso, rosto, trilha, cid=""):
    bruto = BRUTOS / f"{caso}.mp4"
    p["midia"]["bruto"]["src"] = str(bruto)
    p["rosto"] = rosto
    if "trilha_rosto" in p:
        p["trilha_rosto"] = trilha
    if "recorte" in p["midia"]:
        p["midia"]["recorte"]["src"] = str(recorte(caso, 7.9))
    if chave == "orbita-de-reels":
        for i, c in enumerate(capas(), 1):
            p["midia"][f"capa{i}"] = {"src": str(c)}
        # números de ensaio (num cliente real, só os que ele der): metade das capas com número, metade sem
        p["capas"] = [{"numero": n} for n in ["1,2 mi", "", "380 mil", "", "96 mil", ""]]
    if chave == "corpo-janela":
        p["midia"]["janela"]["src"] = str(broll())
        p["midia"]["fundo"]["src"] = str(broll())
    if cid.startswith("raios"):
        p["modo"] = "raios"
        p["linhas"] = ["foi aí que eu vi", "o que ninguém mostra"]
        p["T"] = {"apaga": 0.8, "k1": 1.3, "k2": 1.9, "volta": 5.0}
        p["trilha_rosto"] = trilha
    if chave == "parede-de-reels":
        lista = CAPAS[:4] if cid == "reels_minimo" else CAPAS_PAREDE
        for i, c in enumerate(capas(lista), 1):
            p["midia"][f"capa{i}"] = {"src": str(c)}
        p["capas"] = [{"numero": n} for n in (["", "380 mil", "", "96 mil"] if cid == "reels_minimo" else ["1,2 mi", "", "380 mil", "", "96 mil", "", "", "42 mil", ""])]
    if cid.startswith("estampa"):
        p["modo"] = "papel-de-parede"
        p["padrao"] = "método"
        p["grandes"] = ["sem", "agência"]
        p["T"] = {"imprime": 0.6, "g1": 2.2, "g2": 3.0, "sai": 5.3}
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--marcas", nargs="*", default=list(MARCAS))
    ap.add_argument("--so", nargs="*")
    ap.add_argument("--folha", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    cache = {}
    falhas = 0
    cenas = [c for c in CENAS if not a.so or c[1] in a.so]
    for nome in a.marcas:
        marca = json.loads(MARCAS[nome].read_text(encoding="utf-8"))
        proj = ENSAIO / f"lote4-{nome}"
        if (proj / "cenas.json").exists():
            (proj / "cenas.json").unlink()                     # só as cenas desta rodada entram no index.html
        for cid, chave, caso in cenas:
            p = json.loads((EFEITOS / chave / "parametros.json").read_text(encoding="utf-8"))
            if caso not in cache:
                cache[caso] = mede_rosto(BRUTOS / f"{caso}.mp4", 7.9)
            rosto, trilha = cache[caso]
            if caso == BROLL:
                # c09 é um horizontal com faixas desfocadas do mesmo plano: o resumo do rosto junta o rosto borrado das
                # faixas (queixo e zona enormes). No ensaio vale só a caixa; o resto o efeito estima por ela.
                rosto = {"caixa": rosto["caixa"]}
            montar.monta(chave, prepara(chave, p, caso, rosto, trilha, cid), marca, proj, cid)
            print(f"  ✓ {proj.name}: {cid} ({chave} sobre {caso}, rosto {rosto['caixa']})")
        r = subprocess.run(["npx", "hyperframes", "lint"], cwd=proj, capture_output=True, text=True)
        saida = (r.stdout + r.stderr).strip()
        print(f"── lint {proj.name} ──\n" + "\n".join(l for l in saida.splitlines() if "skills" not in l and "Run: npx" not in l)[-3000:])
        falhas += r.returncode != 0
        if a.check:
            r = subprocess.run(["npx", "hyperframes", "check"], cwd=proj, capture_output=True, text=True)
            print(f"── check {proj.name} ──\n" + (r.stdout + r.stderr)[-3000:])
            falhas += r.returncode != 0
        if a.folha and nome == "prumo":
            r = subprocess.run([sys.executable, str(AQUI / "folha.py"), str(proj)])
            falhas += r.returncode != 0
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
