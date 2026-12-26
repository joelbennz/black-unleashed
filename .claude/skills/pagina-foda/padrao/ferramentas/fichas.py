#!/usr/bin/env python3
"""fichas.py · consulta a biblioteca de fichas de página (01-Base/Paginas/Referencias).

Só leitura local, sem rede, só a biblioteca padrão do Python.

  buscar  lista as fichas de uma seção, na ordem do _INDICE (prioritárias e ⭐ primeiro),
          filtradas e ordenadas pelo frontmatter (estilo, tom, nichos, tags, mobile).
  usar    registra no log da página qual ficha virou qual seção.

Exemplos:
  python3 fichas.py buscar captura --nicho infoproduto --tom amigavel --log <pasta-da-pagina>/FICHAS-USADAS.md
  python3 fichas.py buscar hero cta --estilo minimal --mobile ok -n 5
  python3 fichas.py buscar contador --texto countdown regressiva
  python3 fichas.py usar --secao "Formulário" --ficha Secoes/Captura/sign-up --log <pasta-da-pagina>/FICHAS-USADAS.md
  python3 fichas.py usar --secao "Bio" --sem-ficha --motivo "biblioteca sem categoria de bio" --log <pasta-da-pagina>/FICHAS-USADAS.md

O código da ficha é o caminho dela dentro de Referencias, sem o .md (ex.: Secoes/Captura/sign-up).
A raiz do cofre é achada subindo a partir da pasta atual; use --raiz se precisar.
"""
import argparse
import datetime
import os
import re
import sys

REL = os.path.join("01-Base", "Paginas", "Referencias")

# nome da seção na página -> categoria do frontmatter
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


def achar_raiz(inicio):
    d = os.path.abspath(inicio)
    while True:
        if os.path.isfile(os.path.join(d, REL, "_INDICE.md")):
            return d
        pai = os.path.dirname(d)
        if pai == d:
            return None
        d = pai


def ler_frontmatter(caminho):
    fm = {}
    with open(caminho, encoding="utf-8") as f:
        if f.readline().strip() != "---":
            return fm
        for linha in f:
            if linha.strip() == "---":
                break
            m = re.match(r"^([a-z_]+):\s*(.*?)\s*(#.*)?$", linha)
            if not m:
                continue
            k, v = m.group(1), m.group(2)
            if v.startswith("[") and v.endswith("]"):
                fm[k] = [sem_acento(x.strip().strip('"\'')) for x in v[1:-1].split(",") if x.strip()]
            else:
                fm[k] = v.strip('"\'')
    return fm


def ordem_do_indice(ref):
    """slug -> posição no _INDICE (as primeiras de cada pasta são as prioritárias)."""
    ordem = {}
    with open(os.path.join(ref, "_INDICE.md"), encoding="utf-8") as f:
        for i, linha in enumerate(f):
            m = re.match(r"^- \[\[([^\]|]+)", linha)
            if m:
                slug = m.group(1).rsplit("/", 1)[-1].strip()  # o índice usa [[slug]] ou [[Pasta/slug]]
                ordem.setdefault(slug, i)
    return ordem


def carregar(ref):
    fichas = []
    for base, dirs, arqs in os.walk(ref):
        dirs[:] = [d for d in dirs if not d.startswith("_")]
        for a in arqs:
            if not a.endswith(".md") or a.startswith("_") or a.startswith("FILA"):
                continue
            p = os.path.join(base, a)
            fm = ler_frontmatter(p)
            if not fm.get("categoria") or fm.get("status") == "descartado":
                continue
            codigo = os.path.relpath(p, ref)[:-3]
            fichas.append((codigo, fm))
    return fichas


def lista(fm, k):
    v = fm.get(k)
    if isinstance(v, list):
        return v
    return [sem_acento(v)] if v else []


def buscar(a, ref):
    cats = []
    for s in a.secao:
        c = APELIDOS.get(sem_acento(s), sem_acento(s))
        if c not in cats:
            cats.append(c)
    ordem = ordem_do_indice(ref)
    filtros = {"estilo": a.estilo, "tom": a.tom, "nichos": a.nicho, "tags": a.tag}
    todas = carregar(ref)
    vocab = {k: set() for k in filtros}
    for _, fm in todas:
        for k in filtros:
            vocab[k].update(lista(fm, k))
    avisos = []
    for k, quer in filtros.items():
        for q in quer or []:
            if sem_acento(q) not in vocab[k]:
                parecidos = sorted(v for v in vocab[k] if sem_acento(q)[:4] in v)[:6]
                avisos.append(f"aviso: '{q}' não existe em {k} na biblioteca" + (f" (parecidos: {', '.join(parecidos)})" if parecidos else ""))
    for av in avisos:
        print(av)
    linhas = []
    for codigo, fm in todas:
        if fm["categoria"] not in cats:
            continue
        if a.so_top and fm.get("faixa") != "top":
            continue
        if a.mobile and fm.get("mobile") and sem_acento(fm["mobile"]) != sem_acento(a.mobile):
            continue
        acertos, avaliada = [], fm.get("status") == "referencia"
        for k, quer in filtros.items():
            tem = lista(fm, k)
            for q in quer or []:
                if sem_acento(q) in tem:
                    acertos.append(f"{k}={sem_acento(q)}")
        slug = os.path.basename(codigo)
        if a.texto:
            alvo = sem_acento(" ".join([slug.replace("-", " "), fm.get("palpite", ""), fm.get("nome", "")] + lista(fm, "tags")))
            for t in a.texto:
                if sem_acento(t) in alvo:
                    acertos.append(f"texto={sem_acento(t)}")
        nota = (len(acertos) * 10) + (5 if fm.get("faixa") == "top" else 0) + (2 if avaliada else 0)
        linhas.append((-nota, ordem.get(slug, 9999), codigo, fm, acertos))
    linhas.sort()
    linhas = linhas[: a.n]
    if not linhas:
        print(f"Nenhuma ficha para {cats}. Categorias válidas: {sorted(set(APELIDOS.values()))}")
        if a.log:
            registrar(a.log, f"consulta sem resultado · {', '.join(cats)}", [])
        return 1
    saida = [f"Fichas para {', '.join(cats)} ({len(linhas)} mostradas)"]
    for _, pos, codigo, fm, acertos in linhas:
        estrela = "⭐" if fm.get("faixa") == "top" else "  "
        dica = fm.get("palpite") or fm.get("nome", "")
        extra = f" · casou: {', '.join(acertos)}" if acertos else ""
        sem_tag = "" if fm.get("status") == "referencia" else " · (sem estilo/tom preenchidos)"
        mob = f" · mobile: {fm['mobile']}" if fm.get("mobile") else ""
        saida.append(f"{estrela} {codigo} · dobra {fm.get('dobra') or '?'} · {dica}{mob}{extra}{sem_tag}")
    print("\n".join(saida))
    if a.log:
        flag = {"nichos": "nicho", "tags": "tag"}
        partes = [f"--{flag.get(k, k)} {' '.join(v)}" for k, v in filtros.items() if v]
        if a.mobile:
            partes.append(f"--mobile {a.mobile}")
        if a.so_top:
            partes.append("--so-top")
        if a.texto:
            partes.append(f"--texto {' '.join(a.texto)}")
        registrar(a.log, f"consulta · {', '.join(cats)} · {' '.join(partes) or 'sem filtro'}",
                  [f"    - {l.split(' · ')[0].strip('⭐ ').strip()}" for l in saida[1:]] + [f"    - {av}" for av in avisos])
    return 0


def registrar(log, titulo, corpo):
    novo = not os.path.exists(log)
    os.makedirs(os.path.dirname(os.path.abspath(log)), exist_ok=True)
    agora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(log, "a", encoding="utf-8") as f:
        if novo:
            f.write("# Fichas usadas\n\nLog gerado por `fichas.py`: cada consulta à biblioteca "
                    "`01-Base/Paginas/Referencias` e cada ficha que virou seção desta página.\n\n")
        f.write(f"- {agora} · {titulo}\n")
        for c in corpo:
            f.write(c + "\n")


def usar(a, ref):
    motivo = f" · {a.motivo}" if a.motivo else ""
    if a.sem_ficha:
        if not a.motivo:
            print("Com --sem-ficha, diga o motivo em --motivo.")
            return 1
        registrar(a.log, f"SEM FICHA · seção \"{a.secao}\"{motivo}", [])
        print(f"Registrado: {a.secao} sem ficha")
        return 0
    if not a.ficha:
        print("Passe --ficha <codigo> ou --sem-ficha --motivo \"...\".")
        return 1
    p = os.path.join(ref, a.ficha + ".md")
    if not os.path.isfile(p):
        print(f"Ficha não encontrada: {a.ficha} (código = caminho dentro de Referencias, sem .md)")
        return 1
    fm = ler_frontmatter(p)
    registrar(a.log, f"USADA · seção \"{a.secao}\" ← `{a.ficha}` (faixa {fm.get('faixa', '?')}){motivo}", [])
    print(f"Registrado: {a.secao} ← {a.ficha}")
    return 0


# ---- (aditivo): peça do kit para o código trocado --------------------------------------------------------
# O pacote do aluno não leva a biblioteca (01-Base/Paginas/Referencias). O mesmo código de pedido
# (pagina:<secao>:<slug>, ou só o slug) aponta para a peça própria do kit: kit/mapa-fichas.json (código -> padrão)
# e kit/<secao>/<padrão>-<nome>/ com componente.tsx. Sem peça no kit: "sem ficha", como antes.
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
    import json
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


def usar_kit(a, kit):
    pasta, padrao = peca_do_kit(a.ficha, kit)
    if not pasta:
        registrar(a.log, f"SEM FICHA · seção \"{a.secao}\" · código `{a.ficha}` sem peça no kit", [])
        print(f"Sem ficha: {a.ficha} não tem peça no kit (padrão {padrao or 'não mapeado'}). "
              "Siga sem ficha nesta seção (registrado no log).")
        return 0
    if padrao.startswith("anim:"):
        registrar(a.log, f"USADA · seção \"{a.secao}\" ← efeito de animação `{padrao[5:]}` (código `{a.ficha}`)", [])
        print(f"Registrado: {a.secao} ← efeito {padrao[5:]}\n  efeito: {pasta}\n  como usar: {os.path.join(kit, 'apontamentos-animacoes', 'LEIA-ME.md')}")
        return 0
    if padrao == "icone-oficial":
        registrar(a.log, f"USADA · seção \"{a.secao}\" ← ícones de pacote oficial (código `{a.ficha}`)", [])
        print(f"Registrado: {a.secao} ← ícones de pacote oficial\n  leia: {os.path.join(pasta, 'LEIA-ME.md')}\n  licenças: {os.path.join(pasta, 'LICENCAS.md')}")
        return 0
    registrar(a.log, f"USADA · seção \"{a.secao}\" ← peça do kit `{os.path.basename(pasta)}` (código `{a.ficha}`)", [])
    print(f"Registrado: {a.secao} ← kit {os.path.basename(pasta)}\n  leia: {os.path.join(pasta, 'LEIA-ME.md')}\n  código: {os.path.join(pasta, 'componente.tsx')}\n  demo: {os.path.join(pasta, 'demo.tsx')}")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", help="raiz do cofre (padrão: sobe a partir da pasta atual)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("buscar")
    b.add_argument("secao", nargs="+", help="seção ou categoria: hero, captura, cta, precos, depoimentos, beneficios, faq, comparativo, rodape, contador, selo, navegacao, fundo, texto-animado")
    for k in ("estilo", "tom", "nicho", "tag"):
        b.add_argument(f"--{k}", nargs="+", default=[])
    b.add_argument("--texto", nargs="+", default=[], help="palavras procuradas no nome, no palpite e nas tags (ex.: countdown regressiva)")
    b.add_argument("--mobile", help="ex.: ok (fichas com o campo vazio continuam na lista)")
    b.add_argument("--so-top", action="store_true", help="só faixa top (⭐)")
    b.add_argument("-n", type=int, default=8)
    b.add_argument("--log", help="arquivo de log da página (ex.: <pasta-da-pagina>/FICHAS-USADAS.md)")
    u = sub.add_parser("usar")
    u.add_argument("--secao", required=True)
    u.add_argument("--ficha", help="código da ficha (ex.: Secoes/Captura/sign-up)")
    u.add_argument("--sem-ficha", action="store_true", help="seção sem ficha que sirva (exige --motivo)")
    u.add_argument("--motivo")
    u.add_argument("--log", required=True)
    a = ap.parse_args()
    raiz = a.raiz or achar_raiz(os.getcwd())
    kit = achar_kit(a.raiz)
    if a.cmd == "usar" and a.ficha and kit and (not raiz or not os.path.isfile(os.path.join(raiz, REL, a.ficha + ".md"))):
        return usar_kit(a, kit)   # código trocado (ou cofre sem biblioteca) -> peça do kit
    if not raiz or not os.path.isfile(os.path.join(raiz, REL, "_INDICE.md")):
        if kit:   # sem biblioteca no pacote do aluno; o que existe é o kit
            chave = lambda s: sem_acento(s).lower().rstrip("s")   # noqa: E731
            pedidas = {chave(s) for s in (a.secao or [])} if a.cmd == "buscar" else set()
            linhas = []
            for sec in sorted(os.listdir(kit)):
                sd = os.path.join(kit, sec)
                if os.path.isdir(sd):
                    ok = [p for p in sorted(os.listdir(sd)) if os.path.isfile(os.path.join(sd, p, "componente.tsx"))]
                    if ok:
                        linhas.append((sec, f"  {sec}: {', '.join(ok)}"))
            so = [l for s, l in linhas if chave(s) in pedidas]
            mostra = so or [l for _, l in linhas]
            print("Sem biblioteca de fichas neste cofre. Padrões do kit" + (" da seção pedida:" if so else " por seção:"))
            print("\n".join(mostra))
            print("Leia o LEIA-ME.md do padrão (kit/<seção>/<padrão>/) e registre com `usar --ficha <padrão ou código do pedido> "
                  "--secao ... --log ...` (ex.: --ficha H2-midia-que-cresce). Seção sem padrão que sirva: `usar --sem-ficha --motivo ...`.")
            if a.cmd == "buscar" and a.log:
                registrar(a.log, f"CONSULTA · kit · seção {' '.join(a.secao)}", mostra)
            return 0
        print(f"Biblioteca não encontrada: falta {REL}/_INDICE.md (rode de dentro do cofre ou use --raiz).")
        return 2
    ref = os.path.join(raiz, REL)
    return buscar(a, ref) if a.cmd == "buscar" else usar(a, ref)


if __name__ == "__main__":
    sys.exit(main())
