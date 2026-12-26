"""Regra do som do falado (regra da casa): pop não acompanha toda peça.

O que se ouviu na v001: "um barulhinho que se repete várias vezes, toda vez que algo aparece". Eram 16 pops
de 53 cues (ui-interface-06 5x, ui-interface-05 3x), a maioria itens de lista em sequência, que nunca caíam pela densidade.

A regra (o som.py chama aplica() no lugar da densidade e conta() a cada som tocado):
  · entrada de chip, lista, cartão ou palavra solta não tem som (tipos ENTRADA); som só onde importa: troca de tela,
    título grande, impacto, número, CTA. A cena que precisa do som de entrada marca "forcar": true no cue;
  · sequência ("seq") toca um som só, na primeira peça, e só se o tipo não for de entrada;
  · teto de sons por vídeo: 0,55 por segundo, entre 8 e 22 (uns 20 num vídeo de 30 a 40 s);
    no corte ficam o forçado, depois a classe mais forte, depois o tipo que mais importa;
  · nenhum arquivo toca mais de 2 vezes no vídeo (o terceiro cai);
  · ui-interface-* fora do padrão (só pelo nome em "som": {"permitir": ["ui-interface-05"]}).
Desliga tudo: "som": {"pop_em_toda_peca": true} no plano (a regra antiga, um som por peça).
"""
import re

ENTRADA = {"pop", "hud", "click", "tick", "notificacao", "type", "pulse", "contagem"}
# o que mais importa quando passa do teto (maior primeiro); tipo fora da lista = 1
PESO = {"troca": 5, "transicao": 5, "impacto": 4, "fogo": 4, "glitch": 4, "dinheiro": 4, "sucesso": 3, "subida": 3,
        "whoosh": 3, "zoom": 2, "brilho": 2, "papel": 2, "camera": 2}
ORDEM_NIVEL = {"destaque": 3, "medio": 2, "pequeno": 1, "baixo": 0}
POR_SEGUNDO, TETO_MIN, TETO_MAX, MAX_VEZES = 0.55, 8, 22, 2
FORA_DO_PADRAO = re.compile(r"^ui-interface")


def ligada(s):
    return not s.get("pop_em_toda_peca")


def filtra_banco(idx, s):
    """Tira do índice do banco os sons fora do padrão (ui-interface-*), salvo os permitidos pelo plano."""
    if not ligada(s):
        return idx
    ok = set(s.get("permitir", []))
    return {k: v for k, v in idx.items() if k in ok or not FORA_DO_PADRAO.match(k)}


def teto(dur):
    return int(min(TETO_MAX, max(TETO_MIN, round(dur * POR_SEGUNDO))))


def aplica(cues, dur, tem_pecas, s, densidade):
    """(ficam, caem): a poda antes e depois da densidade de sempre."""
    if not ligada(s):
        return densidade(cues, dur, tem_pecas)
    entram, caem, seqs = [], [], set()
    for c in sorted(cues, key=lambda c: c["t"]):
        if c.get("forcar"):
            entram.append(c)
        elif c["type"] in ENTRADA:
            caem.append({**c, "caiu": "entrada de peça sem som (regra da casa: pop não acompanha toda peça)"})
        elif c.get("seq") in seqs:
            caem.append({**c, "caiu": f"sequência {c['seq']}: um som só, na primeira peça"})
        else:
            entram.append(c)
            if c.get("seq"):
                seqs.add(c["seq"])
    for c in entram:                               # cada sequência virou uma peça só: a densidade trata como peça solta
        c.pop("seq", None)
    ficam, caidos = densidade(entram, dur, tem_pecas)
    n = teto(dur)
    if len(ficam) > n:
        rank = sorted(ficam, key=lambda c: (-int(bool(c.get("forcar"))), -ORDEM_NIVEL.get(c.get("nivel"), 2),
                                            -PESO.get(c["type"], 1), c["t"]))
        sai = {id(c) for c in rank[n:]}
        caidos += [{**c, "caiu": f"teto de {n} sons no vídeo"} for c in ficam if id(c) in sai]
        ficam = [c for c in ficam if id(c) not in sai]
    return ficam, caem + caidos


def estourou(nome, vezes, s):
    """True se o arquivo já tocou MAX_VEZES (o som.py derruba o cue); senão conta mais uma."""
    if not ligada(s) or not nome:
        return False
    if vezes.get(nome, 0) >= MAX_VEZES:
        return True
    vezes[nome] = vezes.get(nome, 0) + 1
    return False
