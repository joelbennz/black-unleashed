# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Ensaio das legendas L1 a L16 da Unleashed v3 sobre brutos reais de teste.

Uso (só biblioteca padrão do Python + ffmpeg + npx hyperframes; não precisa do Python do motor):
  python3 teste_legendas.py [--marcas prumo black-unleashed teste-aurora] [--so fixa placa ...] [--folha] [--check]

Para cada marca, monta um projeto em efeitos/_teste/legendas-<marca>/ com uma cena por legenda, todas com o mesmo
arquivo de palavras (o parametros.json de exemplo de cada uma: frase curta, frase longa e frase com palavra-chave e
número), e roda o lint (e o check com --check). Com --folha, faz a folha da Prumo (_base/folha_legendas.mjs):
3 quadros por legenda (frase curta, longa, palavra-chave) sobre o bruto, com a caixa de olhos e boca, a conferência
de que nada da legenda cai sobre olhos e boca e a das bordas (primeiro e último quadro transparentes).

O rosto de cada bruto é o resumo do vídeo inteiro medido pelo scripts/rosto.py nos ensaios dos lotes 3 e 4
(constantes abaixo; troque se trocar o bruto). O recorte do L4 é o do lote 4 (_teste/lote4-midia/c03).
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

BRUTOS = ENSAIO / "checa-bruto" / "brutos"
MARCAS = {"prumo": EFEITOS / "exemplos" / "marca-ficticia-prumo.json",
          "black-unleashed": EFEITOS / "exemplos" / "marca-black-unleashed.json",
          "teste-aurora": EFEITOS / "exemplos" / "marca-teste-aurora.json"}
# rosto.json (resumo do vídeo inteiro) medido com scripts/rosto.py nos ensaios dos lotes 3 e 4
ROSTO = {
    "c04": {"caixa": [279, 517, 443, 604], "zona": [248, 421, 769, 1190], "topo_cabeca": 306, "queixo": 1190, "olhos_boca": [305, 641, 705, 1053]},
    # c09: horizontal com faixas desfocadas; vale só a caixa do rosto nítido (olhos_boca estimado da caixa, com folga)
    "c09": {"caixa": [462, 821, 144, 189], "topo_cabeca": 755, "queixo": 1031, "olhos_boca": [470, 850, 614, 1000]},
    "c03": {"caixa": [268, 511, 443, 609], "zona": [239, 421, 773, 1198], "topo_cabeca": 298, "queixo": 1198, "olhos_boca": [306, 645, 725, 1048]},
}
RECORTE_C03 = ENSAIO / "lote4-midia" / "c03" / "pecas" / "recorte" / "pessoa" / "pessoa.webm"
# (id da cena, legenda, bruto, sem recorte?)  · a ordem é a do ESPEC (L1 a L8)
CENAS = [("L1_fixa", "fixa", "c04", False), ("L2_placa", "placa", "c04", False),
         ("L3_minuscula", "minuscula-gigante", "c04", False), ("L4_peito", "peito-e-parede", "c03", False),
         ("L4_queda", "peito-e-parede", "c04", True), ("L5_vazada", "vazada", "c04", False),
         ("L6_ficha", "ficha-tecnica", "c04", False), ("L7_prompt", "prompt", "c04", False),
         ("L8_discreta", "discreta", "c04", False),
         ("L9_livro", "livro", "c04", False), ("L10_filme", "filme", "c04", False),
         ("L11_serifa", "serifa-alta", "c04", False), ("L12_calma", "calma-e-brilho", "c04", False),
         ("L13_caixa", "caixa-e-serifa", "c04", False), ("L14_humor", "painel-de-humor", "c04", False),
         ("L15_flutuante", "palavra-flutuante", "c09", False), ("L15_queda", "palavra-flutuante", "c04", False),
         ("L16_fliperama", "fliperama", "c04", False)]
# os 3 quadros da folha: (nome, tempo) · frase curta, frase longa, palavra-chave (no L6, o número dito)
QUADROS = [["curta", 0.95], ["longa", 3.45], ["chave", 6.45]]
QUADROS_L6 = [["curta", 0.95], ["longa", 3.45], ["chave", 7.35]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--marcas", nargs="*", default=list(MARCAS))
    ap.add_argument("--so", nargs="*")
    ap.add_argument("--folha", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    falhas = 0
    cenas = [c for c in CENAS if not a.so or c[1] in a.so]
    for nome in a.marcas:
        marca = json.loads(MARCAS[nome].read_text(encoding="utf-8"))
        proj = ENSAIO / f"legendas-{nome}"
        if (proj / "cenas.json").exists():
            (proj / "cenas.json").unlink()                     # só as cenas desta rodada entram no index.html
        for cid, chave, caso, sem_recorte in cenas:
            p = json.loads((EFEITOS / "legendas" / chave / "parametros.json").read_text(encoding="utf-8"))
            p["rosto"] = ROSTO[caso]
            p["_folha"] = {"bruto": str(BRUTOS / f"{caso}.mp4"), "quadros": QUADROS_L6 if chave == "ficha-tecnica" else QUADROS}
            if "midia" in p:
                if sem_recorte:
                    p.pop("midia")
                else:
                    p["midia"]["recorte"]["src"] = str(RECORTE_C03)
            montar.monta(f"legendas/{chave}", p, marca, proj, cid)
            print(f"  ✓ {proj.name}: {cid} (legendas/{chave} sobre {caso}{', sem recorte' if sem_recorte else ''})")
        r = subprocess.run(["npx", "hyperframes", "lint"], cwd=proj, capture_output=True, text=True)
        saida = (r.stdout + r.stderr).strip()
        print(f"── lint {proj.name} ──\n" + "\n".join(l for l in saida.splitlines() if "skills" not in l and "Run: npx" not in l)[-3000:])
        falhas += r.returncode != 0
        if a.check:
            r = subprocess.run(["npx", "hyperframes", "check"], cwd=proj, capture_output=True, text=True)
            print(f"── check {proj.name} ──\n" + (r.stdout + r.stderr)[-3000:])
            falhas += r.returncode != 0
        if a.folha and nome == "prumo":
            (proj / "folha").mkdir(exist_ok=True)
            n = len(list((proj / "folha").glob("folha-v*.jpg"))) + 1
            r = subprocess.run(["node", str(AQUI / "folha_legendas.mjs"), str(proj), str(proj / "folha" / f"folha-v{n:03d}.jpg"),
                                f"legendas L1 a L16 · {marca.get('nome', nome)}"])
            falhas += r.returncode != 0
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
