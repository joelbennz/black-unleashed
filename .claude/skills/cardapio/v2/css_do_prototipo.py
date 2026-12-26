#!/usr/bin/env python3
"""Gera engine.base.css a partir do CSS aprovado do protótipo (OPR-172), com tudo dentro de .cv2 (sem vazar para a página)
e sem as prévias sintéticas (agora as prévias são as reais). Rode só se o protótipo mudar. Não publica nada."""
import re, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
tpl = (AQUI.parents[3] / "01-Base/Cardapio/v2/_fonte/template.html").read_text(encoding="utf-8")
css = tpl[tpl.index("<style>") + 7: tpl.index("</style>")]
css = css[: css.index("/* ===== previews sintéticos ===== */")] + css[css.index("@media(prefers-reduced-motion"):]
css = css.replace("html,body{height:100%}\n", "")
css = re.sub(r"body\{[^}]*\}\n", "", css, count=1)
css = css.replace(":root{", ".cv2{").replace("body.drawer-open", ".cv2.drawer-open")
css = css.replace("*{box-sizing:border-box;margin:0}", ".cv2 *{box-sizing:border-box;margin:0}")
css = css.replace(":root{--drawer:380px}", ".cv2{--drawer:380px}").replace(":root{--side:64px}", ".cv2{--side:64px}")

def prefixa(bloco):
    out, i = [], 0
    while i < len(bloco):
        j = bloco.find("{", i)
        if j < 0:
            out.append(bloco[i:]); break
        sel = bloco[i:j].strip()
        d, k = 1, j + 1
        while d:
            d += {"{": 1, "}": -1}.get(bloco[k], 0); k += 1
        corpo = bloco[j + 1: k - 1]
        if sel.startswith("@media"):
            out.append(f"{sel}{{{prefixa(corpo)}}}")
        elif sel.startswith("@keyframes") or sel.startswith("@"):
            out.append(f"{sel}{{{corpo}}}")
        else:
            ps = []
            for s in sel.split(","):
                s = s.strip()
                if not s or s.startswith(".cv2"):
                    ps.append(s)
                elif s.startswith(":focus-visible") or s.startswith("button") or s.startswith("svg") or s.startswith("."):
                    ps.append(".cv2 " + s)
                else:
                    ps.append(".cv2 " + s)
            out.append(f"{','.join(ps)}{{{corpo}}}")
        i = k
    return "\n".join(out)

css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
css = prefixa(css)
css = css.replace(".cv2 .cv2{", ".cv2{").replace(".cv2 .cv2.", ".cv2.")
(AQUI / "engine.base.css").write_text(css, encoding="utf-8")
print("engine.base.css", len(css), "bytes")
