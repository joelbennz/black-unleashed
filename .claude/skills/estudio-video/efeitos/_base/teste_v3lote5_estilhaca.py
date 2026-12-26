# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Ensaio do quadro-estilhaca (ESPEC §35, Unleashed v3 lote 5) sobre os brutos de _teste/checa-bruto/.

Uso (com o Python do motor, que tem cv2, numpy e PIL; precisa de node, ffmpeg e do Chrome do hyperframes):
  $PY teste_v3lote5_estilhaca.py [--marcas prumo black-unleashed teste-aurora] [--folha] [--check] [--refaz]

1. Mede o rosto de cada bruto (mesmo detector do scripts/rosto.py), com a trilha quadro a quadro.
2. Pré-render do estilhaço (_base/estilhaca_prerender.mjs, three.js local) por marca e por cena, em
   efeitos/_teste/v3lote5-estilhaca-<marca>/pecas/estilhaca/<cena>/ (cache: refeito só com --refaz).
3. Monta as cenas com o montar.py, roda o lint (e o check com --check). Com --folha, na Prumo: folha de quadros
   (_base/folha.py: confere que o primeiro e o último quadro são o bruto).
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
from teste_lote3 import BRUTOS, MARCAS, mede_rosto  # noqa: E402

CENAS = [("estilhaca_medio", "c03", {}), ("estilhaca_aberto", "c09", {})]
CHAVE = "quadro-estilhaca"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--marcas", nargs="*", default=list(MARCAS))
    ap.add_argument("--folha", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--refaz", action="store_true")
    a = ap.parse_args()
    cache, falhas = {}, 0
    for nome in a.marcas:
        marca_p = MARCAS[nome]
        marca = json.loads(marca_p.read_text(encoding="utf-8"))
        proj = EFEITOS / "_teste" / f"v3lote5-estilhaca-{nome}"
        if (proj / "cenas.json").exists():
            (proj / "cenas.json").unlink()
        for cid, caso, ajustes in CENAS:
            p = json.loads((EFEITOS / CHAVE / "parametros.json").read_text(encoding="utf-8"))
            if caso not in cache:
                rosto, trilha = mede_rosto(BRUTOS / f"{caso}.mp4", 7.9)
                if caso == "c09":                     # horizontal com faixas desfocadas: vale só a caixa (como no lote 4)
                    rosto = {"caixa": rosto["caixa"]}
                cache[caso] = (rosto, trilha)
            rosto, trilha = cache[caso]
            p["midia"]["bruto"]["src"] = str(BRUTOS / f"{caso}.mp4")
            p["rosto"], p["trilha_rosto"] = rosto, trilha
            p.update(ajustes)
            saida = proj / "pecas" / "estilhaca" / cid
            if a.refaz or not (saida / "estilhaco.webm").exists():
                tmp = saida.parent / f"{cid}.params.json"
                saida.mkdir(parents=True, exist_ok=True)
                tmp.write_text(json.dumps(p, ensure_ascii=False), encoding="utf-8")
                r = subprocess.run(["node", str(AQUI / "estilhaca_prerender.mjs"), "--params", str(tmp), "--marca", str(marca_p),
                                    "--saida", str(saida)], text=True, capture_output=True)
                print((r.stdout + r.stderr).strip()[-600:])
                falhas += r.returncode != 0
                tmp.unlink(missing_ok=True)
            p["midia"]["estilhaco"]["src"] = str(saida / "estilhaco.webm")
            montar.monta(CHAVE, p, marca, proj, cid)
            print(f"  ✓ {proj.name}: {cid} ({CHAVE} sobre {caso}, rosto {rosto['caixa']})")
        r = subprocess.run(["npx", "hyperframes", "lint"], cwd=proj, capture_output=True, text=True)
        saida_l = (r.stdout + r.stderr).strip()
        print(f"── lint {proj.name} ──\n" + "\n".join(l for l in saida_l.splitlines() if "skills" not in l and "Run: npx" not in l)[-3000:])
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
