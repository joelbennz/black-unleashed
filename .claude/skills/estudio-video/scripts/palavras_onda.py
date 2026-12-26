"""Começo de cada palavra medido na onda, não no Whisper.

O Whisper costuma adiantar o começo da palavra (às vezes a põe dentro da pausa anterior). Para cada palavra,
procura de 0,10 s antes a 0,40 s depois do tempo dele (sem voltar até a palavra anterior já medida nem passar
do começo da próxima):
  · pausa: silêncio de 0,03 s ou mais seguido de som de 0,04 s ou mais → a palavra começa nesse som;
  · vale:  sem pausa, mas com subida de 10 dB ou mais → começa na metade da subida;
  · senão fica o tempo do Whisper.
Palavra que andaria mais de 0,45 s fica no Whisper. O cortar.py grava o tempo medido no palavras_corte.json
(e o do Whisper ao lado), e toda âncora (cena, som, legenda) usa esse tempo. O montar.py só confia nele se 80% ou
mais das palavras do palavras_corte.json casarem, em texto e hora, com a transcrição atual (casa_com_transcricao);
abaixo disso o arquivo é de outro corte (transcreveu de novo sem cortar) e as âncoras voltam para o Whisper.

Uso direto (só mede, não corta): python palavras_onda.py <video> <projeto>
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from comum import JANELA, energia_db, le_json, le_onda, piso_de_ruido  # noqa: E402

ANTES, DEPOIS = 0.10, 0.40
SILENCIO, SOM = 0.03, 0.04
SUBIDA = 10.0
CASAR_MIN = 0.80
DESLOC_MAX = 0.45


def _inicio_por_pausa(db, i0, i1, limiar):
    quieto, som = int(round(SILENCIO / JANELA)), int(round(SOM / JANELA))
    j, n_quieto = i0, 0
    while j < i1:
        if db[j] < limiar:
            n_quieto += 1
        else:
            if n_quieto >= quieto and j + som <= len(db) and (db[j:j + som] >= limiar).all():
                return j
            n_quieto = 0
        j += 1
    return None


def _inicio_por_vale(db, i0, i1):
    mini, k_min = db[i0], i0
    for j in range(i0, i1):
        if db[j] < mini:
            mini, k_min = db[j], j
        elif db[j] - mini >= SUBIDA:
            topo = j
            while topo + 1 < len(db) and db[topo + 1] > db[topo]:   # sobe até o alto da subida
                topo += 1
            meio = (mini + db[topo]) / 2
            for k in range(k_min, topo + 1):
                if db[k] >= meio:
                    return k
            return j
    return None


def medir(db, palavras, limiar):
    """Para cada palavra: {"ini" (medido ou do Whisper), "metodo": pausa|vale|whisper, "desl"}."""
    out = []
    for n, p in enumerate(palavras):
        # a janela não volta até a palavra anterior (já medida) nem avança até a próxima
        lo = p["ini"] - ANTES
        if out:
            lo = max(lo, out[-1]["ini"] + 0.04)
        hi = p["ini"] + DEPOIS
        if n + 1 < len(palavras):
            hi = min(hi, palavras[n + 1]["ini"] + 0.05)
        i0 = min(max(0, int(lo / JANELA)), len(db) - 1)   # palavra no fim do áudio (vídeo cortado no meio da fala)
        i1 = min(len(db), max(i0 + 1, int(hi / JANELA)))
        k, metodo = _inicio_por_pausa(db, i0, i1, limiar), "pausa"
        if k is None:
            k, metodo = _inicio_por_vale(db, i0, i1), "vale"
        ini = p["ini"] if k is None else round(k * JANELA, 3)
        if k is None or abs(ini - p["ini"]) > DESLOC_MAX:
            ini, metodo = p["ini"], "whisper"
        out.append({"ini": ini, "metodo": metodo, "desl": round(ini - p["ini"], 3)})
    for k in range(1, len(out)):           # nunca uma palavra começando antes da anterior
        if out[k]["ini"] < out[k - 1]["ini"] + 0.02:
            out[k]["ini"] = round(out[k - 1]["ini"] + 0.02, 3)
            out[k]["desl"] = round(out[k]["ini"] - palavras[k]["ini"], 3)
    return out


def aplica(db, palavras, limiar):
    """Devolve (começo de cada palavra, método de cada uma, resumo)."""
    m = medir(db, palavras, limiar)
    movidas = [x["desl"] for x in m if abs(x["desl"]) >= 0.05]
    resumo = {"total": len(m), "medidas": sum(x["metodo"] != "whisper" for x in m), "movidas_005": len(movidas),
              "desl_min": round(min(movidas), 3) if movidas else 0.0, "desl_max": round(max(movidas), 3) if movidas else 0.0,
              "por_metodo": {k: sum(x["metodo"] == k for x in m) for k in ("pausa", "vale", "whisper")}}
    return [x["ini"] for x in m], [x["metodo"] for x in m], resumo


def casa_com_transcricao(pc, palavras_por_indice):
    """Fração das palavras do corte cujo texto bate com a transcrição e cujo tempo do Whisper ainda é o mesmo
    (2 casas). Abaixo de 80%, o palavras_corte.json é de outra transcrição."""
    from comum import norm
    if not pc:
        return 0.0
    ok = 0
    for p in pc:
        t = palavras_por_indice.get(p["i"])
        if t and norm(t["w"]) == norm(p["w"]) and p.get("ini_whisper_orig") is not None \
                and round(t["ini"], 2) == round(p["ini_whisper_orig"], 2):
            ok += 1
    return ok / len(pc)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    video, proj = sys.argv[1], Path(sys.argv[2])
    palavras = le_json(proj / "transcricao.json")["palavras"]
    db = energia_db(le_onda(video))
    ruido, fala = piso_de_ruido(db)
    from cortar import limiar_da_fonte
    limiar = limiar_da_fonte(ruido, fala)
    _, _, r = aplica(db, palavras, limiar)
    print(f"palavras na onda: {r['medidas']} de {r['total']} com borda medida · {r['movidas_005']} andaram 0,05 s "
          f"ou mais ({r['desl_min']:+.2f} a {r['desl_max']:+.2f} s) · {r['por_metodo']}")


if __name__ == "__main__":
    main()
