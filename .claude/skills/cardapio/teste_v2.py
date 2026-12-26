#!/usr/bin/env python3
"""OPR-183: teste do v2 (nome_curto, enriquecer, gerar). Rode da raiz do cofre: python3 .claude/skills/cardapio/teste_v2.py"""
import json, subprocess, sys, tempfile
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import cardapio_v2 as v
ok = falhas = 0
def confere(n, c, d=""):
    global ok, falhas
    if c: ok += 1; print("ok  ", n)
    else: falhas += 1; print("FALHA", n, d)
confere("parêntese de arquivo vira o nome", v.nome_curto("Reflexo de lente (flare) (flare 34)") == "Flare 34")
confere("formato sai do nome", v.nome_curto("Prédio 3D em argila (PNG)") == "Prédio 3D em argila")
confere("seção da página sai do nome", v.nome_curto("Preço: tabela", "Página") == "Tabela")
confere("id longo sai", "1619087" not in v.nome_curto("Queima colorida de filme antigo (orange film reel with grunge 1619087)"))
confere("nome simples não muda", v.nome_curto("Órbita de reels") == "Órbita de reels")
confere("limite de tamanho", len(v.nome_curto("Moldura de filme (Kodak) com a janela transparente (" + "x" * 40 + ")")) <= 46)
raiz = AQUI.parents[2]
mapa = json.loads((raiz / "01-Base/Cardapio/v2/mapeamento.json").read_text(encoding="utf-8"))
cat = {"itens": [{"codigo": i["codigo"], "nome": i["nome"]} for i in mapa["itens"]]}
cat = v.enriquecer(cat, mapa)
cards = [i for i in cat["itens"] if i.get("v2_destino") == "card"]
# OPR-183/230: base do mapeamento = 2.744 cards (2.385 + 359 ícones); o Edit Unleashed final soma +80 fichas awesome-opus = 2.824
confere("2.744 cards no mapeamento (2.385 + 359 ícones)", len(cards) + len(cat["cards_icone_3d"]) == 2744, f"{len(cards)}+{len(cat['cards_icone_3d'])}")
confere("ícones 3D: 352 com 4 estilos, 7 com 1 estilo", sorted(len(c["estilos"]) for c in cat["cards_icone_3d"]).count(4) == 352 and all(len(c["estilos"]) in (1, 4) for c in cat["cards_icone_3d"]))
confere("todo card tem macro, sub e nome_curto", all(c.get("macro") and c.get("sub") and c.get("nome_curto") for c in cards))
confere("nenhum nome de categoria de origem", not any(x in json.dumps([c["sub"] for c in cards]).lower() for x in ("studio", "peças unleashed", "efeitos com você")))
confere("nome_curto até 48", all(len(c["nome_curto"]) <= 48 for c in cards))
with tempfile.TemporaryDirectory() as t:
    r = subprocess.run([sys.executable, str(AQUI / "cardapio.py"), "gerar", "--saida", f"{t}/Cardapio.html"], capture_output=True, text=True, cwd=raiz)
    h = Path(f"{t}/Cardapio.html")
    confere("gerar roda e cria o HTML", r.returncode == 0 and h.exists(), r.stderr[-300:])
    if h.exists():
        s = h.read_text(encoding="utf-8")
        confere("HTML final com 2.824 cards e acento índigo (#FF2D3A)", s.count('"codigo":"') >= 2824 and "--acc:#FF2D3A" in s)
        confere("HTML traz Edit Unleashed, dados e prévias reais", "const DATA=[" in s and "const PREV=" in s and "function tocaVideo" in s and "%%" not in s and "__TOTAL" not in s and "Cardápio" not in s.split("<script>")[0])
print(f"\n{ok} ok, {falhas} falha(s)")
sys.exit(1 if falhas else 0)
