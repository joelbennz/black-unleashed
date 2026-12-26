# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Física 2D nossa da pilha-de-palavras (ESPEC §36): simula ANTES do render, com semente fixa. O HyperFrames só lê as posições.

Uso:
  $PY pilha_fisica.py <parametros.json> --marca <marca.json> [--de <s>] > <parametros-com-simulacao.json>
  (o montador.py chama simula() sozinho quando a cena traz `rastro` e ainda não traz `simulacao`)

Sem pacote novo: só a biblioteca padrão do Python (e o PIL do motor, se achar a fonte, para medir a largura do texto).
Mesma entrada, mesma semente = mesmos números (conferido no ensaio, duas rodadas).

O mundo (px do quadro 1080 x 1920, y para baixo):
  - blocos: caixas com a palavra; gravidade; atrito; quicam pouco (restituição baixa, zero quando a batida é fraca);
  - a cabeça é um obstáculo redondo que vem do rastro do rosto quadro a quadro (posição e velocidade, então um
    rosto que se mexe empurra o que está encostado);
  - o chão é a linha dos ombros (queixo + 0,45 x largura do rosto), as paredes são a zona segura (x 140 a 940);
  - cada bloco cai na sua palavra, de fora do quadro, já virado para raspar na cabeça e escorregar para o lado;
  - na palavra do sopro, todos recebem um empurrão lateral rápido, perdem o chão e saem do quadro.
A inclinação é só visual: gira solta no ar, leva um tranco ao bater na cabeça e assenta numa inclinação pequena.
Saída: P.simulacao = { fps, chao, blocos: [{texto, w, h, fs, i0, q: [[x, y, graus], ...]}], ... }.
"""
import argparse
import json
import math
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ZONA = (140, 230, 940, 1530)
BAIXO = 1410            # a legenda começa em 1430
G = 2600.0              # px/s2
SUB = 240               # passos por segundo
MU, MU_CABECA, REST = 0.55, 0.12, 0.14
PAD_X, ALT_K = 0.62, 1.9   # respiro lateral (em corpos) e altura do bloco (em corpos)


class Acaso:
    """LCG com semente (mesma recorrência de FX.acaso, base.js)."""
    def __init__(self, s):
        self.s = (int(s) & 0xFFFFFFFF) or 1

    def __call__(self):
        self.s = (self.s * 1664525 + 1013904223) & 0xFFFFFFFF
        return self.s / 4294967296


def largura_texto(texto, marca, fs):
    """Largura do texto em px na fonte de título da marca (PIL, se achar o arquivo); senão estimativa de 0,56 corpo por letra."""
    try:
        from PIL import ImageFont
        import montar
        fam = marca["fontes"]["titulo"]["familia"]
        itens = montar.FAMILIAS.get(fam)
        arq = marca["fontes"]["titulo"].get("arquivo")
        src = Path(arq) if arq else (montar.FONTES / itens[0][0])
        f = ImageFont.truetype(str(src), 100)
        try:                                              # fonte variável: põe o peso da marca no eixo wght
            peso = marca["fontes"]["titulo"].get("peso", 700)
            eixos = f.get_variation_axes()
            f.set_variation_by_axes([peso if (a.get("name") or b"").lower() in (b"weight", "weight") else a.get("default", 0) for a in eixos])
        except Exception:
            pass
        return f.getlength(texto) * fs / 100
    except Exception:
        return len(texto) * fs * 0.56


def montar_marca(M):
    import montar
    return montar.normaliza_marca(M, False)


def mediana(v):
    s = sorted(v)
    return s[len(s) // 2]


class Bloco:
    def __init__(self, texto, w, h, t0, x, vx, w_ang, rest_ang, cor_i):
        self.texto, self.w, self.h, self.t0 = texto, w, h, t0
        self.x, self.y = x, -h / 2 - 30
        self.vx, self.vy = vx, 0.0
        self.ang, self.wa, self.rest = 0.0, w_ang, rest_ang
        self.tocou = False
        self.solto = False        # soprado: sem chão, sem parede
        self.fora = False
        self.m = w * h
        self.cor_i = cor_i
        self.q = []               # [[x, y, graus]] a cada quadro desde i0
        self.i0 = None


def simula(P, T, M, dur=None, verboso=False):
    """Devolve o dicionário P.simulacao. Levanta ValueError (mensagem em pt) quando o efeito não entra."""
    dur = float(dur or P["duracao"])
    fps = int((P.get("rastro") or {}).get("fps") or 30)
    rast = (P.get("rastro") or {}).get("q")
    if not rast:
        raise ValueError("pilha-de-palavras: sem rastro do rosto (rode _base/rastreio.py e ponha em P.rastro)")
    itens = P.get("textos") or []
    if not (1 <= len(itens) <= 8):
        raise ValueError("pilha-de-palavras: 1 a 8 textos (só os ditos na fala)")
    n_q = int(round(dur * fps))
    # rastro estendido até o fim da cena (segura o último quadro)
    rast = [rast[min(i, len(rast) - 1)] for i in range(n_q + 1)]
    wm, hm = mediana([q[2] for q in rast]), mediana([q[3] for q in rast])
    chao = mediana([q[1] + 0.57 * q[3] for q in rast]) + 0.45 * wm
    if chao > BAIXO:
        raise ValueError(f"pilha-de-palavras: a linha dos ombros fica em y {chao:.0f}, abaixo da faixa livre (até {BAIXO}): queixo baixo demais, o efeito não entra")
    topo_livre = ZONA[1]
    # cabeça = círculo: centro um pouco acima do meio da caixa (cabelo), raio cobre olhos, boca e topo da cabeça
    def cabeca(i):
        cx, cy, w, h = rast[i][:4]
        return cx, cy - 0.08 * h, 0.5 * math.hypot(w, h * 1.25) * 0.9
    cx0, cy0, r0 = cabeca(0)
    xs = [cabeca(i)[0] for i in range(n_q + 1)]
    rm = mediana([cabeca(i)[2] for i in range(n_q + 1)])
    larg_lado = min(min(xs) - rm - ZONA[0], ZONA[2] - (max(xs) + rm))     # o lado mais estreito
    # corpo da letra: o maior que cabe (lado livre e altura da pilha), no máximo o pedido
    n = len(itens)
    por_lado = math.ceil(n / 2)
    alt_livre = chao - topo_livre
    fs = P.get("tamanho") or 56
    while fs > 24:
        ws = [largura_texto(it["texto"], M, fs) + 2 * PAD_X * fs for it in itens]
        if max(ws) <= larg_lado * 0.96 and por_lado * ALT_K * fs <= alt_livre * 0.5:
            break
        fs -= 2
    ws = [largura_texto(it["texto"], M, fs) + 2 * PAD_X * fs for it in itens]
    if fs <= 24 and (max(ws) > larg_lado * 0.96 or por_lado * ALT_K * fs > alt_livre * 0.5):
        raise ValueError(f"pilha-de-palavras: sem espaço ao lado da cabeça (lado livre de {larg_lado:.0f} px, o maior bloco pede {max(ws):.0f}): "
                         "plano mais aberto, textos menores ou o efeito não entra")
    alt = ALT_K * fs
    az = Acaso(P.get("semente", 7))
    sopro_t = T["sopro"]
    sopro_dir = -1 if P.get("sopro_lado") == "esq" else 1
    blocos = []
    soltos = []
    pilha_lado = {-1: 0.0, 1: 0.0}
    for k, it in enumerate(itens):
        t0 = max(0.0, T[it["palavra"]] - 2 / 30)
        if t0 >= sopro_t:
            raise ValueError(f"pilha-de-palavras: '{it['texto']}' é dita depois do sopro")
        i0 = min(n_q, int(round(t0 * fps)))
        cx, cy, r = cabeca(i0)
        # lado: o de menos pilha (começa pelo lado da tela com mais parede)
        lado = -1 if pilha_lado[-1] < pilha_lado[1] or (pilha_lado[-1] == pilha_lado[1] and cx > 540) else 1
        pilha_lado[lado] += alt
        # cai raspando na cabeça: borda de dentro do bloco um pouco sobre o círculo, com deriva para fora
        x = cx + lado * (0.55 * r + 0.18 * ws[k] + 14 * az())
        x = min(max(x, ZONA[0] + ws[k] / 2), ZONA[2] - ws[k] / 2)
        vx = lado * (70 + 60 * az())
        wa = lado * (18 + 14 * az())                                  # graus/s soltos no ar (pouco: o bloco é pesado)
        rest = (az() - 0.5) * 3.2                                     # ±1,6°
        b = Bloco(it["texto"], ws[k], alt, t0, x, vx, wa, rest, k)
        b.lado, b.i0 = lado, i0
        blocos.append(b)

    def passo(t, dt, vcab, cab):
        ccx, ccy, cr = cab
        vcx, vcy = vcab
        vivos = [b for b in blocos if b.t0 <= t and not b.fora]
        for b in vivos:                                              # integra
            b.vy += (G * (0.35 if b.solto else 1.0)) * dt
            b.x += b.vx * dt
            b.y += b.vy * dt
            if b.tocou and not b.solto:                              # mola crítica até a inclinação de repouso
                b.wa += (-380.0 * (b.ang - b.rest) - 38.0 * b.wa) * dt
            elif b.solto:
                pass
            b.ang += b.wa * dt
        for _ in range(6):                                           # contatos
            for b in vivos:
                if b.solto:
                    continue
                hw, hh = b.w / 2, b.h / 2
                # chão
                if b.y + hh > chao:
                    b.y = chao - hh
                    if b.vy > 0:
                        b.vy = 0.0 if b.vy < 90 else -b.vy * REST
                    b.vx *= (1 - MU * 0.35)
                    b.tocou = True
                # paredes (zona segura)
                if b.x - hw < ZONA[0]:
                    b.x = ZONA[0] + hw
                    b.vx = max(b.vx, 0.0)
                if b.x + hw > ZONA[2]:
                    b.x = ZONA[2] - hw
                    b.vx = min(b.vx, 0.0)
                # cabeça (círculo cinemático) contra a caixa
                px = min(max(ccx, b.x - hw), b.x + hw)
                py = min(max(ccy, b.y - hh), b.y + hh)
                dx, dy = px - ccx, py - ccy
                d = math.hypot(dx, dy)
                if d < cr:
                    if d < 1e-6:                                     # centro do círculo dentro da caixa: sai pelo lado mais perto
                        nx, ny, pen = (1.0 if b.x >= ccx else -1.0), 0.0, cr
                    else:
                        nx, ny, pen = dx / d, dy / d, cr - d
                    b.x += nx * pen
                    b.y += ny * pen
                    rvx, rvy = b.vx - vcx, b.vy - vcy
                    vn = rvx * nx + rvy * ny
                    if vn < 0:
                        e = REST if -vn > 140 else 0.0
                        b.vx += -(1 + e) * vn * nx
                        b.vy += -(1 + e) * vn * ny
                        tx, ty = -ny, nx
                        vt = (b.vx - vcx) * tx + (b.vy - vcy) * ty
                        b.vx -= tx * vt * MU_CABECA
                        b.vy -= ty * vt * MU_CABECA
                        if not b.tocou:                              # o tranco: gira para fora da cabeça, com peso
                            b.wa += (1 if b.x >= ccx else -1) * min(60.0, 10 + (-vn) * 0.04)
                        b.tocou = True
                # blocos entre si
                for o in vivos:
                    if o is b or o.solto or o.cor_i < b.cor_i:
                        continue
                    ox = (b.w + o.w) / 2 - abs(b.x - o.x)
                    oy = (b.h + o.h) / 2 - abs(b.y - o.y)
                    if ox <= 0 or oy <= 0:
                        continue
                    ib, io = 1 / b.m, 1 / o.m
                    s = ib + io
                    if oy < ox:                                      # empilha: resolve na vertical
                        sg = 1.0 if b.y < o.y else -1.0              # b acima de o
                        pen = oy * 0.9
                        b.y -= sg * pen * ib / s
                        o.y += sg * pen * io / s
                        rv = (o.vy - b.vy) * sg
                        if rv < 0:
                            e = REST if -rv > 140 else 0.0
                            j = -(1 + e) * rv / s
                            b.vy -= sg * j * ib
                            o.vy += sg * j * io
                            b.vx += (o.vx - b.vx) * MU * 0.5 * io / s
                            o.vx += (b.vx - o.vx) * MU * 0.5 * ib / s
                    else:                                            # lado a lado
                        sg = 1.0 if b.x < o.x else -1.0
                        pen = ox * 0.9
                        b.x -= sg * pen * ib / s
                        o.x += sg * pen * io / s
                        rv = (o.vx - b.vx) * sg
                        if rv < 0:
                            j = -(1 + 0.0) * rv / s
                            b.vx -= sg * j * ib
                            o.vx += sg * j * io
                    b.tocou = o.tocou = True
        for b in vivos:                                              # repouso: não treme parado
            if not b.solto and b.tocou and abs(b.vx) < 5 and abs(b.vy) < 12:
                b.vx = b.vy = 0.0
            if b.x < -b.w or b.x > 1080 + b.w or b.y > 1920 + b.h:
                b.fora = True

    t = 0.0
    dt = 1.0 / SUB
    soprou = False
    alvo = 0
    nq_total = n_q + 1
    for i in range(nq_total):
        tq = i / fps
        while t < tq - 1e-9:
            # cabeça nesse instante e velocidade (diferença entre quadros)
            fi = min(n_q, t * fps)
            a = int(fi)
            b_ = min(n_q, a + 1)
            u = fi - a
            lerp = lambda p, q: p + (q - p) * u
            ca, cb = cabeca(a), cabeca(b_)
            cab = (lerp(ca[0], cb[0]), lerp(ca[1], cb[1]), lerp(ca[2], cb[2]))
            vc = ((cb[0] - ca[0]) * fps, (cb[1] - ca[1]) * fps)
            if not soprou and t >= sopro_t - 1e-9:
                soprou = True
                for bl in blocos:
                    if bl.t0 <= t and not bl.fora:
                        bl.solto = True
                        bl.vx += sopro_dir * (1500 + 500 * az())
                        bl.vy -= 260 + 120 * az()
                        bl.wa = sopro_dir * (320 + 240 * az())
            passo(t, dt, vc, cab)
            t += dt
        for bl in blocos:
            if bl.i0 is not None and i >= bl.i0 and not bl.fora:
                bl.q.append([round(bl.x, 1), round(bl.y, 1), round(bl.ang, 2)])
    # conferências
    rep = {"assentou": True, "toca_olhos_boca": 0, "fora_da_zona": 0}
    om = P.get("rosto", {}).get("olhos_boca")
    for bl in blocos:
        if not bl.q:
            continue
        i_sopro = int(round(sopro_t * fps))
        j = min(len(bl.q) - 1, max(0, i_sopro - 1 - bl.i0))
        x, y, _ = bl.q[j]
        if om and not (x + bl.w / 2 < om[0] or x - bl.w / 2 > om[2] or y + bl.h / 2 < om[1] or y - bl.h / 2 > om[3]):
            rep["toca_olhos_boca"] += 1
        if x - bl.w / 2 < ZONA[0] - 2 or x + bl.w / 2 > ZONA[2] + 2:
            rep["fora_da_zona"] += 1
        if bl.q[j][1] + bl.h / 2 < chao - 4 and not any(o is not bl and abs(o.q[min(len(o.q) - 1, j)][0] - x) < (o.w + bl.w) / 2 for o in blocos if o.q):
            rep["assentou"] = False
    sai_a_tempo = all(bl.fora or not bl.q for bl in blocos)
    rep["saiu_do_quadro"] = bool(sai_a_tempo)
    return {"fps": fps, "chao": round(chao, 1), "fs": fs, "alt": round(alt, 1), "semente": P.get("semente", 7),
            "relatorio": rep,
            "blocos": [{"texto": b.texto, "w": round(b.w, 1), "h": round(b.h, 1), "i0": b.i0, "cor": b.cor_i % 2, "q": b.q} for b in blocos]}


def assinatura(P, T, M):
    """Impressão digital da entrada da física: mudou um tempo, um texto, o rastro ou a fonte, a simulação refaz."""
    import hashlib
    ent = {"d": P.get("duracao"), "T": {k: T[k] for k in sorted(T) if isinstance(T[k], (int, float))}, "t": P.get("textos"),
           "r": (P.get("rastro") or {}).get("q"), "tam": P.get("tamanho"), "sem": P.get("semente", 7), "sl": P.get("sopro_lado"),
           "f": M["fontes"]["titulo"]}
    return hashlib.md5(json.dumps(ent, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:12]


def prepara(P, T, M):
    """Usado pelo montar.py: devolve P com `simulacao` em dia (refaz só se a assinatura mudou)."""
    ass = assinatura(P, T, M)
    if (P.get("simulacao") or {}).get("assinatura") == ass:
        return P
    P = dict(P)
    P["simulacao"] = simula(P, T, M)
    P["simulacao"]["assinatura"] = ass
    return P


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("params")
    ap.add_argument("--marca", required=True)
    ap.add_argument("--de", type=float, default=None)
    a = ap.parse_args()
    P = json.loads(Path(a.params).read_text(encoding="utf-8"))
    M = json.loads(Path(a.marca).read_text(encoding="utf-8"))
    T = dict(P.get("T", {}))
    if a.de is not None:
        T = {k: round(v - a.de, 3) for k, v in T.items()}
    P["simulacao"] = None
    P = prepara(P, T, montar_marca(M))
    json.dump(P, sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()
