#!/usr/bin/env python3
"""Confere uma página NO AR, pelo endereço final, do jeito que um robô e um
visitante sem cookie a recebem. Deploy não confirmado por requisição no
endereço final é deploy não confirmado: painel, status de build e commit são
indício; a resposta da rota é prova.

Uso:
  python3 confere_publicacao.py <url> [--deve-indexar | --privada]
                                [--esperado "texto que só existe na versão nova"] ...
                                [--versao-meta nome-da-meta]

  --deve-indexar  a página é pública e precisa aparecer no Google: acusa erro
                  se houver noindex (meta ou cabeçalho), se o robots.txt
                  bloquear, se faltar canonical, title ou og:image.
  --privada       a página não deve aparecer em busca: acusa erro se faltar
                  noindex ou se ela estiver no sitemap. Lembra que noindex
                  não é senha.
  --esperado      texto que prova qual versão está no ar (pode repetir).
  --versao-meta   nome de uma meta tag com a versão carimbada (ex.: site-versao).

O que olha: cadeia de redirecionamento (301/302), status, cabeçalhos
(X-Robots-Tag, cache), title, lang, robots, canonical, description, og:image
(e se a imagem abre), h1, dados estruturados, texto de rascunho esquecido
(TODO, A CONFIRMAR, PROVA PENDENTE, lorem, localhost), travessão, e-mail
exposto, robots.txt (inclusive para robôs de IA), sitemap.xml e llms.txt.

Só biblioteca padrão. Saída 0 = sem erro; 1 = há erro.
"""
import argparse
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from html.parser import HTMLParser

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
ROBOS_IA = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "PerplexityBot", "Google-Extended"]
TITULOS_GENERICOS = ["lovable app", "vite + react", "react app", "document", "untitled", "my app"]
RASCUNHO = [r"\bTODO\b", r"A CONFIRMAR", r"PROVA PENDENTE", r"lorem ipsum", r"localhost", r"exemplo\.com",
            r"\bPREENCHER\b", r"\{\{", r"\[COLE", r"\bXXX\b", r"PLACEHOLDER"]
RE_EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
TRAVESSOES = chr(0x2014) + chr(0x2013)  # travessão e meia-risca, montados por código


class SemRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def pede(url, seguir=False, limite=2_000_000):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "pt-BR,pt;q=0.9"})
    opener = urllib.request.build_opener() if seguir else urllib.request.build_opener(SemRedirect)
    try:
        r = opener.open(req, timeout=30)
        return r.status, dict(r.headers), r.read(limite)
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers or {}), (e.read(limite) if e.fp else b"")
    except Exception as e:  # rede, DNS, certificado
        return None, {}, str(e).encode()


class Leitor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.metas, self.links, self.urls, self.h1, self.ldjson = [], [], [], 0, 0
        self.title, self.lang, self.texto = "", "", []
        self._pilha, self._em_title, self._ja_title = [], False, False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for k in ("href", "src", "action"):
            if a.get(k):
                self.urls.append(a[k])
        if tag == "html":
            self.lang = a.get("lang", "")
        elif tag == "meta":
            self.metas.append(a)
        elif tag == "link":
            self.links.append(a)
        elif tag == "h1":
            self.h1 += 1
        elif tag == "title" and not self._ja_title:  # só o primeiro (svg também tem <title>)
            self._em_title = True
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self.ldjson += 1
        if tag in ("script", "style", "noscript", "template"):
            self._pilha.append(tag)

    def handle_endtag(self, tag):
        if tag == "title" and self._em_title:
            self._em_title, self._ja_title = False, True
        if self._pilha and self._pilha[-1] == tag:
            self._pilha.pop()

    def handle_data(self, data):
        if self._em_title:
            self.title += data
        elif not self._pilha and data.strip():
            self.texto.append(data.strip())

    def meta(self, chave):
        chave = chave.lower()
        return [m.get("content", "") for m in self.metas
                if (m.get("name") or m.get("property") or "").lower() == chave]

    def link(self, rel):
        return [l.get("href", "") for l in self.links if (l.get("rel") or "").lower() == rel]


def main():
    ap = argparse.ArgumentParser(description="Confere uma página publicada.")
    ap.add_argument("url")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--deve-indexar", action="store_true")
    g.add_argument("--privada", action="store_true")
    ap.add_argument("--esperado", action="append", default=[])
    ap.add_argument("--versao-meta")
    args = ap.parse_args()

    erros, avisos = [], []
    print(f"# Conferência de publicação\n\nURL pedida: {args.url}\n")

    # 1. cadeia de redirecionamento
    url, cadeia = args.url, []
    for _ in range(10):
        st, hd, corpo = pede(url)
        cadeia.append((st, url))
        if st in (301, 302, 303, 307, 308):
            destino = urllib.parse.urljoin(url, hd.get("Location") or hd.get("location") or "")
            url = destino
            continue
        break
    print("## Cadeia de resposta")
    for st, u in cadeia:
        print(f"- {st} {u}")
    temporarios = [st for st, _ in cadeia if st in (302, 303, 307)]
    if temporarios and args.deve_indexar:
        avisos.append("há redirecionamento temporário (302/307) no caminho; para troca definitiva de endereço o certo é 301/308. Se a plataforma não deixar, use canonical absoluto no destino.")
    # st, hd e corpo já são a resposta da URL final (sem pedir de novo: alguns hosts respondem diferente a cada pedido)
    if st != 200:
        erros.append(f"a URL final respondeu {st}, não 200" + (" (403 pode ser proteção contra robô do próprio host: confira no navegador)" if st == 403 else ""))
        print(f"\nResposta final: {st}. Nada mais a conferir.")
        fim(erros, avisos)
    hd_l = {k.lower(): v for k, v in hd.items()}
    final = urllib.parse.urlparse(url)
    base = f"{final.scheme}://{final.netloc}"

    # 2. cabeçalhos
    print("\n## Cabeçalhos")
    for k in ("content-type", "cache-control", "x-robots-tag", "x-deployment-id", "x-vercel-id", "server"):
        if k in hd_l:
            print(f"- {k}: {hd_l[k]}")

    # 3. HTML
    html = corpo.decode("utf-8", errors="ignore")
    L = Leitor()
    L.feed(html)
    texto = " ".join(L.texto)
    robots = L.meta("robots") + L.meta("googlebot")
    xrobots = hd_l.get("x-robots-tag", "")
    tem_noindex = any("noindex" in r.lower() for r in robots) or "noindex" in xrobots.lower()
    canon = L.link("canonical")
    og = L.meta("og:image")
    print("\n## HTML servido (sem executar JavaScript)")
    print(f"- title: {L.title.strip() or '(ausente)'}")
    print(f"- lang: {L.lang or '(ausente)'}")
    print(f"- robots: {robots or '(ausente)'}; X-Robots-Tag: {xrobots or '(ausente)'}")
    print(f"- canonical: {canon or '(ausente)'}")
    print(f"- description: {(L.meta('description') or ['(ausente)'])[0][:160]}")
    print(f"- og:image: {og or '(ausente)'}")
    print(f"- h1: {L.h1} | dados estruturados (ld+json): {L.ldjson}")
    print(f"- texto visível no HTML cru: {len(texto)} caracteres")
    if args.versao_meta:
        print(f"- versão carimbada ({args.versao_meta}): {L.meta(args.versao_meta) or '(ausente)'}")

    if not L.title.strip():
        erros.append("página sem title")
    elif L.title.strip().lower() in TITULOS_GENERICOS:
        erros.append(f"title genérico da ferramenta: '{L.title.strip()}'")
    if len(robots) > 1 and len({r.lower() for r in robots}) > 1:
        avisos.append(f"mais de uma meta robots com valores diferentes {robots}; o buscador obedece a mais restritiva")
    if len(texto) < 200:
        avisos.append("quase nenhum texto no HTML cru: o conteúdo é montado por JavaScript; robô que não executa JS (vários de IA) lê a página vazia")
    for c in canon:
        if not c.startswith("http"):
            erros.append(f"canonical relativo ({c}); use o endereço absoluto do domínio oficial")
        elif urllib.parse.urlparse(c).netloc != final.netloc:
            avisos.append(f"canonical aponta para outro host ({c}); confira se é o domínio oficial")
    for o in og:
        if not o.startswith("http"):
            erros.append(f"og:image relativo ({o}); redes sociais exigem URL absoluta")
            continue
        if o.count("http") > 1:
            erros.append(f"og:image com dois endereços colados ({o})")
            continue
        sti, hdi, _ = pede(o, seguir=True, limite=200_000)
        tipo = {k.lower(): v for k, v in hdi.items()}.get("content-type", "")
        if sti != 200 or not tipo.startswith("image"):
            erros.append(f"og:image não abre como imagem ({sti}, {tipo or 'sem tipo'})")
    enderecos = " ".join(L.urls)
    for padrao in RASCUNHO:
        m = re.search(padrao, texto + " " + enderecos, re.I)
        if m:
            erros.append(f"texto de rascunho no ar: '{m.group(0)}'")
    if any(t in texto for t in TRAVESSOES):
        avisos.append("travessão ou meia-risca no texto visível")
    emails = sorted(set(RE_EMAIL.findall(html)))
    if emails:
        avisos.append(f"{len(emails)} endereço(s) de e-mail no HTML; confira se é contato público e não dado de alguém")
    for e in args.esperado:
        if e not in html:
            erros.append(f"texto esperado não está no ar: '{e}' (versão antiga servida? cache? deploy não feito?)")

    # 4. robots.txt, sitemap, llms.txt
    print("\n## Arquivos do domínio")
    rst, _, rcorpo = pede(base + "/robots.txt", seguir=True)
    print(f"- robots.txt: {rst}")
    rp = urllib.robotparser.RobotFileParser()
    if rst == 200:
        rp.parse(rcorpo.decode("utf-8", errors="ignore").splitlines())
        pode = rp.can_fetch("*", url)
        print(f"  - robô genérico pode ler esta URL: {'sim' if pode else 'NÃO'}")
        bloqueados = [b for b in ROBOS_IA if not rp.can_fetch(b, url)]
        print(f"  - robôs de IA bloqueados para esta URL: {', '.join(bloqueados) or 'nenhum'}")
        if args.deve_indexar and not pode:
            erros.append("robots.txt bloqueia esta URL")
        if args.privada and not pode:
            avisos.append("robots.txt bloqueia a URL: o robô não chega a ler o noindex e a URL pode continuar indexada por link externo")
    sst, _, scorpo = pede(base + "/sitemap.xml", seguir=True)
    locs = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", scorpo.decode("utf-8", errors="ignore")) if sst == 200 else []
    no_sitemap = any(l.rstrip("/") == url.rstrip("/") for l in locs)
    print(f"- sitemap.xml: {sst} ({len(locs)} URLs; esta {'está' if no_sitemap else 'não está'} nele)")
    lst, _, _ = pede(base + "/llms.txt", seguir=True)
    print(f"- llms.txt: {lst}")

    # 5. veredito por intenção
    if args.deve_indexar:
        if tem_noindex:
            erros.append("a página está com noindex (meta ou cabeçalho) e deveria indexar")
        if not canon:
            erros.append("falta canonical")
        if not og:
            avisos.append("falta og:image: o link compartilhado sai sem imagem (ou a plataforma injeta uma automática)")
        if sst == 200 and not no_sitemap:
            avisos.append("a URL não está no sitemap")
    if args.privada:
        if not tem_noindex:
            erros.append("página privada sem noindex")
        if no_sitemap:
            erros.append("página privada listada no sitemap")
        if not og:
            avisos.append("página privada sem og:image própria: algumas plataformas injetam um print automático da tela no compartilhamento")
        avisos.append("noindex só pede ao buscador para não listar; qualquer pessoa com o link abre. Dado sensível pede senha conferida no servidor.")
    fim(erros, avisos)


def fim(erros, avisos):
    print("\n## Resultado")
    for e in erros:
        print(f"- ERRO: {e}")
    for a in avisos:
        print(f"- aviso: {a}")
    if not erros and not avisos:
        print("- nada a apontar")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
