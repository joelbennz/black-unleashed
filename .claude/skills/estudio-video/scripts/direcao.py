"""Motor de DIREÇÃO de criativo (padrão de densidade do estudio-video): grafismos, texto atrás da pessoa, legenda palavra a palavra,
câmera e som com sentido, num vídeo falado 9:16. Biblioteca; cada vídeo escreve o seu arquivo de direção (`monta_cena(D)`).

Origem: as primitivas (texto, chip, bolha, notificação, marca-texto, ícones, entra/sai, pop, renderização em paralelo e composição) vêm
do `diretor.py` do criativo do escritório (aprovado como régua de qualidade); aqui viraram biblioteca, com paleta,
fontes e janelas por parâmetro, e a câmera/legenda passaram a usar a geometria real do `render_nativo` (zoom com o foco do rosto).

PADRÃO DE DENSIDADE (obrigatório em criativo; `nota.py` confere o que sai em saida/eventos.json):
  · algo NOVO na tela a cada 2–3 s (grafismo, texto, número, ícone, troca de plano, punch-in) — nunca mais de 3 s parado;
  · pelo menos 6 tipos diferentes de peça no vídeo (marca-texto, chip/lista, cartão, número animado, texto atrás da pessoa, transição…);
  · texto atrás da pessoa (RVM só na janela, `recorte_janela.py`) em pelo menos 1 momento forte;
  · câmera: punch-in seco nas palavras de ênfase;
  · um som com sentido por evento (premium: whoosh na entrada, impacto no título, pop/click nos chips, moeda no dinheiro, riser antes do clímax);
  · direção de arte PRÓPRIA do vídeo/projeto: paleta de 3 cores + 1 de alerta, 2–3 fontes, uma linguagem (HUD, extrato, quadro-negro…).

Uso: `PY direcao_<video>.py <projeto>` onde o arquivo faz `import direcao as D; D.inicia(...); D.monta(fn); D.rodar()`.
"""
import importlib.util
import json
import re
import math
import os
import subprocess
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = Path(__file__).resolve().parent
SKILL = AQUI.parent
sys.path.insert(0, str(AQUI))

W, H, FPS = 1080, 1920, 30
ESTADO = {}                      # configuração do vídeo (preenchida por inicia())
ELS, CUES, EVENTOS, EXTRAS = [], [], [], []
LEG = []
ENV = []


# ------------------------------------------------------------------ configuração
def fonte_path(nome):
    """Caminho de fonte pelo nome curto (Anton, Barlow, BarlowBI, Serif, Bebas, Figtree)."""
    f = SKILL / "fontes"
    m = {"Anton": f / "anton/Anton-Regular.ttf", "Barlow": f / "barlow-condensed/BarlowCondensed-ExtraBold.ttf",
         "BarlowI": f / "barlow-condensed/BarlowCondensed-ExtraBoldItalic.ttf",
         "Serif": f / "instrument-serif/InstrumentSerif-Italic.ttf",
         "Bebas": Path.home() / ".estudio-video" / "fontes-ttf" / "BebasNeue-Regular.ttf"}
    if nome == "Bebas" and not m["Bebas"].exists():
        import camadas_nativas
        camadas_nativas.fonte_ttf("BebasNeue", 40)
    if nome not in m:                               # caminho pronto (com ou sem #wght=) ou família da marca ("Manrope" ou "Manrope:800")
        if "#wght=" in str(nome) or Path(str(nome)).is_file():
            return str(nome)
        fam, _, peso = str(nome).partition(":")
        achada = fonte_da_familia(fam, int(peso) if peso.isdigit() else 800)
        if not achada:
            raise KeyError(f"fonte '{nome}' não está em {f} (nomes curtos: {', '.join(m)}; ou a família de uma pasta de lá)")
        return achada
    return str(m[nome])


PESOS = {100: "Thin", 200: "ExtraLight", 300: "Light", 400: "Regular", 500: "Medium", 600: "SemiBold", 700: "Bold", 800: "ExtraBold", 900: "Black"}


def fonte_da_familia(familia, peso=800):
    """TTF de uma família que vem na skill (fontes/<família em minúsculas com hífen>/): o arquivo do peso pedido, o de peso
    mais próximo, ou a fonte variável com o peso marcado no fim (`arquivo.ttf#wght=800`, que o fnt() aplica). None se não vem."""
    pasta = SKILL / "fontes" / re.sub(r"[^a-z0-9]+", "-", str(familia).lower()).strip("-")
    ttfs = sorted(p for p in pasta.glob("*.ttf")) if pasta.is_dir() else []
    if not ttfs:
        return None
    fixas = [p for p in ttfs if "[" not in p.name and "Italic" not in p.stem]
    for alvo in sorted(PESOS, key=lambda k: abs(k - peso)):
        for p in fixas:
            if p.stem.endswith("-" + PESOS[alvo]) or (alvo == 400 and p.stem.endswith("-Regular")):
                return str(p)
    variaveis = [p for p in ttfs if "[" in p.name and "wght" in p.name and "Italic" not in p.stem]
    if variaveis:
        return f"{variaveis[0]}#wght={peso}"
    return str((fixas or ttfs)[0])


def inicia(proj, paleta, fontes, trilha, abaixo_db=19, grade=None, projeto_py=None, legenda=None):
    """paleta: {"tinta","acento","gelo","alerta"} em RGB; fontes: {"disp","cond","serif"} (nomes de fonte_path)."""
    proj = Path(proj).resolve()
    dados = json.loads((proj / "plano_resolvido.json").read_text())
    ESTADO.update({"proj": proj, "dados": dados, "pal": paleta, "fontes": {k: fonte_path(v) for k, v in fontes.items()},
                   "trilha": trilha, "abaixo_db": abaixo_db, "dur": dados["dur"], "nq": int(round(dados["dur"] * FPS)),
                   "palavras": json.loads((proj / "palavras_corte.json").read_text()), "grade": grade,
                   "projeto_py": projeto_py or sys.argv[0], "legenda": legenda or {}, "atras": [], "clipes": [], "telas": [], "mapa": None})
    return ESTADO


def cor(nome):
    return tuple(ESTADO["pal"][nome])


def F(nome):
    return ESTADO["fontes"][nome]


def w(i):
    return ESTADO["palavras"][i]["ini"]


def wf(i):
    return ESTADO["palavras"][i]["fim"]


# ------------------------------------------------------------------ util de desenho
_fc = {}


def fnt(path, size):
    k = (path, size)
    if k not in _fc:
        arq, _, peso = str(path).partition("#wght=")
        f = ImageFont.truetype(arq, size)
        if peso:                                    # fonte variável: põe o peso pedido e deixa os outros eixos no padrão
            try:
                eixos = f.get_variation_axes()
                nome_do = lambda e: (e.get("name") or b"").decode() if isinstance(e.get("name"), bytes) else str(e.get("name") or "")   # noqa: E731
                f.set_variation_by_axes([max(e["minimum"], min(e["maximum"], float(peso))) if nome_do(e).lower() in ("weight", "wght")
                                         else e["default"] for e in eixos])
            except Exception:  # noqa: BLE001
                pass
        _fc[k] = f
    return _fc[k]


def ease_out(u):
    u = max(0.0, min(1.0, u))
    return 1 - (1 - u) ** 3


def ease_back(u, s=1.7):
    u = max(0.0, min(1.0, u))
    return 1 + (s + 1) * (u - 1) ** 3 + s * (u - 1) ** 2


def ease_io(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def lin(t, a, b):
    return max(0.0, min(1.0, (t - a) / max(1e-6, b - a)))


def texto(txt, path, size, fill=None, track=0, stroke=0, stroke_fill=None, sombra=True):
    fill = fill or cor("gelo")
    stroke_fill = stroke_fill or cor("tinta")
    f = fnt(path, size)
    d = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    larg = sum(d.textlength(c, font=f) for c in txt) + track * max(0, len(txt) - 1)
    asc, desc = f.getmetrics()
    pad = 16 + stroke
    im = Image.new("RGBA", (int(larg) + 2 * pad, asc + desc + 2 * pad), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    x = pad
    for c in txt:
        dr.text((x, pad), c, font=f, fill=tuple(fill) + (255,), stroke_width=stroke, stroke_fill=tuple(stroke_fill) + (255,))
        x += dr.textlength(c, font=f) + track
    if sombra:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        sh.putalpha(im.getchannel("A").filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.55)))
        base = Image.new("RGBA", im.size, (0, 0, 0, 0))
        base.alpha_composite(sh, (0, 6))
        base.alpha_composite(im)
        im = base
    return im


def recorta(im):
    bb = im.getchannel("A").getbbox()
    return im.crop(bb) if bb else im


def chip(txt, size=44, fg=None, bg="acento", padx=26, pady=12, raio=None, borda=None, fonte="cond", track=2, icone=None):
    fg = fg or cor("tinta")
    t = recorta(texto(txt, F(fonte), size, fill=fg, track=track, sombra=False))
    iw = size + 14 if icone else 0
    cw, ch = t.width + 2 * padx + iw, t.height + 2 * pady
    raio = ch // 2 if raio is None else raio
    im = Image.new("RGBA", (cw + 24, ch + 30), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((12, 18, 12 + cw, 18 + ch), raio, fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im)
    if bg:
        d.rounded_rectangle((12, 12, 12 + cw, 12 + ch), raio, fill=(cor(bg) if isinstance(bg, str) else tuple(bg)) + (255,))
    if borda:
        d.rounded_rectangle((12, 12, 12 + cw, 12 + ch), raio, outline=(cor(borda) if isinstance(borda, str) else tuple(borda)) + (255,), width=4)
    if icone:
        icone(d, 12 + padx, 12 + (ch - size) // 2, size, fg)
    im.alpha_composite(t, (12 + padx + iw, 12 + pady))
    return im


def destaque(txt, size, fg=None, bg="acento", fonte="disp", track=2):
    """Palavra em bloco de marca-texto (o bloco cresce da esquerda; o texto vem junto)."""
    fg = fg or cor("tinta")
    t = recorta(texto(txt, F(fonte), size, fill=fg, track=track, sombra=False))
    cw, ch = t.width + 44, t.height + 34
    im = Image.new("RGBA", (cw, ch), cor(bg) + (255,))
    im.alpha_composite(t, (22, 17))
    return im


def bolha(txt, larg=420, cor_=None, fg=None, lado="esq", size=46):
    cor_ = cor_ or cor("gelo")
    fg = fg or cor("tinta")
    t = recorta(texto(txt, F("cond"), size, fill=fg, sombra=False, track=1))
    cw, ch = max(larg, t.width + 60), t.height + 44
    im = Image.new("RGBA", (cw + 40, ch + 50), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((20, 26, 20 + cw, 26 + ch), 30, fill=(0, 0, 0, 140))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 16, 20 + cw, 16 + ch), 30, fill=cor_ + (255,))
    if lado == "esq":
        d.polygon([(34, 16 + ch - 6), (20, 16 + ch + 22), (70, 16 + ch - 6)], fill=cor_ + (255,))
    else:
        d.polygon([(20 + cw - 50, 16 + ch - 6), (20 + cw, 16 + ch + 22), (20 + cw - 14, 16 + ch - 6)], fill=cor_ + (255,))
    im.alpha_composite(t, (50, 38))
    return im


def notif(titulo, sub, icone=None, larg=800):
    cw, ch = larg, 140
    im = Image.new("RGBA", (cw + 40, ch + 50), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((20, 28, 20 + cw, 28 + ch), 34, fill=(0, 0, 0, 170))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 16, 20 + cw, 16 + ch), 34, fill=(24, 22, 18, 245), outline=(80, 72, 56, 255), width=2)
    d.ellipse((44, 40, 124, 120), fill=cor("acento") + (255,))
    (icone or ic_moeda)(d, 62, 58, 44, cor("tinta"))
    im.alpha_composite(texto(titulo, F("cond"), 44, fill=cor("gelo"), sombra=False), (138, 18))
    im.alpha_composite(texto(sub, F("cond"), 34, fill=(170, 160, 140), sombra=False, track=1), (138, 66))
    d.ellipse((20 + cw - 50, 16 + ch // 2 - 9, 20 + cw - 32, 16 + ch // 2 + 9), fill=cor("acento") + (255,))
    return im


# ícones (traço desenhado em código)
def ic_check(d, x, y, s, c):
    d.line([(x + s * .15, y + s * .55), (x + s * .42, y + s * .8), (x + s * .88, y + s * .22)], fill=tuple(c) + (255,), width=max(4, s // 7), joint="curve")


def ic_x(d, x, y, s, c):
    k = max(4, s // 7)
    d.line([(x + s * .2, y + s * .2), (x + s * .8, y + s * .8)], fill=tuple(c) + (255,), width=k)
    d.line([(x + s * .8, y + s * .2), (x + s * .2, y + s * .8)], fill=tuple(c) + (255,), width=k)


def ic_ponto(d, x, y, s, c):
    d.ellipse((x + s * .25, y + s * .25, x + s * .75, y + s * .75), fill=tuple(c) + (255,))


def ic_play(d, x, y, s, c):
    d.polygon([(x + s * .28, y + s * .15), (x + s * .85, y + s * .5), (x + s * .28, y + s * .85)], fill=tuple(c) + (255,))


def ic_moeda(d, x, y, s, c):
    d.ellipse((x + s * .05, y + s * .05, x + s * .95, y + s * .95), outline=tuple(c) + (255,), width=max(4, s // 8))
    d.line([(x + s * .5, y + s * .25), (x + s * .5, y + s * .75)], fill=tuple(c) + (255,), width=max(4, s // 9))
    d.arc((x + s * .3, y + s * .3, x + s * .7, y + s * .55), 180, 360, fill=tuple(c) + (255,), width=max(3, s // 10))
    d.arc((x + s * .3, y + s * .45, x + s * .7, y + s * .7), 0, 180, fill=tuple(c) + (255,), width=max(3, s // 10))


def ic_casa(d, x, y, s, c):
    d.polygon([(x + s * .5, y + s * .08), (x + s * .95, y + s * .5), (x + s * .05, y + s * .5)], fill=tuple(c) + (255,))
    d.rectangle((x + s * .18, y + s * .5, x + s * .82, y + s * .92), fill=tuple(c) + (255,))


def ic_calendario(d, x, y, s, c):
    d.rounded_rectangle((x + s * .08, y + s * .18, x + s * .92, y + s * .92), int(s * .1), outline=tuple(c) + (255,), width=max(4, s // 9))
    d.line([(x + s * .08, y + s * .42), (x + s * .92, y + s * .42)], fill=tuple(c) + (255,), width=max(4, s // 9))
    for fx in (.3, .7):
        d.line([(x + s * fx, y + s * .05), (x + s * fx, y + s * .28)], fill=tuple(c) + (255,), width=max(4, s // 9))


def ic_estrela(d, x, y, s, c):
    pts = []
    for k in range(10):
        r = s * (0.48 if k % 2 == 0 else 0.2)
        a = -math.pi / 2 + k * math.pi / 5
        pts.append((x + s * .5 + r * math.cos(a), y + s * .5 + r * math.sin(a)))
    d.polygon(pts, fill=tuple(c) + (255,))


def ic_seta_cima(d, x, y, s, c):
    d.polygon([(x + s * .5, y + s * .08), (x + s * .92, y + s * .6), (x + s * .62, y + s * .6), (x + s * .62, y + s * .92),
               (x + s * .38, y + s * .92), (x + s * .38, y + s * .6), (x + s * .08, y + s * .6)], fill=tuple(c) + (255,))


def desenha_loop(tam, c, espessura=22, graus=300):
    """Seta circular (loop de renda recorrente)."""
    im = Image.new("RGBA", (tam, tam), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    m = espessura
    d.arc((m, m, tam - m, tam - m), -60, -60 + graus, fill=tuple(c) + (255,), width=espessura)
    a = math.radians(-60 + graus)
    cx, cy, r = tam / 2, tam / 2, tam / 2 - m
    px, py = cx + r * math.cos(a), cy + r * math.sin(a)
    tx, ty = -math.sin(a), math.cos(a)
    nx, ny = math.cos(a), math.sin(a)
    d.polygon([(px + tx * espessura * 1.6, py + ty * espessura * 1.6), (px + nx * espessura * 1.5, py + ny * espessura * 1.5),
               (px - nx * espessura * 1.5, py - ny * espessura * 1.5)], fill=tuple(c) + (255,))
    return im


def desenha_infinito(larg, c, espessura=26, u=1.0):
    """Lemniscata desenhada até a fração u (0..1)."""
    h = int(larg * 0.5)
    im = Image.new("RGBA", (larg + 40, h + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pts = []
    n = 160
    for k in range(int(n * u) + 1):
        a = 2 * math.pi * k / n
        den = 1 + math.sin(a) ** 2
        pts.append((20 + larg / 2 + (larg / 2) * math.cos(a) / den, 20 + h / 2 + (h * 0.9) * math.sin(a) * math.cos(a) / den))
    if len(pts) > 1:
        d.line(pts, fill=tuple(c) + (255,), width=espessura, joint="curve")
    return im


def barras_alta(larg, alt, n, c, u=1.0, fundo=True):
    """Gráfico de barras crescente (até a fração u de crescimento)."""
    im = Image.new("RGBA", (larg, alt), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    gap = 10
    bw = (larg - gap * (n - 1)) / n
    for k in range(n):
        alvo = alt * (0.18 + 0.82 * (k + 1) / n)
        hh = alvo * ease_out(lin(u, k / n * 0.7, k / n * 0.7 + 0.35))
        x0 = k * (bw + gap)
        d.rounded_rectangle((x0, alt - hh, x0 + bw, alt), 6, fill=tuple(c) + (255,))
    return im


# ------------------------------------------------------------------ elementos com tempo
class E:
    def __init__(self, img, f, tipo="grafismo"):
        self.img, self.f, self.tipo = img, f, tipo


def cue(t, som, nivel="medio", forcar=False, tipo="fx", seq=None):
    CUES.append({"t": round(t, 3), "type": tipo, "som": som, "nivel": nivel, "forcar": forcar, "peca": len(CUES), **({"seq": seq} if seq else {})})


def evento(t0, t1, tipo, nome=""):
    EVENTOS.append({"de": round(t0, 3), "ate": round(t1, 3), "tipo": tipo, "nome": nome})


def entra_sai(x, y, t0, t1, dx=0, dy=40, dur=0.28, sai=0.18, back=True, revela=False):
    def f(t):
        if t < t0 or t > t1:
            return None
        u = lin(t, t0, t0 + dur)
        e = ease_back(u) if back else ease_out(u)
        v = 1 - lin(t, t1 - sai, t1)
        return (x + dx * (1 - e), y + dy * (1 - e), min(1.0, u * 2.5) * v, 1.0, (ease_out(u) if revela else 1.0))
    return f


def pop(x, y, t0, t1, s0=0.6, dur=0.26, sai=0.16):
    def f(t):
        if t < t0 or t > t1:
            return None
        u = lin(t, t0, t0 + dur)
        v = 1 - lin(t, t1 - sai, t1)
        return (x, y, min(1.0, u * 3) * v, s0 + (1 - s0) * ease_back(u), 1.0)
    return f


def add(img, f, tipo="grafismo", t0=None, t1=None, nome=""):
    """Põe um elemento na cena e registra o evento (para o portão de densidade)."""
    ELS.append(E(img, f, tipo))
    if t0 is not None:
        evento(t0, t1 if t1 is not None else t0 + 1.0, tipo, nome)


def desenhador(fn, tipo, t0, t1, nome=""):
    """Elemento desenhado por quadro: fn(cv, t, n) (barras, contadores, linhas…)."""
    EXTRAS.append(fn)
    evento(t0, t1, tipo, nome)


# ------------------------------------------------------------------ legenda palavra a palavra
def prepara_legenda(esconde=(), tam=64, fonte="cond", on=None, off=None, stroke=5):
    import render_nativo as R
    dados = ESTADO["dados"]
    on = on or cor("acento")
    off = off or cor("gelo")
    for g in dados["legenda"]["grupos"]:
        meio = (g["ini"] + g["fim"]) / 2
        if any(a <= meio <= b for a, b in esconde):
            continue
        ws = [p["w"].upper().strip(",.?!") for p in g["palavras"]]
        f = fnt(F(fonte), tam)
        d = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
        larg = [d.textlength(x, font=f) for x in ws]
        esp = d.textlength(" ", font=f)
        tot = sum(larg) + esp * (len(ws) - 1)
        x0 = (W - tot) / 2
        asc, desc = f.getmetrics()
        alt = asc + desc
        # y que não cobre olhos e boca com o zoom real (pode partir a tela em pedaços quando o rosto se mexe)
        fatias = R.fatias_y(dados, g["ini"], g["fim"], int(x0), int(x0 + tot), alt, 1400)
        sprites, x = [], x0
        for k, wd in enumerate(ws):
            sprites.append((x - 21, texto(wd, F(fonte), tam, fill=on, stroke=stroke, sombra=True), texto(wd, F(fonte), tam, fill=off, stroke=stroke, sombra=True),
                            g["palavras"][k]["ini"]))
            x += larg[k] + esp
        for (fi, ff, y) in fatias:
            LEG.append((fi, ff, int(y), sprites))
    evento_leg = [(a, b) for a, b, _, _ in LEG]
    return evento_leg


def cabe(img, maxw=780):
    """Reduz o sprite se o conteúdo for mais largo que a zona segura (x 140 a 940)."""
    bb = img.getchannel("A").getbbox()
    if not bb or bb[2] - bb[0] <= maxw:
        return img
    k = maxw / (bb[2] - bb[0])
    return img.resize((max(1, int(img.width * k)), max(1, int(img.height * k))), Image.LANCZOS)


def y_livre(img, t0, t1, y_pref, x=None, ymin=None):
    """y (topo do sprite) mais perto de y_pref em que o conteúdo do sprite não cobre olhos e boca durante [t0, t1] (zoom real)."""
    import render_nativo as R
    bb = img.getchannel("A").getbbox() or (0, 0, img.width, img.height)
    xx = (W - img.width) / 2 if x is None else x
    y, _ = R.busca_y(ESTADO["dados"], t0, t1, xx + bb[0], xx + bb[2], bb[3] - bb[1], y_pref + bb[1], evita_cabeca=False, ymin=(None if ymin is None else ymin + bb[1]))
    return y - bb[1]


def coloca(img, t0, t1, y_pref, tipo, nome="", x=None, ymin=None, dy=50, dur=0.28, dx=0):
    """Põe um sprite que desvia de olhos e boca (zoom real): se um y único não serve para a janela toda, o sprite DESLIZA para outro
    y quando o rosto muda (troca de zoom ou de tomada). Registra o evento."""
    import render_nativo as R
    bb = img.getchannel("A").getbbox() or (0, 0, img.width, img.height)
    xx = (W - img.width) / 2 if x is None else x
    fat = R.fatias_y(ESTADO["dados"], t0, t1, xx + bb[0], xx + bb[2], bb[3] - bb[1], y_pref + bb[1], evita_cabeca=False,
                     ymin=(None if ymin is None else ymin + bb[1]))
    fat = [(a, b, y - bb[1]) for a, b, y in fat]
    base = entra_sai(xx, 0, t0, t1, dx=dx, dy=dy, dur=dur)

    def f(t):
        st = base(t)
        if st is None:
            return None
        y = fat[-1][2]
        for a, b, yy in fat:
            if t < b:
                y = yy
                break
        return (st[0], y + st[1], *st[2:])
    add(img, f, tipo, t0, t1, nome)


def envelope(dur=3.0):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ESTADO["proj"] / "corte.mp4"), "-t", str(dur), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                       capture_output=True)
    a = np.frombuffer(r.stdout, np.int16).astype(np.float32) / 32768
    n = 16000 // FPS
    e = [float(np.sqrt((a[i:i + n] ** 2).mean() + 1e-9)) for i in range(0, len(a) - n, n)]
    m = max(e) if e else 1
    return [x / (m or 1) for x in e]


# ------------------------------------------------------------------ quadro
def paste(canvas, img, x, y, alpha=1.0, escala=1.0, revela=1.0, rot=0.0):
    if alpha <= 0.01:
        return
    im = img
    if revela < 0.999:
        cw = max(1, int(im.width * revela))
        im = im.crop((0, 0, cw, im.height))
    if abs(escala - 1) > 0.01:
        nw, nh = max(1, int(im.width * escala)), max(1, int(im.height * escala))
        cx, cy = x + img.width / 2, y + img.height / 2
        im = im.resize((nw, nh), Image.BILINEAR)
        x, y = cx - nw / 2, cy - nh / 2
    if rot:
        cx, cy = x + im.width / 2, y + im.height / 2
        im = im.rotate(rot, Image.BILINEAR, expand=True)
        x, y = cx - im.width / 2, cy - im.height / 2
    if alpha < 0.999:
        a = im.getchannel("A").point(lambda v: int(v * alpha))
        im = im.copy()
        im.putalpha(a)
    x, y = int(round(x)), int(round(y))
    canvas.alpha_composite(im, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))


def desenha_quadro(n):
    t = n / FPS
    cv = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for fn in EXTRAS:
        fn(cv, t, n)
    for el in ELS:
        s = el.f(t)
        if s is None:
            continue
        paste(cv, el.img, s[0], s[1], s[2], s[3], s[4], s[5] if len(s) > 5 else 0.0)
    for (ini, fim, y, sprites) in LEG:
        if ini <= t <= fim:
            u = lin(t, ini, ini + 0.12)
            for (x, on, off, wi) in sprites:
                im = on if (t >= wi - 0.02 and t < wi + 0.45) else off
                paste(cv, im, x, y - 30 + 10 * (1 - ease_out(u)), min(1, u * 2.5))
            break
    return cv


def worker(args):
    a, b, saida = args
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "qtrle", "-pix_fmt", "argb", str(saida)], stdin=subprocess.PIPE)
    vazio = None
    for n in range(a, b):
        cv = desenha_quadro(n)
        if cv.getbbox() is None:
            if vazio is None:
                vazio = cv.tobytes()
            p.stdin.write(vazio)
        else:
            p.stdin.write(cv.tobytes())
    p.stdin.close()
    p.wait()
    return saida


def _carrega_projeto(caminho):
    spec = importlib.util.spec_from_file_location("direcao_projeto", caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def init_worker(estado_json, projeto_py):
    ESTADO.update(json.loads(estado_json))
    for k in ("pal",):
        ESTADO[k] = {a: tuple(b) for a, b in ESTADO[k].items()}
    ESTADO["proj"] = Path(ESTADO["proj"])
    ESTADO["atras"], ESTADO["clipes"], ESTADO["telas"] = [], [], []
    ELS.clear(); CUES.clear(); EVENTOS.clear(); EXTRAS.clear(); LEG.clear()
    sys.modules["direcao"] = sys.modules[__name__]
    mod = _carrega_projeto(projeto_py)
    mod.monta_cena()


# ------------------------------------------------------------------ composição
def _modo():
    from modo import modo_atual
    return modo_atual()


def _ratio_do_modo():
    from modo import perfil
    return ["--ratio", str(perfil()["rvm_ratio"])] if perfil()["rvm_ratio"] else []


def atras(cena):
    """Registra uma cena `camada_atras` (texto atrás da pessoa; o recorte vem de recorte_janela.py).
    Modo básico: não registra (sem recorte); intermediário: a janela fica em até 2,5 s (modo.py)."""
    from modo import filtra_plano
    cenas = filtra_plano({"cenas": [cena]})[0]["cenas"]
    if not cenas:
        return
    cena = cenas[0]
    ESTADO["atras"].append(cena)
    evento(cena["de"], cena["ate"], "texto_atras_da_pessoa", " ".join(l["texto"] for l in cena["linhas"]))


def tela(de, ate, pip=(600, 700, 340, 604), fundo="tinta", nome="tela cheia"):
    """Janela em TELA CHEIA (régua do escritório v001): o vídeo vira PiP (x, y, largura, altura) sobre a cor `fundo` e a camada
    de motion desenha o painel ao lado (título, lista, mapa). O rosto continua no quadro, dentro do PiP."""
    ESTADO.setdefault("telas", []).append({"de": de, "ate": ate, "pip": list(pip), "fundo": fundo})
    evento(de, min(ate, de + 0.6), "tela_cheia", nome)


def em_tela(t):
    return any(c["de"] <= t <= c["ate"] for c in ESTADO.get("telas", []))


def clipe(arquivo, de, ate, nome="efeito", mistura=None, alfa=False, pos=None, tamanho=None):
    """mistura="screen": clipe sobre fundo preto (transições e overlays do banco com `mistura: screen`); o preto vira transparente.
    alfa=True: peça com transparência da Página ($P/pecas/render/<cena>.mov ProRes 4444 ou .webm VP9 com alfa) entra
    por cima SEM esticar: tamanho próprio (ou `tamanho=(w, h)`, h=-1 mantém a proporção), na posição `pos=(x, y)` (canto de
    cima à esquerda, no quadro 1080x1920; sem pos, centrada). Sem alfa, como antes: tela cheia, esticada para 1080x1920."""
    from pecas_trocadas import arquivo_atual
    ESTADO["clipes"].append({"arquivo": arquivo_atual(arquivo), "de": de, "ate": ate, "mistura": mistura, "alfa": bool(alfa),
                             "pos": list(pos) if pos else None, "tamanho": list(tamanho) if tamanho else None})
    evento(de, ate, "efeito_clipe", nome)


def efeito(nome, de, nivel="medio", forcar=False):
    """Efeito do banco (catalogo/efeitos.json, pelo nome do arquivo sem extensão) com o som CASADO: o som que
    veio com ele começa junto do clipe; sem som casado, um do mesmo mundo pelo rodízio (fogo com fogo, papel com papel, luz com
    brilho, punch e trash com glitch). Devolve o item, ou None se o efeito não está no banco instalado: aí a direção segue sem ele."""
    from comum import catalogo
    from rodizio_sons import EFEITO_TIPO
    from pecas_trocadas import nome_atual
    efs = {}
    for i in catalogo("efeitos"):
        efs.setdefault(Path(i["arquivo"]).stem, i)
    e = efs.get(nome_atual(nome, efs))
    if not e:
        return None
    dur = float(e.get("duracao_s") or 0.5)
    clipe(e["caminho"], de, de + dur, nome, e.get("mistura") if e.get("mistura") == "screen" else None)
    if e.get("som_casado"):
        s = next((i for i in catalogo("sons") if i["arquivo"] == e["som_casado"]), None)
        cue(de + float((s or {}).get("ponto_forte_s") or 0.0), Path(e["som_casado"]).stem, nivel, forcar)   # o pico do som cai onde caiu no clipe
    else:
        cue(de + float((e.get("ativo") or {}).get("pico_s") or 0.0), None, nivel, forcar, tipo=EFEITO_TIPO.get(e.get("grupo"), "whoosh"))
    return e


def garante_recortes():
    from recorte_env import python_do_recorte as python_do_studio
    proj = ESTADO["proj"]
    for c in ESTADO["atras"]:
        alvo = proj / "recorte" / f"pessoa-{c['de']:.2f}-{c['ate']:.2f}.mov"
        if alvo.exists():
            continue
        alvo.parent.mkdir(exist_ok=True)
        r = subprocess.run([python_do_studio(), str(AQUI / "recorte_janela.py"), str(proj), "--de", f"{c['de']:.3f}", "--ate", f"{c['ate']:.3f}",
                            "--saida", str(alvo), "--altura", str(int(c.get("altura", 1100))), *_ratio_do_modo()], capture_output=True, text=True)
        print("\n".join(l for l in r.stdout.splitlines() if l.startswith("✓") or "recorte_s" in l))
        if r.returncode != 0 or not alvo.exists():
            sys.exit("✖ recorte falhou:\n" + r.stderr[-800:])


def compoe(movs):
    import camadas_nativas
    import render_nativo as R
    proj, dados = ESTADO["proj"], ESTADO["dados"]
    rd = proj / "render" / "direcao"
    z = R.expr_zoom(dados["camera"])
    rs = [r for r in dados.get("rostos", []) if r.get("caixa")]
    x, y, w_, h_ = dados["rosto"]
    cx, cy = f"{W / 2:.1f}", f"{y + h_ * 0.45:.1f}"            # zoom central: meio do quadro na horizontal, rosto na vertical
    for r in reversed(rs):
        cy = f"if(lt(t,{r['ate'] - 1e-3:.3f}),{r['caixa'][1] + r['caixa'][3] * 0.45:.1f},{cy})"
    ins = ["-i", str(proj / "corte.mp4")]
    fc = [f"[0:v]scale={W}:{H}:flags=lanczos,setsar=1,format=rgba[s0]"]   # bruto 720p: as camadas (1080 de largura) desalinhavam
    ult, n_in = "s0", 1
    for k, c in enumerate(ESTADO["atras"]):
        arq, alt = camadas_nativas.gera(c, rd / f"atras{k}")
        q0 = int(round(c["de"] * FPS)) / FPS
        ins += ["-f", "concat", "-safe", "0", "-i", str(arq)]
        i = n_in; n_in += 1
        fc.append(f"[{i}:v]fps=30,format=rgba,setpts=PTS-STARTPTS+{q0:.4f}/TB[cam{k}]")
        fc.append(f"[{ult}][cam{k}]overlay=0:0:eof_action=pass:enable='between(t,{c['de']:.3f},{c['ate']:.3f})'[vc{k}]")
        ult = f"vc{k}"
        ins += ["-i", str(proj / "recorte" / f"pessoa-{c['de']:.2f}-{c['ate']:.2f}.mov")]
        j = n_in; n_in += 1
        fc.append(f"[{j}:v]format=rgba,setpts=PTS-STARTPTS+{q0:.4f}/TB[pes{k}]")
        fc.append(f"[{ult}][pes{k}]overlay=0:0:eof_action=pass:enable='between(t,{c['de']:.3f},{c['ate']:.3f})'[vp{k}]")
        ult = f"vp{k}"
    fc.append(f"[{ult}]scale=w='{W}*({z})':h='{H}*({z})':eval=frame:flags=lanczos,"
              f"crop={W}:{H}:x='clip(({cx})*(({z})-1),0,{W}*(({z})-1))':y='clip(({cy})*(({z})-1),0,{H}*(({z})-1))',setsar=1,format=yuv420p[base]")   # iw/ih do crop ficam presos no 1º quadro
    ult = "base"
    for k, c in enumerate(ESTADO.get("telas", [])):            # tela cheia: o vídeo vira PiP sobre a cor de fundo
        px, py, pw, ph = c["pip"]
        hexa = "0x%02X%02X%02X" % cor(c["fundo"])
        fc.append(f"[{ult}]split[tm{k}][tp{k}];[tp{k}]scale={pw}:{ph}:flags=lanczos[pip{k}];"
                  f"color=c={hexa}:s={W}x{H}:r={FPS}:d={ESTADO['dur'] + 1:.2f}[ink{k}];[ink{k}][pip{k}]overlay={px}:{py}:shortest=1[win{k}];"
                  f"[tm{k}][win{k}]overlay=0:0:eof_action=pass:enable='between(t,{c['de']:.3f},{c['ate']:.3f})',format=yuv420p[vt{k}]")
        ult = f"vt{k}"
    for k, c in enumerate(ESTADO["clipes"]):
        if c.get("alfa"):                                       # peça com transparência: alfa preservado, sem esticar
            ins += (["-c:v", "libvpx-vp9"] if c["arquivo"].lower().endswith(".webm") else []) + ["-i", c["arquivo"]]   # o vp9 nativo descarta o alfa
            i = n_in; n_in += 1
            esc = f",scale={c['tamanho'][0]}:{c['tamanho'][1] if len(c['tamanho']) > 1 else -1}:flags=lanczos" if c.get("tamanho") else ""
            xy = f"{c['pos'][0]}:{c['pos'][1]}" if c.get("pos") else "(main_w-overlay_w)/2:(main_h-overlay_h)/2"
            fc.append(f"[{i}:v]format=rgba,setpts=PTS-STARTPTS+{int(round(c['de'] * FPS)) / FPS:.4f}/TB{esc},setsar=1[clp{k}]")   # início no quadro, como o recorte_cena.py (senão a pessoa sai 1 quadro atrasada)
            fc.append(f"[{ult}][clp{k}]overlay={xy}:eof_action=pass:enable='between(t,{c['de']:.3f},{c['ate'] - 0.001:.3f})'[vcl{k}]")
            ult = f"vcl{k}"
            continue
        ins += ["-i", c["arquivo"]]
        i = n_in; n_in += 1
        tela = ",format=rgba,colorkey=0x000000:0.12:0.30" if c.get("mistura") == "screen" else ",format=yuv420p"
        fc.append(f"[{i}:v]setpts=PTS-STARTPTS+{c['de']:.3f}/TB,scale={W}:{H}:flags=lanczos,setsar=1{tela}[clp{k}]")
        fc.append(f"[{ult}][clp{k}]overlay=0:0:eof_action=pass:enable='between(t,{c['de']:.3f},{c['ate'] - 0.001:.3f})'[vcl{k}]")
        ult = f"vcl{k}"
    lista = rd / "motion.ffconcat"
    lista.write_text("ffconcat version 1.0\n" + "".join(f"file '{m.name}'\n" for m in movs))
    ins += ["-f", "concat", "-safe", "0", "-i", str(lista)]
    i = n_in; n_in += 1
    fc.append(f"[{i}:v]format=rgba,setpts=PTS-STARTPTS[mot]")
    fc.append(f"[{ult}][mot]overlay=0:0:eof_action=pass[vm]")
    grade = ESTADO["grade"] or "eq=contrast=1.04:saturation=1.04"
    fc.append(f"[vm]{grade},setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv,format=yuv420p[vout]")
    return ins, fc, n_in


def auditar(passo=0.1):
    """Auditoria geométrica do que a direção DESENHOU (zona segura, olhos e boca com o zoom real): grava <projeto>/auditoria.json
    no formato que o nota.py lê (motor "nativo"). Peças com `f(t)` são medidas quadro a quadro; a legenda pela sua caixa."""
    import render_nativo as R
    dados = ESTADO["dados"]
    desenhos = []
    t = 0.0
    while t < ESTADO["dur"]:
        for el in ELS:
            if el.tipo == "mira" or (em_tela(t) and el.tipo.startswith("tela")):
                continue
            st = el.f(t)
            if st is None or st[2] < 0.5:
                continue
            bb = el.img.getchannel("A").getbbox()
            if not bb:
                continue
            esc = st[3] if len(st) > 3 else 1.0
            x0, y0 = st[0] + bb[0] * esc, st[1] + bb[1] * esc
            desenhos.append({"nome": f"{el.tipo}", "ini": t, "fim": t + passo, "legenda": False,
                             "caixa": [x0, y0, x0 + (bb[2] - bb[0]) * esc * (st[4] if len(st) > 4 else 1.0), y0 + (bb[3] - bb[1]) * esc]})
        t += passo
    for (ini, fim, y, sprites) in LEG:
        x0 = min(sp[0] for sp in sprites) + 21
        x1 = max(sp[0] + sp[1].width for sp in sprites) - 21
        desenhos.append({"nome": "legenda: " + " ".join(str(sp[3]) for sp in sprites[:2]), "ini": ini, "fim": fim, "legenda": True,
                         "caixa": [x0, y, x1, y + 70]})
    dados["_desenhos"] = desenhos
    dados["cenas"] = [{"tipo": "clipe", "de": c["de"], "ate": c["ate"]} for c in ESTADO["clipes"]]
    return R.auditoria(ESTADO["proj"], dados, passo=0.2)


def rodar(nproc=10, so_camada=False):
    t0 = time.time()
    proj = ESTADO["proj"]
    rd = proj / "render" / "direcao"
    rd.mkdir(parents=True, exist_ok=True)
    tempos = {}
    ELS.clear(); CUES.clear(); EVENTOS.clear(); EXTRAS.clear(); LEG.clear(); ESTADO["atras"].clear(); ESTADO["clipes"].clear(); ESTADO.setdefault("telas", []).clear()
    mod = _carrega_projeto(ESTADO["projeto_py"])
    mod.monta_cena()                                            # processo principal: cues, eventos, janelas
    n_fora, n_ob, n_lr = auditar()
    print(f"· auditoria geométrica: {n_fora} fora da zona, {n_ob} com olhos/boca cobertos, {n_lr} legenda sobre a cabeça")
    import protocolo                                            # plano aprovado antes do render (ou automático explícito)
    extra = {"trilha": ESTADO["trilha"], "pal": ESTADO["pal"], "atras": ESTADO["atras"], "clipes": len(ESTADO["clipes"])}
    if "--so-plano" in sys.argv:
        return protocolo.grava_plano(proj, ESTADO, EVENTOS, CUES, desenha_quadro, FPS, extra)
    protocolo.exige_plano(proj, EVENTOS, CUES, extra)
    t1 = time.time()
    garante_recortes()
    tempos["recorte_s"] = round(time.time() - t1, 1)
    nq = ESTADO["nq"]
    bloco = math.ceil(nq / nproc)
    jobs = [(k * bloco, min(nq, (k + 1) * bloco), rd / f"motion-{k:02d}.mov") for k in range(nproc) if k * bloco < nq]
    est = json.dumps({k: (str(v) if isinstance(v, Path) else v) for k, v in ESTADO.items() if k not in ("atras", "clipes", "telas", "dados", "palavras")}, default=str)
    est_full = json.loads(est)
    est_full["dados"] = ESTADO["dados"]
    est_full["palavras"] = ESTADO["palavras"]
    t2 = time.time()
    with Pool(len(jobs), initializer=init_worker, initargs=(json.dumps(est_full), ESTADO["projeto_py"])) as pool:
        movs = pool.map(worker, jobs)
    tempos["camada_motion_s"] = round(time.time() - t2, 1)
    (proj / "saida").mkdir(exist_ok=True)
    (proj / "saida" / "cues.json").write_text(json.dumps({"cues": CUES}, ensure_ascii=False, indent=1))
    (proj / "saida" / "eventos.json").write_text(json.dumps({"dur": ESTADO["dur"], "modo": _modo(), "eventos": sorted(EVENTOS, key=lambda e: e["de"])}, ensure_ascii=False, indent=1))
    if so_camada:
        return
    from som import mixar
    from modo import codec_h264
    t3 = time.time()
    audio = mixar(proj, {"dur": ESTADO["dur"]}, {"trilha": ESTADO["trilha"], "abaixo_db": ESTADO["abaixo_db"], "inicio": ESTADO.get("trilha_inicio", 0.0)})
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(audio), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
    AF = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,"
          "alimiter=limit=0.79:level=false:attack=1:release=50")       # o linear sobe o ganho inteiro: fala longa com pico alto passava de -1 dBTP
    tempos["som_s"] = round(time.time() - t3, 1)
    ins, fc, n_in = compoe(movs)
    t4 = time.time()
    saida = proj / "saida" / "video.mp4"
    cmd = ["ffmpeg", "-v", "error", "-y", *ins, "-i", str(audio), "-filter_complex", ";".join(fc), "-map", "[vout]", "-map", f"{n_in}:a",
           "-t", f"{ESTADO['dur']:.3f}", "-r", "30", *codec_h264("16M", 18),
           "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
           "-af", AF, "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(saida)]
    r = subprocess.run(cmd, cwd=rd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("✖ composição falhou:\n" + r.stderr[-2500:])
    tempos["encode_s"] = round(time.time() - t4, 1)
    tempos["total_s"] = round(time.time() - t0, 1)
    (proj / "saida" / "tempos-direcao.json").write_text(json.dumps(tempos, indent=1))
    # o que a direção de fato pôs neste vídeo (punch-ins e peças vivem na memória, não no plano_resolvido.json): o nota.py
    # lê daqui, para o portão medir o mesmo que o --so-plano mediu e não cobrar cena do plano.json que a direção não desenha
    (proj / "saida" / "direcao.json").write_text(json.dumps(
        {"video": protocolo.assinatura_video(proj), "direcao": Path(str(ESTADO["projeto_py"])).name,
         "camera": (ESTADO["dados"].get("camera") or {}).get("aproxima") or [], "pecas": len(EVENTOS)}, ensure_ascii=False, indent=1),
        encoding="utf-8")
    print("· motor=direcao", " ".join(f"{k}={v}" for k, v in tempos.items()))
    print("✓", saida)
