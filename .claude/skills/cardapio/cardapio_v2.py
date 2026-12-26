#!/usr/bin/env python3
"""Cardápio v2 (OPR-170/OPR-183): junta o mapeamento (macro, sub, subgrupo, banco, formato, clima) ao catálogo do `publicar`.

- `enriquecer(catalogo, mapeamento)` devolve o catálogo com os campos novos em cada item (os antigos ficam; a aba antiga
  do aluno continua funcionando) e dois blocos novos: `cards_icone_3d` (351 cards com 4 estilos) e `v2` (contagens).
- `nome_curto` = nome limpo para o card (o `nome` original fica, o `busca` e o contrato seguem usando ele).
- Uso: `python3 cardapio.py v2 [--catalogo <catalogo.json>]` grava o catálogo enriquecido no mesmo arquivo (idempotente).
Só lê o mapeamento (`01-Base/Cardapio/v2/mapeamento.json`); não sobe nada."""
import json
import re
import unicodedata
from pathlib import Path

FORMATOS = r"(?:png|webm|svg|mp4|mov|mp3|wav|jpg|jpeg|webp|gif)"
MAX_NOME = 44


def _cap(s):
    s = s.strip(" -·:;,")
    return s[:1].upper() + s[1:] if s else s


def _slug_bonito(s):
    s = re.sub(rf"\.{FORMATOS}\b", "", s, flags=re.I)
    s = re.sub(r"\bfs\s*\d{4,}\b", "", s, flags=re.I)          # id de banco externo (freesound)
    s = re.sub(r"\b\d{6,}\b", "", s)                          # id numérico longo
    s = re.sub(r"(?<=[A-Za-zÀ-ú0-9])[-_](?=[A-Za-zÀ-ú0-9])", " ", s)
    return re.sub(r"\s{2,}", " ", s).strip(" -·:;,")


def _corta(s, limite=MAX_NOME):
    if len(s) <= limite:
        return s
    i = s.rfind(" ", 0, limite)
    return s[:i if i >= 12 else limite].rstrip(" ,·-:")


def _numeros_finais(s):
    m = re.search(r"((?:\b\d{1,3}\b[\s-]*){1,2})$", s.strip())
    return re.sub(r"[\s-]+", " ", m.group(1)).strip() if m else ""


SECOES_PAGINA = {"topo", "captura", "chamada", "benefícios", "depoimentos", "preço", "perguntas", "fundos", "textos",
                 "contadores", "comparativo", "selos", "menu", "rodapé", "ícones", "faixa", "rolagem", "animações"}


def _partes(n):
    """(a, b) quando o nome é 'descrição: arquivo' ou 'descrição · arquivo'; senão None."""
    if " · " in n and ":" not in n.split(" · ")[0]:
        a, b = n.split(" · ", 1)
        if (re.search(r"\d", b) or b.lower().startswith(("acervo", "fs "))) and not re.search(r"\d", a):
            return a.strip(), b.strip(), True        # descrição + arquivo
        return a.strip(), b.strip(), False           # título/arquivo + descrição
    if ": " in n:
        a, b = n.rsplit(": ", 1)
        return re.sub(r"\s*\([^)]*\)\s*", " ", a).strip().replace(": ", " · "), b.strip(), True
    return None


def familia(nome):
    p = _partes(nome)
    return p[0].lower() if p and p[2] else None


def nome_curto(nome, macro=None, fam=None):
    """Tira o que é de arquivo/origem do nome. Só deixa o que distingue o item."""
    n = (nome or "").strip()
    if not n:
        return n
    n = re.sub(rf"\s*\((?:{FORMATOS})(?:[^)]*)\)\s*$", "", n, flags=re.I)      # "(WebM com transparência)" sai
    m = re.match(r"^(.*?)\s*\(([^()]{3,44})\)\s*$", n)
    if m and (len(m.group(1)) > 22 or re.search(r"\d", m.group(2))):               # "Descrição longa (nome do arquivo 12)"
        return _cap(_corta(_slug_bonito(m.group(2))))
    p = _partes(n)
    if p:
        a, b, arq = p
        if macro == "Página" and a.lower() in SECOES_PAGINA:
            return _cap(_corta(_slug_bonito(b)))
        if arq:
            b = _slug_bonito(b)
            num = _numeros_finais(b)
            if len(a) > 30 and "," in a:
                a = a.split(",")[0]
            if num and fam and fam.get(a.lower(), 0) > 6:        # família grande: o número distingue
                return _cap(_corta(f"{a} {num}"))
            if b and b.lower() not in a.lower():
                return _cap(_corta(f"{a} · {b}"))
            return _cap(_corta(a))
        return _cap(_corta(f"{_slug_bonito(a)} · {b}"))
    return _cap(_corta(_slug_bonito(n)))


def enriquecer(cat, mapa):
    mi = {i["codigo"]: i for i in mapa["itens"]}
    sons = {}
    for i in mapa["itens"]:
        if i.get("destino") == "ligado" and i.get("ligado_a"):
            sons[i["ligado_a"]] = sons.get(i["ligado_a"], 0) + 1
    por_cod = {it["codigo"]: it for it in cat["itens"]}
    fam = {}
    for it in cat["itens"]:
        m = mi.get(it["codigo"])
        if m and m.get("destino") == "card" and familia(it["nome"]):
            fam[familia(it["nome"])] = fam.get(familia(it["nome"]), 0) + 1
    vistos = {}
    for it in cat["itens"]:
        m = mi.get(it["codigo"])
        if not m:
            continue
        for k in ("macro", "sub", "subgrupo", "banco", "formato", "clima", "destino", "agrupado_em", "estilo", "ligado_a"):
            if m.get(k) is not None:
                it["v2_" + k if k in ("destino", "estilo") else k] = m[k]
            else:
                it.pop(k, None)
        if m.get("tags"):
            it["tags"] = sorted(set(it.get("tags") or []) | set(m["tags"]))
        if it["codigo"] in sons:
            it["sons_casados"] = sons[it["codigo"]]
        if m.get("destino") == "card":
            it["nome_curto"] = nome_curto(it["nome"], m.get("macro"), fam)
            chave = (m["macro"], m["sub"], m.get("subgrupo"), it["nome_curto"].lower())
            vistos.setdefault(chave, []).append(it)
    for lst in vistos.values():                              # nomes iguais no mesmo grupo: 2, 3… (o código continua único)
        for j, it in enumerate(lst[1:]):
            it["nome_curto"] = f"{it['nome_curto']} ({'bcdefghijklmnop'[j % 15]})"
    icones = []
    for c in mapa.get("cards_icone_3d", []):
        presentes = {e: cod for e, cod in c["codigos_por_estilo"].items() if cod in por_cod}
        if not presentes:
            continue
        icones.append({"codigo": c["codigo"], "nome": c["nome"], "nome_curto": c["nome"], "macro": "Elementos", "sub": "Ícones 3D",
                       "subgrupo": c.get("subgrupo"), "banco": c.get("banco", "simples"), "formato": "pack",
                       "estilos": [e for e in c["estilos"] if e in presentes], "codigos_por_estilo": presentes})
    cat["cards_icone_3d"] = icones
    cont = {}
    for it in cat["itens"]:
        if it.get("v2_destino") == "card":
            k = f"{it['macro']}|{it['sub']}"
            cont[k] = cont.get(k, 0) + 1
    cont["Elementos|Ícones 3D"] = cont.get("Elementos|Ícones 3D", 0) + len(icones)
    cat["v2"] = {"versao": 2, "ticket": "OPR-183", "contagens": cont, "cards": sum(cont.values()),
                 "b_roll": sum(1 for it in cat["itens"] if "b-roll" in (it.get("tags") or []))}
    return cat


def cmd_v2(cardapio, a):
    raiz = cardapio.RAIZ
    mapa = json.loads((raiz / "01-Base" / "Cardapio" / "v2" / "mapeamento.json").read_text(encoding="utf-8"))
    p = Path(a.catalogo).expanduser() if a.catalogo else cardapio.fisico("01-Base/Cardapio/publicar") / "catalogo.json"
    cat = json.loads(p.read_text(encoding="utf-8"))
    cat = enriquecer(cat, mapa)
    p.write_text(json.dumps(cat, ensure_ascii=False), encoding="utf-8")
    print(f"✓ {p}: {cat['v2']['cards']} cards ({len(cat['cards_icone_3d'])} ícones 3D com estilos), {len(cat['itens'])} itens")
    return 0


def carregar_catalogo_v2(cardapio):
    """Usado pelo `gerar`: catálogo do `publicar` já enriquecido (enriquece na hora se ainda não estiver)."""
    raiz = cardapio.RAIZ
    p = cardapio.fisico("01-Base/Cardapio/publicar") / "catalogo.json"
    cat = json.loads(p.read_text(encoding="utf-8"))
    if "v2" not in cat:
        mapa = json.loads((raiz / "01-Base" / "Cardapio" / "v2" / "mapeamento.json").read_text(encoding="utf-8"))
        cat = enriquecer(cat, mapa)
    return cat, p.parent


# ---------------------------------------------------------------- Cardapio.html (cofre)

CAMPOS_ENGINE = ("codigo", "nome", "nome_curto", "aba", "macro", "sub", "subgrupo", "banco", "formato", "clima", "tags", "sons_casados",
                 "tipo_previa", "previa", "miniatura", "alfa", "v", "v2_destino", "o_que_faz", "quando_usar")


def _rgba(hexa, a):
    h = hexa.lstrip("#")[:6]
    return f"rgba({int(h[0:2], 16)},{int(h[2:4], 16)},{int(h[4:6], 16)},{a})"


def cmd_gerar(cardapio, a):
    """OPR-183: `gerar` = Edit Unleashed completo (EditUnleashed.html) + Cardapio.html como redirecionamento (alias). Não publica."""
    import subprocess, sys
    raiz = cardapio.RAIZ
    em = Path(a.saida).expanduser() if a.saida else raiz / "01-Base" / "Cardapio" / "EditUnleashed.html"
    if not em.is_absolute():
        em = raiz / em
    rc = subprocess.run([sys.executable, str(raiz / "01-Base/Cardapio/v2/_fonte/build_em_completo.py"), "--saida", str(em)]).returncode
    if rc:
        return rc
    if not a.saida:
        red = em.parent / "Cardapio.html"
        if red.exists() and "EditUnleashed.html" not in red.read_text(encoding="utf-8", errors="ignore")[:2000]:
            import datetime, shutil
            bk = em.parent / "_backup"
            bk.mkdir(exist_ok=True)
            shutil.copy2(red, bk / f"Cardapio-{datetime.datetime.now():%Y%m%d-%H%M%S}.html")
        red.write_text('<!doctype html><meta charset="utf-8"><title>Edit Unleashed</title><meta http-equiv="refresh" content="0;url=EditUnleashed.html"><a href="EditUnleashed.html">O Cardápio agora é o Edit Unleashed</a><script>location.replace("EditUnleashed.html"+location.search)</script>', encoding="utf-8")
    if a.abrir:
        subprocess.run(["open", str(em)])
    return 0


def cmd_gerar_v2_antigo(cardapio, a):
    """(OPR-183, antes do Edit Unleashed) `cardapio.py gerar`: Cardapio.html no desenho v2 (um arquivo só; as prévias são arquivos ao lado, em publicar/previas)."""
    import datetime
    import os
    import shutil
    import subprocess
    import urllib.parse
    aqui = Path(__file__).resolve().parent
    cat, pasta_pub = carregar_catalogo_v2(cardapio)
    marca_p = cardapio.acha_marca(a.marca)
    marca = json.loads(marca_p.read_text(encoding="utf-8"))
    T = cardapio.tema(marca)
    saida = Path(a.saida).expanduser() if a.saida else cardapio.RAIZ / "01-Base" / "Cardapio" / "Cardapio.html"
    if not saida.is_absolute():
        saida = cardapio.RAIZ / saida
    base = urllib.parse.quote(os.path.relpath(pasta_pub, saida.parent).replace(os.sep, "/"))
    itens = [{k: it[k] for k in CAMPOS_ENGINE if it.get(k) is not None} for it in cat["itens"] if it.get("v2_destino") != "ligado" and it.get("macro")]
    dados = {"itens": itens, "icones": cat["cards_icone_3d"], "contagens": cat["v2"]["contagens"]}
    js = json.dumps(dados, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    css = (aqui / "v2" / "engine.css").read_text(encoding="utf-8")
    dest = T["destaque"]
    css += f"\n.cv2{{--acc:{dest};--acc-ink:{T['sobre_destaque']};--acc-soft:{_rgba(dest, .14)}}}\n"
    modelo = (aqui / "v2" / "modelo.html").read_text(encoding="utf-8")
    html = (modelo.replace("%%CSS%%", css).replace("%%ENGINE%%", (aqui / "v2" / "engine.js").read_text(encoding="utf-8"))
            .replace("%%MARCA%%", cardapio.esc(marca.get("nome", ""))).replace("%%BASE%%", base)
            .replace("%%GERADO%%", f"{datetime.datetime.now():%d/%m/%Y %H:%M}").replace("%%DADOS%%", js))
    saida.parent.mkdir(parents=True, exist_ok=True)
    if saida.exists():                                  # nunca apaga: a versão anterior vai para _backup/
        bk = cardapio.caminhos.pesado(saida.parent / "_backup", cardapio.RAIZ)
        bk.mkdir(parents=True, exist_ok=True)
        shutil.copy2(saida, bk / f"{saida.stem}-{datetime.datetime.fromtimestamp(saida.stat().st_mtime):%Y%m%d-%H%M%S}.html")
    saida.write_text(html, encoding="utf-8")
    print(f"✓ {saida}  ({cat['v2']['cards']} cards, prévias em {pasta_pub}, {saida.stat().st_size / 1e6:.1f} MB)")
    if a.abrir:
        subprocess.run(["open", str(saida)])
    return 0
