# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Monta uma cena do plano a partir de um efeito (ou legenda) da biblioteca, na marca do projeto.

Uso:
  python3 montar.py <chave> --params <parametros.json> --marca <marca.json> --projeto <$P/pecas> --id <C03>
                    [--de <s>]   # T veio em tempo absoluto do vídeo: subtrai o início da cena

  <chave> = pull-back-reveal · freeze-and-label · pointer-callout · timeline-burn · before-after · zoom-through ·
            ui-world · phone-mockup · legendas/vitrine · legendas/rotulo-e-peso · legendas/uma-palavra ·
            legendas/caderno · legendas/assinatura
            v1 lote 1 (peca.html): two · print-real · pilha-de-valor · preco-cta · recibo · janela-chat ·
            ilha-de-edicao · antes-depois · pagina-celular
            v3 lote 4 (com recorte): paineis-de-vidro · orbita-de-reels · neon-na-parede · recorte-de-papel ·
            corpo-janela (midia com "mascara": "recorte" = só dentro do contorno da pessoa)

O que faz (tudo local, nada de rede no render):
  1. lê efeitos/<chave>/efeito.html e cola nele _base/base.css, os tokens da marca (variáveis CSS + @font-face)
     as linhas `const T`, `const P`, `const M`, `const ID`, `const DUR` e `const FX = FXbase(...)` no topo do script
     (o _base/base.js vai uma vez para assets/vendor/fx-base.js, carregado pelo index.html);
  2. copia as fontes da marca de estudio-video/fontes/ para <projeto>/assets/fonts/;
  3. prepara a mídia de P.midia em <projeto>/assets/<id>/ com ffmpeg (trecho do bruto com quadro-chave a cada
     quadro de segundo, recorte .mov -> .webm com alfa, quadro parado, quadro desfocado, versão tratada);
  4. copia o GSAP que vem com o hyperframes para <projeto>/assets/vendor/ (uma vez);
  5. grava <projeto>/compositions/<id>/index.html (com o parametros.json da cena ao lado) e refaz <projeto>/index.html com as cenas em sequência
     (lista em <projeto>/cenas.json; o corte por cena sai com ffmpeg pelo início e duração de cada uma).
"""
import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
EFEITOS = AQUI.parent
def _acha_fontes():
    """v1: FX_FONTES; senão estudio-video/fontes ao lado da biblioteca; senão a da skill, subindo até a pasta com .claude/."""
    if os.environ.get("FX_FONTES"):
        return Path(os.environ["FX_FONTES"])
    if (EFEITOS.parent / "fontes").exists():
        return EFEITOS.parent / "fontes"
    for p in EFEITOS.parents:
        if (p / ".claude" / "skills" / "estudio-video" / "fontes").exists():
            return p / ".claude" / "skills" / "estudio-video" / "fontes"
    return EFEITOS.parent / "fontes"


FONTES = _acha_fontes()
CABECALHO = "BLACK UNLEASHED · biblioteca de efeitos · código original"

# família -> [(arquivo em fontes/, estilo, pesos)]
FAMILIAS = {
    "Bricolage Grotesque": [("bricolage-grotesque/BricolageGrotesque[opsz,wdth,wght].ttf", "normal", "200 800")],
    "Manrope": [("manrope/Manrope[wght].ttf", "normal", "200 800")],
    "JetBrains Mono": [("jetbrains-mono/JetBrainsMono[wght].ttf", "normal", "100 800")],
    "Instrument Serif": [("instrument-serif/InstrumentSerif-Regular.ttf", "normal", "400"),
                         ("instrument-serif/InstrumentSerif-Italic.ttf", "italic", "400")],
    "Playfair Display": [("playfair-display/PlayfairDisplay[wght].ttf", "normal", "400 900"),
                         ("playfair-display/PlayfairDisplay-Italic[wght].ttf", "italic", "400 900")],
    "Figtree": [("figtree/Figtree[wght].ttf", "normal", "300 900")],
    "Caveat": [("caveat/Caveat[wght].ttf", "normal", "400 700")],
    "Inter": [("inter/Inter[opsz,wght].ttf", "normal", "100 900")],
    "Montserrat": [("montserrat/Montserrat[wght].ttf", "normal", "100 900")],
    "Sora": [("sora/Sora[wght].ttf", "normal", "100 800")],
    "Anton": [("anton/Anton-Regular.ttf", "normal", "400")],
    "Permanent Marker": [("permanent-marker/PermanentMarker-Regular.ttf", "normal", "400")],
    "Silkscreen": [("silkscreen/Silkscreen-Regular.ttf", "normal", "400"),          # v3: pixel do L16
                   ("silkscreen/Silkscreen-Bold.ttf", "normal", "700")],
    "Barlow Condensed": [("barlow-condensed/BarlowCondensed-Bold.ttf", "normal", "700"),
                         ("barlow-condensed/BarlowCondensed-ExtraBold.ttf", "normal", "800"),
                         ("barlow-condensed/BarlowCondensed-BoldItalic.ttf", "italic", "700"),
                         ("barlow-condensed/BarlowCondensed-ExtraBoldItalic.ttf", "italic", "800")],
}
# Reserva do DNA Editorial (só quando a marca permite fonte a mais: P.fonte_extra_permitida).
RESERVA_SERIFA = {"familia": "Instrument Serif", "peso": 400}
RESERVA_MANUSCRITA = {"familia": "Caveat", "peso": 700}


def erro(msg):
    sys.exit(f"✗ {msg}")


def le(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


# ---------------------------------------------------------------- marca
def normaliza_marca(m, extra):
    """Preenche as cores e fontes que a marca não tem com as dela mesma (nunca com cor de fora)."""
    c = dict(m["cores"])
    for k in ("bg", "panel", "line", "ink", "destaque"):
        if k not in c:
            erro(f"marca sem a cor obrigatória '{k}'")
    c.setdefault("bg2", c["bg"])
    c.setdefault("panel2", c["panel"])
    c.setdefault("line2", c["line"])
    c.setdefault("ink2", c["ink"])
    c.setdefault("dim", c["ink2"])
    c.setdefault("numero", c["destaque"])
    c.setdefault("paper", c["ink"])
    c.setdefault("paper_ink", c["bg"])
    c.setdefault("assuntos", {})
    if len(c.get("degrade_destaque") or []) < 2:
        c["degrade_destaque"] = [c["numero"], c["destaque"]]
    f = {k: dict(v) for k, v in m["fontes"].items()}
    f.setdefault("rotulo", f["apoio"])
    tem_serifa = "serifa" in f or bool(extra)
    f.setdefault("serifa", RESERVA_SERIFA if extra else f["titulo"])
    if "manuscrita" not in f and extra:
        f["manuscrita"] = RESERVA_MANUSCRITA
    forma = {"raio": 20, "fio": 1.5, "brilho": ""}
    forma.update(m.get("forma") or {})
    out = dict(m)
    out.update({"cores": c, "fontes": f, "forma": forma, "_tem_serifa": tem_serifa})
    return out


def hex_rgb(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    return ",".join(str(int(h[i:i + 2], 16)) for i in (0, 2, 4))


def tokens_css(m, cena_sel, projeto):
    c, f, forma = m["cores"], m["fontes"], m["forma"]
    linhas = []
    for k in ("bg", "bg2", "panel", "panel2", "line", "line2", "ink", "ink2", "dim", "destaque", "numero", "paper", "paper_ink"):
        nome = k.replace("_", "-")
        linhas.append(f"--{nome}: {c[k]}; --{nome}-rgb: {hex_rgb(c[k])};")
    linhas.append(f"--deg: linear-gradient(90deg, {', '.join(c['degrade_destaque'])});")
    linhas.append(f"--raio: {forma['raio']}px; --fio: {forma['fio']}px;")
    faces, usadas = [], set()
    for papel in ("titulo", "apoio", "rotulo", "serifa", "manuscrita"):
        if papel not in f:
            continue
        fam = f[papel]["familia"]
        linhas.append(f'--f-{papel}: "{fam}"; --w-{papel}: {f[papel].get("peso", 400)};')
        if papel == "titulo":
            linhas.append(f'--ls-titulo: {f[papel].get("espacamento_em", -0.02)}em; --lh-titulo: {f[papel].get("entrelinha", 1.02)};')
        if fam not in usadas:
            usadas.add(fam)
            faces += font_faces(fam, f[papel].get("arquivo"), projeto)
    texto = f["serifa"] if m.get("_tem_serifa") else f["apoio"]          # caderno: serifa de texto (ou apoio)
    linhas.append(f'--f-texto: "{texto["familia"]}"; --w-texto: {texto.get("peso", 400) if m.get("_tem_serifa") else 500};')
    tem_manu = "1" if "manuscrita" in f else "0"
    linhas.append(f"--tem-manuscrita: {tem_manu};")
    return "\n".join(faces) + f"\n{cena_sel} {{ {' '.join(linhas)} }}"


def fontes_estilo(pedidas, cena_sel, projeto):
    """v3: { papel: família } -> @font-face + --fe-<papel>. Só famílias OFL registradas em FAMILIAS."""
    faces, linhas = [], []
    for papel, fam in pedidas.items():
        if fam not in FAMILIAS:
            erro(f"fonte de estilo '{fam}' não está em FAMILIAS (baixe a OFL para fontes/ com a licença e registre)")
        faces += font_faces(fam, None, projeto)
        linhas.append(f'--fe-{papel}: "{fam}";')
    return "\n".join(faces) + f"\n{cena_sel} {{ {' '.join(linhas)} }}"


def font_faces(fam, arquivo, projeto):
    destino = projeto / "assets" / "fonts"
    destino.mkdir(parents=True, exist_ok=True)
    itens = [(arquivo, "normal", "100 900")] if arquivo else FAMILIAS.get(fam)
    if not itens:
        erro(f"fonte '{fam}' não está em estudio-video/fontes/ (baixe a OFL, ponha a licença e registre em FAMILIAS) "
             "ou ponha 'arquivo' na marca")
    out = []
    for rel, estilo, pesos in itens:
        src = Path(rel) if Path(rel).is_absolute() else FONTES / rel
        if not src.exists():
            erro(f"arquivo de fonte não achado: {src}")
        nome = re.sub(r"[^a-z0-9.]+", "-", src.name.lower()).strip("-")
        shutil.copy2(src, destino / nome)
        fmt = "woff2" if nome.endswith("woff2") else "truetype"
        out.append(f'@font-face {{ font-family: "{fam}"; src: url("assets/fonts/{nome}") format("{fmt}"); '
                   f"font-style: {estilo}; font-weight: {pesos}; font-display: block; }}")
    return out


# ---------------------------------------------------------------- mídia
def ff(*args):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *map(str, args)], capture_output=True, text=True)
    if r.returncode:
        erro("ffmpeg: " + r.stderr.strip()[-400:])


TRATAMENTO = "eq=contrast=1.08:saturation=1.14:gamma=0.97,colorbalance=rs=0.03:bs=-0.03:rh=0.02,vignette=PI/5"


def prepara_midia(midia, projeto, cid, dur):
    """P.midia: { nome: {src, de?, t?, desfoque?, tratamento?, alfa?} }  ->  { nome: 'assets/<id>/<arquivo>' }"""
    pasta = projeto / "assets" / cid
    if midia:
        pasta.mkdir(parents=True, exist_ok=True)
    out = {}
    for nome, d in (midia or {}).items():
        if isinstance(d, str):
            d = {"src": d}
        src = Path(d["src"]).expanduser()
        if not src.exists():
            erro(f"mídia '{nome}' não achada: {src}")
        ext = src.suffix.lower()
        imagem = ext in (".png", ".jpg", ".jpeg", ".webp", ".svg")
        if d.get("mascara"):                             # v3: só dentro do contorno de outra mídia com alfa
            alvo = pasta / f"{nome}.webm"
            prepara_mascarada(d, src, imagem, midia, alvo, dur)
        elif d.get("copia") or (imagem and not d.get("desfoque")):   # v1: copia = usa o arquivo como veio (sem ffmpeg)
            alvo = pasta / f"{nome}{ext}"
            shutil.copy2(src, alvo)
        elif "t" in d:                                   # um quadro parado do vídeo
            alvo = pasta / f"{nome}.png"
            vf = f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
            if d.get("desfoque"):
                vf += f",gblur=sigma={d['desfoque']}"
            dec = ["-c:v", "libvpx-vp9"] if ext == ".webm" else []   # quadro de um recorte .webm com alfa (o decodificador padrão joga o alfa fora)
            if dec:
                vf += ",format=rgba"
            ff("-ss", d["t"], *dec, "-i", src, "-frames:v", 1, "-vf", vf, alvo)
        elif imagem:                                     # imagem desfocada
            alvo = pasta / f"{nome}.png"
            ff("-i", src, "-vf", f"gblur=sigma={d['desfoque']}", alvo)
        elif d.get("alfa") or nome.startswith("recorte"):
            alvo = pasta / f"{nome}.webm"                 # recorte com alfa: Chrome lê VP9 com alfa, não ProRes
            dec = ["-c:v", "libvpx-vp9"] if ext == ".webm" else []    # o decodificador padrão do VP9 joga o alfa fora
            ff("-ss", d.get("de", 0), "-t", dur + 0.2, *dec, "-i", src, "-an", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p",
               "-b:v", "0", "-crf", 28, "-auto-alt-ref", 0, "-g", 30, "-r", 30, alvo)
        else:                                            # trecho de vídeo, quadro-chave a cada segundo (seek sem travar)
            alvo = pasta / f"{nome}.mp4"
            vf = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30"
            if d.get("tratamento"):
                vf += "," + (TRATAMENTO if d["tratamento"] == "padrao" else d["tratamento"])
            ff("-ss", d.get("de", 0), "-t", dur + 0.2, "-i", src, "-an", "-vf", vf, "-c:v", "libx264", "-crf", 16,
               "-preset", "fast", "-g", 30, "-pix_fmt", "yuv420p", "-movflags", "+faststart", alvo)
        out[nome] = f"assets/{cid}/{alvo.name}"
        tam = tamanho_imagem(alvo)
        if tam:
            TAMANHOS[nome] = tam
    return out


def prepara_mascarada(d, src, imagem, midia, alvo, dur):
    """v3 (corpo-janela): o vídeo ou a imagem `src` só onde a mídia `d.mascara` (o recorte da pessoa, com alfa)
    é opaca; fora dela, transparente. Sai um .webm VP9 com alfa, 1080 x 1920, 30 q/s, do tamanho da cena."""
    m = midia.get(d["mascara"])
    if m is None:
        erro(f"mídia '{d['mascara']}' (a máscara) não está em midia")
    m = {"src": m} if isinstance(m, str) else m
    msrc = Path(m["src"]).expanduser()
    if not msrc.exists():
        erro(f"máscara não achada: {msrc}")
    longo = dur + 0.2
    entrada = ["-loop", 1, "-t", longo, "-i", src] if imagem else ["-ss", d.get("de", 0), "-t", longo, "-i", src]
    dec = ["-c:v", "libvpx-vp9"] if msrc.suffix.lower() == ".webm" else []   # o decodificador padrão joga o alfa fora
    cobre = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30"
    ff(*entrada, "-ss", m.get("de", 0), "-t", longo, *dec, "-i", msrc, "-filter_complex",
       f"[0:v]{cobre},format=yuva420p[b];[1:v]{cobre},format=yuva420p,alphaextract[a];[b][a]alphamerge,format=yuva420p[o]",
       "-map", "[o]", "-an", "-t", longo, "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", 28,
       "-auto-alt-ref", 0, "-g", 30, "-r", 30, alvo)


TAMANHOS = {}   # v1: largura e altura de cada imagem preparada (vão para P.midia_tam; a peça encaixa sem medir)


def tamanho_imagem(p):
    """Largura e altura de um PNG ou JPEG lendo só o cabeçalho (sem PIL)."""
    try:
        b = Path(p).read_bytes()[:65536] if Path(p).suffix.lower() in (".png", ".jpg", ".jpeg") else b""
    except OSError:
        return None
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        return [int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big")]
    if b[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(b):
            if b[i] != 0xFF:
                i += 1
                continue
            m, n = b[i + 1], int.from_bytes(b[i + 2:i + 4], "big")
            if m in (0xC0, 0xC1, 0xC2):
                return [int.from_bytes(b[i + 7:i + 9], "big"), int.from_bytes(b[i + 5:i + 7], "big")]
            i += 2 + n
    return None


def caches_npx():
    """As pastas onde o npx guarda os pacotes baixados: a do npm em uso (se ele disser), a padrão do Windows e a do Mac/Linux."""
    bases = []
    if os.environ.get("npm_config_cache"):
        bases.append(Path(os.environ["npm_config_cache"]) / "_npx")
    if os.environ.get("LOCALAPPDATA"):
        bases.append(Path(os.environ["LOCALAPPDATA"]) / "npm-cache" / "_npx")
    bases.append(Path.home() / ".npm" / "_npx")
    return bases


def copia_gsap(projeto):
    (projeto / "assets" / "vendor").mkdir(parents=True, exist_ok=True)
    shutil.copy2(AQUI / "base.js", projeto / "assets" / "vendor" / "fx-base.js")
    alvo = projeto / "assets" / "vendor" / "gsap.min.js"
    if alvo.exists():
        return
    achados = []
    for base in caches_npx():                         # Mac/Linux: ~/.npm · Windows: %LOCALAPPDATA%\npm-cache
        achados += sorted(glob.glob(str(base / "*/node_modules/hyperframes/dist/vendor/npm/gsap@*/dist/gsap.min.js")))
    if not achados:
        erro("GSAP local não achado: rode `npx hyperframes --version` uma vez (baixa o pacote com o GSAP dentro)")
    alvo.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(achados[-1], alvo)


# ---------------------------------------------------------------- cena
def monta(chave, params, marca, projeto, cid, de=None):
    pasta = EFEITOS / chave
    modelo = pasta / "peca.html"                      # v1: peca.html; os 13 ainda usam efeito.html
    if not modelo.exists():
        modelo = pasta / "efeito.html"
    if not modelo.exists():
        erro(f"efeito não achado: {modelo}")
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]*", cid):
        erro("id da cena: letras, números, - e _, começando por letra")
    P = dict(params)
    T = dict(P.pop("T", {}))
    if de is not None:
        T = {k: (v if isinstance(v, list) else round(v - de, 3)) for k, v in T.items()}
    dur = float(P.get("duracao") or 0)
    if dur <= 0:
        erro("parametros sem 'duracao' (segundos da cena)")
    for k, v in T.items():
        if isinstance(v, list):                      # legenda: [[palavra, t(, fim)], ...]
            if de is not None:
                T[k] = v = [[w[0]] + [round(x - de, 3) for x in w[1:]] for w in v]
            ruins = [w for w in v if not (0 <= w[1] <= dur)]
            if ruins:
                erro(f"T.{k}: palavras fora da cena (0 a {dur}): {ruins[:3]}")
        elif not (0 <= v <= dur):
            erro(f"T.{k} = {v} fora da cena (0 a {dur})")
    M = normaliza_marca(marca, P.get("fonte_extra_permitida", False))
    if chave == "pilha-de-palavras":                  # v3 lote 5: física nossa roda aqui, antes do render, com semente fixa
        import pilha_fisica
        try:
            P = pilha_fisica.prepara(P, T, M)
        except ValueError as e:
            erro(str(e))
    TAMANHOS.clear()
    P["midia"] = prepara_midia(P.get("midia"), projeto, cid, dur)
    if TAMANHOS:
        P["midia_tam"] = dict(TAMANHOS)
    for chave_json, caminho_json in (P.pop("incluir_json", None) or {}).items():   # v3 lote 5: dados pré-renderizados (ex.: contorno-de-giz)
        P[chave_json] = json.loads(Path(caminho_json).expanduser().read_text(encoding="utf-8"))
    html = modelo.read_text(encoding="utf-8")
    base_css = (AQUI / "base.css").read_text(encoding="utf-8")
    dados = ("// Tempos das palavras, relativos ao início da cena. Com o tempo real da gravação, troca-se só esta linha.\n"
             f"    const T = {json.dumps(T, ensure_ascii=False)};\n"
             f"    const P = {json.dumps(P, ensure_ascii=False)};\n"
             f"    const M = {json.dumps(M, ensure_ascii=False)};\n"
             f'    const ID = "{cid}";\n    const DUR = {dur};\n'
             "    const FX = FXbase(T, P, M, ID);")
    tokens = tokens_css(M, f"#{cid}-cena", projeto)
    if P.get("fontes_estilo"):                       # v3: fonte que o estilo pede (mono, serifa, pixel), OFL de fontes/
        tokens += "\n" + fontes_estilo(P["fontes_estilo"], f"#{cid}-cena", projeto)
    if "/*@MOTOR_LEGENDA*/" in html:                 # v3: motor comum das legendas L1 a L16
        html = html.replace("/*@MOTOR_LEGENDA*/", (EFEITOS / "legendas" / "_motor.js").read_text(encoding="utf-8"))
    for marcador, valor in (("/*@BASE_CSS*/", base_css), ("/*@TOKENS*/", tokens),
                            ("/*@DADOS*/", dados)):
        if marcador not in html:
            erro(f"{modelo} sem o marcador {marcador}")
        html = html.replace(marcador, valor)
    html = html.replace("__ID__", cid).replace("__DUR__", f"{dur:g}")
    # {{midia.nome}} no HTML vira o caminho da mídia preparada (fica no HTML para o HyperFrames achar e pré-carregar)
    html = re.sub(r"\{\{midia\.(\w+)\}\}", lambda m: P["midia"].get(m.group(1), ""), html)
    # mídia opcional que a cena não trouxe: a tag sai inteira (nada de src vazio no render)
    html = re.sub(r'\s*<(video|img)\b[^>]*\ssrc=""[^>]*>(?:\s*</video>)?', "", html)
    pasta_cena = projeto / "compositions" / cid                      # uma pasta por cena (contrato D4)
    pasta_cena.mkdir(parents=True, exist_ok=True)
    (pasta_cena / "index.html").write_text(html, encoding="utf-8")
    (pasta_cena / "parametros.json").write_text(json.dumps(dict(params, efeito=chave), ensure_ascii=False, indent=2), encoding="utf-8")
    copia_gsap(projeto)
    registra(projeto, cid, chave, dur, P.get("saida") or {})
    return pasta_cena / "index.html"


def registra(projeto, cid, chave, dur, saida):
    lista_p = projeto / "cenas.json"
    lista = json.loads(lista_p.read_text()) if lista_p.exists() else []
    lista = [c for c in lista if c["id"] != cid] + [{"id": cid, "chave": chave, "duracao": dur, "alfa": saida.get("alfa", True)}]
    t = 0.0
    for c in lista:
        c["inicio"] = round(t, 3)
        t += c["duracao"]
    lista_p.write_text(json.dumps(lista, ensure_ascii=False, indent=2), encoding="utf-8")
    hosts = "\n".join(
        f'      <div id="{c["id"]}" data-composition-id="{c["id"]}" data-composition-src="compositions/{c["id"]}/index.html"\n'
        f'        data-start="{c["inicio"]}" data-duration="{c["duracao"]}" data-track-index="1" data-track-kind="graphics"'
        f' data-width="1080" data-height="1920"></div>' for c in lista)
    (projeto / "index.html").write_text(f"""<!doctype html>
<!-- {CABECALHO} -->
<!-- Gerado por efeitos/_base/montar.py: as cenas em sequência (cenas.json diz início e duração de cada uma). -->
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/vendor/gsap.min.js"></script>
    <script src="assets/vendor/fx-base.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: transparent; }}
      #root {{ width: 100%; height: 100%; position: relative; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{round(t, 3)}" data-width="1080" data-height="1920">
{hosts}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""", encoding="utf-8")
    hf = projeto / "hyperframes.json"
    if not hf.exists():
        hf.write_text(json.dumps({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
                                  "paths": {"blocks": "compositions", "assets": "assets"}}, indent=2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chave")
    ap.add_argument("--params", required=True)
    ap.add_argument("--marca", required=True)
    ap.add_argument("--projeto", required=True)
    ap.add_argument("--id", required=True)
    ap.add_argument("--de", type=float, default=None)
    a = ap.parse_args()
    projeto = Path(a.projeto).expanduser().resolve()
    projeto.mkdir(parents=True, exist_ok=True)
    out = monta(a.chave, le(a.params), le(a.marca), projeto, a.id, a.de)
    print(f"✓ {a.chave} -> {out}")


if __name__ == "__main__":
    main()
