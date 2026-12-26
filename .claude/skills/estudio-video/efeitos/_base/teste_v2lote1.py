# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Ensaio do lote 1 da Unleashed v2: os 5 efeitos de sobreposição com alfa, sem recorte (ESPEC §9 a §13).

Uso (com o Python do motor, que tem cv2, numpy e PIL):
  $PY teste_v2lote1.py [--marcas prumo black-unleashed teste-aurora] [--so <efeito> ...] [--folha] [--check]

Para cada marca, monta um projeto em efeitos/_teste/v2lote1-<marca>/ com as cenas abaixo sobre os brutos de
efeitos/_teste/checa-bruto/brutos/ (rosto medido aqui pelo mesmo detector do scripts/rosto.py) e roda o lint
(e o check com --check). Com --folha, na Prumo: folha de quadros (_base/folha.py, que põe cada quadro sobre o
bruto e confere as bordas: primeiro e último quadro 100% transparentes).
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
EFEITOS = AQUI.parent
sys.path.insert(0, str(AQUI))
sys.path.append(str(EFEITOS.parent / "scripts"))   # caminhos.py; depois do _base, que também tem montar.py
import caminhos  # noqa: E402
ENSAIO = caminhos.ensaio()   # efeitos/_teste mora no acervo (gêmea); sem acervo, na skill como antes
import montar  # noqa: E402
from teste_lote3 import BRUTOS, MARCAS, mede_rosto  # noqa: E402

# (id da cena, efeito, bruto, ajustes de ensaio)
CENAS = [
    ("comenta_medio", "comenta-palavra", "c04", {}),
    ("comenta_close", "comenta-palavra", "c01", {}),
    ("numero_medio", "numero-gigante", "c04", {}),
    ("numero_close", "numero-gigante", "c02", {}),
    ("gancho_medio", "gancho-espalhado", "c03", {}),
    ("gancho_aberto", "gancho-espalhado", "c09", {"escurece": True}),
    ("contador_bolinha", "contador-de-itens", "c04", {}),
    ("contador_pilula", "contador-de-itens", "c03", {"modo": "pilula"}),
    ("metodo", "metodo-no-cartao", "c04", {}),
]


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
        proj = ENSAIO / f"v2lote1-{nome}"
        if (proj / "cenas.json").exists():
            (proj / "cenas.json").unlink()                     # só as cenas desta rodada entram no index.html
        for cid, chave, caso, ajustes in cenas:
            p = json.loads((EFEITOS / chave / "parametros.json").read_text(encoding="utf-8"))
            bruto = BRUTOS / f"{caso}.mp4"
            if caso not in cache:
                rosto, _ = mede_rosto(bruto, p["duracao"])
                if caso == "c09":
                    rosto = {"caixa": rosto["caixa"]}          # c09: faixas desfocadas do mesmo plano (ver teste_v2lote2)
                cache[caso] = rosto
            p["rosto"] = cache[caso]
            p.setdefault("midia", {})["bruto"] = {"src": str(bruto), "de": 0}   # só para a folha pôr o quadro por baixo
            p.update(ajustes)
            montar.monta(chave, p, marca, proj, cid)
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
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
