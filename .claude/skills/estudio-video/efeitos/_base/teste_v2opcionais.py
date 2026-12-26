# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Ensaio dos 2 opcionais da Unleashed v2: adesivo-congelado (ESPEC §21) e quadro-quebrado (§22).

Uso (com o Python do motor, que tem cv2, numpy, PIL e o LiteRT do recorte):
  $PY teste_v2opcionais.py [--marcas prumo black-unleashed teste-aurora] [--so <efeito> ...] [--folha] [--check]

Recorte MediaPipe (scripts/recorte_cena.py, Apache 2.0; nunca o RVM), com o cache do lote 4. Para cada marca monta
efeitos/_teste/v2opc-<marca>/ e roda o lint (e o check com --check). Com --folha, na Prumo: folha de quadros
(_base/folha.py, que confere as bordas) + folha de zoom da borda (adesivo e topo do cartão a 2x) em folha/zoom-vNNN.jpg.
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

# (id da cena, efeito, bruto, ajustes de ensaio)
CENAS = [
    ("adesivo_medio", "adesivo-congelado", "c03", {}),
    ("adesivo_aberto", "adesivo-congelado", "c09", {"notas": [
        {"texto": "esse sou eu", "palavra": "n1", "ponto": "cabeca", "lado": "dir"}], "carimbo": None}),
    ("quadro_medio", "quadro-quebrado", "c03", {}),
    ("quadro_aberto", "quadro-quebrado", "c09", {}),
]
# Momento do zoom (chave de T + deslocamento): o efeito inteiro, com a borda bem visível.
ZOOM = {"adesivo-congelado": ("congela", 0.9), "quadro-quebrado": ("entra", 1.2)}


def prepara(chave, p, caso, rosto, ajustes):
    p["midia"]["bruto"] = dict(p["midia"].get("bruto") or {}, src=str(BRUTOS / f"{caso}.mp4"))
    p["rosto"] = rosto
    rec = str(recorte(caso, 7.9))
    if chave == "adesivo-congelado":
        for k in ("quadro", "fundo"):
            p["midia"][k]["src"] = str(BRUTOS / f"{caso}.mp4")
        p["midia"]["pessoa"]["src"] = rec
    else:
        p["midia"]["recorte"]["src"] = rec
    for k, v in ajustes.items():
        if v is None:
            p.pop(k, None)
        else:
            p[k] = v
    if "carimbo" not in p:
        p["T"].pop("carimbo", None)
    if len(p.get("notas", [])) < 3:
        for k in ("n2", "n3"):
            p["T"].pop(k, None)
    return p


def zoom(proj):
    from PIL import Image, ImageDraw, ImageFont
    cenas = json.loads((proj / "cenas.json").read_text())
    pasta = proj / ".hyperframes" / "zoom"
    tempos, cortes = [], []
    for c in cenas:
        if c["chave"] not in ZOOM:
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
        if c["chave"] == "quadro-quebrado":                 # a cabeça passa da borda de cima do cartão
            sc, sai = P.get("escala", 0.62), P.get("sai", 0.1)
            ct = P.get("centro_y", 960) - 960 * sc
            topo = ct - sai * 1920 * sc
            cx = 540 + (cx - 540) * sc
            lado = max(w, h) * 1.9 * sc * 1.3
        cortes.append((c["id"], len(tempos) - 1, [int(max(0, cx - lado / 2)), int(max(0, topo - 0.25 * lado)), int(min(1080, cx + lado / 2)), int(min(1920, topo + 0.75 * lado))]))
    r = subprocess.run(["npx", "hyperframes", "snapshot", "--at", ",".join(f"{t:.3f}" for t in tempos), "--no-end",
                        "--output", str(pasta), "--json"], cwd=proj, capture_output=True, text=True)
    dd = json.loads(r.stdout[r.stdout.index("{"):])
    frames = [Path(f["path"]) for f in sorted(dd["frames"], key=lambda f: f["time"])]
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
    cache, falhas = {}, 0
    cenas = [c for c in CENAS if not a.so or c[1] in a.so]
    for nome in a.marcas:
        marca = json.loads(MARCAS[nome].read_text(encoding="utf-8"))
        proj = EFEITOS / "_teste" / f"v2opc-{nome}"
        if (proj / "cenas.json").exists():
            (proj / "cenas.json").unlink()
        for cid, chave, caso, ajustes in cenas:
            p = json.loads((EFEITOS / chave / "parametros.json").read_text(encoding="utf-8"))
            if caso not in cache:
                rosto, _ = mede_rosto(BRUTOS / f"{caso}.mp4", 7.9)
                if caso == "c09":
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
