#!/usr/bin/env python3
# BLACK UNLEASHED · cardápio · teste do pacote publicado (OPR-144) · código original
"""Confere o pacote do `cardapio.py publicar`: todo código único, toda `previa`/`miniatura` aponta para arquivo que
existe, nenhum item sem nível, nada de caminho do Mac. Primeiro prova que a checagem pega cada erro (casos montados),
depois confere o pacote de verdade (01-Base/Cardapio/publicar, na gêmea) se ele existir.
Uso (da raiz do cofre): python3 .claude/skills/cardapio/teste_publicar.py [<pasta-do-pacote>]
"""
import json
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import publicar  # noqa: E402

falhas = 0


def ok(nome, cond):
    global falhas
    falhas += not cond
    print(("✅" if cond else "❌"), nome)


def item(cod, **kw):
    base = {"codigo": cod, "nome": "x", "aba": "video", "categoria": "c", "subcategoria": None, "quando_usar": "q",
            "onde": ".claude/skills/x", "tags": [], "precisa": None, "tipo_previa": "imagem",
            "previa": "previas/a.png", "miniatura": "previas/a.png", "publico": False, "nivel": "aluno"}
    base.update(kw)
    return base


with tempfile.TemporaryDirectory() as t:
    s = Path(t)
    (s / "previas").mkdir()
    (s / "previas/a.png").write_bytes(b"x")
    ok("pacote bom passa", publicar.verifica({"itens": [item("video:a"), item("video:b")]}, s) == [])
    ok("código repetido é pego", any("repetido" in p for p in publicar.verifica({"itens": [item("video:a"), item("video:a")]}, s)))
    ok("prévia que não existe é pega",
       any("previa" in p for p in publicar.verifica({"itens": [item("video:a", previa="previas/nao.png")]}, s)))
    ok("miniatura que não existe é pega",
       any("miniatura" in p for p in publicar.verifica({"itens": [item("video:a", miniatura="previas/nao.jpg")]}, s)))
    ok("item sem nível é pego", any("nivel" in p for p in publicar.verifica({"itens": [item("video:a", nivel="")]}, s)))
    ok("caminho do Mac é pego",
       any("Mac" in p for p in publicar.verifica({"itens": [item("video:a", onde="/Users/fulano/x")]}, s)))
    ok("prévia fora do pacote (..) é pega",
       any("previa" in p for p in publicar.verifica({"itens": [item("video:a", previa="../a.png")]}, s)))
    ok("código de banco é pego (aba duplicada fora)",
       any("banco" in p for p in publicar.verifica({"itens": [item("banco:premium:lut:x")]}, s)))
    ok("publico precisa ser true/false",
       any("publico" in p for p in publicar.verifica({"itens": [item("video:a", publico="sim")]}, s)))
    ok("chave da prévia vira pasta", publicar.chave("video:icone-3d:rocket", ".png") == "previas/video/icone-3d/rocket.png")

if len(sys.argv) > 1:
    pac = Path(sys.argv[1]).expanduser()
else:
    import importlib.util
    spec = importlib.util.spec_from_file_location("caminhos", AQUI.parent / "estudio-video" / "scripts" / "caminhos.py")
    cam = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cam)
    raiz = AQUI.parent.parent.parent
    try:
        pac = cam.pesado(raiz / "01-Base" / "Cardapio" / "publicar", raiz)
    except SystemExit:
        pac = raiz / "01-Base" / "Cardapio" / "publicar"
cat = pac / "catalogo.json"
if cat.exists():
    doc = json.loads(cat.read_text(encoding="utf-8"))
    prob = publicar.verifica(doc, pac)
    ok(f"pacote real ({doc['total']} itens) sem problema" + (f": {prob[:5]}" if prob else ""), not prob)
    cods = [c["codigo"] for c in doc["itens"]]
    ok("pacote real: todo código único", len(cods) == len(set(cods)))
    ok("pacote real: toda previa existe", all((pac / c["previa"]).is_file() for c in doc["itens"] if c["previa"]))
    ok("pacote real: nenhum item sem nível", all(c.get("nivel") for c in doc["itens"]))
    ok("pacote real: volume.md existe", (pac / "volume.md").is_file())
else:
    print(f"(sem pacote em {pac}: rode cardapio.py publicar para conferir o de verdade)")

print("✓ tudo certo" if not falhas else f"✗ {falhas} falha(s)")
sys.exit(1 if falhas else 0)
