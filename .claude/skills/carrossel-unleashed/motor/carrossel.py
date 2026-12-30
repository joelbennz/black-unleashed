# BLACK UNLEASHED · carrossel-unleashed · código original
"""Motor do carrossel: slides.json aprovado -> HTML 1080x1350 -> PNG -> prévia que arrasta (e PDF para o LinkedIn).

Só Python padrão + o Chrome do computador em modo sem tela (linha de comando). Nada de pacote novo.

Uso:
  carrossel.py looks                                   lista os 8 looks
  carrossel.py aprovar <pasta> --ok "frase do usuário" [--slide N]
  carrossel.py checar <pasta> [--look K]               só mede: algum texto não cabe? (não tira PNG)
  carrossel.py desenhar <pasta> [--look K] [--slide N] [--pdf] [--sem-previa]
  carrossel.py finalizar <pasta> [--trocar]            aprovado: leva os PNG (e o PDF) para a pasta final/ da peça
  carrossel.py previa <pasta>                          refaz só a previa.html
  carrossel.py amostras <pasta-do-cliente> [--looks K1,K2]   3 slides de amostra em cada look, com as fotos do cliente

A <pasta> do carrossel tem slides.json; o perfil vem de <pasta>/perfil.json, ou do caminho em slides.json
("perfil"), ou da pasta acima. O perfil aponta o marca.json do cliente. Saída na própria pasta:
html/, png/slide-01.png..., previa.html, carrossel.pdf (com --pdf).

Regra do texto: cada caixa de texto encolhe até um mínimo legível. Se ainda não couber, o motor PARA,
diz qual slide e qual campo, e pede para cortar o texto (nunca espreme nem corta letra).
"""
import argparse
import datetime
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from navegador import Navegador, pode_usar_pipe  # noqa: E402

AQUI = Path(__file__).resolve().parent
SKILL = AQUI.parent
LOOKS_DIR = SKILL / "looks"
FIG_DIR = SKILL / "figurinhas"
W, H = 1080, 1350

LOOKS = {
    "K1": "rosto-primeiro", "K2": "editorial-forte", "K3": "folha-limpa", "K4": "sol-nascente",
    "K5": "jornal-mural", "K6": "estudio-suave", "K7": "convite", "K8": "rolo-da-camera",
}
CAMPOS_DE_TEXTO = ("tipo", "titulo", "apoio", "destaque", "caixa", "itens", "numero", "rotulo", "chamada")
TIPOS = ("capa", "conteudo", "lista", "numero", "frase", "cta")


# ---------------------------------------------------------------- fontes (só OFL, da pasta fontes/)
def pasta_fontes():
    for p in (os.environ.get("CARROSSEL_FONTES"), SKILL.parent / "estudio-video" / "fontes", SKILL / "fontes"):
        if p and Path(p).is_dir():
            return Path(p)
    sys.exit("✗ não achei a pasta fontes/ (estudio-video/fontes ao lado desta skill, ou CARROSSEL_FONTES=<pasta>)")


# família CSS -> [(arquivo, peso "a b" ou "n", estilo)]
FONTES = {
    "Anton": [("anton/Anton-Regular.ttf", "400", "normal")],
    "Barlow Condensed": [
        ("barlow-condensed/BarlowCondensed-Bold.ttf", "700", "normal"),
        ("barlow-condensed/BarlowCondensed-ExtraBold.ttf", "800 900", "normal"),
        ("barlow-condensed/BarlowCondensed-SemiBoldItalic.ttf", "600", "italic"),
        ("barlow-condensed/BarlowCondensed-BoldItalic.ttf", "700", "italic"),
        ("barlow-condensed/BarlowCondensed-ExtraBoldItalic.ttf", "800 900", "italic")],
    "Bricolage Grotesque": [("bricolage-grotesque/BricolageGrotesque[opsz,wdth,wght].ttf", "200 800", "normal")],
    "Caveat": [("caveat/Caveat[wght].ttf", "400 700", "normal")],
    "Figtree": [("figtree/Figtree[wght].ttf", "300 900", "normal")],
    "Instrument Serif": [("instrument-serif/InstrumentSerif-Regular.ttf", "400", "normal"),
                         ("instrument-serif/InstrumentSerif-Italic.ttf", "400", "italic")],
    "Inter": [("inter/Inter[opsz,wght].ttf", "100 900", "normal")],
    "JetBrains Mono": [("jetbrains-mono/JetBrainsMono[wght].ttf", "100 800", "normal")],
    "Manrope": [("manrope/Manrope[wght].ttf", "200 800", "normal")],
    "Montserrat": [("montserrat/Montserrat[wght].ttf", "100 900", "normal")],
    "Permanent Marker": [("permanent-marker/PermanentMarker-Regular.ttf", "400", "normal")],
    "Playfair Display": [("playfair-display/PlayfairDisplay[wght].ttf", "400 900", "normal"),
                         ("playfair-display/PlayfairDisplay-Italic[wght].ttf", "400 900", "italic")],
    "Sora": [("sora/Sora[wght].ttf", "100 800", "normal")],
}


def css_fontes():
    base = pasta_fontes()
    linhas = []
    for fam, arqs in FONTES.items():
        for arq, peso, estilo in arqs:
            p = base / arq
            if p.exists():
                linhas.append(f'@font-face{{font-family:"{fam}";src:url("{p.as_uri()}");'
                              f'font-weight:{peso};font-style:{estilo};font-display:block}}')
    return "\n".join(linhas)


# ---------------------------------------------------------------- marca -> variáveis CSS
def css_marca(marca):
    c = marca.get("cores", {})

    def pega(*chaves, padrao):
        for k in chaves:
            if c.get(k):
                return c[k]
        return padrao
    bg = pega("bg", padrao="#111111")
    ink = pega("ink", padrao="#F5F5F5")
    destaque = pega("destaque", padrao="#FFD400")
    paper = pega("paper", padrao="#F4EFE6")
    paper_ink = pega("paper_ink", padrao=bg)
    v = {
        "bg": bg, "bg2": pega("bg2", "panel", padrao=bg), "panel": pega("panel", padrao=bg),
        "panel2": pega("panel2", "panel", padrao=bg), "line": pega("line", padrao="#333333"),
        "line2": pega("line2", "line", padrao="#444444"), "ink": ink, "ink2": pega("ink2", padrao=ink),
        "dim": pega("dim", padrao="#999999"), "faint": pega("faint", "dim", padrao="#777777"),
        "destaque": destaque, "numero": pega("numero", padrao=destaque), "paper": paper, "paper-ink": paper_ink,
        "destaque-claro": pega("destaque_no_claro", padrao=paper_ink),
    }
    deg = c.get("degrade_destaque") or [destaque, destaque]
    linhas = [f"--{k}:{val};" for k, val in v.items()]
    linhas.append(f"--degrade:linear-gradient(135deg,{','.join(deg)});")
    for i, cor in enumerate(deg[:3]):
        linhas.append(f"--deg{i}:{cor};")
    f = marca.get("fontes", {})
    if f.get("apoio", {}).get("familia"):
        linhas.append(f'--fonte-marca:"{f["apoio"]["familia"]}";')
    if f.get("titulo", {}).get("familia"):
        linhas.append(f'--fonte-marca-titulo:"{f["titulo"]["familia"]}";')
    raio = marca.get("forma", {}).get("raio")
    if raio is not None:
        linhas.append(f"--raio:{raio}px;")
    return ":root{" + "".join(linhas) + "}"


# ---------------------------------------------------------------- leitura do carrossel
def le_json(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def acha_perfil(pasta, dados):
    cands = []
    if dados.get("perfil"):
        cands.append((pasta / dados["perfil"]).resolve())
    cands += [pasta / "perfil.json", pasta.parent / "perfil.json", pasta.parent.parent / "perfil.json"]
    for p in cands:
        if p.exists():
            return p
    sys.exit(f"✗ sem perfil.json para {pasta} (rode a primeira vez do cliente: @, foto de perfil, look, marca)")


def carrega(pasta):
    pasta = Path(pasta).resolve()
    sj = pasta / "slides.json"
    if not sj.exists():
        sys.exit(f"✗ não achei {sj}")
    dados = le_json(sj)
    pp = acha_perfil(pasta, dados)
    perfil = le_json(pp)
    base_perfil = pp.parent
    mp = (base_perfil / perfil.get("marca", "marca.json")).resolve()
    if not mp.exists():
        sys.exit(f"✗ o perfil {pp} aponta a marca {mp}, que não existe")
    marca = le_json(mp)
    foto_perfil = perfil.get("foto_perfil")
    perfil["_foto_perfil_abs"] = str((base_perfil / foto_perfil).resolve()) if foto_perfil else None
    perfil["_pasta"] = str(base_perfil)
    valida(dados)
    return pasta, dados, perfil, marca


def valida(dados):
    sl = dados.get("slides")
    if not isinstance(sl, list) or not sl:
        sys.exit("✗ slides.json sem a lista \"slides\"")
    if len(sl) > 20:
        sys.exit("✗ o Instagram aceita até 20 slides; corte o carrossel")
    erros = []
    for i, s in enumerate(sl, 1):
        if s.get("tipo") not in TIPOS:
            erros.append(f"slide {i}: tipo \"{s.get('tipo')}\" não existe (use {', '.join(TIPOS)})")
        if not (s.get("titulo") or s.get("numero") or s.get("itens")):
            erros.append(f"slide {i}: sem título")
        if s.get("tipo") == "lista" and not s.get("itens"):
            erros.append(f"slide {i}: tipo lista sem \"itens\"")
        d = s.get("destaque")
        if d and d.lower() not in (s.get("titulo") or "").lower():
            erros.append(f"slide {i}: o destaque \"{d}\" não aparece no título")
    if erros:
        sys.exit("✗ slides.json com problema:\n  " + "\n  ".join(erros))


def chave_look(nome):
    if not nome:
        return None
    nome = nome.strip()
    if nome.upper() in LOOKS:
        return LOOKS[nome.upper()]
    if nome in LOOKS.values() or (LOOKS_DIR / nome / "look.js").exists():
        return nome
    sys.exit(f"✗ look \"{nome}\" não existe. Looks: " + ", ".join(f"{k} {v}" for k, v in LOOKS.items()))


# ---------------------------------------------------------------- aprovação do texto
def assinatura_slide(s):
    so_texto = {k: s.get(k) for k in CAMPOS_DE_TEXTO if s.get(k) not in (None, "", [])}
    return hashlib.sha256(json.dumps(so_texto, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:12]


def marca_do_desenho(pasta, dados, perfil, marca, n):
    """Tudo o que muda o desenho do slide (texto, posição, arquivo da foto, total, visual, perfil e marca): diz se o PNG que
    está na pasta é o de agora."""
    s = dados["slides"][n - 1]
    fotos = [resolve_foto(pasta, perfil, s.get("foto")), perfil.get("_foto_perfil_abs")]
    tudo = [s, len(dados["slides"]), dados.get("look"), dados.get("rede"), {k: v for k, v in perfil.items() if not k.startswith("_")}, marca,
            [hashlib.sha256(Path(f).read_bytes()).hexdigest() if f and Path(f).is_file() else "" for f in fotos]]
    return hashlib.sha256(json.dumps(tudo, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:12]


def soma_dos_png(pasta, total):
    """De quais PNG o PDF foi feito: muda quando um slide é refeito, entra ou sai."""
    h = hashlib.sha256()
    for n in range(1, total + 1):
        h.update((Path(pasta) / "png" / f"slide-{n:02d}.png").read_bytes())
    return f"{total}-{h.hexdigest()[:12]}"


def aprovar(pasta, ok, slide=None):
    pasta, dados, _, _ = carrega(pasta)
    if not ok or len(ok.strip()) < 2:
        sys.exit("✗ --ok precisa da frase do usuário que aprovou o texto")
    ap_p = pasta / "aprovacao.json"
    ap = le_json(ap_p) if ap_p.exists() else {"slides": {}, "historico": []}
    alvo = [slide] if slide else range(1, len(dados["slides"]) + 1)
    for n in alvo:
        ap["slides"][str(n)] = assinatura_slide(dados["slides"][n - 1])
    ap["historico"].append({"ok": ok, "slides": list(alvo)})
    ap_p.write_text(json.dumps(ap, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"✓ texto aprovado ({'slide ' + str(slide) if slide else 'todos os slides'}): \"{ok}\"")


def confere_aprovacao(pasta, dados, alvo):
    ap_p = pasta / "aprovacao.json"
    if os.environ.get("CARROSSEL_TESTE") == "1":
        return
    if not ap_p.exists():
        sys.exit("✗ o texto ainda não foi aprovado. Mostre o texto slide a slide ao usuário e, com o ok:\n"
                 f"  carrossel.py aprovar {pasta} --ok \"<frase do usuário>\"")
    ap = le_json(ap_p)["slides"]
    mudou = [n for n in alvo if ap.get(str(n)) != assinatura_slide(dados["slides"][n - 1])]
    if mudou:
        sys.exit(f"✗ o texto do(s) slide(s) {', '.join(map(str, mudou))} mudou depois da aprovação "
                 "(ou nunca foi aprovado). Mostre de novo e aprove: carrossel.py aprovar <pasta> --slide N --ok \"...\"")


# ---------------------------------------------------------------- HTML de cada slide
def uri(p):
    return Path(p).resolve().as_uri() if p else None


def resolve_foto(pasta, perfil, foto):
    if not foto:
        return None
    if re.match(r"^(https?:|data:)", foto):
        sys.exit("✗ foto da internet não entra no carrossel: baixe para a pasta do cliente (e confira a licença)")
    for base in (pasta, Path(perfil["_pasta"])):
        p = (base / foto).resolve()
        if p.exists():
            return str(p)
    sys.exit(f"✗ foto não encontrada: {foto} (procurei em {pasta} e {perfil['_pasta']})")


def html_slide(pasta, dados, perfil, marca, look, n):
    s = dict(dados["slides"][n - 1])
    s["foto"] = uri(resolve_foto(pasta, perfil, s.get("foto")))
    total = len(dados["slides"])
    ctx = {
        "slide": s, "n": n, "total": total, "look": look, "rede": dados.get("rede", "instagram"),
        "perfil": {"arroba": perfil.get("arroba", ""), "nome": perfil.get("nome", ""),
                   "foto": uri(perfil.get("_foto_perfil_abs"))},
        "marca": {"nome": marca.get("nome", ""), "contraste_proibido": marca.get("contraste_proibido", [])},
        "fotos_do_post": [uri(resolve_foto(pasta, perfil, x.get("foto"))) for x in dados["slides"]],
        "semente": int(hashlib.sha256(f"{dados.get('titulo_do_post', '')}{n}".encode()).hexdigest()[:6], 16),
    }
    dados_js = json.dumps(ctx, ensure_ascii=False).replace("</", "<\\/")
    ld = LOOKS_DIR / look
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>slide {n}</title>
<style>{css_fontes()}</style>
<link rel="stylesheet" href="{uri(AQUI / 'base.css')}">
<link rel="stylesheet" href="{uri(FIG_DIR / 'figurinhas.css')}">
<link rel="stylesheet" href="{uri(ld / 'look.css')}">
<style>{css_marca(marca)}</style>
</head><body class="look-{look} tipo-{html.escape(s.get('tipo', 'conteudo'))}">
<main class="slide" id="slide"></main>
<script>window.CARROSSEL={dados_js};</script>
<script src="{uri(FIG_DIR / 'figurinhas.js')}"></script>
<script src="{uri(AQUI / 'base.js')}"></script>
<script src="{uri(ld / 'look.js')}"></script>
<script>Carrossel.monta();</script>
</body></html>
"""


# ---------------------------------------------------------------- Chrome sem tela
def acha_chrome():
    cands = [os.environ.get("CARROSSEL_CHROME"),
             "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
             "/Applications/Chromium.app/Contents/MacOS/Chromium",
             "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
             shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chromium-browser"),
             shutil.which("chrome"), shutil.which("msedge"),
             r"C:\Program Files\Google\Chrome\Application\chrome.exe",
             r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"]
    pw = Path.home() / "Library/Caches/ms-playwright"
    if pw.is_dir():
        cands += [str(p) for p in sorted(pw.glob("chromium-*/chrome-mac*/Chromium.app/Contents/MacOS/Chromium"))]
        cands += [str(p) for p in sorted(pw.glob("chromium-*/chrome-mac*/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing"))]
    for c in cands:
        if c and Path(c).exists():
            return c
    sys.exit("✗ não achei o Chrome. Instale o Google Chrome ou aponte CARROSSEL_CHROME=<caminho do executável>")


def chrome(args, saida_texto=False):
    perfil_tmp = tempfile.mkdtemp(prefix="carrossel-chrome-")
    cmd = [acha_chrome(), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
           "--no-default-browser-check", "--force-device-scale-factor=1", "--allow-file-access-from-files",
           f"--user-data-dir={perfil_tmp}", f"--window-size={W},{H}"] + args
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    finally:
        shutil.rmtree(perfil_tmp, ignore_errors=True)
    return r.stdout if saida_texto else r


def mede_cli(arq_html):
    """Reserva para quem não tem o canal de depuração (Windows): relógio virtual, com nova tentativa."""
    for budget in ("6000", "15000"):
        dom = chrome(["--dump-dom", Path(arq_html).as_uri(), f"--virtual-time-budget={budget}"], saida_texto=True)
        m = re.search(r"<body[^>]*>", dom)
        tag = m.group(0) if m else ""
        st = re.search(r'data-status="([^"]*)"', tag)
        if st:
            pr = re.search(r'data-problemas="([^"]*)"', tag)
            esc = re.search(r'data-escala="([^"]*)"', tag)
            return {"status": st.group(1), "problemas": json.loads(html.unescape(pr.group(1))) if pr else [],
                    "escala": esc.group(1) if esc else ""}
    return {"status": "sem-resposta", "problemas": [], "escala": ""}


def fotografa(arq_html, png, largura=W, altura=H):
    """PNG de uma página qualquer (espera fonte e imagem)."""
    if pode_usar_pipe():
        with Navegador(acha_chrome(), largura, altura) as nav:
            alvo, s = nav.abre(Path(arq_html).resolve().as_uri(), espera_status=False)
            nav.png(s, png)
            nav.fecha(alvo)
    else:
        chrome([f"--screenshot={png}", f"--window-size={largura},{altura}", "--virtual-time-budget=15000", Path(arq_html).resolve().as_uri()])
    if not Path(png).exists():
        sys.exit(f"✗ o Chrome não gerou {png}")


def relata(n, r):
    st, probs, esc = r["status"], r["problemas"], r["escala"]
    if st == "ok":
        print(f"  ✓ slide {n:02d} cabe (escala do texto {esc})")
        return []
    if st == "corta":
        for p in probs:
            if p.get("campo") == "foto":
                print(f"  ✖ slide {n:02d}: {p.get('erro')}")
            else:
                print(f"  ✖ slide {n:02d}: o campo \"{p.get('campo')}\" não cabe nem no mínimo legível "
                      f"({p.get('min')} px). Corte uns {p.get('sobra_pct', '?')}% desse texto")
        return probs
    print(f"  ✖ slide {n:02d}: a página não respondeu ({st}, etapa {r.get('etapa') or '?'}); confira o look.js")
    return [{"campo": "?", "erro": st}]


def processa(arqs, pasta_png=None):
    """Mede todos os slides; se tudo couber e pasta_png vier, tira os PNG. Devolve {n: problemas}."""
    problemas = {}
    if pode_usar_pipe():
        with Navegador(acha_chrome()) as nav:
            abertos = {}
            for n, arq in sorted(arqs.items()):
                alvo, s = nav.abre(Path(arq).as_uri())
                abertos[n] = (alvo, s)
                p = relata(n, nav.estado(s))
                if p:
                    problemas[n] = p
            if pasta_png and not problemas:
                for n, (alvo, s) in sorted(abertos.items()):
                    nav.png(s, Path(pasta_png) / f"slide-{n:02d}.png")
            for alvo, _ in abertos.values():
                nav.fecha(alvo)
        return problemas
    for n, arq in sorted(arqs.items()):
        p = relata(n, mede_cli(arq))
        if p:
            problemas[n] = p
    if pasta_png and not problemas:
        for n, arq in sorted(arqs.items()):
            chrome([f"--screenshot={Path(pasta_png) / f'slide-{n:02d}.png'}", "--virtual-time-budget=15000",
                    Path(arq).as_uri()])
    return problemas


# ---------------------------------------------------------------- comandos
def prepara(pasta, dados, perfil, marca, look, alvo, saida=None):
    saida = Path(saida or pasta)
    (saida / "html").mkdir(parents=True, exist_ok=True)
    arqs = {}
    for n in alvo:
        p = saida / "html" / f"slide-{n:02d}.html"
        p.write_text(html_slide(pasta, dados, perfil, marca, look, n), encoding="utf-8")
        arqs[n] = p
    return arqs


def look_do(dados, perfil, arg):
    return chave_look(arg) or chave_look(dados.get("look")) or chave_look(perfil.get("look")) or "folha-limpa"


def cmd_checar(a):
    pasta, dados, perfil, marca = carrega(a.pasta)
    look = look_do(dados, perfil, a.look)
    alvo = [a.slide] if a.slide else list(range(1, len(dados["slides"]) + 1))
    print(f"• medindo {len(alvo)} slide(s) no look {look}")
    probs = processa(prepara(pasta, dados, perfil, marca, look, alvo))
    if probs:
        sys.exit("✗ texto que não cabe: encurte esses campos no slides.json (e aprove de novo) antes de desenhar")
    print("✓ todo o texto cabe")


def cmd_desenhar(a):
    pasta, dados, perfil, marca = carrega(a.pasta)
    look = look_do(dados, perfil, a.look)
    total = len(dados["slides"])
    alvo = [a.slide] if a.slide else list(range(1, total + 1))
    if a.slide and not 1 <= a.slide <= total:
        sys.exit(f"✗ o carrossel tem {total} slides")
    if getattr(a, "ok", None):   # aprovar e desenhar num comando só: emendar dois com && pede permissão à pessoa
        aprovar(a.pasta, a.ok, a.slide)
    confere_aprovacao(pasta, dados, alvo)
    saida = Path(a.saida).resolve() if a.saida else pasta
    print(f"• look {look} · {len(alvo)} slide(s) · {saida}")
    arqs = prepara(pasta, dados, perfil, marca, look, alvo, saida)
    (saida / "png").mkdir(exist_ok=True)
    if processa(arqs, saida / "png"):
        sys.exit("✗ parei: tem texto que não cabe (ou foto que não abriu). Encurte no slides.json, mostre ao usuário e aprove de novo.")
    for n in alvo:
        confere_png(saida / "png" / f"slide-{n:02d}.png")
    print(f"✓ {len(alvo)} PNG em {saida / 'png'}")
    if not a.sem_previa:
        faz_previa(saida, dados, perfil)
    resumo_p = saida / "carrossel.json"
    resumo = le_json(resumo_p) if resumo_p.exists() else {}
    desenhados = resumo.get("desenhados") or {}
    desenhados.update({str(n): {"marca": marca_do_desenho(pasta, dados, perfil, marca, n), "look": look} for n in alvo})
    resumo.update(look=look, slides=total, rede=dados.get("rede", "instagram"), desenhados=desenhados)
    if (a.pdf or dados.get("rede") == "linkedin") and faz_pdf(saida, total):
        resumo["pdf_de"] = soma_dos_png(saida, total)
    resumo_p.write_text(json.dumps(resumo, indent=1), encoding="utf-8")


def confere_png(p):
    b = Path(p).read_bytes()[:32]
    if b[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit(f"✗ {p} não é PNG")
    w, h = int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big")
    if (w, h) != (W, H):
        sys.exit(f"✗ {p} saiu {w}x{h}, não {W}x{H}")


def faz_previa(saida, dados, perfil):
    saida = Path(saida)
    pngs = sorted((saida / "png").glob("slide-*.png"))
    foto = perfil.get("_foto_perfil_abs")
    if foto:
        destino = saida / ("perfil" + Path(foto).suffix.lower())
        if Path(foto).resolve() != destino.resolve():
            shutil.copyfile(foto, destino)
        foto_rel = destino.name
    else:
        foto_rel = ""
    modelo = (AQUI / "previa.html").read_text(encoding="utf-8")
    info = {"arroba": perfil.get("arroba", ""), "nome": perfil.get("nome", ""), "foto": foto_rel,
            "slides": [f"png/{p.name}" for p in pngs], "legenda": dados.get("legenda", ""),
            "rede": dados.get("rede", "instagram")}
    (saida / "previa.html").write_text(
        modelo.replace("/*DADOS*/null", json.dumps(info, ensure_ascii=False).replace("</", "<\\/")), encoding="utf-8")
    print(f"✓ prévia: {saida / 'previa.html'}")


def faz_pdf(saida, total):
    saida = Path(saida)
    imgs = "".join(f'<img src="png/slide-{n:02d}.png">' for n in range(1, total + 1))
    p = saida / "html" / "_pdf.html"
    p.parent.mkdir(exist_ok=True)
    p.write_text(f"""<!doctype html><html><head><meta charset="utf-8"><style>
@page{{size:{W}px {H}px;margin:0}} html,body{{margin:0}} img{{display:block;width:{W}px;height:{H}px;break-after:page}}
</style></head><body>{imgs.replace('src="png/', 'src="../png/')}</body></html>""", encoding="utf-8")
    pdf = saida / "carrossel.pdf"
    pdf.unlink(missing_ok=True)   # se este não sair, o antigo não pode passar por ele
    if pode_usar_pipe():
        with Navegador(acha_chrome()) as nav:
            alvo, s = nav.abre(p.as_uri(), espera_status=False)
            nav.pdf(s, pdf, W, H)
            nav.fecha(alvo)
    else:
        chrome([f"--print-to-pdf={pdf}", "--no-pdf-header-footer", "--virtual-time-budget=15000", p.as_uri()])
    print(f"✓ PDF para o LinkedIn: {pdf}" if pdf.exists() else "⚠ o PDF não saiu (os PNG estão prontos)")
    return pdf.exists()


def cmd_finalizar(a):
    """Leva os PNG aprovados (e o PDF, se houver) do trabalho para a pasta final/ da peça. Nunca troca em silêncio o que já está lá."""
    pasta, dados, perfil, marca = carrega(a.pasta)
    total = len(dados["slides"])
    confere_aprovacao(pasta, dados, range(1, total + 1))
    arqs = [pasta / "png" / f"slide-{n:02d}.png" for n in range(1, total + 1)]
    faltam = [p.name for p in arqs if not p.exists()]
    if faltam:
        sys.exit(f"✗ falta desenhar: {', '.join(faltam)} (rode: carrossel.py desenhar {pasta})")
    resumo_p = pasta / "carrossel.json"
    resumo = le_json(resumo_p) if resumo_p.exists() else {}
    desenhados = {k: v if isinstance(v, dict) else {} for k, v in (resumo.get("desenhados") or {}).items()}
    velhos = [n for n in range(1, total + 1)
              if desenhados.get(str(n), {}).get("marca") != marca_do_desenho(pasta, dados, perfil, marca, n)]
    if velhos:
        um = f" --slide {velhos[0]}" if len(velhos) == 1 else ""
        sys.exit(f"✗ precisa desenhar de novo o(s) slide(s) {', '.join(map(str, velhos))}: algo mudou depois do desenho (texto, foto, visual, "
                 f"marca ou perfil), ou o desenho é de uma versão anterior do BLACK UNLEASHED. Desenhe, mostre à pessoa e finalize: "
                 f"carrossel.py desenhar {pasta}{um}")
    visuais = sorted({desenhados[str(n)].get("look") or "" for n in range(1, total + 1)})
    if len(visuais) > 1:
        sys.exit(f"✗ os slides foram desenhados em visuais diferentes ({', '.join(visuais)}). Desenhe todos no mesmo: carrossel.py desenhar {pasta}")
    for p in arqs:
        confere_png(p)
    pdf = pasta / "carrossel.pdf"
    if pdf.exists() or dados.get("rede") == "linkedin":
        soma = soma_dos_png(pasta, total)
        if not pdf.exists() or resumo.get("pdf_de") != soma:   # um slide foi refeito, entrou ou saiu depois do PDF
            if not faz_pdf(pasta, total):
                sys.exit(f"✗ o PDF não saiu, e nada foi para a final/. Rode: carrossel.py desenhar {pasta} --pdf")
            resumo["pdf_de"] = soma
            resumo_p.write_text(json.dumps(resumo, indent=1), encoding="utf-8")
        arqs.append(pdf)
    final = (pasta.parent if pasta.name == "trabalho" else pasta) / "final"
    final.mkdir(exist_ok=True)
    mudam = [p for p in arqs if (final / p.name).exists() and (final / p.name).read_bytes() != p.read_bytes()]
    sobram = [p for p in [*sorted(final.glob("slide-*.png")), *final.glob("carrossel.pdf")] if p.name not in {x.name for x in arqs}]
    if (mudam or sobram) and not a.trocar:
        sys.exit(f"✗ em {final} já há uma versão diferente deste carrossel. Nada mudou. Se é para ir ao ar a nova, repita com --trocar: "
                 "a anterior fica guardada na pasta de trabalho.")
    if mudam or sobram:
        guarda = pasta / f"final-anterior-{datetime.datetime.now():%Y-%m-%d-%H%M%S-%f}"
        guarda.mkdir()
        for p in mudam:
            shutil.copy2(final / p.name, guarda / p.name)
        for p in sobram:   # o carrossel novo tem menos slides: o que sobrou sai do que vai ao ar
            shutil.move(str(p), str(guarda / p.name))
        print(f"• a versão anterior ficou em {guarda}")
    for p in arqs:
        shutil.copy2(p, final / p.name)
    print(f"✓ pronto para publicar: {total} PNG{' e o PDF' if len(arqs) > total else ''} em {final}: "
          + ", ".join(p.name for p in arqs))


def cmd_previa(a):
    pasta, dados, perfil, _ = carrega(a.pasta)
    faz_previa(pasta, dados, perfil)


def cmd_looks(_a):
    for k, v in LOOKS.items():
        md = LOOKS_DIR / v / "look.md"
        linha = ""
        if md.exists():
            for l in md.read_text(encoding="utf-8").splitlines():
                if l.startswith("> "):
                    linha = l[2:].strip()
                    break
        ok = "✓" if (LOOKS_DIR / v / "look.js").exists() else "·"
        print(f"{ok} {k} {v:16s} {linha}")


def cmd_amostras(a):
    """3 slides de amostra (capa, conteúdo, cta) de cada look, com as fotos do cliente, para ele escolher."""
    cliente = Path(a.pasta).resolve()
    perfil_p = cliente / "perfil.json"
    if not perfil_p.exists():
        sys.exit(f"✗ {perfil_p} não existe")
    perfil_dados = le_json(perfil_p)
    looks = [chave_look(x) for x in a.looks.split(",")] if a.looks else list(LOOKS.values())
    saida = cliente / "amostras-de-look"
    saida.mkdir(exist_ok=True)
    resumo = []
    for look in looks:
        amostra = LOOKS_DIR / look / "amostra.json"
        if not amostra.exists():
            print(f"  · {look}: ainda sem amostra.json")
            continue
        dados = le_json(amostra)
        foto_perfil = (cliente / perfil_dados.get("foto_perfil", "")).resolve() if perfil_dados.get("foto_perfil") else None
        fotos = sorted([p for p in (cliente / "fotos").glob("*") if p.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")
                        and p.resolve() != foto_perfil and not p.stem.lower().startswith("perfil")]) \
            if (cliente / "fotos").is_dir() else []
        k = 0
        for s in dados["slides"]:
            if s.get("foto") == "@cliente":
                s["foto"] = str(fotos[k % len(fotos)]) if fotos else None
                k += 1
        pasta_look = saida / look
        pasta_look.mkdir(exist_ok=True)
        dados["perfil"] = os.path.relpath(perfil_p, pasta_look)
        (pasta_look / "slides.json").write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
        os.environ["CARROSSEL_TESTE"] = "1"
        ns = argparse.Namespace(pasta=str(pasta_look), look=look, slide=None, pdf=False, sem_previa=True, saida=None)
        cmd_desenhar(ns)
        resumo.append((look, [f"{look}/png/slide-{n:02d}.png" for n in range(1, len(dados['slides']) + 1)]))
    linhas = ""
    for lk, ss in resumo:
        imgs = "".join('<img src="%s">' % s for s in ss)
        linhas += f"<section><h2>{lk}</h2><div>{imgs}</div></section>"
    (saida / "escolher-look.html").write_text(f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<title>Escolha o look</title><style>body{{margin:0;padding:32px;background:#111;color:#eee;font:16px system-ui}}
h2{{font-weight:600;margin:28px 0 10px}} section div{{display:flex;gap:12px;overflow-x:auto}}
img{{height:420px;border-radius:6px}}</style></head><body><h1>Escolha o look do seu carrossel</h1>{linhas}</body></html>""",
                                             encoding="utf-8")
    print(f"✓ amostras: {saida / 'escolher-look.html'}")


def main():
    ap = argparse.ArgumentParser(description="carrossel-unleashed")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("looks")
    s.set_defaults(f=cmd_looks)
    s = sub.add_parser("aprovar")
    s.add_argument("pasta")
    s.add_argument("--ok", required=True)
    s.add_argument("--slide", type=int)
    s.set_defaults(f=lambda a: aprovar(a.pasta, a.ok, a.slide))
    for nome, f in (("checar", cmd_checar), ("desenhar", cmd_desenhar)):
        s = sub.add_parser(nome)
        s.add_argument("pasta")
        s.add_argument("--look")
        s.add_argument("--slide", type=int)
        if nome == "desenhar":
            s.add_argument("--ok")
            s.add_argument("--pdf", action="store_true")
            s.add_argument("--sem-previa", action="store_true")
            s.add_argument("--saida")
        s.set_defaults(f=f)
    s = sub.add_parser("finalizar")
    s.add_argument("pasta")
    s.add_argument("--trocar", action="store_true")
    s.set_defaults(f=cmd_finalizar)
    s = sub.add_parser("previa")
    s.add_argument("pasta")
    s.set_defaults(f=cmd_previa)
    s = sub.add_parser("amostras")
    s.add_argument("pasta")
    s.add_argument("--looks")
    s.set_defaults(f=cmd_amostras)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
