"""Direção AUTOMÁTICA por roteiro de batidas: o modo automático no nível do criativo do escritório v001.

Por que existe: o `direcao_auto.py` escolhe uma palavra solta a cada 2,4 s e gira 8 peças fixas ("QUERIA DO", "JOGAR A", barras e laço
genéricos, sem tela cheia, sem CTA). Cumpre a densidade, mas a peça não diz nada. A régua (escritório v001) tem peça com SENTIDO:
a lista do que a pessoa disse, o mapa em tela cheia com o vídeo em PiP, a grade de simulações que vira erro, a chamada no fim.

Como funciona, sem conversa com ninguém:
  1. o agente lê `palavras_corte.json` (palavras com índice e tempo) e escreve `<projeto>/batidas.json` pelo
     `reference/roteiro-de-batidas.md` (5 a 10 minutos de leitura e escrita; nenhuma pergunta ao usuário);
  2. `PY direcao_roteiro.py <projeto> --checar` valida o roteiro (texto falado, densidade, tipos, CTA) sem renderizar;
  3. `PY direcao_roteiro.py <projeto>` desenha e compõe (mesmo motor `direcao.py`: legenda, câmera, som casado, auditoria, portão).
Sem `batidas.json` o script para e diz o que falta (não cai no gabarito de palavra solta).

Formato do batidas.json (tempos: inteiro = índice da palavra em palavras_corte.json; número com ponto = segundos):
{
  "paleta": "acido" | "ouro" | "gelo",  "trilha": "<nome>" (opcional),  "moldura": true (cantos de mira HUD),
  "atras":   [{"em": 1, "ate": 11, "linhas": ["MENOS DE", "2 MIN"]}],
  "punch":   [12, 77, 156],                       (palavras de ênfase; título, palavra e serif ganham punch sozinhos)
  "batidas": [ {"peca": "<tipo>", "em": <tempo>, "ate": <tempo>, ...campos da peça...} ]
}
Peças: kicker · titulo · destaque · lista · bolha · palavra · tela · grade · toggle · serif · check · chip · numero · notificacoes · vidro · cta
(campos de cada uma em reference/roteiro-de-batidas.md).
"""
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import direcao as D  # noqa: E402
from direcao import W, add, cue, cor, desenhador, ease_out, ease_back, lin, entra_sai, evento  # noqa: E402

PALETAS = {
    "ouro": {"tinta": (10, 9, 7), "acento": (255, 200, 61), "gelo": (245, 240, 230), "alerta": (255, 95, 60)},
    "acido": {"tinta": (11, 11, 16), "acento": (212, 255, 58), "gelo": (243, 243, 238), "alerta": (255, 61, 61)},
    "gelo": {"tinta": (8, 14, 26), "acento": (90, 200, 255), "gelo": (240, 246, 255), "alerta": (255, 110, 90)},
}
ICONE = {"check": "ic_check", "x": "ic_x", "play": "ic_play", "moeda": "ic_moeda", "casa": "ic_casa", "calendario": "ic_calendario",
         "estrela": "ic_estrela", "seta": "ic_seta_cima", "ponto": "ic_ponto"}
CHAMADA = re.compile(r"\b(clica|clique|link|comenta|comente|manda|chama|toca|arrasta|segue|siga|acessa|garante|inscreve)", re.I)
YMIN = 250
TOPO_LIVRE = 1530


def T(x):
    """Tempo de um campo: int = início da palavra (índice); float = segundos; str = número em segundos."""
    if isinstance(x, bool) or x is None:
        raise ValueError("tempo vazio")
    if isinstance(x, int):
        return D.w(x)
    return float(x)


def Tf(x):
    return D.wf(x) if isinstance(x, int) and not isinstance(x, bool) else float(x)


def roteiro(proj):
    p = Path(proj) / "batidas.json"
    if not p.exists():
        sys.exit(f"✖ falta {p}: escreva o roteiro de batidas pela reference/roteiro-de-batidas.md (sem ele o automático volta ao gabarito de "
                 "palavra solta, que foi reprovado)")
    return json.loads(p.read_text(encoding="utf-8"))


# ------------------------------------------------------------------ desenho das peças (primitivas do direcao.py, linguagem do escritório v001)
def _txt(s, fonte, tam, fill=None, **k):
    return D.recorta(D.texto(s, D.F(fonte), tam, fill=fill, **k))


def _pilha(imgs, gap=14):
    larg = max(i.width for i in imgs)
    alt = sum(i.height for i in imgs) + gap * (len(imgs) - 1)
    from PIL import Image
    cv = Image.new("RGBA", (larg, alt), (0, 0, 0, 0))
    y, pos = 0, []
    for i in imgs:
        cv.alpha_composite(i, (0, y)); pos.append(y); y += i.height + gap
    return cv, pos


def _y(img, t0, t1, pref):
    return max(YMIN, min(TOPO_LIVRE - img.height, D.y_livre(img, t0, t1, pref, x=None, ymin=YMIN)))


def peca_kicker(b, t0, t1):
    img = D.cabe(_txt(b["texto"].upper(), "cond", 46, fill=cor("gelo"), track=3, sombra=True))
    D.coloca(img, t0, t1, b.get("y", YMIN), "tag", b["texto"], ymin=YMIN, dy=-20)
    cue(t0, None, "baixo", tipo="hud")


def peca_titulo(b, t0, t1):
    """topo pequeno + DESTAQUE em marca-texto + serif itálico (ex.: NASCEU UM / AGENTE DE VENDAS / inteiro.)."""
    partes = []
    if b.get("topo"):
        partes.append(_txt(b["topo"].upper(), "cond", 54, fill=cor("gelo"), track=3))
    partes.append(D.destaque(b["destaque"].upper(), 112, fg=cor("tinta"), bg="acento", fonte="disp"))
    if b.get("serif"):
        partes.append(_txt(b["serif"], "serif", 96, fill=cor("gelo"), sombra=True))
    img, pos = _pilha([D.cabe(p) for p in partes], gap=8)
    img = D.cabe(img)
    D.coloca(img, t0, t1, b.get("y", 270), "titulo", b["destaque"], ymin=YMIN, dy=60)
    cue(t0 - 0.04, None, "destaque", tipo="impacto")
    if b.get("serif"):
        cue(t0 + 0.35, None, "baixo", tipo="troca")


def peca_destaque(b, t0, t1):
    img = D.cabe(D.destaque(b["texto"].upper(), b.get("tam", 120), fg=cor("tinta"), bg=b.get("cor", "acento"), fonte="disp"))
    D.coloca(img, t0, t1, b.get("y", 300), "marca_texto", b["texto"], ymin=YMIN, dy=50)
    cue(t0 - 0.05, None, "medio", tipo="impacto")


def peca_palavra(b, t0, t1):
    """Uma palavra grande na cor de alerta (ex.: FORA.)."""
    img = D.cabe(_txt(b["texto"].upper(), "disp", b.get("tam", 200), fill=cor(b.get("cor", "alerta")), sombra=True))
    D.coloca(img, t0, t1, b.get("y", 280), "marca_texto", b["texto"], ymin=YMIN, dy=0, dur=0.12)
    cue(t0 - 0.03, None, "destaque", tipo="impacto")


def peca_serif(b, t0, t1):
    partes = []
    if b.get("topo"):
        partes.append(_txt(b["topo"].upper(), "cond", 58, fill=cor("gelo"), track=4))
    partes.append(_txt(b["serif"], "serif", b.get("tam", 120), fill=cor("acento"), sombra=True))
    img, _ = _pilha([D.cabe(p) for p in partes], gap=4)
    D.coloca(D.cabe(img), t0, t1, b.get("y", 280), "titulo", b["serif"], ymin=YMIN, dy=40)
    cue(t0, None, "medio", tipo="troca")


def peca_chip(b, t0, t1, tipo="chip_icone"):
    ic = getattr(D, ICONE.get(b.get("icone", "ponto"), "ic_ponto"))
    img = D.cabe(D.chip(b["texto"].upper(), b.get("tam", 64), fg=cor("tinta"), bg=b.get("cor", "acento"), icone=ic, padx=30, pady=14))
    D.coloca(img, t0, t1, b.get("y", 290), tipo, b["texto"], ymin=YMIN, dx=-60, dy=0)
    cue(t0, None, "medio", tipo="hud")


def peca_check(b, t0, t1):
    b = {**b, "icone": "check"}
    img = D.cabe(D.chip(b["texto"].upper(), b.get("tam", 60), fg=cor("acento"), bg=None, borda="acento", icone=D.ic_check, padx=26, pady=12, raio=8))
    D.coloca(img, t0, t1, b.get("y", 290), "chip_icone", b["texto"], ymin=YMIN, dx=-40, dy=0)
    cue(t0, None, "medio", tipo="hud")


def peca_lista(b, t0, t1):
    """Itens numerados que entram um a um na palavra em que são ditos (01 QUEM VAI CHEGAR / 02 ... )."""
    itens = b["itens"]
    sprites = []
    for k, it in enumerate(itens):
        num = D.chip(f"{k + 1:02d}", 46, fg=cor("tinta"), bg="acento", padx=12, pady=6, raio=6)
        tx = D.chip(it["texto"].upper(), 46, fg=cor("gelo"), bg="tinta", padx=16, pady=6, raio=6)
        from PIL import Image
        row = Image.new("RGBA", (num.width + tx.width - 14, max(num.height, tx.height)), (0, 0, 0, 0))
        row.alpha_composite(num, (0, 0)); row.alpha_composite(tx, (num.width - 14, 0))
        sprites.append(D.cabe(row))
    stack, pos = _pilha(sprites, gap=-12)
    x = 150
    y0 = max(YMIN, min(TOPO_LIVRE - stack.height, D.y_livre(stack, t0, t1, b.get("y", YMIN), x=x, ymin=YMIN)))
    for k, (it, sp) in enumerate(zip(itens, sprites)):
        ti = T(it["em"]) - 0.05
        add(sp, entra_sai(x, y0 + pos[k], ti, t1, dx=-50, dy=0), "chip_lista", ti, t1, it["texto"])
        cue(ti, None, "medio", tipo="hud")


def peca_bolha(b, t0, t1):
    for k, it in enumerate(b["itens"]):
        ti = T(it["em"]) - 0.05
        im = D.bolha(it["texto"], larg=it.get("larg", 120 if len(it["texto"]) < 3 else 300), lado=it.get("lado", "esq"), size=it.get("tam", 46),
                     cor_=cor("acento") if it.get("lado", "esq") == "esq" else cor("gelo"))
        im = D.cabe(im)
        x = it.get("x", 150 if it.get("lado", "esq") == "esq" else 260 + 60 * k)
        y = _y(im, ti, t1, b.get("y", YMIN) + 20 * k)
        add(im, D.pop(x, y, ti, t1), "cartao_notificacao", ti, t1, it["texto"])
        cue(ti, None, "medio", tipo="notificacao")


def peca_toggle(b, t0, t1):
    from PIL import Image, ImageDraw
    rot = _txt(b["texto"].upper(), "cond", 58, fill=cor("gelo"), track=3)
    tw, th = 150, 78
    larg = tw + 60 + rot.width
    E_ = cor("acento"); A_ = cor("alerta")

    def quadro(u):
        im = Image.new("RGBA", (larg + 20, max(th, rot.height) + 20), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        on = u > 0.5
        d.rounded_rectangle((10, 10, 10 + tw, 10 + th), th // 2, fill=(E_ if on else (70, 70, 76)) + (255,))
        cx = 10 + th // 2 + (tw - th) * ease_out(u)
        d.ellipse((cx - th // 2 + 8, 18, cx + th // 2 - 8, 10 + th - 8), fill=cor("gelo") + (255,))
        if on:
            d.ellipse((10 + tw + 24, 10 + th // 2 - 12, 10 + tw + 48, 10 + th // 2 + 12), fill=A_ + (255,))
        im.alpha_composite(rot, (10 + tw + (60 if on else 24), 10 + (th - rot.height) // 2))
        return im
    ref = quadro(1.0)
    x = (W - ref.width) / 2
    y = _y(ref, t0, t1, b.get("y", 290))
    cache = {}

    def f(cv, t, n):
        if t < t0 or t > t1:
            return
        u = round(lin(t, t0 + 0.15, t0 + 0.45), 2)
        if u not in cache:
            cache[u] = quadro(u)
        v = min(1, lin(t, t0, t0 + 0.15) * 2) * (1 - lin(t, t1 - 0.18, t1))
        D.paste(cv, cache[u], x, y, v)
    desenhador(f, "toggle_animado", t0, t1, b["texto"])
    cue(t0 + 0.15, None, "medio", tipo="hud")


def peca_grade(b, t0, t1):
    """Grade de N chips (SIM) que entram em cascata; em `vira.em`, alguns viram ERRO na cor de alerta e o título troca."""
    n, por_linha = b.get("n", 10), b.get("por_linha", 5)
    on = D.chip(b.get("texto", "SIM"), 46, fg=cor("gelo"), bg=(40, 40, 46), padx=12, pady=8, raio=6)
    vira = b.get("vira")
    err = D.chip(vira.get("texto", "ERRO"), 46, fg=cor("gelo"), bg="alerta", padx=8, pady=8, raio=6) if vira else None
    cw = max(on.width, err.width if err else 0) - 10
    gw = cw * por_linha
    tit1 = _txt(b.get("titulo", "").upper(), "cond", 54, fill=cor("gelo"), track=4) if b.get("titulo") else None
    tit2 = _txt(vira.get("titulo", "").upper(), "cond", 54, fill=cor("gelo"), track=4) if vira and vira.get("titulo") else tit1
    from PIL import Image
    ref = Image.new("RGBA", (gw, (tit1.height + 16 if tit1 else 0) + on.height * ((n + por_linha - 1) // por_linha)), (0, 0, 0, 255))
    x0 = (W - gw) / 2
    y0 = _y(ref, t0, t1, b.get("y", YMIN + 20))
    tv = T(vira["em"]) if vira else 1e9
    quais = set(vira.get("quais", [])) if vira else set()

    def f(cv, t, nq):
        if t < t0 or t > t1:
            return
        v = 1 - lin(t, t1 - 0.2, t1)
        y = y0
        tit = tit2 if t >= tv else tit1
        if tit is not None:
            D.paste(cv, tit, x0, y, v); y += tit.height + 16
        for k in range(n):
            tk = t0 + 0.08 * k
            if t < tk:
                continue
            u = lin(t, tk, tk + 0.18)
            im = err if (k in quais and t >= tv + 0.07 * sorted(quais).index(k)) else on
            D.paste(cv, im, x0 + cw * (k % por_linha), y + on.height * (k // por_linha), min(1, u * 2) * v, 0.7 + 0.3 * ease_back(u))
    desenhador(f, "grafico_animado", t0, t1, b.get("titulo", "grade"))
    cue(t0, None, "medio", tipo="subida")
    if vira:
        evento(tv, tv + 0.6, "icone_animado", vira.get("titulo", "vira"))
        cue(tv, None, "destaque", tipo="glitch")


def peca_numero(b, t0, t1):
    alvo = float(b["valor"])
    pre, suf = b.get("prefixo", ""), b.get("sufixo", "")
    rot = _txt(b["rotulo"].upper(), "cond", 46, fill=cor("gelo"), track=3) if b.get("rotulo") else None
    ref = _txt(f"{pre}{int(alvo)}{suf}", "disp", 300, fill=cor("acento"))
    y = _y(ref, t0, t1, b.get("y", 260))

    def f(cv, t, n):
        if t < t0 or t > t1:
            return
        u = ease_out(lin(t, t0, t0 + 0.8))
        v = min(1.0, lin(t, t0, t0 + 0.2) * 3) * (1 - lin(t, t1 - 0.2, t1))
        big = _txt(f"{pre}{int(round(alvo * u))}{suf}", "disp", 300, fill=cor("acento"), sombra=True)
        D.paste(cv, big, (W - big.width) / 2, y, v)
        if rot is not None:
            D.paste(cv, rot, (W - rot.width) / 2, y + ref.height + 10, v)
    desenhador(f, "numero_animado", t0, t1, f"{pre}{alvo:g}{suf}")
    cue(t0, None, "destaque", tipo="dinheiro" if (pre + suf).strip().startswith("R$") or b.get("dinheiro") else "subida")


def peca_notificacoes(b, t0, t1):
    cards = [D.cabe(D.notif(it["titulo"], it.get("sub", "agora"), icone=getattr(D, ICONE.get(it.get("icone", "check"), "ic_check")), larg=760))
             for it in b["itens"]]
    stack, pos = _pilha(cards, gap=-30)
    y0 = _y(stack, t0, t1, b.get("y", YMIN))
    x = (W - stack.width) / 2
    for k, (it, im) in enumerate(zip(b["itens"], cards)):
        ti = T(it["em"]) - 0.05
        add(im, entra_sai(x, y0 + pos[k], ti, t1, dx=0, dy=-50), "cartao_notificacao", ti, t1, it["titulo"])
        cue(ti, None, "medio", tipo="notificacao")


def peca_vidro(b, t0, t1):
    a0 = t0 - 0.3
    AC, GE = cor("acento"), cor("gelo")

    def f_vidro(cv, t, n, a0=a0):
        if not (a0 <= t <= a0 + 0.22):
            return
        import numpy as np
        from PIL import ImageDraw
        u = lin(t, a0, a0 + 0.22)
        dd = ImageDraw.Draw(cv)
        rng = np.random.default_rng(n)
        for _ in range(7):
            yy = int(rng.uniform(240, 1500)); hh = int(rng.uniform(8, 40))
            dd.rectangle((0, yy, W, yy + hh), fill=((AC if rng.uniform() > 0.5 else GE) + (int(170 * (1 - u)),)))
    desenhador(f_vidro, "transicao_vidro", a0, a0 + 0.22, "corte de vidro")
    cue(a0, None, "medio", tipo="glitch")


def peca_cta(b, t0, t1):
    from PIL import Image, ImageDraw
    partes = []
    if b.get("topo"):
        partes.append(_txt(b["topo"].upper(), "cond", 40, fill=cor("gelo"), track=3))
    partes.append(D.chip(b["texto"].upper(), 60, fg=cor("tinta"), bg="acento", padx=34, pady=14, raio=14))
    img, pos = _pilha([D.cabe(p) for p in partes], gap=10)
    seta = Image.new("RGBA", (80, 90), (0, 0, 0, 0))
    d = ImageDraw.Draw(seta)
    d.line([(40, 6), (40, 74)], fill=cor("acento") + (255,), width=9)
    d.line([(14, 50), (40, 80), (66, 50)], fill=cor("acento") + (255,), width=9, joint="curve")
    x = (W - img.width) / 2
    from PIL import Image as _I
    caixa = _I.new("RGBA", (img.width, img.height + 120), (0, 0, 0, 255))      # chamada + seta: o conjunto desvia de olhos e boca
    y = max(YMIN, min(TOPO_LIVRE - caixa.height, D.y_livre(caixa, t0, t1, b.get("y", 1240), x=x, ymin=YMIN)))
    add(img, entra_sai(x, y, t0, t1 + 0.5, dy=60), "tag", t0, t1, b["texto"])

    def f_seta(t):
        if t < t0 + 0.2:
            return None
        return ((W - 80) / 2, y + img.height + 6 + 12 * abs(__import__("math").sin((t - t0) * 6)), min(1, lin(t, t0 + 0.2, t0 + 0.4)), 1.0, 1.0)
    add(seta, f_seta, "icone_animado", t0 + 0.2, t1, "seta")
    cue(t0, None, "destaque", tipo="impacto")


def peca_tela(b, t0, t1):
    """Tela cheia: vídeo em PiP à direita, painel à esquerda (kicker, título, serif, itens que entram na palavra dita)."""
    from PIL import Image, ImageDraw
    pip = tuple(b.get("pip", (600, 700, 340, 604)))
    D.tela(t0, t1, pip, fundo="tinta", nome=b.get("titulo", "tela"))
    cue(t0, None, "destaque", forcar=True, tipo="troca")
    px, py, pw, ph = pip
    borda = Image.new("RGBA", (pw + 16, ph + 16), (0, 0, 0, 0))
    ImageDraw.Draw(borda).rounded_rectangle((2, 2, pw + 13, ph + 13), 18, outline=cor("acento") + (255,), width=5)
    D.ELS.append(D.E(borda, D.pop(px - 8, py - 8, t0, t1, s0=0.9), "tela_borda"))
    if b.get("pip_rotulo"):
        r = _txt(b["pip_rotulo"].upper(), "cond", 28, fill=cor("gelo"), track=2)
        D.ELS.append(D.E(r, entra_sai(px + (pw - r.width) / 2, py + ph + 18, t0 + 0.2, t1, dy=10), "tela_rotulo"))
    y = 250
    if b.get("kicker"):
        k = _txt(b["kicker"].upper(), "cond", 34, fill=cor("acento"), track=3)
        D.ELS.append(D.E(k, entra_sai(150, y, t0, t1, dx=-30, dy=0), "tela_kicker")); y += k.height + 10
    tit = D.cabe(_txt(b["titulo"].upper(), "disp", b.get("tam", 190), fill=cor("gelo")), maxw=780)
    D.ELS.append(D.E(tit, entra_sai(150, y, t0 + 0.08, t1, dy=40), "tela_titulo")); y += tit.height - 10
    evento(t0 + 0.08, t0 + 1.0, "titulo", b["titulo"])
    if b.get("serif"):
        s = _txt(b["serif"], "serif", 96, fill=cor("acento"))
        D.ELS.append(D.E(s, entra_sai(160, y, t0 + 0.3, t1, dy=20), "tela_serif")); y += s.height + 30
        cue(t0 + 0.3, None, "baixo", tipo="troca")
    y = max(y, py - 20)
    for k, it in enumerate(b.get("itens", [])):
        ti = T(it["em"]) - 0.05
        c = D.chip(it["texto"].upper(), 40, fg=cor("tinta"), bg="acento", padx=14, pady=6, raio=6,
                   icone=getattr(D, ICONE[it["icone"]]) if it.get("icone") in ICONE else None)
        linha = [c]
        if it.get("sub"):
            linha.append(_txt(it["sub"], "serif", 38, fill=(190, 190, 184), sombra=False))
        sp, _ = _pilha(linha, gap=0)
        sp = D.cabe(sp, maxw=430)
        dot = Image.new("RGBA", (28, 28), (0, 0, 0, 0))
        ImageDraw.Draw(dot).ellipse((4, 4, 24, 24), fill=cor("acento") + (255,))
        D.ELS.append(D.E(dot, D.pop(150, y + 18, ti, t1), "tela_ponto"))
        D.ELS.append(D.E(sp, entra_sai(190, y, ti, t1, dx=-30, dy=0), "tela_item"))
        evento(ti, ti + 0.6, "chip_lista", it["texto"])
        cue(ti, None, "medio", tipo="hud")
        y += sp.height + 12


def peca_moldura(dur, fora):
    """Cantos de mira HUD (linguagem do escritório): some na tela cheia e no CTA."""
    from PIL import Image, ImageDraw
    from direcao import H
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = cor("gelo") + (150,)
    for (x, y, sx, sy) in [(150, 240, 1, 1), (930, 240, -1, 1), (150, 1520, 1, -1), (930, 1520, -1, -1)]:
        d.line([(x, y), (x + 46 * sx, y)], fill=c, width=4); d.line([(x, y), (x, y + 46 * sy)], fill=c, width=4)
    D.ELS.append(D.E(im, lambda t: None if any(a <= t <= b for a, b in fora) else (0, 0, 0.85, 1.0, 1.0), "mira"))


PECAS = {"kicker": peca_kicker, "titulo": peca_titulo, "destaque": peca_destaque, "palavra": peca_palavra, "serif": peca_serif,
         "chip": peca_chip, "check": peca_check, "lista": peca_lista, "bolha": peca_bolha, "toggle": peca_toggle, "grade": peca_grade,
         "numero": peca_numero, "notificacoes": peca_notificacoes, "vidro": peca_vidro, "cta": peca_cta, "tela": peca_tela}
ESCONDE_LEGENDA = {"titulo", "palavra", "serif", "tela", "cta", "destaque"}
COM_PUNCH = {"titulo", "palavra", "serif", "destaque"}


def _inicio(b):
    if "em" in b:
        return T(b["em"])
    if b.get("itens"):
        return T(b["itens"][0]["em"])
    raise ValueError(f"batida sem 'em': {b}")


def _fim(b, t0, dur, prox):
    if "ate" in b:
        return min(dur - 0.05, Tf(b["ate"]))
    return min(dur - 0.05, t0 + b.get("dura", 2.2), (prox - 0.05) if prox else 1e9)


# ------------------------------------------------------------------ checagem (antes de gastar render)
def checa(R, pal, dur):
    erros, avisos = [], []
    falado = " ".join(re.sub(r"[^\wà-ÿ0-9 ]", "", p["w"].lower()) for p in pal)
    bats = sorted(R["batidas"], key=_inicio)
    ons = [0.0, dur]
    tipos = set()
    for b in bats:
        if b["peca"] not in PECAS:
            erros.append(f"peça desconhecida: {b['peca']}")
            continue
        t0 = _inicio(b)
        ons.append(t0)
        ons += [T(i["em"]) for i in b.get("itens", [])]
        if b.get("vira"):
            ons.append(T(b["vira"]["em"]))
        tipos.add({"kicker": "tag", "titulo": "titulo", "destaque": "marca_texto", "palavra": "marca_texto", "serif": "titulo",
                   "chip": "chip_icone", "check": "chip_icone", "lista": "chip_lista", "bolha": "cartao_notificacao", "toggle": "toggle_animado",
                   "grade": "grafico_animado", "numero": "numero_animado", "notificacoes": "cartao_notificacao", "vidro": "transicao_vidro",
                   "cta": "tag", "tela": "tela_cheia"}[b["peca"]])
        for campo in ("texto", "destaque", "titulo"):
            v = b.get(campo)
            if v and len(v.split()) == 1 and len(v) <= 3 and b["peca"] not in ("palavra", "numero", "grade"):
                avisos.append(f"{b['peca']} em {t0:.1f}s: '{v}' é palavra solta curta; a peça precisa dizer uma ideia")
        # cada palavra de conteúdo do texto da peça tem que ter sido dita (paráfrase curta é aceita; palavra nova vira aviso)
        for v in [b.get(c) for c in ("texto", "destaque", "titulo", "topo", "serif")] + [i.get("texto") for i in b.get("itens", [])]:
            for x in re.findall(r"[a-zà-ÿ]{5,}", (v or "").lower()):
                if x not in falado:
                    avisos.append(f"{b['peca']} em {t0:.1f}s: '{x}' não foi dito (confira se é rótulo honesto do que foi dito)")
    if R.get("atras"):
        tipos.add("texto_atras_da_pessoa")
        ons += [T(a["em"]) for a in R["atras"]]
    ons += [T(p) + 0.05 for p in R.get("punch", [])]
    ons = sorted(ons)
    vao = max(b - a for a, b in zip(ons, ons[1:]))
    if vao > 3.0:
        a, b = next((a, b) for a, b in zip(ons, ons[1:]) if b - a == vao)
        erros.append(f"vão de {vao:.1f} s sem nada novo entre {a:.1f} e {b:.1f} s (máximo 3,0 no roteiro; o portão trava em 3,2)")
    if len(tipos) < 6:
        erros.append(f"só {len(tipos)} tipos de peça ({', '.join(sorted(tipos))}); mínimo 6")
    if not R.get("atras"):
        erros.append("falta texto atrás da pessoa (atras) num momento forte")
    fim = " ".join(p["w"] for p in pal if p["ini"] > dur * 0.7)
    if CHAMADA.search(fim) and not any(b["peca"] == "cta" for b in bats):
        erros.append("a fala termina com chamada e o roteiro não tem cta")
    if not any(b["peca"] == "tela" for b in bats) and dur > 25:
        avisos.append("sem tela cheia: a régua tem 1 momento de painel com o vídeo em PiP quando a fala explica algo com partes")
    return erros, avisos, vao, tipos


# ------------------------------------------------------------------ cena
def monta_cena():
    D.ELS.clear(); D.CUES.clear(); D.EVENTOS.clear(); D.EXTRAS.clear(); D.LEG.clear()
    E = D.ESTADO
    R = E["roteiro"]
    dur = E["dur"]
    bats = sorted(R["batidas"], key=_inicio)
    esconde, fora_moldura, punch = [], [], [T(p) for p in R.get("punch", [])]
    for k, b in enumerate(bats):
        t0 = _inicio(b)
        prox = _inicio(bats[k + 1]) if k + 1 < len(bats) else None
        t1 = _fim(b, t0, dur, prox if b["peca"] not in ("lista", "tela", "grade", "notificacoes", "bolha") else None)
        PECAS[b["peca"]](b, t0, t1)
        if b["peca"] in ESCONDE_LEGENDA:
            esconde.append((t0 - 0.1, t1 if b["peca"] in ("tela", "cta") else min(t1, t0 + 1.4)))
        if b["peca"] in ("tela", "cta"):
            fora_moldura.append((t0, t1 + 1 if b["peca"] == "cta" else t1))
        if b["peca"] in COM_PUNCH and not D.em_tela(t0):
            punch.append(t0)
    for a in R.get("atras", []):
        t0, t1 = T(a["em"]), Tf(a["ate"])
        D.atras({"tipo": "camada_atras", "de": round(t0, 2), "ate": round(t1, 2), "altura": 1100, "veu": False, "fade_s": 0.15,
                 "fonte": a.get("fonte", "BebasNeue"),
                 "linhas": [{"texto": l, "topo": a.get("topo", 280) + j * a.get("passo", 300), "tam": a.get("tam", 300),
                             "gradiente": a.get("gradiente", ["#%02X%02X%02X" % cor("gelo"), "#%02X%02X%02X" % cor("acento")]), "espaco": 6,
                             "stagger": 0.08, "atraso": 0.06 * j} for j, l in enumerate(a["linhas"])]})
        cue(t0 + 0.05, None, "destaque", forcar=True, tipo="impacto")
        esconde.append((t0, t1))
    if R.get("moldura"):
        peca_moldura(dur, fora_moldura)
    # câmera: punch-in seco nas ênfases (fora da tela cheia)
    pun = sorted({round(t, 2) for t in punch if not D.em_tela(t)})
    E["dados"]["camera"]["aproxima"] = [{"t": t + 0.05, "nivel": 1.12 if k % 2 else 1.18, "dura": 0.9, "volta": 0.3} for k, t in enumerate(pun)]
    D.prepara_legenda(esconde=esconde + [(c["de"], c["ate"]) for c in E.get("telas", [])], tam=64, fonte="cond", on=cor("acento"), off=cor("gelo"))


def main():
    proj = Path(sys.argv[1]).resolve()
    R = roteiro(proj)
    paleta = PALETAS[R.get("paleta", "acido")]
    trilha = R.get("trilha") or _trilha(proj)
    D.inicia(proj, paleta, {"disp": R.get("fonte_display", "Anton"), "cond": "Barlow", "serif": "Serif"}, trilha=trilha, abaixo_db=R.get("abaixo_db", 21),
             projeto_py=__file__, grade="eq=contrast=1.05:saturation=1.06:gamma=0.98,vignette=angle=PI/5,noise=alls=4:allf=t")
    D.ESTADO["roteiro"] = R
    erros, avisos, vao, tipos = checa(R, D.ESTADO["palavras"], D.ESTADO["dur"])
    for a in avisos:
        print("· aviso:", a)
    print(f"· roteiro: {len(R['batidas'])} batidas · maior vão {vao:.1f} s · {len(tipos)} tipos ({', '.join(sorted(tipos))})")
    if erros:
        sys.exit("✖ roteiro reprovado antes do render:\n  - " + "\n  - ".join(erros))
    if "--checar" in sys.argv:
        print("✓ roteiro ok (sem render)")
        return
    D.rodar()


def init_worker_roteiro():
    pass


def _trilha(proj):
    try:
        return json.loads((proj / "plano.json").read_text())["som"]["trilha"]
    except Exception:  # noqa: BLE001
        return "holizna-bouncing"


if __name__ == "__main__":
    main()
