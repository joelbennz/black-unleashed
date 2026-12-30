#!/usr/bin/env python3
"""fichas.py · consulta o kit de seções da skill (pagina-foda/kit) e registra o que virou cada seção.

Só leitura local, sem rede, só a biblioteca padrão do Python.

  buscar  lista os padrões do kit para uma seção, com o "quando usar" de cada um.
  usar    registra no log da página qual peça virou qual seção.

Exemplos:
  python3 fichas.py buscar captura --log <pasta-da-pagina>/FICHAS-USADAS.md
  python3 fichas.py buscar hero cta --texto vídeo rolagem
  python3 fichas.py usar --secao "Abertura" --ficha H2-midia-que-cresce --motivo "tem VSL" --log <pasta-da-pagina>/FICHAS-USADAS.md
  python3 fichas.py usar --secao "Bio" --sem-ficha --motivo "kit sem padrão de bio" --log <pasta-da-pagina>/FICHAS-USADAS.md

A ficha é o nome do padrão (H2 ou H2-midia-que-cresce) ou o código do cardápio (pagina:hero:liquid-metal-hero).
Código de ficha antiga (Secoes/Captura/sign-up) continua valendo: cai na peça do kit que entrou no lugar.
"""
import argparse
import datetime
import json
import os
import re
import sys

# nome da seção na página -> pasta do kit
APELIDOS = {
    "hero": "hero", "topo": "hero", "abertura": "hero", "dobra1": "hero",
    "captura": "captura", "formulario": "captura", "cadastro": "captura", "inscricao": "captura",
    "cta": "cta", "chamada": "cta", "botao": "cta",
    "precos": "precos", "preco": "precos", "oferta": "precos", "planos": "precos", "pacotes": "precos",
    "depoimentos": "depoimentos", "depoimento": "depoimentos", "prova": "depoimentos", "provas": "depoimentos",
    "beneficios": "beneficios", "beneficio": "beneficios", "entregaveis": "beneficios", "modulos": "beneficios",
    "faq": "faq", "perguntas": "faq", "objecoes": "faq",
    "comparativo": "comparativo", "comparacao": "comparativo", "antes-depois": "comparativo",
    "rodape": "rodape",
    "contador": "contador", "contadores": "contador", "escassez": "contador", "prazo": "contador",
    "selo": "selo", "selos": "selo", "garantia": "selo", "seguranca": "selo",
    "navegacao": "navegacao", "menu": "navegacao",
    "fundo": "fundo", "fundos": "fundo",
    "texto-animado": "texto-animado", "texto": "texto-animado", "titulo": "texto-animado",
}


def sem_acento(s):
    tr = str.maketrans("áàâãéêíóôõúüç", "aaaaeeiooouuc")
    return s.lower().translate(tr).strip()


def registrar(log, titulo, corpo):
    novo = not os.path.exists(log)
    os.makedirs(os.path.dirname(os.path.abspath(log)), exist_ok=True)
    agora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(log, "a", encoding="utf-8") as f:
        if novo:
            f.write("# Fichas usadas\n\nLog gerado por `fichas.py`: cada consulta ao kit de seções e cada peça que virou seção desta página.\n\n")
        f.write(f"- {agora} · {titulo}\n")
        for c in corpo:
            f.write(c + "\n")


KIT_REL = os.path.join(".claude", "skills", "pagina-foda", "kit")


def achar_kit(raiz=None):
    cand = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit")]
    d = os.path.abspath(raiz or os.getcwd())
    while True:
        cand.append(os.path.join(d, KIT_REL))
        pai = os.path.dirname(d)
        if pai == d:
            break
        d = pai
    if raiz:
        cand.insert(0, os.path.join(raiz, KIT_REL))
    for c in cand:
        c = os.path.abspath(c)
        if os.path.isfile(os.path.join(c, "mapa-fichas.json")):
            return c
    return None


def peca_do_kit(codigo, kit):
    """codigo: 'pagina:hero:slug', 'Secoes/Hero/slug' ou 'slug' -> (pasta da peça, padrão) se testada; senão (None, padrão|None)."""
    if not kit:
        return None, None
    mapa = json.load(open(os.path.join(kit, "mapa-fichas.json"), encoding="utf-8"))
    slug = re.split(r"[:/]", codigo.strip())[-1]
    padrao = next((m["padrao"] for m in mapa if m["codigo"] == codigo or m["codigo"].rsplit(":", 1)[-1] == slug), None)
    if not padrao and re.fullmatch(r"[A-Z]+[0-9]+(-.+)?", slug):      # o nome do padrão, como o `buscar` lista (H2 ou H2-midia-que-cresce)
        padrao = slug.split("-", 1)[0]
    if not padrao:
        return None, None
    if padrao.startswith("anim:"):                                    # efeito da biblioteca de animações
        ef = os.path.normpath(os.path.join(kit, "..", "padrao", "animacoes", "efeitos", padrao[5:] + ".html"))
        return (ef if os.path.isfile(ef) else None), padrao
    if padrao == "icone-oficial":
        ic = os.path.join(kit, "icones")
        return (ic if os.path.isfile(os.path.join(ic, "LEIA-ME.md")) else None), padrao
    for sec in sorted(os.listdir(kit)):
        sd = os.path.join(kit, sec)
        if os.path.isdir(sd):
            for p in sorted(os.listdir(sd)):
                if (p == padrao or p.startswith(padrao + "-")) and os.path.isfile(os.path.join(sd, p, "componente.tsx")):
                    return os.path.join(sd, p), padrao
    return None, padrao


def usar(a, kit):
    if a.sem_ficha:
        if not a.motivo:
            print("Com --sem-ficha, diga o motivo em --motivo.")
            return 1
        registrar(a.log, f"SEM FICHA · seção \"{a.secao}\" · {a.motivo}", [])
        print(f"Registrado: {a.secao} sem ficha")
        return 0
    if not a.ficha:
        print("Passe --ficha <padrão ou código> ou --sem-ficha --motivo \"...\".")
        return 1
    motivo = f" · {a.motivo}" if a.motivo else ""
    pasta, padrao = peca_do_kit(a.ficha, kit)
    if not pasta:
        registrar(a.log, f"SEM FICHA · seção \"{a.secao}\" · código `{a.ficha}` sem peça no kit", [])
        print(f"Sem ficha: {a.ficha} não tem peça no kit (padrão {padrao or 'não mapeado'}). "
              "Siga sem ficha nesta seção (registrado no log).")
        return 0
    if padrao.startswith("anim:"):
        registrar(a.log, f"USADA · seção \"{a.secao}\" ← efeito de animação `{padrao[5:]}` (código `{a.ficha}`){motivo}", [])
        print(f"Registrado: {a.secao} ← efeito {padrao[5:]}\n  efeito: {pasta}\n  como usar: {os.path.join(kit, 'apontamentos-animacoes', 'LEIA-ME.md')}")
        return 0
    if padrao == "icone-oficial":
        registrar(a.log, f"USADA · seção \"{a.secao}\" ← ícones de pacote oficial (código `{a.ficha}`){motivo}", [])
        print(f"Registrado: {a.secao} ← ícones de pacote oficial\n  leia: {os.path.join(pasta, 'LEIA-ME.md')}\n  licenças: {os.path.join(pasta, 'LICENCAS.md')}")
        return 0
    registrar(a.log, f"USADA · seção \"{a.secao}\" ← peça do kit `{os.path.basename(pasta)}` (código `{a.ficha}`){motivo}", [])
    print(f"Registrado: {a.secao} ← kit {os.path.basename(pasta)}\n  leia: {os.path.join(pasta, 'LEIA-ME.md')}\n  código: {os.path.join(pasta, 'componente.tsx')}\n  demo: {os.path.join(pasta, 'demo.tsx')}")
    return 0


def linha_do_leia_me(pasta, rotulo):
    try:
        with open(os.path.join(pasta, "LEIA-ME.md"), encoding="utf-8") as f:
            texto = f.read()
    except OSError:
        return ""
    m = re.search(r"^\*\*" + rotulo + r"\.\*\*\s*(.+)$", texto, re.M)
    return m.group(1).strip() if m else ""


def padroes(kit):
    """[(seção, padrão, pasta)] das peças prontas do kit."""
    achados = []
    for sec in sorted(os.listdir(kit)):
        sd = os.path.join(kit, sec)
        if os.path.isdir(sd):
            achados += [(sec, p, os.path.join(sd, p)) for p in sorted(os.listdir(sd)) if os.path.isfile(os.path.join(sd, p, "componente.tsx"))]
    return achados


def buscar(a, kit):
    pedidas = [APELIDOS.get(sem_acento(s), sem_acento(s)) for s in a.secao]
    todos = padroes(kit)
    achados = [x for x in todos if x[0] in pedidas]
    corpo, linhas = [], []
    animados = [s for s in pedidas if s in ("texto-animado", "fundo")]
    if not achados and not animados:
        linhas.append(f"O kit não tem padrão para {', '.join(a.secao)}. Seções do kit: {', '.join(sorted({s for s, _, _ in todos}))}.")
        linhas.append("Escolha a mais próxima, ou registre com `usar --sem-ficha --motivo ...`.")
    for sec, nome, pasta in achados:
        faz, quando = linha_do_leia_me(pasta, "O que faz"), linha_do_leia_me(pasta, "Quando usar")
        casou = [t for t in a.texto if sem_acento(t) in sem_acento(" ".join((nome.replace("-", " "), faz, quando)))]
        corpo.append((-len(casou), sec, nome, f"  {nome} ({sec}) · {quando or faz}" + (f" · casou: {', '.join(casou)}" if casou else "")))
    corpo.sort()
    if corpo:
        linhas.append(f"Padrões do kit para {', '.join(dict.fromkeys(pedidas))}:")
        linhas += [c[3] for c in corpo]
        linhas.append("Leia o LEIA-ME.md do padrão e registre a escolha com `usar --ficha <padrão> --secao ... --log ...`.")
    if animados:
        linhas.append(f"Efeitos de {' e '.join(animados)}: {os.path.join(kit, 'apontamentos-animacoes', 'LEIA-ME.md')}")
    print("\n".join(linhas))
    if a.log:
        registrar(a.log, f"CONSULTA · kit · seção {' '.join(a.secao)}", [f"    - {c[2]}" for c in corpo])
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", help="raiz do cofre, para achar o kit quando a skill está noutro lugar")
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("buscar")
    b.add_argument("secao", nargs="+", help="hero, captura, cta, precos, depoimentos, beneficios, faq, comparativo, rodape, contador, selo, navegacao, fundo, texto-animado")
    b.add_argument("--texto", nargs="+", default=[], help="palavras procuradas no nome, no que faz e no quando usar; o que casa vem primeiro")
    b.add_argument("--log", help="arquivo de log da página (ex.: <pasta-da-pagina>/FICHAS-USADAS.md)")
    for k in ("--estilo", "--tom", "--nicho", "--tag", "--mobile", "-n"):      # filtros da biblioteca antiga: aceitos e sem efeito
        b.add_argument(k, nargs="*", help=argparse.SUPPRESS)
    b.add_argument("--so-top", action="store_true", help=argparse.SUPPRESS)
    u = sub.add_parser("usar")
    u.add_argument("--secao", required=True)
    u.add_argument("--ficha", help="padrão do kit (H2-midia-que-cresce) ou código do pedido (pagina:hero:...)")
    u.add_argument("--sem-ficha", action="store_true", help="seção sem padrão que sirva (exige --motivo)")
    u.add_argument("--motivo")
    u.add_argument("--log", required=True)
    a = ap.parse_args()
    kit = achar_kit(a.raiz)
    if not kit:
        print("Kit de seções não encontrado (.claude/skills/pagina-foda/kit): confira a instalação do BLACK UNLEASHED.")
        return 2
    return buscar(a, kit) if a.cmd == "buscar" else usar(a, kit)


if __name__ == "__main__":
    sys.exit(main())
