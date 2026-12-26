# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Ensaio do lote 5 da Unleashed v3, parte rastreio e física: etiqueta-que-segue (§33) e pilha-de-palavras (§36).

Uso (com o Python do motor, que tem cv2, numpy e PIL):
  $PY teste_v3lote5_rastreio.py [--marcas prumo black-unleashed teste-aurora] [--so <efeito> ...] [--folha] [--check]

1. Rastreio do rosto quadro a quadro de cada bruto usado (_base/rastreio.py), com cache em efeitos/_teste/v3lote5-midia/.
2. Para cada marca, monta um projeto em efeitos/_teste/v3lote5-rastreio-<marca>/ e roda o lint (e o check com --check).
   A pilha-de-palavras roda a física no montar.py (semente fixa) e o ensaio confere que duas rodadas dão o MESMO resultado.
3. Casos de "não entra" (plano médio sem lado livre, na pilha) precisam falhar com a mensagem certa: se montarem, é erro.
4. Com --folha, na Prumo, a folha de quadros (_base/folha.py: quadros + conferência das bordas, 1º e último transparentes).
Sem recorte nestes dois efeitos: não há folha de zoom da borda.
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
import pilha_fisica  # noqa: E402
import rastreio  # noqa: E402
from teste_lote3 import BRUTOS, MARCAS, mede_rosto  # noqa: E402

MIDIA = EFEITOS / "_teste" / "v3lote5-midia"
DUR = 5.0
# (id da cena, efeito, bruto, ajustes, erro esperado (trecho da mensagem) ou None)
CENAS = [
    ("etq_bone_medio", "etiqueta-que-segue", "c03", {"onde": "bone"}, None),
    ("etq_peito_medio", "etiqueta-que-segue", "c04", {"onde": "peito", "texto": "Ana, gestora de tráfego"}, None),
    ("etq_lado_aberto", "etiqueta-que-segue", "c09", {"onde": "ao-lado", "texto": "sou eu", "fundo": "panel"}, None),
    ("etq_bone_aberto", "etiqueta-que-segue", "c09", {"onde": "bone", "texto": "gestora de tráfego"}, None),
    ("pilha_aberto", "pilha-de-palavras", "c09", {}, None),
    ("pilha_medio", "pilha-de-palavras", "c03", {}, "sem espaço ao lado da cabeça"),   # §36: queixo/cabeça sem lado livre = não entra
]


def rastro_de(caso):
    alvo = MIDIA / f"rastro-{caso}.json"
    if alvo.exists():
        return json.loads(alvo.read_text())
    MIDIA.mkdir(parents=True, exist_ok=True)
    r = rastreio.rastro(BRUTOS / f"{caso}.mp4", 0.0, DUR)
    alvo.write_text(json.dumps(r))
    return r


def prepara(chave, p, caso, rosto, ajustes):
    p["midia"]["bruto"]["src"] = str(BRUTOS / f"{caso}.mp4")
    p["rosto"] = rosto
    p["rastro"] = rastro_de(caso)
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
    cenas = [c for c in CENAS if not a.so or c[1] in a.so]
    for nome in a.marcas:
        marca = json.loads(MARCAS[nome].read_text(encoding="utf-8"))
        proj = EFEITOS / "_teste" / f"v3lote5-rastreio-{nome}"
        if (proj / "cenas.json").exists():
            (proj / "cenas.json").unlink()                     # só as cenas desta rodada entram no index.html
        for cid, chave, caso, ajustes, esperado in cenas:
            p = json.loads((EFEITOS / chave / "parametros.json").read_text(encoding="utf-8"))
            if caso not in cache:
                rosto, _ = mede_rosto(BRUTOS / f"{caso}.mp4", 7.9)
                if caso == "c09":                              # como nos lotes 2 e 4: no c09 vale só a caixa
                    rosto = {"caixa": rosto["caixa"]}
                cache[caso] = rosto
            p = prepara(chave, p, caso, cache[caso], ajustes)
            try:
                montar.monta(chave, p, marca, proj, cid)
            except SystemExit as e:
                msg = str(e)
                if esperado and esperado in msg:
                    print(f"  ✓ {proj.name}: {cid} ({chave} sobre {caso}) NÃO ENTRA, como esperado: {msg[:140]}")
                    continue
                print(f"  ✗ {cid}: {msg}")
                falhas += 1
                continue
            if esperado:
                print(f"  ✗ {cid}: era para NÃO entrar ({esperado}) e montou")
                falhas += 1
                continue
            extra = ""
            if chave == "pilha-de-palavras":                   # duas rodadas, mesmo resultado
                T = {k: v for k, v in p["T"].items()}
                M = montar.normaliza_marca(marca, False)
                h = [hashlib.md5(json.dumps(pilha_fisica.simula(p, T, M), sort_keys=True).encode()).hexdigest() for _ in range(2)]
                par = json.loads((proj / "compositions" / cid / "index.html").read_text(encoding="utf-8").split("const P = ")[1].split(";\n")[0])
                h3 = hashlib.md5(json.dumps({k: v for k, v in par["simulacao"].items() if k != "assinatura"}, sort_keys=True).encode()).hexdigest()
                ok = h[0] == h[1] == h3
                falhas += not ok
                extra = f" · física igual em 2 rodadas e no montado: {'SIM' if ok else 'NÃO'} ({h[0][:8]}) · {par['simulacao']['relatorio']}"
            print(f"  ✓ {proj.name}: {cid} ({chave} sobre {caso}){extra}")
        r = subprocess.run(["npx", "hyperframes", "lint"], cwd=proj, capture_output=True, text=True)
        saida = (r.stdout + r.stderr).strip()
        print(f"── lint {proj.name} ──\n" + "\n".join(l for l in saida.splitlines() if "skills" not in l and "Run: npx" not in l)[-3000:])
        falhas += r.returncode != 0
        if a.check:
            r = subprocess.run(["npx", "hyperframes", "check"], cwd=proj, capture_output=True, text=True)
            print(f"── check {proj.name} ──\n" + (r.stdout + r.stderr)[-3000:])
            # o efeito que dá erro em JS some em silêncio no render: o relatório do check guarda a mensagem
            rel = sorted((proj / ".hyperframes" / "artifacts" / "checks").glob("*.json"), key=lambda f: f.stat().st_mtime)[-1:]
            msgs = sorted(set(re.findall(r"(?:etiqueta-que-segue|pilha-de-palavras): [^\"]*", rel[0].read_text(encoding="utf-8")))) if rel else []
            for m in msgs:
                print(f"  ⚠ do efeito: {m}")
            ruins = [m for m in msgs if re.search(r"não entra|encostada|sai da zona|sem rastro|sem P.simulacao|sem texto|desconhecido", m)]
            falhas += len(ruins)
            # first_frame_empty / dead_stretch / film_silent são avisos próprios de sobreposição com alfa e mudo (iguais nos outros lotes)
        if a.folha and nome == "prumo":
            r = subprocess.run([sys.executable, str(AQUI / "folha.py"), str(proj)])
            falhas += r.returncode != 0
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
