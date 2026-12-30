#!/usr/bin/env python3
"""Cria a pasta de um negócio ou de um projeto a partir do molde e troca os nomes. Nunca grava por cima.

    python3 .claude/skills/novo-projeto/scripts/criar.py negocio <Negocio> --nome "Nome do negócio" --produto "Nome do produto"
    python3 .claude/skills/novo-projeto/scripts/criar.py projeto <Negocio> P.OF-<nome> --nome "Nome do projeto" --produto "Nome do produto"
    python3 .claude/skills/novo-projeto/scripts/criar.py cop <Negocio> P.OF-<nome> --produto "Nome do outro produto"

O tipo do projeto sai do começo do nome: P.OF- Oferta, P.CT- Conteudo, P.PD- Produto. Só biblioteca padrão.
"""
import argparse
import os
import re
import shutil
import sys
import unicodedata
from datetime import date
from pathlib import Path

COFRE = Path(__file__).resolve().parents[4]
MOLDES = COFRE / "_Sistema" / "Modelos" / "Projetos"
PROJETOS = COFRE / "02-Projetos"
TIPOS = {"P.OF-": "Oferta", "P.CT-": "Conteudo", "P.PD-": "Produto"}
SEM_PRODUTO = "[INSERIR produto]"


def pasta(nome):
    """Um nome de pasta, e não um caminho: sem barra, sem '..' e sem o que o Windows recusa."""
    if not nome.strip() or nome != nome.strip() or nome[0] in "._" or nome[-1] == "." or ".." in nome or re.search(r'[<>:"/\\|?*{}\x00-\x1f]', nome) \
            or re.match(r"(?i)(con|prn|aux|nul|com\d|lpt\d)(\.|$)", nome):
        sys.exit(f"NOME RECUSADO: {nome!r} não serve para nome de pasta. Nada foi criado.")
    return nome


def no_texto(nome):
    """O nome como a pessoa escreve. Aspas duplas fechariam o campo do cabeçalho antes da hora."""
    return " ".join(nome.split()).replace('"', "'")


def no_arquivo(nome):
    """'Pão em Casa' → 'Pao-em-Casa': a regra de nomes do cofre."""
    sem_acento = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Za-z0-9]+", "-", sem_acento).strip("-") or "Produto"


def preencher(texto, trocas):
    for campo, valor in trocas.items():
        texto = texto.replace("{{%s}}" % campo, valor)
    return re.sub(r"(?m)^(criado|atualizado): \{\{AAAA-MM-DD\}\}", rf"\1: {date.today().isoformat()}", texto)


def montar(pasta_nova, trocas):
    no_painel = {campo: valor.replace("'", "''") for campo, valor in trocas.items()}   # o filtro do painel fica entre aspas simples
    for arq in sorted(p for p in pasta_nova.rglob("*") if p.is_file()):
        if arq.suffix == ".md":
            arq.write_bytes(preencher(arq.read_bytes().decode("utf-8"), trocas).encode("utf-8"))
        elif arq.suffix == ".base":
            linhas = arq.read_bytes().decode("utf-8").splitlines(keepends=True)
            arq.write_bytes("".join(preencher(x, no_painel if "'!" in x else trocas) for x in linhas).encode("utf-8"))
        novo = arq.name
        for campo, valor in trocas.items():
            novo = novo.replace("{{%s}}" % campo, no_arquivo(valor))
        if novo != arq.name:
            arq.rename(arq.with_name(novo))


def criar(molde, destino, trocas):
    if destino.exists():
        sys.exit(f"JÁ EXISTE: {destino.relative_to(COFRE).as_posix()}. Nada foi criado; peça outro nome à pessoa.")
    if not molde.is_dir():
        sys.exit(f"SEM MOLDE: {molde.relative_to(COFRE).as_posix()} não existe. Nada foi criado.")
    obra = destino.parent / f".{os.getpid()}"   # a pasta só ganha o nome dela quando está inteira
    try:
        shutil.copytree(molde, obra)
        montar(obra, trocas)
        obra.rename(destino)
    except (OSError, UnicodeError) as e:   # shutil.Error é OSError
        shutil.rmtree(obra, ignore_errors=True)
        sys.exit(f"NÃO DEU: {e}. Nada foi criado. Tente de novo; se repetir, use um nome mais curto.")
    print(f"CRIADO: {destino.relative_to(COFRE).as_posix()}")
    for p in sorted(destino.rglob("*")):
        if p.is_file():
            print("  " + p.relative_to(destino).as_posix())


def criar_cop(projeto, trocas):
    """Mais uma COP num projeto de Oferta que já existe."""
    molde = MOLDES / "Oferta" / "3-Estrategia" / "COP-{{Produto}}.md"
    destino = projeto / "3-Estrategia" / f"COP-{no_arquivo(trocas['Produto'])}.md"
    if not destino.parent.is_dir():
        sys.exit(f"SEM PROJETO: crie antes {projeto.relative_to(COFRE).as_posix()}. Nada foi criado.")
    texto = preencher(molde.read_bytes().decode("utf-8"), trocas)
    try:
        with open(destino, "xb") as f:
            f.write(texto.encode("utf-8"))
    except FileExistsError:
        sys.exit(f"JÁ EXISTE: {destino.relative_to(COFRE).as_posix()}. Nada foi criado.")
    print(f"CRIADO: {destino.relative_to(COFRE).as_posix()}")


def main():
    ap = argparse.ArgumentParser(description="Cria o negócio ou o projeto a partir do molde.")
    sub = ap.add_subparsers(dest="o_que", required=True)
    n = sub.add_parser("negocio")
    n.add_argument("negocio")
    n.add_argument("--nome", required=True)
    n.add_argument("--produto")
    p = sub.add_parser("projeto")
    p.add_argument("negocio")
    p.add_argument("projeto")
    p.add_argument("--nome", required=True)
    p.add_argument("--produto")
    c = sub.add_parser("cop")
    c.add_argument("negocio")
    c.add_argument("projeto")
    c.add_argument("--produto", required=True)
    a = ap.parse_args()
    trocas = {"pasta-do-negocio": pasta(a.negocio), "Produto": no_texto(a.produto or "") or SEM_PRODUTO}
    if a.o_que == "negocio":
        trocas["Nome do negócio"] = no_texto(a.nome)
        criar(MOLDES / "Negocio", PROJETOS / a.negocio, trocas)
        return
    tipo = TIPOS.get(pasta(a.projeto)[:5])
    if not tipo:
        sys.exit(f"TIPO DESCONHECIDO: {a.projeto!r} tem de começar com P.OF-, P.CT- ou P.PD-. Nada foi criado.")
    if tipo != "Conteudo" and trocas["Produto"] == SEM_PRODUTO:
        sys.exit(f"FALTA O PRODUTO: projeto de {tipo} pede --produto. Nada foi criado.")
    if not (PROJETOS / a.negocio).is_dir():
        sys.exit(f"SEM NEGÓCIO: crie antes 02-Projetos/{a.negocio}. Nada foi criado.")
    if a.o_que == "cop":
        if tipo != "Oferta":
            sys.exit("SÓ EM OFERTA: a COP mora em projeto P.OF-. Nada foi criado.")
        criar_cop(PROJETOS / a.negocio / a.projeto, {**trocas, "pasta-do-projeto": a.projeto})
        return
    trocas.update({"pasta-do-projeto": a.projeto, "Nome do projeto": no_texto(a.nome)})
    criar(MOLDES / tipo, PROJETOS / a.negocio / a.projeto, trocas)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    main()
