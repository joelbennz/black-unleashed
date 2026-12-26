#!/usr/bin/env python3
"""Monta engine.css (base do protótipo + complementos) e copia o motor para o código do site.
Uso: python3 sincronizar.py [<pasta site/ do repositório>]   (sem argumento só monta o engine.css). Não publica nada."""
import pathlib, sys
AQUI = pathlib.Path(__file__).resolve().parent
css = (AQUI / "engine.base.css").read_text(encoding="utf-8") + "\n" + (AQUI / "engine.extra.css").read_text(encoding="utf-8")
(AQUI / "engine.css").write_text(css, encoding="utf-8")
print("engine.css", len(css), "bytes")
if len(sys.argv) > 1:
    d = pathlib.Path(sys.argv[1]) / "lib" / "cardapio-v2"
    d.mkdir(parents=True, exist_ok=True)
    js = (AQUI / "engine.js").read_text(encoding="utf-8")
    (d / "engine.js").write_text("/* eslint-disable */\n// Gerado de .claude/skills/cardapio/v2/engine.js (OPR-183). Não edite aqui: edite no cofre e rode sincronizar.py.\nexport " + js, encoding="utf-8")
    (d / "engine.css").write_text(css, encoding="utf-8")
    (d / "engine.d.ts").write_text("export const CardapioV2: { montar(host: HTMLElement, cfg: Record<string, unknown>): { destruir(): void; estado: unknown; pedido(): string; total(): number } };\n", encoding="utf-8")
    print("copiado para", d)
