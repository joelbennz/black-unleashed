"""Câmera viva automática: o vídeo "respira" sem peça nenhuma.

Usado pelo montar.py. Regras:
  · a fala é dividida em frases (ponto, interrogação, exclamação, reticências ou pausa de mais de 0,6 s);
    frase de mais de 4,5 s é partida na vírgula ou num corte (o ponto mais perto do meio, com 1,2 s de cada lado);
    frase de menos de 1,2 s junta com a vizinha;
  · cada frase é um bloco; o bloco começa no corte se houver um a até 0,25 s, senão 0,04 s antes da primeira palavra
    (o primeiro começa em 0). Zoom de base alternando 1,0 e 1,12, com troca seca;
  · em cada bloco, uma aproximação (1,3 em número ou negação, 1,25 na palavra de conteúdo mais alta) na palavra de
    ênfase: número ("um/uma" só se dito forte) → negação → palavra de conteúdo mais alta (percentil 90 da onda);
    pelo menos 2,5 s entre aproximações; começa 0,45 s ou mais depois do início do bloco e termina 0,85 s ou mais
    antes do fim; fica até 0,6 s depois da palavra; entra em 0,2 s e volta em 0,35 s;
  · bloco com peça sobre a pessoa (cena em modo "rosto" cobrindo 0,3 s ou mais dele) fica parado em 1,0 e sem
    aproximação; nenhuma aproximação encosta numa peça sobre a pessoa;
  · aproximação escrita à mão no plano é respeitada (o bloco dela não ganha outra);
  · "camera_viva": false no plano desliga tudo (volta o zoom alternado a cada corte).
"""
import re

import numpy as np

from comum import JANELA, energia_db, le_onda, norm

ZOOM_A, ZOOM_B = 1.0, 1.12
FRASE_MAX, FRASE_MIN, LADO_MIN = 4.5, 1.2, 1.2
PAUSA_FRASE = 0.6
ENCOSTA_NO_CORTE, ANTES_DA_PALAVRA = 0.25, 0.04
NIVEL_FORTE, NIVEL_ALTO = 1.3, 1.25
ENTRE_APROX, DEPOIS_DO_INICIO, ANTES_DO_FIM = 2.5, 0.45, 0.85
SEGURA, ENTRA, VOLTA = 0.6, 0.2, 0.35
PARADO_MAX = 4.0
SOBRE_MIN = 0.3          # peça cobrindo ao menos isto do bloco: o bloco fica parado em 1,0

NUMEROS = {"dois", "duas", "tres", "quatro", "cinco", "seis", "sete", "oito", "nove", "dez", "onze", "doze", "quinze",
           "vinte", "trinta", "quarenta", "cinquenta", "cem", "cento", "duzentos", "trezentos", "quinhentos", "mil",
           "milhao", "milhoes", "bilhao", "metade", "dobro", "triplo", "primeiro", "primeira", "segundo", "terceiro"}
UM = {"um", "uma"}
NEGACOES = {"nao", "nunca", "sem", "nem", "jamais", "nenhum", "nenhuma", "ninguem"}
VAZIAS = {"o", "a", "os", "as", "um", "uma", "uns", "umas", "de", "do", "da", "dos", "das", "em", "no", "na", "nos", "nas",
          "por", "pelo", "pela", "pra", "pro", "para", "com", "ao", "aos", "e", "ou", "que", "se", "mas", "eu", "voce", "ele",
          "ela", "eles", "elas", "me", "te", "lhe", "isso", "isto", "esse", "essa", "este", "esta", "aquilo", "quem", "e",
          "foi", "ta", "tô", "to", "vai", "so", "aqui", "la", "ai", "ne", "tipo", "entao", "assim", "olha", "meu", "minha",
          "seu", "sua", "como", "quando", "onde", "muito", "mais", "ja", "tem", "ter", "ser", "estar", "fazer", "faz"}


def frases(pc, emendas):
    """Blocos de palavras: [[i0, i1], ...] índices em pc (inclusive)."""
    if not pc:
        return []
    blocos, ini = [], 0
    for k, p in enumerate(pc):
        fim_frase = re.search(r"[.!?…]$", p["w"]) or (k + 1 < len(pc) and pc[k + 1]["ini"] - p["fim"] > PAUSA_FRASE)
        if fim_frase or k == len(pc) - 1:
            blocos.append([ini, k])
            ini = k + 1

    def parte(b):
        i0, i1 = b
        dur = pc[i1]["fim"] - pc[i0]["ini"]
        if dur <= FRASE_MAX or i1 - i0 + 1 < 4:
            return [b]
        meio = pc[i0]["ini"] + dur / 2
        opcoes = []
        for k in range(i0, i1):
            corte = any(pc[k]["fim"] - 0.05 <= e <= pc[k + 1]["ini"] + 0.05 for e in emendas)
            if (pc[k]["w"].rstrip().endswith((",", ";", ":")) or corte) and \
                    pc[k]["fim"] - pc[i0]["ini"] >= LADO_MIN and pc[i1]["fim"] - pc[k + 1]["ini"] >= LADO_MIN:
                opcoes.append((abs(pc[k]["fim"] - meio), k))
        if not opcoes:
            return [b]
        k = min(opcoes)[1]
        return parte([i0, k]) + parte([k + 1, i1])

    partidos = [x for b in blocos for x in parte(b)]
    juntos = []
    for b in partidos:
        if juntos and pc[juntos[-1][1]]["fim"] - pc[juntos[-1][0]]["ini"] < FRASE_MIN:
            juntos[-1][1] = b[1]
        else:
            juntos.append(list(b))
    if len(juntos) > 1 and pc[juntos[-1][1]]["fim"] - pc[juntos[-1][0]]["ini"] < FRASE_MIN:
        juntos[-2][1] = juntos.pop()[1]
    return juntos


def energia_das_palavras(arquivo, pc):
    db = energia_db(le_onda(arquivo))
    out = []
    for p in pc:
        i0, i1 = int(p["ini"] / JANELA), max(int(p["ini"] / JANELA) + 1, int(p["fim"] / JANELA))
        seg = db[i0:min(i1, len(db))]
        out.append(float(np.percentile(seg, 90)) if len(seg) else -120.0)
    return out


def planeja(pc, emendas, dur, cenas, arquivo, manuais=()):
    """Devolve (blocos [{de, ate, zoom, sobre_pessoa}], aproximações automáticas, avisos)."""
    fr = frases(pc, emendas)
    nivel = energia_das_palavras(arquivo, pc)
    blocos = []
    for k, (i0, i1) in enumerate(fr):
        de = 0.0 if k == 0 else pc[i0]["ini"] - ANTES_DA_PALAVRA
        perto = [e for e in emendas if abs(e - de) <= ENCOSTA_NO_CORTE]
        if k and perto:
            de = min(perto, key=lambda e: abs(e - de))
        blocos.append({"de": round(max(0.0, de), 3), "palavras": [i0, i1]})
    for k, b in enumerate(blocos):
        b["ate"] = blocos[k + 1]["de"] if k + 1 < len(blocos) else round(dur, 3)
    sobre = [c for c in cenas if c.get("modo") == "rosto" and c.get("ate") is not None]
    anterior = None
    for b in blocos:
        b["sobre_pessoa"] = any(min(c["ate"], b["ate"]) - max(c["de"], b["de"]) >= SOBRE_MIN for c in sobre)
        b["zoom"] = ZOOM_A if b["sobre_pessoa"] or anterior == ZOOM_B else ZOOM_B if anterior == ZOOM_A else ZOOM_A
        anterior = b["zoom"]
    # aproximação na palavra de ênfase
    aprox, ultima = [], -1e9
    tempos_manuais = [a["t"] for a in manuais]
    for b in blocos:
        if b["sobre_pessoa"] or any(b["de"] <= t < b["ate"] for t in tempos_manuais):
            continue
        i0, i1 = b["palavras"]
        idx = [i for i in range(i0, i1 + 1)
               if pc[i]["ini"] - 0.1 >= b["de"] + DEPOIS_DO_INICIO and pc[i]["fim"] + SEGURA <= b["ate"] - ANTES_DO_FIM
               and pc[i]["ini"] - ultima >= ENTRE_APROX
               and not any(c["de"] - VOLTA < pc[i]["fim"] + SEGURA and c["ate"] > pc[i]["ini"] - 0.1 for c in sobre)]
        if not idx:
            continue
        forte = np.percentile([nivel[i] for i in range(i0, i1 + 1)], 75)
        n = lambda i: norm(pc[i]["w"])
        escolha = None
        numeros = [i for i in idx if re.search(r"\d", pc[i]["w"]) or n(i) in NUMEROS or (n(i) in UM and nivel[i] >= forte)]
        negs = [i for i in idx if n(i) in NEGACOES]
        conteudo = [i for i in idx if n(i) not in VAZIAS and len(n(i)) > 2]
        if numeros:
            escolha, nv, por = numeros[0], NIVEL_FORTE, "número"
        elif negs:
            escolha, nv, por = negs[0], NIVEL_FORTE, "negação"
        elif conteudo:
            escolha, nv, por = max(conteudo, key=lambda i: nivel[i]), NIVEL_ALTO, "mais alta"
        if escolha is None:
            continue
        t = round(pc[escolha]["ini"] - 0.1, 3)
        aprox.append({"t": t, "nivel": nv, "entra": ENTRA, "volta": VOLTA, "absoluto": True,
                      "dura": round(pc[escolha]["fim"] + SEGURA - t, 3), "palavra": pc[escolha]["w"], "por": por})
        ultima = pc[escolha]["ini"]
    # aviso: trecho de mais de 4 s sem nada mudando na tela
    marcas = sorted({0.0, dur} | set(emendas) | {b["de"] for k, b in enumerate(blocos) if k and b["zoom"] != blocos[k - 1]["zoom"]}
                    | {a["t"] for a in aprox} | {round(a["t"] + a["dura"], 3) for a in aprox}
                    | {a["t"] for a in manuais} | {c["de"] for c in cenas if c.get("ate") is not None}
                    | {c["ate"] for c in cenas if c.get("ate") is not None})
    marcas = [m for m in marcas if 0 <= m <= dur]
    avisos, maior = [], 0.0
    for a, b in zip(marcas, marcas[1:]):
        maior = max(maior, b - a)
        if b - a > PARADO_MAX:
            avisos.append(f"câmera: {a:.2f} a {b:.2f} s ({b - a:.1f} s) sem nada mudando na tela; ponha uma cena, "
                          f"uma aproximação ou parta o trecho")
    for b in blocos:
        b.pop("palavras")
    return blocos, aprox, avisos, round(maior, 2)
