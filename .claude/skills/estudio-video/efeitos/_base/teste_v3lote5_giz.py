# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Ensaio do lote 5 da Unleashed v3, Via B: contorno-de-giz (ESPEC §37) e vidro-na-parede (§39).

Uso (com o Python do motor, que tem cv2, numpy, PIL e o LiteRT do recorte):
  $PY teste_v3lote5_giz.py [--marcas prumo black-unleashed teste-aurora] [--so <efeito> ...] [--folha] [--check]

1. Recorte da pessoa: scripts/recorte_cena.py (MediaPipe), no mesmo cache do lote 4 (_teste/lote4-midia/<caso>/).
2. Pré-render do contorno-de-giz: _base/giz_prerender.py (OpenCV), em _teste/v3lote5-midia/<caso>/giz.json.
3. Para cada marca, monta _teste/v3lote5giz-<marca>/ e roda o lint (e o check com --check). Com --folha, na Prumo:
   folha de quadros (folha.py: confere as bordas) + zoom 2x da borda do contorno.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
EFEITOS = AQUI.parent
sys.path.insert(0, str(AQUI))
import montar  # noqa: E402
import teste_v2lote2  # noqa: E402
from teste_lote3 import BRUTOS, MARCAS, mede_rosto  # noqa: E402
from teste_lote4 import recorte  # noqa: E402

MIDIA = EFEITOS / "_teste" / "v3lote5-midia"
CENAS = [
    ("giz_medio", "contorno-de-giz", "c03", {}),
    ("giz_aberto", "contorno-de-giz", "c09", {}),
    ("vidro_medio", "vidro-na-parede", "c03", {}),
    ("vidro_aberto", "vidro-na-parede", "c09", {}),
]
teste_v2lote2.ZOOM["contorno-de-giz"] = ("contorna", 1.8)
teste_v2lote2.ZOOM["vidro-na-parede"] = ("entra", 1.2)


def prepara(chave, p, caso, rosto, ajustes):
    p["midia"]["bruto"]["src"] = str(BRUTOS / f"{caso}.mp4")
    p["rosto"] = rosto
    rec = recorte(caso, 7.9)
    if "recorte" in p["midia"]:
        p["midia"]["recorte"]["src"] = str(rec)
    if chave == "vidro-na-parede":
        p["midia"]["quadro"]["src"] = str(BRUTOS / f"{caso}.mp4")
        p["midia"]["quadro"]["t"] = p["T"]["entra"] + 1.0
    if chave == "contorno-de-giz":
        alvo = MIDIA / caso / "giz.json"
        alvo.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([sys.executable, str(AQUI / "giz_prerender.py"), str(rec), "--saida", str(alvo), "--dur", str(p["duracao"])], check=True)
        p["incluir_json"] = {"giz": str(alvo)}
    p.update(ajustes)
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--marcas", nargs="*", default=list(MARCAS))
    ap.add_argument("--so", nargs="*")
    ap.add_argument("--folha", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    cache, falhas = {}, 0
    cenas = [c for c in CENAS if (not a.so or c[1] in a.so) and (EFEITOS / c[1] / "efeito.html").exists()]
    chaves = sorted({c[1] for c in cenas})
    for nome in a.marcas:
        marca = json.loads(MARCAS[nome].read_text(encoding="utf-8"))
        proj = EFEITOS / "_teste" / f"v3lote5giz-{nome}"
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
            print(f"  ✓ {proj.name}: {cid} ({chave} sobre {caso})")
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
            teste_v2lote2.zoom(proj)
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
