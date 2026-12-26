"""Formato 100% animado: troca os tokens de fábrica do sistema.js e da cena.html pelos da marca do projeto.

Chamado pelo preparar.py depois de copiar o kit. A marca é o `marca.json` do projeto (o mesmo dos efeitos:
`efeitos/marca.schema.json`). Sem ele, o vídeo sairia com a paleta e a fonte de fábrica, que não são do cliente.

    aplica(<projeto>, <marca.json>)  -> lista de fontes para o fonts.mjs ("Família:pesos")

Só troca cor e família de fonte; não muda desenho, tempo nem movimento. Só biblioteca padrão.
"""
import json
import re
from pathlib import Path

# Tokens de fábrica (sistema.js e cena.html) -> papel na marca.
FABRICA = {
    "bg": "#0c0c0c", "panel": "#171514", "line": "#2a2624", "ink": "#F5F1EA", "dim": "#8C8580",
    "g1": "#FFC351", "g2": "#FF4B29", "g3": "#FF0296", "apoio": "#3562DD",
}
FONTE_TITULO, FONTE_ROTULO = "Montserrat", "JetBrains Mono"


def _hex(h):
    h = str(h).strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if not re.fullmatch(r"[0-9A-Fa-f]{6}", h):
        raise ValueError(f"cor inválida no marca.json: {h!r} (esperava #RRGGBB)")
    return "#" + h.upper()


def _rgb(h):
    h = _hex(h).lstrip("#")
    return ",".join(str(int(h[i:i + 2], 16)) for i in (0, 2, 4))


def papeis(marca):
    """As 9 cores do sistema do animado, tiradas só da marca (nunca cor de fora)."""
    c = marca.get("cores") or {}
    falta = [k for k in ("bg", "panel", "line", "ink", "destaque") if not c.get(k)]
    if falta:
        raise ValueError("marca.json sem a(s) cor(es) obrigatória(s): " + ", ".join(falta))
    deg = [x for x in (c.get("degrade_destaque") or []) if x]
    if len(deg) < 2:
        deg = [c.get("numero") or c["destaque"], c["destaque"]]
    assuntos = [v for v in (c.get("assuntos") or {}).values() if v]
    apoio = assuntos[0] if assuntos else c.get("numero") or c.get("ink2") or c["destaque"]
    return {"bg": _hex(c["bg"]), "panel": _hex(c["panel"]), "line": _hex(c["line"]), "ink": _hex(c["ink"]),
            "dim": _hex(c.get("dim") or c.get("ink2") or c["ink"]),
            "g1": _hex(deg[0]), "g2": _hex(deg[len(deg) // 2] if len(deg) > 2 else c["destaque"]), "g3": _hex(deg[-1]),
            "apoio": _hex(apoio)}


def fontes(marca):
    f = marca.get("fontes") or {}
    tit = (f.get("titulo") or {}).get("familia")
    if not tit:
        raise ValueError("marca.json sem fontes.titulo.familia")
    rot = (f.get("rotulo") or f.get("apoio") or {}).get("familia") or tit
    apo = (f.get("apoio") or {}).get("familia")
    return tit, rot, apo


def troca(texto, cores, titulo, rotulo):
    """Troca cada cor de fábrica (em #hex e em rgba) e as duas famílias de fonte."""
    for papel, de in FABRICA.items():
        para = cores[papel]
        texto = re.sub(re.escape(de), lambda _m, p=para: p, texto, flags=re.I)
        texto = re.sub(r"rgba\(\s*" + r"\s*,\s*".join(_rgb(de).split(",")) + r"\s*,", lambda _m, p=para: f"rgba({_rgb(p)},", texto)
    texto = texto.replace(f"'{FONTE_TITULO}'", f"'{titulo}'").replace(f"'{FONTE_ROTULO}'", f"'{rotulo}'")
    return texto


def aplica(proj, marca_arq):
    proj, marca_arq = Path(proj), Path(marca_arq)
    marca = json.loads(marca_arq.read_text(encoding="utf-8"))
    cores = papeis(marca)
    titulo, rotulo, apoio = fontes(marca)
    for nome in ("sistema.js", "cena.html"):
        arq = proj / nome
        arq.write_text(troca(arq.read_text(encoding="utf-8"), cores, titulo, rotulo), encoding="utf-8")
    sis = proj / "sistema.js"
    t = sis.read_text(encoding="utf-8")
    t = re.sub(r"/\* 1\) TOKENS:[^\n]*\*/", f"/* 1) TOKENS: marca {marca.get('nome', marca_arq.name)} (gerado pelo preparar.py a partir do marca.json) */", t, count=1)
    sis.write_text(t, encoding="utf-8")
    (proj / "marca-aplicada.json").write_text(json.dumps({"marca": marca.get("nome"), "de": str(marca_arq), "cores": cores,
                                                           "fontes": {"titulo": titulo, "rotulo": rotulo, "apoio": apoio}},
                                                          ensure_ascii=False, indent=1), encoding="utf-8")
    specs = [f"{titulo}:600,800,900"]
    if rotulo != titulo:
        specs.append(f"{rotulo}:400,500,700")
    if apoio and apoio not in (titulo, rotulo):
        specs.append(f"{apoio}:500,700,800")
    return specs, cores, (titulo, rotulo, apoio)
