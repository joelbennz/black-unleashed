#!/usr/bin/env python3
"""Índice de skills do cofre (no lugar do índice externo).

Lê cada `.claude/skills/*/SKILL.md` e cada `_Sistema/Fabrica/Agentes/*/AGENTS.md`
e grava `_Sistema/Indice-Skills.md` com, para cada skill: o que faz, o que lê
antes (arquivos citados), de quem depende (outras skills citadas no SKILL.md),
quem depende dela (skills que a citam) e quais agentes a usam.

Sem rede, sem LLM, R$ 0. Rode da raiz do cofre:
    python3 _Sistema/ferramentas/indice_skills.py
"""
import re
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SKILLS = RAIZ / ".claude" / "skills"
AGENTES = RAIZ / "_Sistema" / "Fabrica" / "Agentes"
SAIDA = RAIZ / "_Sistema" / "Indice-Skills.md"


def frontmatter(txt):
    m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
    meta = {}
    if not m:
        return meta, txt
    chave = None
    for linha in m.group(1).splitlines():
        if ":" in linha and not linha.startswith(" "):
            k, v = linha.split(":", 1)
            chave, v = k.strip(), v.strip()
            meta[chave] = "" if v in (">", ">-", "|", "|-") else v.strip('"').strip("'")
        elif chave and linha.startswith(" "):
            meta[chave] = (meta[chave] + " " + linha.strip()).strip()
    return meta, txt[m.end():]


def curto(s, n=160):
    s = re.sub(r"\s+", " ", s or "").strip()
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def lista(xs, n=8):
    if not xs:
        return "—"
    extra = f" (+{len(xs) - n})" if len(xs) > n else ""
    return ", ".join(xs[:n]) + extra


def main():
    skills = {}
    for sk in sorted(SKILLS.glob("*/SKILL.md")):
        txt = sk.read_text(encoding="utf-8", errors="replace")
        meta, corpo = frontmatter(txt)
        nome = sk.parent.name
        lidos = sorted(set(re.findall(r"`((?:01-Base|03-Validados|_Sistema|04-Mercado|02-Projetos)/[^`\s]+)`", corpo)))
        skills[nome] = {"desc": meta.get("description", ""), "corpo": corpo, "lidos": lidos,
                        "kb": round(len(txt.encode()) / 1024)}
    nomes = sorted(skills, key=len, reverse=True)

    def citadas(texto, exceto=None):
        achou = set()
        for n in nomes:
            if n != exceto and re.search(r"(?<![\w-])" + re.escape(n) + r"(?![\w-])", texto):
                achou.add(n)
        return achou

    for n, s in skills.items():
        s["depende"] = sorted(citadas(s["corpo"], n))
    for n, s in skills.items():
        s["dependentes"] = sorted(o for o, x in skills.items() if n in x["depende"])
        s["agentes"] = []
    for ag in sorted(AGENTES.glob("*/AGENTS.md")):
        txt = ag.read_text(encoding="utf-8", errors="replace")
        for n in citadas(txt):
            skills[n]["agentes"].append(ag.parent.name)

    linhas = [
        "---", "type: system", "status: active", f"updated: {date.today()}",
        "tags:", "  - sistema/indice-skills", "---", "",
        "# Índice de skills", "",
        "> Gerado por `python3 _Sistema/ferramentas/indice_skills.py` (não edite à mão; rode de novo). "
        "Complementa o `_Sistema/Mapa-Skills.md`: o Mapa diz como usar; este índice diz o que existe, "
        "quem usa e o que quebra se mudar. Sem rede e sem LLM.", "",
        f"**{len(skills)} skills.** Sem agente = ninguém da fábrica cita a skill no AGENTS.md.", "",
        "| Skill | O que faz | Agentes | Depende de | Quem depende dela | KB |",
        "|---|---|---|---|---|---:|",
    ]
    for n in sorted(skills):
        s = skills[n]
        linhas.append("| `{}` | {} | {} | {} | {} | {} |".format(
            n, curto(s["desc"]).replace("|", "/"),
            lista(s["agentes"], 20), lista(s["depende"]),
            f"{len(s['dependentes'])}: " + lista(s["dependentes"]) if s["dependentes"] else "—", s["kb"]))
    linhas += ["", "## O que cada skill lê antes (arquivos do cofre citados no SKILL.md)", ""]
    for n in sorted(skills):
        if skills[n]["lidos"]:
            linhas.append(f"- `{n}`: " + " · ".join(f"`{p}`" for p in skills[n]["lidos"][:8]))
    SAIDA.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(f"{SAIDA.relative_to(RAIZ)}: {len(skills)} skills")


if __name__ == "__main__":
    sys.exit(main())
