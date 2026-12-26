# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Ensaio do lote 2 da Unleashed v2: os 7 efeitos com a camada atrás da pessoa (ESPEC §14 a §20).

Uso (com o Python do motor, que tem cv2, numpy, PIL e o LiteRT do recorte):
  $PY teste_v2lote2.py [--marcas prumo black-unleashed teste-aurora] [--so <efeito> ...] [--folha] [--check]

1. Recorte da pessoa de cada bruto usado: scripts/recorte_cena.py (MediaPipe, Apache 2.0). Nunca o RVM.
   Usa o mesmo cache do lote 4 (efeitos/_teste/lote4-midia/<caso>/): recorte já feito não é refeito.
2. Material de ensaio do "cliente", feito aqui (nada de terceiro): uma página longa desenhada com PIL para o
   tela-atras (texto genérico nosso, sem marca real).
3. Para cada marca, monta um projeto em efeitos/_teste/v2lote2-<marca>/ e roda o lint (e o check com --check).
   Com --folha, na Prumo: folha de quadros (_base/folha.py, que confere as bordas) + folha de zoom da borda do
   recorte (cabelo e ombros a 2x, no momento em que o efeito está inteiro), em <projeto>/folha/zoom-vNNN.jpg.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
EFEITOS = AQUI.parent
sys.path.insert(0, str(AQUI))
import montar  # noqa: E402
from teste_lote3 import BRUTOS, MARCAS, mede_rosto  # noqa: E402
from teste_lote4 import recorte  # noqa: E402

sys.path.append(str(EFEITOS.parent / "scripts"))   # caminhos.py; depois do _base, que também tem montar.py
import caminhos  # noqa: E402
ENSAIO = caminhos.ensaio()   # efeitos/_teste mora no acervo (gêmea); sem acervo, na skill como antes
MIDIA = ENSAIO / "v2lote2-midia"
# (id da cena, efeito, bruto, ajustes de ensaio)
CENAS = [
    ("texto_medio", "texto-atras", "c03", {}),
    ("texto_aberto", "texto-atras", "c09", {"tamanho": 200}),
    ("apagao_palavra", "apagao", "c03", {}),
    ("apagao_foco", "apagao", "c09", {"modo": "foco"}),
    ("tela_medio", "tela-atras", "c03", {}),
    ("riscados_aberto", "riscados-na-parede", "c09", {}),
    ("grafico_aberto", "grafico-sobe", "c09", {}),
    ("grafico_medio", "grafico-sobe", "c03", {}),
    ("capa_medio", "capa-de-revista", "c03", {}),
    ("manchetes_aberto", "manchetes-na-parede", "c09", {}),
]
# Momento do zoom da borda (chave de T + deslocamento): o efeito inteiro, com a camada atrás bem visível.
ZOOM = {"texto-atras": ("p2", 0.4), "apagao": ("apaga", 0.6), "tela-atras": ("entra", 1.2),
        "riscados-na-parede": ("b2", 0.3), "grafico-sobe": ("dispara", 0.8), "capa-de-revista": ("entra", 1.4),
        "manchetes-na-parede": ("aproxima", 0.5)}


def pagina():
    """Página longa de ensaio (1080 x 2700), desenhada aqui: blocos de texto genérico, sem marca nem veículo real."""
    from PIL import Image, ImageDraw, ImageFont
    alvo = MIDIA / "pagina.png"
    if alvo.exists():
        return alvo
    MIDIA.mkdir(parents=True, exist_ok=True)
    fontes = EFEITOS.parent / "fontes"
    f_t = ImageFont.truetype(str(fontes / "inter" / "Inter[opsz,wght].ttf"), 78)
    f_s = ImageFont.truetype(str(fontes / "inter" / "Inter[opsz,wght].ttf"), 38)
    img = Image.new("RGB", (1080, 2700), (247, 246, 242))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, 1080, 120), fill=(30, 34, 44))
    d.text((60, 34), "PÁGINA DE ENSAIO", fill=(240, 240, 240), font=f_s)
    y = 200
    d.text((60, y), "Pequenas empresas", fill=(20, 20, 24), font=f_t); y += 96
    d.text((60, y), "trocam a agência", fill=(20, 20, 24), font=f_t); y += 96
    d.text((60, y), "por um método", fill=(20, 20, 24), font=f_t); y += 150
    d.rectangle((60, y, 1020, y + 520), fill=(205, 212, 222)); y += 580
    for i in range(26):
        larg = 960 if i % 5 != 4 else 560
        d.rectangle((60, y, 60 + larg, y + 22), fill=(120, 124, 132)); y += 50
        if i % 5 == 4:
            y += 40
    d.rectangle((60, y, 1020, y + 380), fill=(190, 198, 210))
    img.save(alvo)
    return alvo


def prepara(chave, p, caso, rosto, ajustes):
    p["midia"]["bruto"]["src"] = str(BRUTOS / f"{caso}.mp4")
    p["rosto"] = rosto
    p["midia"]["recorte"]["src"] = str(recorte(caso, 7.9))
    if chave == "tela-atras":
        p["midia"]["tela"]["src"] = str(pagina())
    p.update(ajustes)
    return p


def zoom(proj):
    """Folha de zoom da borda do recorte: um quadro por cena no momento ZOOM, recortado em volta da cabeça e dos
    ombros e ampliado 2x (cabelo contra a camada atrás é onde a borda aparece)."""
    from PIL import Image, ImageDraw, ImageFont
    cenas = json.loads((proj / "cenas.json").read_text())
    pasta = proj / ".hyperframes" / "zoom"
    tempos, cortes = [], []
    for c in cenas:
        if c["chave"] not in ZOOM:                         # projeto com efeitos sem recorte (reel): só os que têm borda
            continue
        html = (proj / "compositions" / c["id"] / "index.html").read_text(encoding="utf-8")
        T = json.loads(re.search(r"const T = (.*?);\n", html).group(1))
        P = json.loads(re.search(r"const P = (.*?);\n", html).group(1))
        k, d = ZOOM[c["chave"]]
        tempos.append(c["inicio"] + T[k] + d)
        x, y, w, h = P["rosto"]["caixa"]
        topo = P["rosto"].get("topo_cabeca", y - 0.35 * h)
        lado = max(w, h) * 1.9
        cx = x + w / 2
        if c["chave"] == "tela-atras":                     # a pessoa encolhida: a cabeça desce para a parte de baixo
            e = P.get("escala", 0.55)
            cx, topo, lado = 540 + (cx - 540) * e, 1920 - (1920 - topo) * e, lado * max(e, 0.7)
        cortes.append((c["id"], len(tempos) - 1, [int(max(0, cx - lado / 2)), int(max(0, topo - 0.25 * lado)), int(min(1080, cx + lado / 2)), int(min(1920, topo + 0.75 * lado))]))
        if c["chave"] == "tela-atras":                     # o ombro encolhido, onde o quadro original cortava reto
            e = P.get("escala", 0.55)
            xb = 540 - 540 * e
            cortes.append((c["id"] + " ombro", len(tempos) - 1, [int(max(0, xb - 120)), 1620, int(xb + 120), 1860]))
    r = subprocess.run(["npx", "hyperframes", "snapshot", "--at", ",".join(f"{t:.3f}" for t in tempos), "--no-end",
                        "--output", str(pasta), "--json"], cwd=proj, capture_output=True, text=True)
    d = json.loads(r.stdout[r.stdout.index("{"):])
    frames = [Path(f["path"]) for f in sorted(d["frames"], key=lambda f: f["time"])]
    LADO = 480
    fonte = ImageFont.truetype(str(EFEITOS.parent / "fontes" / "jetbrains-mono" / "JetBrainsMono[wght].ttf"), 20)
    folha = Image.new("RGB", ((LADO + 10) * min(5, len(cortes)), (LADO + 10) * ((len(cortes) + 4) // 5)), (18, 18, 18))
    for i, (cid, k, box) in enumerate(cortes):
        q = Image.open(frames[k]).convert("RGB").resize((1080, 1920)).crop(box).resize((LADO, LADO), Image.LANCZOS)
        dr = ImageDraw.Draw(q)
        dr.rectangle((0, 0, LADO, 28), fill=(0, 0, 0))
        dr.text((6, 4), f"{cid} · zoom 2x da borda", fill=(255, 255, 255), font=fonte)
        folha.paste(q, ((i % 5) * (LADO + 10), (i // 5) * (LADO + 10)))
    (proj / "folha").mkdir(exist_ok=True)
    n = len(list((proj / "folha").glob("zoom-v*.jpg"))) + 1
    saida = proj / "folha" / f"zoom-v{n:03d}.jpg"
    folha.save(saida, quality=90)
    print(f"✓ zoom da borda: {saida}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--marcas", nargs="*", default=list(MARCAS))
    ap.add_argument("--so", nargs="*")
    ap.add_argument("--folha", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    cache = {}
    falhas = 0
    cenas = [c for c in CENAS if (not a.so or c[1] in a.so) and (EFEITOS / c[1] / "efeito.html").exists()]
    for nome in a.marcas:
        marca = json.loads(MARCAS[nome].read_text(encoding="utf-8"))
        proj = ENSAIO / f"v2lote2-{nome}"
        if (proj / "cenas.json").exists():
            (proj / "cenas.json").unlink()                     # só as cenas desta rodada entram no index.html
        for cid, chave, caso, ajustes in cenas:
            p = json.loads((EFEITOS / chave / "parametros.json").read_text(encoding="utf-8"))
            if caso not in cache:
                rosto, _ = mede_rosto(BRUTOS / f"{caso}.mp4", 7.9)
                if caso == "c09":
                    # c09: horizontal com faixas desfocadas do mesmo plano; o resumo do rosto junta o rosto borrado das
                    # faixas. No ensaio vale só a caixa (o resto o efeito estima por ela), como no lote 4.
                    rosto = {"caixa": rosto["caixa"]}
                cache[caso] = rosto
            montar.monta(chave, prepara(chave, p, caso, cache[caso], ajustes), marca, proj, cid)
            print(f"  ✓ {proj.name}: {cid} ({chave} sobre {caso}, rosto {cache[caso]['caixa']})")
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
            zoom(proj)
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
