#!/usr/bin/env python3
"""Modelos de página prontos do cofre (01-Base/Paginas/Modelos): listar, copiar para a pasta da página, conferir.

Uso:
    python3 modelos.py listar [--tipo captura|obrigado|upsell|vendas|vsl|bio|outro] [--raiz <raiz do cofre>]
    python3 modelos.py campos <modelo> [--raiz <raiz do cofre>]
    python3 modelos.py copiar <modelo> <pasta da página> [--raiz <raiz do cofre>]
    python3 modelos.py conferir <pasta da página>
    python3 modelos.py preparar-publicacao <pasta da página>

`copiar` leva o modelo inteiro (menos a capa) para a pasta da página e guarda ali uma cópia do original
(`_modelo-original/`), que o `conferir` usa. Nunca escreve na pasta de modelos do cofre.
`conferir` compara a página preenchida com o original e diz: campos que continuam com o texto de exemplo,
campos da ficha sem marca na página, campos que sumiram, selos de garantia desenhados e endereços de fora novos. Sai com 1 se a página
passou a carregar algo de um endereço que o modelo não tinha (script, imagem, fonte, vídeo embutido).
`preparar-publicacao` monta `<pasta da página>/deploy/` só com o que vai ao ar (sem o original do modelo, a ficha,
o CLAUDE.md de entrega e outros .md).
Só usa a biblioteca padrão do Python.
"""
import html
import json
import re
import shutil
import sys
from html.parser import HTMLParser
from pathlib import Path

REL = Path("01-Base") / "Paginas" / "Modelos"
ORIGINAL = "_modelo-original"
VAZIAS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
IRMAOS = {"li": {"li"}, "dt": {"dt", "dd"}, "dd": {"dt", "dd"}, "p": {"p"}, "option": {"option"},
          "tr": {"tr", "td", "th"}, "td": {"td", "th"}, "th": {"td", "th"}}
BLOCOS = {"address", "article", "aside", "blockquote", "details", "div", "dl", "fieldset", "figure", "footer", "form",
          "h1", "h2", "h3", "h4", "h5", "h6", "header", "hr", "main", "nav", "ol", "pre", "section", "table", "ul"}
REL_CARGA = {"stylesheet", "preload", "modulepreload", "prefetch", "preconnect", "dns-prefetch", "icon",
             "apple-touch-icon", "manifest"}
MARCA_CSS = re.compile(r"^(.*?)/\*\s*data-campo=\"([^\"]+)\"")
SELO = re.compile(r"[^\s\"'()=,]*(?:selo|garantia)[^\s\"'()=,/]*\.(?:svg|webp|png|jpe?g|avif|gif)", re.I)
URL = re.compile(r"(?:https?:)?//[A-Za-z0-9.-]+\.[A-Za-z]{2,}[^\s\"'<>)]*")


def sair(msg, codigo=1):
    print(msg, file=sys.stderr)
    sys.exit(codigo)


def achar_modelos(raiz):
    if raiz:
        p = Path(raiz).expanduser() / REL
        return p if p.is_dir() else None
    for base in [Path.cwd(), *Path.cwd().parents, Path(__file__).resolve()] + list(Path(__file__).resolve().parents):
        p = base / REL
        if p.is_dir():
            return p
    return None


def carregar(raiz):
    pasta = achar_modelos(raiz)
    if not pasta or not (pasta / "modelos.json").is_file():
        sair("Não achei os modelos (01-Base/Paginas/Modelos). Passe --raiz \"<raiz do cofre>\"; se o cofre "
             "não tem essa pasta, atualize o cofre.")
    return pasta, json.loads((pasta / "modelos.json").read_text(encoding="utf-8"))["modelos"]


class Leitor(HTMLParser):
    """Guarda cada elemento com data-campo (marca, atributos, texto), os endereços que a página carrega
    (script, imagem, fonte, vídeo embutido, CSS) e os de destino (link, formulário, canonical, metadado)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.campos = {}          # nome -> lista de registros {tag, attrs, texto}
        self.cargas = set()       # o navegador busca ao abrir a página
        self.destinos = set()     # para onde a página manda ou aponta; não é carga
        self.pilha = []           # (tag, registro ou None)

    def fechar_implicitos(self, tag):
        """<li>, <p>, <dt>, <dd>, <td>... podem vir sem a marca de fim: a seguinte fecha a anterior."""
        if not self.pilha:
            return
        topo = self.pilha[-1][0]
        if topo in IRMAOS.get(tag, ()) or (topo == "p" and tag in BLOCOS):
            self.pilha.pop()

    def handle_starttag(self, tag, attrs):
        self.fechar_implicitos(tag)
        d = dict(attrs)
        rel = (d.get("rel") or "").lower().split()
        for nome, valor in attrs:
            if not valor or nome == "data-campo":
                continue
            achados = {u.rstrip(".,;") for u in URL.findall(valor)}
            if not achados:
                continue
            destino = (
                (tag in ("a", "area") and nome == "href")
                or (tag == "form" and nome == "action")
                or (tag in ("button", "input") and nome == "formaction")
                or (tag == "meta" and nome == "content")
                or (tag == "link" and nome == "href" and not (set(rel) & REL_CARGA))
                or nome in ("xmlns", "xmlns:xlink", "cite", "itemtype", "itemid")
                or (nome.startswith("data-") and any(t in nome for t in ("redirec", "link", "url", "href", "destino")))
            )
            (self.destinos if destino else self.cargas).update(achados)
        reg = None
        if "data-campo" in d:
            nome = (d.get("data-campo") or "").strip()
            outros = tuple(sorted((k, v or "") for k, v in attrs if k != "data-campo"))
            reg = {"tag": tag, "attrs": outros, "texto": []}
            self.campos.setdefault(nome, []).append(reg)
        if tag not in VAZIAS:
            self.pilha.append((tag, reg))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VAZIAS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for i in range(len(self.pilha) - 1, -1, -1):
            if self.pilha[i][0] == tag:
                del self.pilha[i:]
                return

    def handle_data(self, data):
        if self.pilha and self.pilha[-1][0] in ("style", "script"):
            self.cargas.update(u.rstrip(".,;") for u in URL.findall(data))
        for _, reg in self.pilha:
            if reg is not None:
                reg["texto"].append(data)


def ler_pagina(caminho):
    """Devolve (campos, cargas, destinos). campos: nome -> lista de (marca, atributos, texto), uma por ocorrência."""
    texto = caminho.read_text(encoding="utf-8")
    leitor = Leitor()
    leitor.feed(texto)
    leitor.close()
    campos = {
        nome: [(r["tag"], r["attrs"], " ".join("".join(r["texto"]).split())) for r in regs]
        for nome, regs in leitor.campos.items()
    }
    # cor e variável: o modelo marca no CSS, com um comentário na mesma linha (/* data-campo="cor_principal" ... */)
    for linha in texto.splitlines():
        m = MARCA_CSS.search(linha)
        if m:
            campos.setdefault(m.group(2), []).append(("css", (), " ".join(m.group(1).split())))
    return campos, leitor.cargas, leitor.destinos


def selos_desenhados(caminho):
    """Selos cujo prazo está no desenho: arquivo de imagem de selo ou de garantia, e texto de garantia dentro de um
    <svg> da própria página sem data-campo. Comentário não conta. Devolve (arquivos, textos)."""
    texto = re.sub(r"<!--.*?-->", "", caminho.read_text(encoding="utf-8"), flags=re.S)
    texto = re.sub(r"<style\b.*?</style>", lambda m: re.sub(r"/\*.*?\*/", "", m.group(0), flags=re.S), texto, flags=re.S | re.I)
    textos = []
    for svg in re.findall(r"<svg\b.*?</svg>", texto, flags=re.S | re.I):
        partes = [" ".join(html.unescape(re.sub(r"<[^>]+>", " ", m.group(0))).split())
                  for m in re.finditer(r"<(text|title|desc)\b.*?</\1>", svg, flags=re.S | re.I) if "data-campo" not in m.group(0)]
        frase = " · ".join(p for p in partes if p)
        if "garantia" in frase.lower():
            textos.append(frase)
    return sorted({m.group(0) for m in SELO.finditer(texto)}), list(dict.fromkeys(textos))


def host(url):
    return re.sub(r"^(?:https?:)?//", "", url).split("/")[0].split("?")[0].lower()


def cmd_listar(args, raiz):
    tipo = None
    if "--tipo" in args:
        i = args.index("--tipo")
        if i + 1 >= len(args):
            sair("--tipo pede um valor (captura, obrigado, upsell, vendas...)", 2)
        tipo = args[i + 1].lower()
    pasta, modelos = carregar(raiz)
    escolhidos = [m for m in modelos if not tipo or m["tipo"] == tipo]
    if not escolhidos:
        tipos = ", ".join(sorted({m["tipo"] for m in modelos}))
        print(f"Nenhum modelo do tipo \"{tipo}\". Tipos que existem: {tipos}.")
        return 0
    for m in escolhidos:
        print(f"{m['pasta']} · {m['tipo']} · {m['nome']} · {m['campos']} campos")
        print(f"  capa: {pasta / m['capa']}")
        print(f"  {m['descricao']}")
    return 0


def achar_modelo(nome, raiz):
    pasta, modelos = carregar(raiz)
    nome = nome.replace("pagina:modelo:", "").strip("/")
    if not any(m["pasta"] == nome for m in modelos) or not (pasta / nome / "index.html").is_file():
        sair(f"Modelo \"{nome}\" não existe. Rode `listar` para ver os nomes.")
    return pasta / nome


def cmd_campos(args, raiz):
    if not args:
        sair("Uso: modelos.py campos <modelo>", 2)
    origem = achar_modelo(args[0], raiz)
    ficha = json.loads((origem / "modelo.json").read_text(encoding="utf-8")).get("campos") or []
    campos, _, _ = ler_pagina(origem / "index.html")
    for nome in list(dict.fromkeys(ficha + sorted(campos))):
        if nome not in campos:
            print(f"{nome} · sem marca na página (procure pelo nome no index.html: variável ou texto de script)")
            continue
        for tag, attrs, texto in campos[nome]:
            alvo = [f"{k}=\"{v}\"" for k, v in attrs if k in ("href", "src", "action", "content", "poster", "datetime")]
            mostra = texto if len(texto) <= 90 else texto[:87] + "..."
            print(f"{nome} · <{tag}> · " + (" ".join(alvo) + " · " if alvo else "") + (f"\"{mostra}\"" if mostra else "(sem texto)"))
    return 0


def cmd_copiar(args, raiz):
    if len(args) < 2:
        sair("Uso: modelos.py copiar <modelo> <pasta da página>", 2)
    origem = achar_modelo(args[0], raiz)
    destino = Path(args[1]).expanduser()
    if REL.as_posix().casefold() in destino.resolve().as_posix().casefold():      # Windows e Mac não diferenciam maiúsculas
        sair("A pasta da página não pode ficar dentro da pasta de modelos do cofre.")
    if destino.exists() and any(destino.iterdir()):
        sair(f"{destino} já tem arquivos. Escolha uma pasta vazia; nada foi copiado.")
    destino.mkdir(parents=True, exist_ok=True)
    ignora = shutil.ignore_patterns("capa.webp", "capa.png")
    shutil.copytree(origem, destino, dirs_exist_ok=True, ignore=ignora)
    guarda = destino / ORIGINAL
    guarda.mkdir()
    shutil.copyfile(origem / "index.html", guarda / "index.html")
    shutil.copyfile(origem / "modelo.json", guarda / "modelo.json")
    (guarda / "LEIA.txt").write_text(
        f"Cópia do modelo \"{origem.name}\" como veio, para a conferência (modelos.py conferir).\n"
        "Não publique esta pasta junto com a página.\n", encoding="utf-8")
    print(f"Copiado: {origem.name} → {destino}")
    print("Edite o index.html dessa pasta. O original ficou em _modelo-original/ (não vai ao ar).")
    return 0


def cmd_conferir(args):
    if not args:
        sair("Uso: modelos.py conferir <pasta da página>", 2)
    pagina = Path(args[0]).expanduser()
    guarda = pagina / ORIGINAL
    if not (pagina / "index.html").is_file() or not (guarda / "index.html").is_file():
        sair(f"{pagina} não é uma página feita de modelo (falta index.html ou {ORIGINAL}/).")
    antes, cargas_antes, destinos_antes = ler_pagina(guarda / "index.html")
    depois, cargas_depois, destinos = ler_pagina(pagina / "index.html")
    ficha = json.loads((guarda / "modelo.json").read_text(encoding="utf-8")).get("campos") or []

    iguais, sumiram, sem_marca, trocados = [], [], [], 0
    for nome in list(dict.fromkeys(ficha + sorted(antes))):
        if nome not in antes:
            sem_marca.append(nome)
        elif nome not in depois:
            sumiram.append(nome)
        else:
            # um campo pode aparecer mais de uma vez (dois formulários, o nome do evento no topo e no fim):
            # cada ocorrência que continua igual à do modelo conta como "ainda com o exemplo"
            originais = list(antes[nome])
            paradas = 0
            for ocorrencia in depois[nome]:
                if ocorrencia in originais:
                    originais.remove(ocorrencia)
                    paradas += 1
            if paradas:
                vezes = len(depois[nome])
                iguais.append(nome if vezes == 1 else f"{nome} ({paradas} de {vezes} lugares)")
            else:
                trocados += 1
    total = len(set(ficha) | set(antes))

    hosts_antes = {host(u) for u in cargas_antes}
    novas_cargas = sorted(u for u in cargas_depois - cargas_antes if host(u) not in hosts_antes)
    mesmos_hosts = sorted(u for u in cargas_depois - cargas_antes if host(u) in hosts_antes)

    print(f"Campos: {total} · trocados: {trocados} · ainda com o exemplo: {len(iguais)} · "
          f"sem marca na página: {len(sem_marca)} · sumiram: {len(sumiram)}")
    if iguais:
        print("\nAinda com o texto ou o endereço de exemplo (troque, ou confirme que fica assim):")
        for n in iguais:
            print(f"  - {n}")
    if sem_marca:
        print("\nNa ficha, mas sem marca na página (confira à mão se foi trocado: variável ou texto de script):")
        for n in sem_marca:
            print(f"  - {n}")
    if sumiram:
        print("\nMarcas que o modelo tinha e a página não tem mais (seção tirada de propósito?):")
        for n in sumiram:
            print(f"  - {n}")
    arquivos, textos = selos_desenhados(pagina / "index.html")
    if arquivos or textos:
        print("\nSelo desenhado: o que está escrito nele não muda com o texto da página. Confira o prazo e a promessa de cada um:")
        for a in arquivos:
            print(f"  - imagem: {a}")
        for t in textos:
            print(f"  - desenho no index.html (<svg>): {t}")
    if destinos:
        print("\nPara onde a página manda ou aponta: links, formulário, endereço oficial (confira um por um):")
        for d in sorted(destinos):
            print(f"  - {d}")
    if mesmos_hosts:
        print("\nEndereço novo num serviço que o modelo já usava (vídeo, fonte: confira):")
        for u in mesmos_hosts:
            print(f"  - {u}")
    if novas_cargas:
        print("\nPAROU: a página passou a carregar algo de um endereço que o modelo não tinha:")
        for u in novas_cargas:
            print(f"  - {u}")
        print("Não apague sozinho. Se foi a pessoa que pediu (o vídeo dela, uma imagem hospedada, a medição da etapa 5),")
        print("confirme com ela, registre na entrega e siga. Se ninguém pediu, tire.")
        return 1
    print("\nNenhum endereço de fora novo sendo carregado.")
    return 0


FORA_DA_PUBLICACAO = {ORIGINAL, "deploy", "node_modules"}
# O que uma página usa. Qualquer outro tipo de arquivo fica de fora e é mostrado para a pessoa decidir.
VAI_AO_AR = {".html", ".htm", ".css", ".js", ".mjs", ".png", ".jpg", ".jpeg", ".webp", ".avif", ".gif", ".svg", ".ico",
             ".woff", ".woff2", ".ttf", ".otf", ".mp4", ".webm", ".mp3", ".webmanifest", ".xml"}
NOMES_NA_RAIZ = {"robots.txt", "llms.txt", "ads.txt", "_headers", "_redirects"}


def cmd_preparar_publicacao(args):
    """Monta <pasta>/deploy/ só com o que vai ao ar: o index.html e os arquivos que uma página usa (imagens, fontes,
    vídeo, robots.txt). Ficam de fora o original do modelo, a ficha, o CLAUDE.md, o checklist e qualquer arquivo de
    outro tipo (PDF, planilha, zip), que é listado para a pessoa decidir."""
    if not args:
        sair("Uso: modelos.py preparar-publicacao <pasta da página>", 2)
    pagina = Path(args[0]).expanduser()
    if not (pagina / "index.html").is_file():
        sair(f"{pagina} não tem index.html.")
    saida = pagina / "deploy"
    if saida.exists():
        shutil.rmtree(saida)
    saida.mkdir()
    levados, internos, duvida = [], [], []
    for arq in sorted(p for p in pagina.rglob("*") if p.is_file()):
        rel = arq.relative_to(pagina)
        ext = arq.suffix.lower()
        if rel.parts[0] in FORA_DA_PUBLICACAO or any(parte.startswith(".") for parte in rel.parts):
            internos.append(rel.as_posix())
        elif ext in VAI_AO_AR or (len(rel.parts) == 1 and rel.name.lower() in NOMES_NA_RAIZ):
            (saida / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(arq, saida / rel)
            levados.append(rel.as_posix())
        elif ext in (".md", ".txt", ".json", ".py", ".sh", ".log"):
            internos.append(rel.as_posix())
        else:
            duvida.append(rel.as_posix())
    print(f"Pronto para publicar: {saida} ({len(levados)} arquivos)")
    for r in levados:
        print(f"  vai ao ar: {r}")
    if internos:
        print("Ficou de fora, de propósito (arquivos de trabalho):")
        for r in internos:
            print(f"  - {r}")
    if duvida:
        print("FICOU DE FORA e precisa de decisão: confirme com a pessoa se é para ir ao ar (um PDF de isca, por exemplo).")
        print("Se for, copie o arquivo para dentro de deploy/ depois deste comando:")
        for r in duvida:
            print(f"  ? {r}")
    print("Publique a pasta deploy/, nunca a pasta da página inteira.")
    return 0


def main():
    args = sys.argv[1:]
    raiz = None
    if "--raiz" in args:
        i = args.index("--raiz")
        if i + 1 >= len(args):
            sair("--raiz pede o caminho do cofre", 2)
        raiz = args[i + 1]
        del args[i:i + 2]
    if not args:
        print(__doc__)
        return 2
    cmd, resto = args[0], args[1:]
    if cmd == "listar":
        return cmd_listar(resto, raiz)
    if cmd == "campos":
        return cmd_campos(resto, raiz)
    if cmd == "copiar":
        return cmd_copiar(resto, raiz)
    if cmd == "conferir":
        return cmd_conferir(resto)
    if cmd == "preparar-publicacao":
        return cmd_preparar_publicacao(resto)
    print(__doc__)
    return 2


if __name__ == "__main__":
    for fluxo in (sys.stdout, sys.stderr):                      # Windows: console em cp1252 quebra com acento
        try:
            fluxo.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    sys.exit(main())
