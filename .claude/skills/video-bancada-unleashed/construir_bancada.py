#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Constrói a bancada.html offline a partir de bancada.json + bancada.template.html.

Uso:
    python construir_bancada.py

- Valida os dados (22 peças, códigos únicos, prévias conhecidas, DNA coerente).
- Embutе as fontes (Anton, Inter, JetBrains Mono) em base64 para a página funcionar sem rede.
- Grava bancada.html ao lado deste script.
"""
from __future__ import annotations

import base64
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DADOS = AQUI / "bancada.json"
TEMPLATE = AQUI / "bancada.template.html"
SAIDA = AQUI / "bancada.html"
FONTES = AQUI / "fontes"

DNA_VALIDOS = {"impacto", "editorial", "limpo"}
TIPOS_VALIDOS = {"efeito", "legenda", "transicao", "som"}
PREVIAS_VALIDAS = {
    "faisca", "martelo", "barras", "numero", "carimbo", "split", "janela", "lista",
    "legenda-magma", "legenda-revista", "legenda-limpa", "legenda-karaoke", "manchete",
    "corte-seco", "chicote", "flash", "punch",
    "som-pulso", "som-chicote", "som-martelo", "som-moeda", "som-faisca",
}


def validar(dados: dict) -> list[str]:
    erros: list[str] = []
    itens = dados.get("itens", [])
    if len(itens) != 22:
        erros.append("esperadas 22 peças, encontradas %d" % len(itens))
    codigos, previas = set(), set()
    for i, it in enumerate(itens):
        for campo in ("codigo", "tipo", "nome", "estilo", "funcao", "quando", "preview"):
            if not str(it.get(campo, "")).strip():
                erros.append("item %d sem %s" % (i, campo))
        cod = it.get("codigo", "")
        if cod in codigos:
            erros.append("código repetido: %s" % cod)
        codigos.add(cod)
        if not re.fullmatch(r"bancada:(efeito|legenda|transicao|som):[a-z0-9-]+", cod):
            erros.append("código fora do formato bancada:<tipo>:<slug>: %s" % cod)
        if it.get("tipo") not in TIPOS_VALIDOS:
            erros.append("tipo inválido em %s" % cod)
        if it.get("preview") not in PREVIAS_VALIDAS:
            erros.append("prévia desconhecida em %s: %s" % (cod, it.get("preview")))
        if it.get("preview") in previas:
            erros.append("prévia repetida: %s" % it.get("preview"))
        previas.add(it.get("preview"))
        estilos = it.get("estilos") or [it.get("estilo")]
        if not estilos or any(e not in DNA_VALIDOS for e in estilos):
            erros.append("estilos inválidos em %s" % cod)
        if it.get("estilo") not in estilos:
            erros.append("estilo principal fora de estilos em %s" % cod)
    if len(dados.get("regras", [])) != 5:
        erros.append("esperadas 5 regras")
    if set(dados.get("dnas", {}).keys()) != DNA_VALIDOS:
        erros.append("dnas deve ter impacto, editorial e limpo")
    return erros


def b64(caminho: Path) -> str:
    return base64.b64encode(caminho.read_bytes()).decode("ascii") if caminho.exists() else ""


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    dados = json.loads(DADOS.read_text(encoding="utf-8"))
    erros = validar(dados)
    if erros:
        print(json.dumps({"ok": False, "erros": erros}, ensure_ascii=False, indent=2))
        return 2
    template = TEMPLATE.read_text(encoding="utf-8")
    fontes = {
        "__FONTE_ANTON__": b64(FONTES / "anton.woff2"),
        "__FONTE_INTER__": b64(FONTES / "inter.woff2"),
        "__FONTE_MONO__": b64(FONTES / "jetbrains-mono.woff2"),
    }
    for chave, valor in fontes.items():
        template = template.replace(chave, valor)
    json_dados = json.dumps(dados, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = template.replace("__DADOS__", json_dados)
    if "__FONTE_" in html or "__DADOS__" in html:
        print(json.dumps({"ok": False, "erro": "placeholders por substituir"}, ensure_ascii=False))
        return 2
    SAIDA.write_text(html, encoding="utf-8")
    resumo = {
        "ok": True,
        "saida": str(SAIDA),
        "bytes": SAIDA.stat().st_size,
        "pecas": len(dados["itens"]),
        "por_tipo": {t: sum(1 for i in dados["itens"] if i["tipo"] == t) for t in sorted(TIPOS_VALIDOS)},
        "por_dna": {d: sum(1 for i in dados["itens"] if d in (i.get("estilos") or [i.get("estilo")])) for d in sorted(DNA_VALIDOS)},
        "fontes_embutidas": {k: bool(v) for k, v in fontes.items()},
        "versao": dados.get("versao"),
    }
    print(json.dumps(resumo, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
