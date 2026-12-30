"""Monta e renderiza o vídeo a partir do plano.

Uso:
  python montar.py <projeto> --folha            # folha de contato + TABELA DE CENAS para o usuário aprovar
  python montar.py <projeto> --aprovar          # grava o ok do usuário para este plano (depois que ele aprovou a tabela)
  python montar.py <projeto> --rascunho         # vídeo em meia resolução
  python montar.py <projeto>                    # vídeo final em <projeto>/saida/video.mp4

Lê <projeto>/plano.json (escrito pelo agente), corte.mp4, corte.json, palavras_corte.json e rosto.json.
Âncora de tempo (campos "de", "ate", "em" e "ancoras"): "palavra" (primeira depois do cursor), "palavra#2"
(segunda ocorrência), "palavra+0.3" (com deslocamento), "i:117" (índice da palavra na transcrição) ou um número
em segundos do corte; "w:68" é a palavra falada "68" (sem o w:, número vira segundos). O cursor de cada cena começa no "de" da cena anterior.
"""
import argparse
import json
import os
import re
import time
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from comum import AMBIENTE, FPS, SKILL, ZONA_SEGURA, confere_vertical, grava_json, info_video, le_json, norm, roda  # noqa: E402
from rodizio_sons import EFEITO_TIPO  # noqa: E402

PADRAO_MODO = {"lista": "janela", "passos": "janela", "tela": "cheia", "simulacoes": "cheia", "logo": "cheia", "fundo": "efeito"}
NAO_ESCONDE = {"selo", "fundo"}


class Ancoras:
    def __init__(self, palavras):
        self.p = palavras

    def resolve(self, spec, cursor=0.0):
        if spec is None:
            return None
        if isinstance(spec, (int, float)):
            return float(spec)
        s = str(spec).strip()
        desl = 0.0
        m = re.match(r"^(.*?)([+-]\d+(?:\.\d+)?)$", s)
        if m and m.group(1):
            s, desl = m.group(1), float(m.group(2))
        if s.startswith("w:"):                      # palavra literal, mesmo que pareça número ("w:68")
            s = s[2:]
        elif re.fullmatch(r"\d+(\.\d+)?", s):
            return float(s) + desl
        if s.startswith("i:"):
            i = int(s[2:])
            w = next((p for p in self.p if p["i"] == i), None)
            if not w:
                sys.exit(f"✖ âncora {spec}: índice fora do corte")
            return w["ini"] + desl
        alvo, n = s, 1
        if "#" in s:
            alvo, n = s.split("#")[0], int(s.split("#")[1])
        a = norm(alvo)
        bate = (lambda w: w == a) if len(a) <= 3 else (lambda w: w.startswith(a))   # palavra curta: só exata
        achadas = [p for p in self.p if p["ini"] >= cursor - 1e-3 and bate(norm(p["w"]))]
        if len(achadas) < n:
            sys.exit(f"✖ âncora '{spec}' não achada depois de {cursor:.2f} s")
        return achadas[n - 1]["ini"] + desl

    def fim_da_palavra(self, t):
        w = min(self.p, key=lambda p: abs(p["ini"] - t))
        return w["fim"]


FIM_RUIM = {"o", "a", "os", "as", "um", "uma", "uns", "umas", "de", "do", "da", "dos", "das", "em", "no", "na", "nos", "nas",
            "por", "pelo", "pela", "pelos", "pelas", "pra", "pro", "para", "com", "sem", "ao", "aos", "sob", "sobre", "ate",
            "nao", "r"}


def grupos_de_legenda(palavras, max_palavras=3, max_chars=14, quebra=0.6):
    """Legenda dividida pelo sentido.
    · Frase termina em pausa de mais de 0,6 s ou em pontuação (, . ? ! …).
    · Dentro da frase, o menor número de telas com até 3 palavras e 14 letras; no empate, a de menor custo:
      palavra sozinha +4; tela terminando em artigo, preposição, "não" ou "R$" +3; quebra onde a pessoa respira
      -2 × a pausa; equilíbrio +0,1 × n² por tela.
    · Tela de menos de 0,3 s junta com a vizinha; nunca duas na tela; mínimo de 0,35 s."""
    ws = []
    for p in palavras:
        w = re.sub(r"[.,;:!?…\"“”]", "", p["w"]).strip()
        if w:
            ws.append({"w": w, "ini": p["ini"], "fim": p["fim"], "fecha": bool(re.search(r"[,.;:!?…]$", p["w"].strip()))})
    frases, atual = [], []
    for k, p in enumerate(ws):
        atual.append(p)
        pausa = ws[k + 1]["ini"] - p["fim"] if k + 1 < len(ws) else 9
        if p["fecha"] or pausa > quebra:
            frases.append(atual)
            atual = []
    if atual:
        frases.append(atual)

    def custo(fr, j, i):
        tela = fr[j:i]
        c = 0.1 * len(tela) ** 2
        if len(tela) == 1 and len(fr) > 1:
            c += 4
        if norm(tela[-1]["w"]) in FIM_RUIM and i < len(fr):
            c += 3
        if i < len(fr):
            c -= 2 * max(0.0, fr[i]["ini"] - tela[-1]["fim"])
        return c

    telas = []
    for fr in frases:
        melhor = [(0, 0.0, None)] + [(9999, 0.0, None)] * len(fr)
        for i in range(1, len(fr) + 1):
            for j in range(max(0, i - max_palavras), i):
                txt = " ".join(x["w"] for x in fr[j:i])
                if i - j > 1 and len(txt) > max_chars:
                    continue
                # tela que ficaria menos de 0,3 s não é divisão válida (assim a junção depois não estoura o limite)
                fim = fr[i]["ini"] if i < len(fr) else fr[i - 1]["fim"] + 0.5
                curta = fim - fr[j]["ini"] < 0.3 and len(fr) > 1
                cand = (melhor[j][0] + 1 + (100 if curta else 0), melhor[j][1] + custo(fr, j, i), j)
                if (cand[0], cand[1]) < (melhor[i][0], melhor[i][1]):
                    melhor[i] = cand
        cortes, i = [], len(fr)
        while i > 0:
            j = melhor[i][2]
            cortes.append((j, i))
            i = j
        telas += [fr[j:i] for j, i in reversed(cortes)]

    def tempos(ts):
        out = []
        for k, g in enumerate(ts):
            prox = ts[k + 1][0]["ini"] - 0.02 if k + 1 < len(ts) else g[-1]["fim"] + 0.4
            out.append({"ini": round(g[0]["ini"] - 0.02, 3), "fim": round(min(prox, g[-1]["fim"] + 0.5), 3), "palavras": g})
        return out

    gs = tempos(telas)
    k = 0
    while k < len(gs):                                  # tela curta demais junta com a vizinha
        g = gs[k]
        if g["fim"] - g["ini"] < 0.3 and len(gs) > 1:
            if k + 1 < len(gs) and (k == 0 or gs[k + 1]["ini"] - g["fim"] <= g["ini"] - gs[k - 1]["fim"]):
                telas[k] = telas[k] + telas.pop(k + 1)
            else:
                telas[k - 1] = telas[k - 1] + telas.pop(k)
            gs = tempos(telas)
            k = 0
            continue
        k += 1
    for k, g in enumerate(gs):                         # mínimo de 0,35 s, sem encostar na próxima
        lim = gs[k + 1]["ini"] if k + 1 < len(gs) else g["ini"] + 9
        g["fim"] = round(min(lim, max(g["fim"], g["ini"] + 0.35)), 3)
        for x in g["palavras"]:
            x.pop("fecha", None)
    return gs


ALTURA_LEGENDA = {"abaixo_do_queixo": 300, "min": 1100, "max": 1400, "sem_rosto": 1290, "histerese": 40,
                  "alternativas": (1420, 1120)}


def alturas_da_legenda(grupos, rostos, zoom_em, tamanho, cenas, numeros=None):
    """Altura de cada tela da legenda: queixo do trecho + 300 px, presa entre 1100 e 1400 (1290 sem rosto). Se a nova
    altura difere menos de 40 px da anterior, repete a anterior. Se bater no rosto (com o zoom do instante) ou numa peça
    que fica com a legenda, tenta 1420 e depois 1120; sem saída, fica onde não cobre olhos nem boca."""
    A = {**ALTURA_LEGENDA, **(numeros or {})}
    fixas = [(c, b) for c in cenas if c.get("esconde_legenda") is False or c["tipo"] in NAO_ESCONDE
             for b in blocos_da_cena(c) if c.get("ate") is not None]
    anterior = None
    for g in grupos:
        r = rosto_do_instante(rostos, g["ini"]) if rostos else None
        larg_txt = len(" ".join(x["w"] for x in g["palavras"])) * 0.7 * tamanho
        zona_larg = ZONA_SEGURA[2] - ZONA_SEGURA[0]
        linhas = 1 if larg_txt <= zona_larg else 2         # tela longa quebra em duas linhas dentro da zona
        alt = tamanho * 1.1 * linhas
        larg = min(zona_larg, larg_txt)
        x0, x1 = 540 - larg / 2, 540 + larg / 2
        teto = ZONA_SEGURA[3] - alt                         # a última linha nunca passa da zona segura
        if r:
            zz = zona_com_zoom(r, sorted({zoom_em(g["ini"]), zoom_em((g["ini"] + g["fim"]) / 2)}))
            base = min(A["max"], max(A["min"], zz["cabeca"][3] + A["abaixo_do_queixo"]))
        else:
            zz, base = None, A["sem_rosto"]
        ordem = ([anterior] if anterior is not None and abs(base - anterior) < A["histerese"] else []) + [base, *A["alternativas"]]
        ordem = [min(y, teto) for y in ordem]

        def bate(y, caixa):
            return y < caixa[3] and y + alt > caixa[1] and x0 < caixa[2] and x1 > caixa[0]

        def livre(y):
            if zz and bate(y, zz["zona"]):
                return False
            for c, (nome, bx0, bx1, h, ypad, _) in fixas:
                yc = c.get("y", ypad)
                if c["de"] < g["fim"] and c["ate"] > g["ini"] and bate(y, [bx0, yc, bx1, yc + h]):
                    return False
            return True
        y = next((y for y in ordem if livre(y)), None)
        if y is None:
            y = next((y for y in ordem if not (zz and bate(y, zz["olhos_boca"]))), min(base, teto))
        g["y"] = round(y)
        anterior = g["y"]
    return grupos


def palavras_das_ancoras(proj, pc, corte):
    """Começo das palavras medido na onda (cortar.py); se o palavras_corte.json não casar com a transcrição atual
    (80% das palavras em texto e hora do Whisper), é de outro corte e as âncoras voltam para o tempo do Whisper."""
    from palavras_onda import CASAR_MIN, casa_com_transcricao
    if not pc or "ini_whisper_orig" not in pc[0]:
        return pc                                   # corte feito antes da palavra na onda
    por_indice = {}
    for chave, f in corte.get("fontes", {"principal": {"indice_inicial": 0}}).items():
        arq = proj / ("transcricao.json" if chave == "principal" else f"transcricao-{chave}.json")
        if arq.exists():
            for k, p in enumerate(le_json(arq)["palavras"]):
                por_indice[f["indice_inicial"] + k] = p
    fracao = casa_com_transcricao(pc, por_indice)
    if fracao >= CASAR_MIN:
        movidas = sum(1 for p in pc if p.get("ini_whisper") is not None and abs(p["ini"] - p["ini_whisper"]) >= 0.05)
        print(f"· âncoras na onda: {movidas} de {len(pc)} palavras fora do tempo do Whisper ({fracao * 100:.0f}% casam)")
        return pc
    print(f"⚠ palavras_corte.json casa só {fracao * 100:.0f}% com a transcrição atual (é de outro corte): âncoras no "
          f"tempo do Whisper. Rode o cortar.py de novo para medir na onda.")
    return [{**p, "ini": p["ini_whisper"]} if p.get("ini_whisper") is not None else p for p in pc]


def textos_da_cena(c):
    """Palavras que a peça escreve na tela (para a legenda não repetir)."""
    out = []
    for k in ("texto", "rotulo", "nome", "troca", "titulo", "objecao", "virada", "pedido"):
        if isinstance(c.get(k), str):
            out.append(c[k])
    for lista in ("palavras", "itens"):
        for it in c.get(lista) or []:
            if isinstance(it, dict) and isinstance(it.get("texto"), str):
                out.append(it["texto"])
    return {norm(w) for t in out for w in re.sub(r"[\[\]]", "", t).split() if len(norm(w)) > 2}


def legenda_sem_repetir(grupos, cenas, esconder):
    """Onda 6 · T22: palavra da legenda sai (1) quando a peça na tela já escreve a mesma palavra (furo X3 deles) e
    (2) quando começa a menos de 0,3 s de uma troca (entrada ou saída de peça que esconde a legenda)."""
    bordas = [x for a, b in esconder for x in (a, b)]
    tirou = 0
    for g in grupos:
        for w in g["palavras"]:
            ativas = [c for c in cenas if c.get("ate") is not None and c["de"] <= w["ini"] < c["ate"]]
            repete = any(norm(w["w"]) in textos_da_cena(c) for c in ativas)
            perto = any(abs(w["ini"] - b) < 0.3 for b in bordas)
            if repete or perto:
                w["oculta"] = True
                tirou += 1
    return tirou


def avisos_de_ritmo(cenas, dur):
    """Onda 6 · T20: ritmo como regra de plano, avisado antes do render.
    peça nova a cada 4–6 s; tela que tira a pessoa (pela ÁREA: tela cheia, ou janela, onde ela fica com ~10% do quadro)
    no máximo uma a cada 15 s (trechos seguidos contam como um); lettering 2–3 por minuto; 1 transição por vídeo."""
    cat = {p["id"]: p for p in le_json(SKILL / "cenas" / "catalogo-pecas.json")["pecas"]}
    avisos = []
    pecas = sorted((c for c in cenas if c.get("ate") is not None and c["tipo"] not in ("grade", "fundo")), key=lambda c: c["de"])
    inicios = [0.0] + [c["de"] for c in pecas] + [dur]
    for a, b in zip(inicios, inicios[1:]):
        if b - a > 6.0:
            avisos.append(f"ritmo: {a:.1f} a {b:.1f} s ({b - a:.1f} s) sem peça nova (o bom é uma a cada 4–6 s)")
    telas = []
    for c in sorted((c for c in pecas if c.get("modo") in ("cheia", "janela")), key=lambda c: c["de"]):
        if telas and c["de"] - telas[-1][1] < 0.3:
            telas[-1][1] = max(telas[-1][1], c["ate"])
        else:
            telas.append([c["de"], c["ate"]])
    for (a0, a1), (b0, b1) in zip(telas, telas[1:]):
        if b0 - a0 < 15.0:
            avisos.append(f"ritmo: duas telas que tiram a pessoa em {a0:.1f} s e {b0:.1f} s (no máximo uma a cada 15–20 s)")
    letras = [c for c in pecas if cat.get(c["tipo"], {}).get("lettering")]
    if dur > 0 and len(letras) > max(1, round(3 * dur / 60)):
        avisos.append(f"ritmo: {len(letras)} letterings em {dur:.0f} s (o bom é 2–3 por minuto)")
    trans = [c for c in pecas if cat.get(c["tipo"], {}).get("familia") == "transicao"]
    if len(trans) > 1:
        avisos.append(f"ritmo: {len(trans)} transições (o bom é 1 por vídeo)")
    return avisos


def rosto_do_instante(rostos, t):
    """Rosto do pedaço do corte em que o instante t (segundos do corte) cai; None se não houver rosto ali."""
    for r in rostos:
        if r["de"] - 1e-3 <= t < r["ate"]:
            return r if r.get("caixa") else None
    return None


# Peças que ficam por cima da pessoa (modo "rosto"): o bloco que o montar posiciona pela altura ("y"), a altura que ele
# ocupa e as partes fixas que só são conferidas. Altura estimada pela largura média da Montserrat 900 em caixa alta.
def _linhas(txt, tamanho, largura):
    palavras = re.sub(r"[\[\]]", "", str(txt or "")).split()
    if not palavras:
        return 0
    n, atual = 1, 0.0
    for w in palavras:
        lw = len(w) * 0.70 * tamanho
        if atual and atual + 0.30 * tamanho + lw > largura:
            n, atual = n + 1, lw
        else:
            atual += (0.30 * tamanho if atual else 0) + lw
    return n


def blocos_da_cena(c):
    """[(nome, x0, x1, altura, y_padrao, ajustavel)] do que a cena desenha sobre a pessoa."""
    larg = ZONA_SEGURA[2] - ZONA_SEGURA[0]
    z0, z2 = ZONA_SEGURA[0], ZONA_SEGURA[2]
    tp = c["tipo"]
    if tp == "destaque":
        t = c.get("tamanho", 92)
        return [("texto", z0, z2, _linhas(c.get("texto"), t, larg) * t * 1.02 + (28 if c.get("sublinha", True) else 0), 1180, True)]
    if tp == "numero":
        t = c.get("tamanho", 150)
        return [("número", z0, z2, t * 1.05 + _linhas(c.get("rotulo"), 52, larg) * 52 * 1.02, 1150, True)]
    if tp == "selo":
        return [("selo", 380, 700, 96, 520, True)]
    if tp == "cta":
        return [("botão", 190, 890, 220, 1380, True)]
    if tp == "gancho":
        return [("bolha", 250, 830, 118, 250, False), ("rótulo", 140, 940, 40, 390, False),
                ("título", z0, z2, _linhas(c.get("texto"), 96, larg) * 96 * 1.02, 1180, True)]
    if tp == "objecao":
        return [("objeção", 160, 920, _linhas(c.get("objecao"), 50, 700) * 56 + 68, 300, False),
                ("virada", z0, z2, _linhas(c.get("virada"), 92, larg) * 92 * 1.02, 1180, True)]
    return []


def zona_com_zoom(r, zooms):
    """Caixas do rosto na tela com a câmera (zoom em volta do rosto, como no video.js), unidas para os zooms dados."""
    x, y, w, h = r["caixa"]
    fx, fy = 1080 / 2, y + h * 0.45                 # zoom central na horizontal, como no video.js e no render nativo
    def tela(caixa, z):
        tx = min(0, max(1080 - 1080 * z, fx * (1 - z)))
        ty = min(0, max(1920 - 1920 * z, fy * (1 - z)))
        return [caixa[0] * z + tx, caixa[1] * z + ty, caixa[2] * z + tx, caixa[3] * z + ty]
    out = {}
    for nome, caixa in (("zona", r["zona"]), ("olhos_boca", r["olhos_boca"]),
                        ("cabeca", [r["zona"][0], r["topo_cabeca"], r["zona"][2], r["queixo"]])):
        cs = [tela(caixa, z) for z in zooms]
        out[nome] = [min(c[0] for c in cs), min(c[1] for c in cs), max(c[2] for c in cs), max(c[3] for c in cs)]
    return out


def posiciona(c, rostos, zooms, num):
    """Peça pequena: 40 px acima da cabeça; sem espaço, 40 px abaixo do queixo; não cabendo, aviso, e a peça vai
    para onde não cobre olhos nem boca (testa ou queixo). "y" escrito no plano é respeitado e só conferido."""
    avisos = []
    if c.get("modo", "rosto") != "rosto":
        return avisos
    r = rosto_do_instante(rostos, c["de"])
    if not r:
        return avisos
    zz = zona_com_zoom(r, zooms)
    zona, ob, cab = zz["zona"], zz["olhos_boca"], zz["cabeca"]
    topo_min, base_max = ZONA_SEGURA[1] + 20, ZONA_SEGURA[3]
    toca = lambda y0, y1, x0, x1, cx: y0 < cx[3] and y1 > cx[1] and x0 < cx[2] and x1 > cx[0]
    rotulo = f"cena {num} ({c['tipo']} em {c['de']:.2f} s)"
    for nome, x0, x1, alt, y_pad, ajusta in blocos_da_cena(c):
        if not ajusta:
            if toca(y_pad, y_pad + alt, x0, x1, ob):
                avisos.append(f"{rotulo}: {nome} fixo cobre olhos ou boca; use modo janela nesse trecho")
            continue
        if "y" in c:
            y = c["y"]
            if toca(y, y + alt, x0, x1, ob):
                avisos.append(f"{rotulo}: o y {y} escrito no plano põe o {nome} sobre olhos ou boca")
            continue
        acima = cab[1] - 40 - alt
        abaixo = max(cab[3], zona[3]) + 40
        if acima >= topo_min and not toca(acima, acima + alt, x0, x1, zona):
            c["y"] = round(acima)
            continue
        if abaixo + alt <= base_max:
            c["y"] = round(abaixo)
            continue
        testa, queixo = ob[1] - 20 - alt, ob[3] + 20
        opcoes = [y for y in (testa, queixo) if y >= topo_min and y + alt <= base_max]
        if opcoes:
            c["y"] = round(opcoes[0])
            onde = "na testa" if opcoes[0] == testa else "no queixo"
            avisos.append(f"{rotulo}: o {nome} não cabe acima da cabeça nem abaixo do queixo sem encostar no rosto; "
                          f"ficou {onde}, fora de olhos e boca. Melhor: use janela/palco ou uma peça menor")
        else:
            avisos.append(f"{rotulo}: o {nome} ({alt:.0f} px) não cabe sem cobrir olhos ou boca. Use janela/palco "
                          f"(modo janela) ou uma peça menor")
    return avisos


def midia_do_banco(c, rd):
    """Troca, na cena, nomes do banco por arquivos na pasta do render: "icone"/"troca_icone" (catálogo 3d, nome do arquivo
    sem extensão) viram caminho do PNG; "objeto" (catálogo objetos) vira uma sequência de quadros PNG com transparência
    ({"pasta", "n", "fps"}), porque o render anda quadro a quadro e não toca vídeo; "efeito" (catálogo
    efeitos) vira a sequência da janela ativa + mistura, quadro do corte e som casado."""
    from comum import catalogo
    from pecas_trocadas import COMO_TRAZER, nome_atual
    idx = {}

    def item(nome, cat):
        if cat not in idx:
            idx[cat] = {}
            for i in catalogo(cat):                   # Banco-Premium (instalação antiga) vem primeiro: no nome repetido, fica o dele
                idx[cat].setdefault(Path(i["arquivo"]).stem, i)
        return idx[cat].get(nome_atual(nome, idx[cat]))    # peça que saiu do banco: vale a que entrou no lugar

    def achar(nome, cat):
        i = item(nome, cat)
        if not i:
            sys.exit(f"✖ \"{nome}\" não está no catálogo {cat} do banco. {COMO_TRAZER}")
        return Path(i["caminho"])

    def efeito(nome, c):
        """Efeito do banco (catalogo/efeitos.json): quadros PNG só da janela com conteúdo, mais o que a peça
        precisa para encaixar: "mistura" (tela, sobreposição...), "corte_s" (quadro que vai em cima do corte ou da
        palavra, contado do início da janela) e o som casado."""
        e = item(nome, "efeitos")
        if not e:
            sys.exit(f"✖ \"{nome}\" não está no catálogo de efeitos do banco de mídia (catalogo/efeitos.json). {COMO_TRAZER}")
        src = Path(e["caminho"])
        at = e.get("ativo") or {"de_s": 0, "ate_s": e.get("duracao_s") or 0}
        de, ate = at["de_s"], at["ate_s"] or e.get("duracao_s") or 0
        pasta = rd / "midia" / "efeito" / src.stem
        if not (pasta / "f0001.png").exists():
            pasta.mkdir(parents=True, exist_ok=True)
            dec = ["-c:v", "libvpx-vp9"] if src.suffix == ".webm" else []
            roda(["ffmpeg", "-v", "error", *dec, "-ss", f"{de:.3f}", "-to", f"{ate:.3f}", "-i", str(src), "-vf", "fps=30",
                  str(pasta / "f%04d.png")])
        if e["tipo"] == "transicao" and "sobre_o_rosto" not in c:
            c["sobre_o_rosto"] = True                 # transição de tela cheia, curta, no corte (uma por vídeo)
        return {"pasta": f"midia/efeito/{src.stem}", "n": len(list(pasta.glob("f*.png"))), "fps": 30, "tipo": e["tipo"],
                "mistura": e.get("mistura", "normal"), "corte_s": max(0.0, (e.get("corte_s") or (ate - de) / 2) - de),
                "som": Path(e["som_casado"]).stem if e.get("som_casado") else None,
                "som_tipo": EFEITO_TIPO.get(e.get("grupo"))}       # sem som casado: um do mesmo mundo

    def anda(x):
        if isinstance(x, dict):
            for k, v in list(x.items()):
                if k in ("icone", "troca_icone") and isinstance(v, str) and not v.startswith("midia/"):
                    src = achar(v, "3d")
                    dst = rd / "midia" / "3d" / src.name
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    if not dst.exists():
                        shutil.copy(src, dst)
                    x[k] = f"midia/3d/{src.name}"
                elif k == "efeito" and isinstance(v, str):
                    x[k] = efeito(v, x)
                elif k == "objeto" and isinstance(v, str) and not item(v, "objetos") and item(v, "efeitos"):
                    x[k] = efeito(v, x)                    # efeito premium pedido como objeto
                elif k == "objeto" and isinstance(v, str):
                    src = achar(v, "objetos")
                    pasta = rd / "midia" / "obj" / src.stem
                    if not (pasta / "f0001.png").exists():
                        pasta.mkdir(parents=True, exist_ok=True)
                        roda(["ffmpeg", "-v", "error", "-c:v", "libvpx-vp9", "-i", str(src), "-vf", "fps=30", str(pasta / "f%04d.png")])
                    x[k] = {"pasta": f"midia/obj/{src.stem}", "n": len(list(pasta.glob("f*.png"))), "fps": 30}
                elif k not in ("ancoras", "t", "sons"):        # âncoras e sons usam os mesmos nomes de chave
                    anda(v)
        elif isinstance(x, list):
            for v in x:
                anda(v)
    anda(c)


def prepara(proj, plano, rascunho=False, nativo=False):
    corte = le_json(proj / "corte.json")
    pc = palavras_das_ancoras(proj, le_json(proj / "palavras_corte.json"), corte)
    animado = plano.get("formato") == "animado"
    rj = {} if animado else le_json(proj / "rosto.json")
    rosto = rj.get("caixa")
    rostos = rj.get("trechos", [])                  # um rosto por pedaço do corte (rosto.py novo)
    estilo = le_json(SKILL / "cenas" / "estilo-padrao.json")
    marca = {**estilo["marca"], **plano.get("marca", {})}
    anc = Ancoras(pc)
    rd = proj / "render"
    (rd / "midia").mkdir(parents=True, exist_ok=True)

    # quadros do corte (uma vez só), fora do cofre: milhares de JPG não devem ser indexados pelo Obsidian
    import hashlib
    chave = hashlib.sha1(str(proj).encode()).hexdigest()[:10]
    qd = AMBIENTE / "cache" / f"{proj.name}-{chave}" / "quadros"
    if (rd / "quadros").exists():
        shutil.rmtree(rd / "quadros")
    total = int(round(corte["dur_corte"] * FPS))
    if animado:
        total = 0
    else:
        confere_vertical(proj / "corte.mp4")
    if not animado and not nativo and (not qd.exists() or len(list(qd.glob("q*.jpg"))) < total - 2):
        shutil.rmtree(qd, ignore_errors=True)
        qd.mkdir(parents=True, exist_ok=True)
        roda(["ffmpeg", "-v", "error", "-i", str(proj / "corte.mp4"), "-vf", f"fps={FPS},scale=1080:1920:flags=lanczos",
              "-q:v", "3", str(qd / "q%05d.jpg")])
    n_quadros = len(list(qd.glob("q*.jpg"))) if qd.exists() else 0

    # arquivos do motor e fontes
    shutil.copy(SKILL / "motor" / "motion.js", rd / "motion.js")
    shutil.copy(SKILL / "cenas" / "video.js", rd / "video.js")
    shutil.copy(SKILL / "cenas" / "animado.js", rd / "animado.js")
    extras = plano.get("extras", [])                 # peças extras (cenas/<arquivo>.js), antes do video.js
    for e in extras:
        shutil.copy(SKILL / "cenas" / e, rd / e)
    if not (rd / "fontes").exists():
        shutil.copytree(AMBIENTE / "fontes", rd / "fontes")

    def midia(src):
        from pecas_trocadas import arquivo_atual
        p = Path(src).expanduser()
        if not p.is_absolute():
            p = proj / p
        p = Path(arquivo_atual(p))
        destino = rd / "midia" / p.name
        if not destino.exists():
            shutil.copy(p, destino)
        return "midia/" + p.name

    # cenas
    cenas, esconder, aproxima = [], [], list(plano.get("aproxima", []))
    cursor = 0.0
    for c in plano["cenas"]:
        c = json.loads(json.dumps(c))
        midia_do_banco(c, rd)
        de = (pc[-1]["fim"] + c.get("depois", 0.3)) if c["de"] == "fim" else anc.resolve(c["de"], cursor)
        cursor = de
        ate = anc.resolve(c["ate"], de) if "ate" in c else None
        t = {k: anc.resolve(v, de) for k, v in c.get("ancoras", {}).items()}
        for k, it in enumerate(c.get("itens", [])):
            t[f"item{k}"] = anc.resolve(it["em"], de)
        if c.get("fecho"):
            t["fecho"] = anc.resolve(c["fecho"]["em"], de)
        for im in c.get("imagens", []):
            im["src"] = midia(im["src"])
            im["t"] = {"de": anc.resolve(im.get("de", de), de), "ate": anc.resolve(im["ate"], de) if "ate" in im else None}
            for r in im.get("rolagem", []):
                r["t"] = anc.resolve(r["em"], de)
            for d in im.get("destaques", []):
                d["t"] = anc.resolve(d["em"], de)
                if "ate" in d:
                    d["t_fim"] = anc.resolve(d["ate"], de)
            if im.get("toque"):
                im["toque"]["t"] = anc.resolve(im["toque"]["em"], de)
        if c["tipo"] == "logo":
            c["imagem"] = midia(c["imagem"])
            ate = de + c.get("dura", 1.7)
        if ate is None and c["tipo"] != "quadro":
            sys.exit(f"✖ cena {c['tipo']} sem 'ate'")
        for im in c.get("imagens", []):
            im["t"]["ate"] = im["t"]["ate"] or ate
        if c["tipo"] == "quadro" and c.get("ilustra", {}).get("src"):
            c["ilustra"]["src"] = midia(c["ilustra"]["src"])
        c.update({"de": round(de, 3), "ate": round(ate, 3) if ate is not None else None, "t": t, "modo": c.get("modo", PADRAO_MODO.get(c["tipo"], "rosto"))})
        if c["ate"] is None:                      # quadro do formato animado: resolvido no fim (corte seco)
            cenas.append(c)
            continue
        lettering = c["tipo"] in ("destaque", "palavra_gigante")
        discreta = plano.get("legenda", {}).get("estilo") == "discreto"
        if c.get("esconde_legenda", c["tipo"] not in NAO_ESCONDE) and not (discreta and lettering):
            esconder.append([c["de"] - 0.1, c["ate"]])          # some 0,1 s antes da peça que a esconde
        if c.get("aproxima"):
            a = c["aproxima"]
            aproxima.append({"t": anc.resolve(a.get("em", c["de"]), de), "nivel": a.get("nivel", 1.2), "dura": a.get("dura", 1.0)})
        cenas.append(c)
    # corte seco: quadro sem "ate" vai até o começo do próximo (o último, até o fim da fala + folga)
    for k, c in enumerate(cenas):
        if c["ate"] is None:
            prox = next((x["de"] for x in cenas[k + 1:]), None)
            c["ate"] = round(prox if prox is not None else pc[-1]["fim"] + plano.get("folga_final", 0.8), 3)
    for a in aproxima:
        if isinstance(a.get("t"), str) or "em" in a:
            a["t"] = anc.resolve(a.get("em", a.get("t")), 0)

    # câmera viva (camera.py): blocos por frase com zoom 1,0/1,12 e aproximação na palavra de ênfase
    emendas = [] if animado else [m["corte_ini"] for m in corte["trechos"][1:]]
    alterna = plano.get("zoom_alternado", estilo["zoom_alternado"])
    avisos, blocos, maior_parado = [], [], None
    for c in cenas:                                   # modo de cada cena já resolvido (rosto, janela, cheia)
        c.setdefault("modo", "rosto")
    if not animado and plano.get("camera_viva", True):
        from camera import planeja
        from comum import arquivo_do_corte
        blocos, auto, av_cam, maior_parado = planeja(pc, emendas, corte["dur_corte"], cenas, arquivo_do_corte(proj),
                                                     manuais=aproxima)
        aproxima = aproxima + auto
        avisos += av_cam

    def zoom_base(t):
        if blocos:
            return next((b["zoom"] for b in blocos if b["de"] <= t < b["ate"]), blocos[-1]["zoom"])
        return alterna if sum(1 for e in emendas if e <= t) % 2 else 1.0

    def zoom_em(t):
        z = zoom_base(t)
        for a in aproxima:
            if a["t"] <= t < a["t"] + a.get("dura", 1.0) + a.get("volta", 0.35):
                z = max(z, a["nivel"]) if a.get("absoluto") else z * a.get("nivel", 1.2)
        return z

    # cada cena recebe o rosto do trecho em que entra, e a peça sobre a pessoa é posta fora dele
    for num, c in enumerate(cenas, 1):
        r = rosto_do_instante(rostos, c["de"]) if rostos else None
        c["rosto"] = {k: r[k] for k in ("caixa", "zona", "topo_cabeca", "queixo", "olhos_boca")} if r else None
        if not rostos or c["ate"] is None:
            continue
        pontos = [c["de"] + (c["ate"] - c["de"]) * k / 10 for k in range(11)]
        zooms = sorted({round(zoom_em(t), 3) for t in pontos})
        avisos += posiciona(c, rostos, zooms, num)

    dur = max([corte["dur_corte"]] + [c["ate"] for c in cenas])
    dur = round(round(dur * FPS) / FPS, 4)          # quadro inteiro: imagem e som do mesmo tamanho
    if not animado:
        avisos += avisos_de_ritmo(cenas, dur)
    # troca de fundo: a pessoa recortada (recorte.py) nos quadros das cenas "fundo"
    recorte = None
    faixas = [[max(0, int(c["de"] * FPS) - 1), min(n_quadros - 1, int(c["ate"] * FPS) + 1)] for c in cenas if c["tipo"] == "fundo"]
    if faixas and not animado and not nativo:
        from recorte import recorta
        pasta_rec = qd.parent / "recorte"
        if pasta_rec.exists():
            shutil.rmtree(pasta_rec)                 # o recorte depende do rosto e das faixas: refaz
        t_rec = time.time()
        n_rec = recorta(proj / "corte.mp4", faixas, pasta_rec, rostos)
        print(f"· recorte_s={time.time() - t_rec:.1f}")           # o lote (lote_criativos.py) lê este tempo do log
        recorte = {"pasta": pasta_rec.as_uri(), "faixas": faixas}
        print(f"· fundo trocado: {n_rec} quadro(s) com a pessoa recortada")
    leg = estilo["legenda"]
    rosto_base = rosto[1] + rosto[3] if rosto else 0
    leg_y = int(min(ZONA_SEGURA[3] - leg["tamanho"] * 1.2, max(rosto_base + leg["abaixo_do_rosto"], 1200))) if rosto else 0
    grupos = [] if animado else grupos_de_legenda(pc, leg["max_palavras"], leg["max_caracteres"], leg.get("quebra", 0.6))
    if grupos and rostos:
        alturas_da_legenda(grupos, rostos, zoom_em, leg["tamanho"], cenas, leg.get("altura"))
    if grupos:
        legenda_sem_repetir(grupos, cenas, esconder)
    janela = plano.get("janela", estilo["janela"])
    dados = {"formato": plano.get("formato", "falado"), "blur": plano.get("blur", True), "dur": dur, "fps": FPS, "zona": list(ZONA_SEGURA), "rosto": rosto, "rostos": rostos, "janela": janela, "marca": marca,
             "quadros": {"pasta": qd.as_uri(), "n": n_quadros}, "recorte": recorte,
             "legenda": {"y": leg_y, "tamanho": leg["tamanho"], "grupos": grupos, "palavras": pc,
                         "estilo": plano.get("legenda", {}).get("estilo", "forte")},
             "esconder": esconder, "cenas": cenas,
             "camera": {"emendas": emendas, "alterna": alterna, "blocos": blocos, "aproxima": aproxima,
                        "maior_parado": maior_parado}, "avisos": avisos}
    grava_json(proj / "plano_resolvido.json", dados)
    html = f"""<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="fontes/fonts.css">
<style>html,body{{margin:0;background:#000;overflow:hidden}}</style>
<script src="motion.js"></script></head>
<body><div id="stage"></div>
<script>window.PLANO = {json.dumps(dados, ensure_ascii=False)};</script>
<script src="animado.js"></script>
{"".join(f'<script src="{e}"></script>' for e in extras)}
<script src="video.js"></script></body></html>"""
    (rd / "video.html").write_text(html, encoding="utf-8")
    return rd / "video.html", dados


def assinatura(dados):
    """Muda sempre que muda uma cena, um texto ou um tempo: o ok vale só para o plano que o usuário viu."""
    import hashlib
    return hashlib.sha1(json.dumps(dados["cenas"], sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


def tabela(dados, plano):
    def texto(c):
        if c.get("texto"): return c["texto"]
        if c.get("titulo"): return c["titulo"]
        if c.get("virada"): return f"{c.get('objecao', '')} → {c['virada']}"
        if c.get("itens"): return " · ".join(i["texto"] for i in c["itens"])
        if c.get("imagens"): return "tela: " + ", ".join(Path(i["src"]).name for i in c["imagens"])
        return ""
    ancora = {i: c.get("de") for i, c in enumerate(plano["cenas"])}
    linhas = ["| # | Segundo | Âncora | Cena | Texto na tela |", "|---|---|---|---|---|"]
    for i, c in enumerate(dados["cenas"]):
        linhas.append(f"| {i + 1} | {c['de']:.1f} a {c['ate']:.1f} s | {ancora.get(i, '')} | {c['tipo']} | {texto(c).replace('|', '/')} |")
    return "\n".join(linhas)


def render(html, proj, modo, dados, plano):
    node = ["node", str(SKILL / "motor" / "render.mjs"), str(html), "--size", "1080x1920", "--fps", str(FPS), "--sub", "1"]
    if modo == "folha":
        tempos = sorted({round(c["de"] + min(1.0, (c["ate"] - c["de"]) / 2), 2) for c in dados["cenas"]} |
                        {round(x, 2) for x in [0.5, dados["dur"] * 0.33, dados["dur"] * 0.66]})
        node += ["--stills", ",".join(map(str, tempos)), "--outdir", str(proj / "saida"), "--cols", "6"]
    else:
        saida = proj / "saida" / ("rascunho.mp4" if modo == "rascunho" else "video.mp4")
        saida.parent.mkdir(exist_ok=True)
        from comum import arquivo_do_corte
        audio = arquivo_do_corte(proj)
        # cues: cada movimento registrado pelas cenas (M.cue), exportado pelo render.mjs --cues
        (proj / "saida").mkdir(exist_ok=True)
        rc = subprocess.run(["node", str(SKILL / "motor" / "render.mjs"), str(html), "--size", "1080x1920",
                             "--cues", str(proj / "saida" / "cues.json")], cwd=AMBIENTE, capture_output=True, text=True)
        if rc.returncode != 0:
            sys.exit("✖ não exportei os cues:\n" + rc.stderr[-800:])
        if plano.get("som"):
            from som import mixar
            audio = mixar(proj, dados, plano["som"])
        node += ["--audio", str(audio), "--out", str(saida), "--lufs", "-14"]
        if modo == "rascunho":
            node += ["--draft"]
    if os.environ.get("ESTUDIO_WORKERS", "").isdigit() and int(os.environ["ESTUDIO_WORKERS"]) > 0:
        node += ["--workers", os.environ["ESTUDIO_WORKERS"]]       # lote: divide os núcleos entre os vídeos
    r = subprocess.run(node, cwd=AMBIENTE)
    if r.returncode != 0:
        sys.exit("✖ render falhou")
    if modo != "folha" and plano.get("cor"):
        cor_e_textura(saida, plano["cor"], proj)
    if modo != "folha":
        import hdr
        hdr.marca_bt709(saida)                       # o hyperframes exporta com color_primaries=unknown


def cor_e_textura(video, cor, proj):
    """Cor do vídeo inteiro depois do render (antes do portão): LUT do banco e textura (grão/poeira).
    Plano: "cor": {"lut": "areia-quente-suave", "forca": 1.0, "textura": "grao-fino", "textura_forca": 0.35}
    (tudo opcional). LUT do grupo "log" só com "log": true (estraga vídeo de celular). O som é copiado sem mexer."""
    from comum import catalogo
    from pecas_trocadas import COMO_TRAZER, nome_atual
    luts = {Path(i["arquivo"]).stem: i for i in catalogo("luts")}
    efs = {Path(i["arquivo"]).stem: i for i in catalogo("efeitos") if i["tipo"] == "textura"}
    md = proj / "render" / "midia"
    md.mkdir(parents=True, exist_ok=True)
    ins, fc, ult = ["-i", str(video)], ["[0:v]format=gbrp[v0]"], "v0"
    if cor.get("lut"):
        lt = luts.get(nome_atual(cor["lut"], luts))
        if not lt:
            sys.exit(f"✖ LUT \"{cor['lut']}\" não está no catalogo/luts.json do banco de mídia. {COMO_TRAZER}")
        if lt.get("nao_usar_em_celular") and not cor.get("log"):
            sys.exit(f"✖ a LUT \"{cor['lut']}\" é conversão de log de câmera; em vídeo de celular estraga a cor (\"log\": true força)")
        shutil.copy(lt["caminho"], md / "lut.cube")         # caminho sem espaço nem dois-pontos para o filtro
        f = float(cor.get("forca", 1.0))
        if f >= 0.999:
            fc.append(f"[{ult}]lut3d=file=lut.cube:interp=tetrahedral[v1]")
        else:
            fc.append(f"[{ult}]split[a][b];[b]lut3d=file=lut.cube:interp=tetrahedral[l];[a][l]blend=all_mode=normal:all_opacity={1 - f:.3f}[v1]")   # a opacidade é a da 1ª entrada, o original
        ult = "v1"
    if cor.get("textura"):
        tx = efs.get(nome_atual(cor["textura"], efs))
        if not tx and not efs:        # banco de versão anterior, sem nenhuma textura: o vídeo sai sem ela
            print(f"aviso: este banco de mídia não traz texturas; o vídeo sai sem a textura \"{cor['textura']}\". {COMO_TRAZER}")
            cor = {k: v for k, v in cor.items() if k != "textura"}
    if cor.get("textura"):
        tx = efs.get(nome_atual(cor["textura"], efs))
        if not tx:
            sys.exit(f"✖ textura \"{cor['textura']}\" não está no catalogo/efeitos.json (tipo textura). {COMO_TRAZER}")
        ins += ["-stream_loop", "-1", "-i", tx["caminho"]]
        modo = {"overlay": "overlay", "screen": "screen"}.get(tx.get("mistura"), "overlay")
        fc.append(f"[1:v]scale=1080:1920,fps=30,format=gbrp[g];[{ult}][g]blend=all_mode={modo}:all_opacity={float(cor.get('textura_forca', 0.35)):.3f}:shortest=1[v2]")
        ult = "v2"
    fc.append(f"[{ult}]format=yuv420p[out]")
    tmp = video.with_name(video.stem + "-cor.mp4")
    roda(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[out]", "-map", "0:a?", "-c:a", "copy",
          "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-colorspace", "bt709", "-color_primaries", "bt709",
          "-color_trc", "bt709", "-movflags", "+faststart", str(tmp)], cwd=md)
    tmp.replace(video)
    print(f"✓ cor: {cor.get('lut') or 'sem LUT'}" + (f" · textura {cor['textura']}" if cor.get("textura") else ""))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("projeto")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--folha", action="store_true")
    g.add_argument("--rascunho", action="store_true")
    g.add_argument("--so-preparar", action="store_true")
    g.add_argument("--aprovar", action="store_true", help="registra que o usuário aprovou a tabela de cenas deste plano")
    ap.add_argument("--motor", choices=["hyperframes", "nativo", "auto"], default="hyperframes",
                    help="render: hyperframes (vitrine, navegador quadro a quadro), nativo (ffmpeg, o do lote) ou auto "
                         "(nativo se o plano só tem gancho/destaque/cta, senão hyperframes)")
    ap.add_argument("--modo", choices=["completo", "intermediario", "basico"],
                    help="força o modo da máquina (padrão: modo.py decide; intermediário e básico usam só o motor nativo)")
    a = ap.parse_args()
    proj = Path(a.projeto).resolve()
    plano = le_json(proj / "plano.json")
    from modo import filtra_plano, perfil
    if a.modo:
        os.environ["ESTUDIO_MODO"] = a.modo                  # os filhos (recorte, encoder) leem o mesmo modo
    perf = perfil()
    plano, av_modo = filtra_plano(plano, perf)
    for av in av_modo:
        print("  ⚠", av)
    motor = a.motor
    if perf["motor"] == "nativo" and motor != "nativo":
        from render_nativo import motor_do_plano
        _, fora = motor_do_plano(plano)
        if fora:
            print(f"  ⚠ modo {perf['modo']}: o plano pede {', '.join(fora)}, que só o hyperframes faz; essas cenas ficam fora")
            plano = {**plano, "cenas": [c for c in plano.get("cenas", []) if c.get("tipo") not in fora]}
            if "extras" in fora:
                plano.pop("extras", None)
            if "textura" in fora:
                plano["cor"] = {k: v for k, v in plano["cor"].items() if not k.startswith("textura")}
        motor = "nativo"
    if motor == "auto":
        from render_nativo import motor_do_plano
        motor, fora = motor_do_plano(plano)
        if fora:
            print(f"· motor=hyperframes (o plano pede: {', '.join(fora)}; só peça de vitrine usa o navegador)")
    nativo = motor == "nativo" and not (a.folha or a.so_preparar or a.aprovar)
    html, dados = prepara(proj, plano, a.rascunho, nativo=nativo)
    print(f"✓ plano resolvido: {len(dados['cenas'])} cenas, {len(dados['legenda']['grupos'])} grupos de legenda, {dados['dur']} s")
    for av in dados["avisos"]:
        print("  ⚠", av)
    if a.so_preparar:
        return
    apr = proj / "saida" / "aprovacao.json"
    (proj / "saida").mkdir(exist_ok=True)
    if a.aprovar:
        grava_json(apr, {"assinatura": assinatura(dados), "aprovado": True})
        print("✓ tabela de cenas aprovada para este plano; pode renderizar")
        return
    if a.folha:
        tab = tabela(dados, plano)
        (proj / "saida" / "tabela-cenas.md").write_text(tab + "\n", encoding="utf-8")
        render(html, proj, "folha", dados, plano)
        print("\nTABELA DE CENAS (mostre ao usuário junto com a folha e espere o ok antes de renderizar):\n" + tab)
        return
    if not a.rascunho and not plano.get("automatico"):
        ok = apr.exists() and le_json(apr).get("assinatura") == assinatura(dados)
        if not ok:
            sys.exit("✖ falta o ok do usuário para ESTE plano. Rode --folha, mostre a folha e a tabela de cenas, "
                     "e depois do ok rode --aprovar. (\"automatico\": true no plano pula esta etapa.)")
    if nativo:
        from render_nativo import render as render_nativo, garante_recortes
        garante_recortes(proj, dados)
        render_nativo(proj, dados, plano, rascunho=a.rascunho)
        return
    render(html, proj, "rascunho" if a.rascunho else "final", dados, plano)
    print("· motor=hyperframes")


if __name__ == "__main__":
    main()
