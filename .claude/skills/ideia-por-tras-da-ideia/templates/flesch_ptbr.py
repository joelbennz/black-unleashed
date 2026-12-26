#!/usr/bin/env python3
"""Indice de Flesch adaptado ao portugues brasileiro (Martins et al., 1996).

Uso:
    python3 -I flesch_ptbr.py "texto entre aspas"
    python3 -I flesch_ptbr.py --arquivo caminho/do/texto.txt

Formula (Martins et al., 1996, ajuste de +42 sobre o Flesch Reading Ease original):
    Flesch_PT = 248.835 - 1.015 * (palavras / frases) - 84.6 * (silabas / palavras)

Faixas de Martins et al.:
    75-100  muito facil   (1o ao 5o ano do fundamental)
    50-75   facil         (6o ao 9o ano do fundamental)
    25-50   dificil       (ensino medio / universitario)
     0-25   muito dificil (textos academicos)

A contagem de silabas e heuristica (ditongos decrescentes, ditongos nasais,
qu/gu). Margem tipica: +-5 pontos frente a contagem manual. Em textos de uma
frase so, o indice oscila muito: leia junto com os proxies (palavras por frase,
% de palavras com 4+ silabas, voz passiva).
"""
import re
import sys
import unicodedata

VOGAIS = set("aeiouáéíóúâêôãõàü")
SEMIVOGAIS = set("iu")
ACENTUADAS = set("áéíóúâêô")

PASSIVA = re.compile(
    r"\b(foi|foram|é|são|era|eram|será|serão|seria|seriam|sido|ser|está|estão|estava|estavam)\s+"
    r"(\w+(ado|ada|ados|adas|ido|ida|idos|idas|ito|ita|eito|eita|osto|osta))\b",
    re.IGNORECASE,
)


def silabas(palavra: str) -> int:
    p = palavra.lower()
    if p.isdigit():
        return max(1, len(p))  # numero falado: aproximacao grosseira
    # u mudo ou semivogal depois de q/g vira consoante
    p = re.sub(r"([qg])u(?=[aeioáéíóâêô])", r"\1w", p)
    p = p.replace("ü", "w")
    n = 0
    anterior = ""
    for i, c in enumerate(p):
        if c in VOGAIS:
            if anterior and anterior in VOGAIS:
                # ditongo decrescente: vogal + i/u atono
                if c in SEMIVOGAIS and anterior not in SEMIVOGAIS:
                    anterior = c
                    continue
                # ditongos nasais: ão, ãe, õe
                if anterior in "ãõ" and c in "oe":
                    anterior = c
                    continue
            n += 1
        anterior = c
    return max(1, n)


def analisar(texto: str) -> dict:
    t = unicodedata.normalize("NFC", texto)
    frases = [f for f in re.split(r"[.!?…]+|\n+", t) if re.search(r"\w", f)]
    palavras = re.findall(r"[A-Za-zÀ-ÿ0-9]+(?:-[A-Za-zÀ-ÿ]+)*", t)
    if not palavras:
        return {}
    sil = [sum(silabas(x) for x in w.split("-")) for w in palavras]
    nf, nw, ns = max(1, len(frases)), len(palavras), sum(sil)
    asl, asw = nw / nf, ns / nw
    flesch = 248.835 - 1.015 * asl - 84.6 * asw
    if flesch >= 75:
        faixa = "muito facil (1o-5o ano)"
    elif flesch >= 50:
        faixa = "facil (6o-9o ano)"
    elif flesch >= 25:
        faixa = "dificil (medio/universitario)"
    else:
        faixa = "muito dificil (academico)"
    longas = [w for w, s in zip(palavras, sil) if s >= 4]
    return {
        "frases": nf,
        "palavras": nw,
        "silabas": ns,
        "palavras_por_frase": round(asl, 1),
        "silabas_por_palavra": round(asw, 2),
        "flesch_pt": round(flesch, 1),
        "faixa": faixa,
        "pct_palavras_4mais_silabas": round(100 * len(longas) / nw, 1),
        "palavras_4mais_silabas": longas[:15],
        "passiva_suspeita": [m.group(0) for m in PASSIVA.finditer(t)],
    }


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    if sys.argv[1] == "--arquivo":
        with open(sys.argv[2], encoding="utf-8") as fh:
            texto = fh.read()
    else:
        texto = " ".join(sys.argv[1:])
    r = analisar(texto)
    for k, v in r.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
