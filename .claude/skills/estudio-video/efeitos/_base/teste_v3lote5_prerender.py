# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Ensaio dos 2 efeitos Via B com pré-render em Python (Unleashed v3 lote 5): codigo-na-tela (§34) e vertigem (§38).

Uso (com o Python do motor, que tem cv2, numpy, PIL e o LiteRT do recorte):
  $PY teste_v3lote5_prerender.py [--marcas prumo black-unleashed teste-aurora] [--so <efeito> ...] [--folha] [--check]
                                 [--determinismo] [--mostrar-fora]

1. Pré-render (prerender.py) de cada cena, nas cores de cada marca (codigo-na-tela) ou uma vez por bruto (vertigem),
   em efeitos/_teste/v3lote5-midia/<cena>/. Recorte pelo `scripts/recorte_cena.py` (cache do lote 4); o bruto "aberto"
   é feito aqui com ffmpeg (a faixa nítida do c09 num quadro vertical, céu em cima), porque todos os brutos reais de
   ensaio são close ou médio, e a vertigem exige a sala livre.
2. Monta o projeto de cada marca em efeitos/_teste/v3lote5pre-<marca>/ e roda o lint (e o check com --check).
3. --folha (na Prumo): folha de quadros + conferência das bordas (_base/folha.py) e, na vertigem, folha de zoom 2x da
   borda da pessoa (<projeto>/folha/zoom-vNNN.jpg).
4. --determinismo: refaz o pré-render do codigo-na-tela e do fundo da vertigem e confere que os quadros saem iguais.
5. --mostrar-fora: inclui a vertigem num bruto close (c03), que o pré-render recusa (--forcar), para a folha mostrar o risco.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
EFEITOS = AQUI.parent
sys.path.insert(0, str(AQUI))
import montar  # noqa: E402
import prerender  # noqa: E402
from teste_lote3 import BRUTOS, MARCAS, mede_rosto  # noqa: E402
from teste_lote4 import recorte  # noqa: E402

MIDIA = EFEITOS / "_teste" / "v3lote5-midia"
DE, DUR = 1.0, 6.0                                       # a cena começa em 1 s do bruto e dura 6 s
# (id da cena, efeito, bruto, tem recorte, ajustes de ensaio)
CENAS = [
    ("codigo_medio", "codigo-na-tela", "c03", True, {}),
    ("codigo_aberto", "codigo-na-tela", "aberto", True, {"T": {"entra": 0.8, "l1": 2.2, "l2": 3.3, "sai": 5.0}}),
    ("codigo_locucao", "codigo-na-tela", "c04", False, {}),            # sem recorte: a pessoa também vira código
    ("vertigem_aberto", "vertigem", "aberto", True, {}),
    ("vertigem_fora", "vertigem", "c03", True, {}),                    # só com --mostrar-fora
]
ZOOM = {"vertigem": ("estica", 1.6)}


def bruto_e_recorte(caso):
    if caso == "aberto":
        return MIDIA / "aberto.mp4", MIDIA / "aberto" / "pecas" / "recorte" / "pessoa" / "pessoa.webm"
    return BRUTOS / f"{caso}.mp4", recorte(caso, 7.9)


def sha_quadros(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "framemd5", "-"], capture_output=True, text=True)
    return hashlib.sha256("".join(l.rsplit(",", 1)[-1] for l in r.stdout.splitlines() if not l.startswith("#")).encode()).hexdigest()[:16]


def prerende(cid, chave, caso, com_rec, nome_marca, marca_json):
    bruto, rec = bruto_e_recorte(caso)
    pasta = MIDIA / cid
    if chave == "codigo-na-tela":
        alvo = pasta / f"codigo-{nome_marca}.mp4"
        if not alvo.exists():
            pasta.mkdir(parents=True, exist_ok=True)
            prerender.codigo_na_tela(bruto, rec if com_rec else None, DE, DE, DUR, marca_json, alvo)
        return alvo, None
    alvo = pasta / "fundo.png"
    if not alvo.exists():
        pasta.mkdir(parents=True, exist_ok=True)
        prerender.sala_limpa(bruto, rec, DE, DE, DUR, alvo, forcar=True)
    return alvo, json.loads(alvo.with_suffix(".json").read_text())


def zoom(proj):
    """Folha de zoom da borda da pessoa na vertigem: a sala crescendo atrás, a borda do recorte a 2x."""
    from PIL import Image, ImageDraw, ImageFont
    cenas = [c for c in json.loads((proj / "cenas.json").read_text()) if c["chave"] in ZOOM]
    if not cenas:
        return
    tempos, cortes = [], []
    for c in cenas:
        html = (proj / "compositions" / c["id"] / "index.html").read_text(encoding="utf-8")
        T = json.loads(re.search(r"const T = (.*?);\n", html).group(1))
        P = json.loads(re.search(r"const P = (.*?);\n", html).group(1))
        k, d = ZOOM[c["chave"]]
        tempos.append(c["inicio"] + T[k] + d)
        x, y, w, h = P["rosto"]["caixa"]
        topo = P["rosto"].get("topo_cabeca", y - 0.35 * h)
        lado = max(w, h) * 2.2
        cx = x + w / 2
        cortes.append((c["id"], len(tempos) - 1, [int(max(0, cx - lado / 2)), int(max(0, topo - 0.2 * lado)), int(min(1080, cx + lado / 2)), int(min(1920, topo + 0.8 * lado))]))
        cb = (P.get("sala") or {}).get("caixa_buraco")
        if cb:                                           # o ombro, onde o buraco do preenchimento cresce com a sala
            cortes.append((c["id"] + " ombro", len(tempos) - 1, [max(0, cb[0] - 60), max(0, cb[1] - 40), min(1080, cb[2] + 60), min(1920, cb[1] + 460)]))
    pasta = proj / ".hyperframes" / "zoom"
    r = subprocess.run(["npx", "hyperframes", "snapshot", "--at", ",".join(f"{t:.3f}" for t in tempos), "--no-end",
                        "--output", str(pasta), "--json"], cwd=proj, capture_output=True, text=True)
    d = json.loads(r.stdout[r.stdout.index("{"):])
    frames = [Path(f["path"]) for f in sorted(d["frames"], key=lambda f: f["time"])]
    LADO = 480
    fonte = ImageFont.truetype(str(EFEITOS.parent / "fontes" / "jetbrains-mono" / "JetBrainsMono[wght].ttf"), 20)
    folha = Image.new("RGB", ((LADO + 10) * min(4, len(cortes)), (LADO + 10) * ((len(cortes) + 3) // 4)), (18, 18, 18))
    for i, (cid, k, box) in enumerate(cortes):
        q = Image.open(frames[k]).convert("RGB").resize((1080, 1920)).crop(box).resize((LADO, LADO), Image.LANCZOS)
        dr = ImageDraw.Draw(q)
        dr.rectangle((0, 0, LADO, 28), fill=(0, 0, 0))
        dr.text((6, 4), f"{cid} · zoom 2x da borda", fill=(255, 255, 255), font=fonte)
        folha.paste(q, ((i % 4) * (LADO + 10), (i // 4) * (LADO + 10)))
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
    ap.add_argument("--determinismo", action="store_true")
    ap.add_argument("--mostrar-fora", action="store_true")
    a = ap.parse_args()
    falhas = 0
    cenas = [c for c in CENAS if (not a.so or c[1] in a.so) and (a.mostrar_fora or c[0] != "vertigem_fora")]
    cache_rosto = {}
    for nome in a.marcas:
        marca_json = MARCAS[nome]
        marca = json.loads(marca_json.read_text(encoding="utf-8"))
        proj = EFEITOS / "_teste" / f"v3lote5pre-{nome}"
        if (proj / "cenas.json").exists():
            (proj / "cenas.json").unlink()                     # só as cenas desta rodada entram no index.html
        for cid, chave, caso, com_rec, ajustes in cenas:
            p = json.loads((EFEITOS / chave / "parametros.json").read_text(encoding="utf-8"))
            bruto, rec = bruto_e_recorte(caso)
            if caso not in cache_rosto:
                rosto, _ = mede_rosto(bruto, 7.9)
                cache_rosto[caso] = {"caixa": rosto["caixa"]} if caso == "aberto" else rosto
            p["rosto"] = cache_rosto[caso]
            p["midia"]["bruto"] = {"src": str(bruto), "de": DE}
            p["duracao"] = DUR
            alvo, sala = prerende(cid, chave, caso, com_rec, nome, marca_json)
            if chave == "codigo-na-tela":
                p["midia"]["codigo"] = {"src": str(alvo), "de": 0}
            else:
                p["midia"]["recorte"] = {"src": str(rec), "de": DE}
                p["midia"]["fundo"] = {"src": str(alvo)}
                p["sala"] = sala
                if cid == "vertigem_fora":
                    p["buraco_max_pct"] = 12                    # a folha mostra o aviso e a mancha
            p.update(ajustes)
            montar.monta(chave, p, marca, proj, cid)
            print(f"  ✓ {proj.name}: {cid} ({chave} sobre {caso}{'' if com_rec else ', sem recorte'}" + (f", buraco {sala['buraco_pct']}%" if sala else "") + ")")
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
    if a.determinismo:
        print("── determinismo do pré-render ──")
        d = MIDIA / "_det"
        d.mkdir(parents=True, exist_ok=True)
        bruto, rec = bruto_e_recorte("c03")
        hs = []
        for i in (1, 2):
            prerender.codigo_na_tela(bruto, rec, DE, DE, 2.0, MARCAS["prumo"], d / f"codigo{i}.mp4")
            hs.append(sha_quadros(d / f"codigo{i}.mp4"))
        print(f"  codigo-na-tela: {hs[0]} · {hs[1]} · {'IGUAIS' if hs[0] == hs[1] else 'DIFERENTES'}")
        bruto, rec = bruto_e_recorte("aberto")
        hf = []
        for i in (1, 2):
            prerender.sala_limpa(bruto, rec, DE, DE, 3.0, d / f"fundo{i}.png", forcar=True)
            hf.append(hashlib.sha256((d / f"fundo{i}.png").read_bytes()).hexdigest()[:16])
        print(f"  vertigem (fundo.png): {hf[0]} · {hf[1]} · {'IGUAIS' if hf[0] == hf[1] else 'DIFERENTES'}")
        falhas += hs[0] != hs[1] or hf[0] != hf[1]
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
