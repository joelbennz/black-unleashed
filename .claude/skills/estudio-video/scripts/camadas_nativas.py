"""Camada de texto ATRÁS da pessoa (render nativo): letras que sobem, véu escuro e saída em fade, como a camada
"escala-atras" do Studio. Gera uma sequência de PNG (1080 x ALTURA, RGBA) e a lista ffconcat; o render nativo põe a camada
sobre o vídeo e a pessoa recortada (recorte_janela.py) por cima dela.

Cena do plano:
  {"tipo": "camada_atras", "de": 3.85, "ate": 13.35, "altura": 1100, "veu": true, "fade_s": 0.18,
   "linhas": [{"texto": "ESCALA", "topo": 228, "tam": 270, "cor": "#ffffff", "espaco": 6, "stagger": 0.05, "atraso": 0.0},
              {"texto": "RESIDUAL", "topo": 442, "tam": 300, "gradiente": ["#FFE08A", "#FFC83D", "#FF9F1C"], "espaco": 4,
               "stagger": 0.045, "atraso": 0.3}],
   "fonte": "BebasNeue"}
Fonte: Bebas Neue (SIL OFL) convertida de woff2 para ttf uma vez (precisa de fontTools+brotli); sem ela, Anton/Montserrat.
"""
import math
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W = 1080
FPS = 30
AMBIENTE = Path(os.environ.get("ESTUDIO_VIDEO_HOME", Path.home() / ".estudio-video"))
SKILL = Path(__file__).resolve().parent.parent


def fonte_ttf(nome, tam):
    """TTF do nome pedido (cache em ~/.estudio-video/fontes-ttf; sem o woff2, cai nas fontes da skill)."""
    cache = AMBIENTE / "fontes-ttf"
    cache.mkdir(parents=True, exist_ok=True)
    alvo = cache / f"{nome}-Regular.ttf"
    if not alvo.exists():
        woff = SKILL / "studio" / "engine" / "fonts" / f"{'BebasNeue' if nome == 'BebasNeue' else nome}-400-normal.woff2"
        if woff.exists():
            try:
                from fontTools.ttLib import TTFont
                f = TTFont(str(woff))
                f.flavor = None
                f.save(str(alvo))
            except Exception:  # noqa: BLE001 - sem fontTools/brotli: cai nas fontes da skill
                pass
    for c in (alvo, SKILL / "fontes" / "anton" / "Anton-Regular.ttf", SKILL / "fontes" / "montserrat" / "Montserrat[wght].ttf"):
        if Path(c).exists():
            f = ImageFont.truetype(str(c), tam)
            if "Montserrat" in str(c):
                try:
                    f.set_variation_by_axes([900])
                except Exception:  # noqa: BLE001
                    pass
            return f
    return ImageFont.load_default()


def _hex(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def _out_cubic4(p):
    return 1 - (1 - min(1.0, max(0.0, p))) ** 4        # power4.out


def _sprites(linhas, nome_fonte):
    """Para cada linha: lista de letras com sprite (RGBA do glifo + sombra) e posição x; altura do quadro da linha."""
    out = []
    for ln in linhas:
        f = fonte_ttf(nome_fonte, ln["tam"])
        esp = ln.get("espaco", 0)
        medida = ImageDraw.Draw(Image.new("L", (4, 4)))
        letras = list(ln["texto"])
        largs = [medida.textlength(ch, font=f) for ch in letras]
        total = sum(largs) + esp * (len(letras) - 1)
        x = (W - total) / 2
        alt_cx = int(ln["tam"] * 0.82) + 12                 # line-height .82 + padding 6 + 6, overflow escondido
        spr = []
        for ch, lw in zip(letras, largs):
            pad = 60
            tw, th = int(lw) + 2 * pad, int(ln["tam"] * 1.3) + 2 * pad
            mask = Image.new("L", (tw, th), 0)
            ImageDraw.Draw(mask).text((pad, pad), ch, font=f, fill=255)
            cor = Image.new("RGBA", (tw, th), (255, 255, 255, 255))
            if ln.get("gradiente"):
                g = [_hex(c) for c in ln["gradiente"]]
                px = cor.load()
                for yy in range(th):
                    u = min(1.0, max(0.0, (yy - pad) / (ln["tam"] * 1.0)))
                    a, b, k = (g[0], g[1], u / 0.55) if u < 0.55 else (g[1], g[-1], (u - 0.55) / 0.45)
                    c3 = tuple(int(a[i] + (b[i] - a[i]) * min(1, k)) for i in range(3)) + (255,)
                    for xx in range(tw):
                        px[xx, yy] = c3
            else:
                cor = Image.new("RGBA", (tw, th), _hex(ln.get("cor", "#ffffff")) + (255,))
            glifo = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
            glifo.paste(cor, (0, 0), mask)
            sombra = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
            sombra.putalpha(mask.point(lambda v: int(v * 0.55)))
            sombra = sombra.filter(ImageFilter.GaussianBlur(14))
            spr.append({"x": x - pad, "glifo": glifo, "sombra": sombra, "pad": pad})
            x += lw + esp
        out.append({"spr": spr, "topo": ln["topo"], "alt": alt_cx, "ln": ln})
    return out


def _quadro(sprites, t, altura, veu, fade, dur):
    canvas = Image.new("RGBA", (W, altura), (0, 0, 0, 0))
    if veu:
        p = min(1.0, t / 0.4)
        g = Image.new("RGBA", (1, altura), (0, 0, 0, 0))
        px = g.load()
        for yy in range(altura):
            u = yy / 1100
            a = 0.55 + (0.38 - 0.55) * (u / 0.55) if u < 0.55 else 0.38 * max(0.0, 1 - (u - 0.55) / 0.45)
            borda = min(1.0, (altura - yy) / 140.0)              # o véu some suave no pé da camada (sem degrau no queixo)
            px[0, yy] = (8, 6, 2, int(255 * max(0.0, a) * p * borda))
        canvas.alpha_composite(g.resize((W, altura)))
    for L in sprites:
        ln = L["ln"]
        caixa = Image.new("RGBA", (W, L["alt"] + 80), (0, 0, 0, 0))     # recorte da linha (overflow hidden), com folga p/ sombra
        for j, s in enumerate(L["spr"]):
            inicio = ln.get("atraso", 0.0) + j * ln.get("stagger", 0.05)
            e = _out_cubic4((t - inicio) / 0.45)
            if t < inicio:
                continue
            desloc = (1 - e) * 1.15 * ln["tam"]                         # yPercent 115 -> 0
            pos = (int(s["x"]), int(-s["pad"] + 40 + desloc))
            _cola(caixa, s["sombra"], (pos[0], pos[1] + 10))
            _cola(caixa, s["glifo"], pos)
        # overflow hidden: só a faixa da linha (40 px de folga em cima/baixo para a sombra)
        canvas.alpha_composite(caixa.crop((0, 0, W, L["alt"] + 80)), dest=(0, max(0, int(L["topo"] - 40))))
    if fade and t > dur - fade:
        k = max(0.0, (dur - t) / fade)
        a = canvas.getchannel("A").point(lambda v: int(v * k))
        canvas.putalpha(a)
    return canvas


def _cola(base, img, pos):
    x, y = pos
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(base.width, x + img.width), min(base.height, y + img.height)
    if x1 <= x0 or y1 <= y0:
        return
    base.alpha_composite(img.crop((x0 - x, y0 - y, x1 - x, y1 - y)), dest=(x0, y0))


def gera(c, destino):
    """Grava a sequência de PNG e o arquivo ffconcat da cena `camada_atras` em `destino`. Devolve o caminho do ffconcat."""
    destino = Path(destino)
    destino.mkdir(parents=True, exist_ok=True)
    dur = c["ate"] - c["de"]
    altura = int(c.get("altura", 1100))
    fade = float(c.get("fade_s", 0.18))
    sp = _sprites(c["linhas"], c.get("fonte", "BebasNeue"))
    fim_anim = max(l.get("atraso", 0.0) + (len(l["texto"]) - 1) * l.get("stagger", 0.05) + 0.45 for l in c["linhas"])
    fim_anim = max(fim_anim, 0.4)
    n_anim = int(math.ceil(fim_anim * FPS))
    n_fade = int(math.ceil(fade * FPS)) if fade else 0
    linhas = ["ffconcat version 1.0"]
    passo = 1.0 / FPS
    k = 0
    for k in range(n_anim):
        png = destino / f"cam{k:03d}.png"
        _quadro(sp, k * passo, altura, c.get("veu", True), 0, dur).save(png, compress_level=1)
        linhas += [f"file '{png.name}'", f"duration {passo:.5f}"]
    estatico = destino / "cam-estatico.png"
    _quadro(sp, fim_anim + 0.01, altura, c.get("veu", True), 0, dur).save(estatico, compress_level=1)
    resto = dur - n_anim * passo - n_fade * passo
    if resto > 0:
        linhas += [f"file '{estatico.name}'", f"duration {resto:.5f}"]
    for j in range(n_fade):
        t = dur - (n_fade - j) * passo
        png = destino / f"camf{j:03d}.png"
        _quadro(sp, max(fim_anim + 0.01, t), altura, c.get("veu", True), fade, dur).save(png, compress_level=1)
        linhas += [f"file '{png.name}'", f"duration {passo:.5f}"]
    vazio = destino / "cam-vazio.png"
    Image.new("RGBA", (W, altura), (0, 0, 0, 0)).save(vazio, compress_level=1)
    linhas += [f"file '{vazio.name}'", "duration 0.5", f"file '{vazio.name}'"]
    arq = destino / "camada.ffconcat"
    arq.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return arq, altura
