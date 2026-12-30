"""Rodízio de sons por tipo de cue, escolhido pelas MEDIDAS do arquivo.

Uso:  PY rodizio_sons.py            (mede os sons do banco e grava base/rodizio-sons.json)
      PY rodizio_sons.py --ver      (só imprime as filas que estão gravadas)

Para cada tipo de cue (pop, tick, click, type, notes, pulse, sucesso, brilho, contagem, whoosh, troca, impacto, transicao,
subida e os casados com efeito: hud, camera, zoom, fogo, papel, glitch, notificacao) monta uma fila de 5 a 10 sons:
  · candidatos pelo grupo e pelo nome no catálogo (tabela FONTES);
  · medidas de cada arquivo (48 kHz, blocos de 5 ms): ponto forte (ataque), subida até o pico, ruído de fundo (o piso do arquivo,
    5º percentil dos blocos, em relação ao pico), estouro na fonte (amostras em 0 dBFS) e duração útil (até 0,8 s depois do pico,
    que é o que o som.py toca);
  · cai quem tem ataque tarde demais para o tipo, ruído de fundo acima de -40 dB do pico (-18 nos de textura) ou estouro;
  · o resto é ordenado pela nota (ataque cedo, subida seca, menos ruído, curto) e entram os 10 melhores.
Entram até 6 dos sons feitos pelo BLACK UNLEASHED e a fila se completa com os CC0 mais antigos do Banco-Estudio (quem ainda está com o
pacote de mídia anterior fica com estes). O som.py lê este arquivo; o vídeo é determinístico porque a ordem da fila sai de uma semente.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from comum import SKILL, catalogo  # noqa: E402

SR = 48000
SAIDA = SKILL / "base" / "rodizio-sons.json"
MAX_FILA, MAX_PROPRIOS = 10, 6
# som de textura (teclado, papel, glitch, fogo, riser) é contínuo por natureza: o piso alto é o próprio som, não chiado
TEXTURA = {"type", "papel", "glitch", "fogo", "subida", "transicao"}

# tipo: (ataque máximo em s, grupos dos sons próprios, filtro deles, grupos dos CC0, filtro deles)
# o filtro é uma expressão no id + papel ("" = o grupo inteiro); som próprio = id que começa com "es-som-"
FONTES = {
    "pop":         (0.12, ["hud", "clique"], r"painel-pop|painel-acerto|clique-macio|clique-de-futuro", ["pop"], ""),
    "tick":        (0.08, ["clique"], "", ["clique", "tique", "blip"], ""),
    "click":       (0.08, ["clique"], "", ["clique"], ""),
    "type":        (0.50, ["diegetico", "foley-detalhe", "retro"], r"som-teclado|caneta-que-escreve", ["teclado", "escrita"], ""),
    "notes":       (0.50, ["hud", "whoosh"], r"acerto|magica", ["sucesso", "ding"], ""),
    "pulse":       (0.40, ["hud"], r"painel-pulso|painel-pop", ["blip", "beep"], ""),
    "sucesso":     (0.50, ["hud", "whoosh"], r"acerto|magica", ["sucesso"], ""),
    "brilho":      (0.60, ["whoosh", "cauda"], r"com-brilho|magica|cauda-clara", ["brilho"], ""),
    "contagem":    (0.30, ["tempo", "clique"], r"som-relogio|som-clique", ["contagem", "tempo", "beep", "blip"], ""),
    "whoosh":      (0.60, ["whoosh"], "", ["whoosh"], ""),
    "troca":       (0.60, ["whoosh"], r"piscar|passagem-(curta|leve|media|esquerda|direita)", ["whoosh"], ""),
    "impacto":     (0.35, ["impacto", "punch"], r"som-impacto|tranco-curto", ["impacto"], ""),
    "transicao":   (1.60, ["transicao", "whoosh"], r"som-transicao|abafada|grave-lenta", ["whoosh", "subida"], ""),
    "subida":      (1.50, ["subida"], "", ["subida"], ""),
    "hud":         (0.12, ["hud", "clique"], r"painel-(pop|acerto|liga|desliga)|clique-(de-futuro|eletronico)", ["pop", "notificacao", "blip"], ""),
    "notificacao": (0.15, ["hud"], r"painel-(pop|acerto)", ["notificacao", "ding", "mensagem"], ""),
    "camera":      (0.12, ["camera"], "", ["camera"], ""),
    "zoom":        (0.50, ["zoom-lente"], "", ["camera", "whoosh"], ""),
    "fogo":        (0.35, ["fogo"], r"curt|media|estouro|fosforo", ["impacto", "whoosh"], ""),
    # papel-amassa-bola fica fora: no banco de antes da 10.16.2, o arquivo com esse nome tem o ponto forte tarde demais (1,8 s)
    "papel":       (0.50, ["papel", "diegetico"], r"som-papel(?!-amassa-bola)", ["escrita", "scratch"], ""),
    "glitch":      (0.60, ["punch"], r"quebra|atrito|arranhado", ["glitch"], ""),
    "dinheiro":    (0.20, [], r"$^", ["dinheiro"], ""),
}
# grupo do catálogo -> tipo: um som pedido pelo nome que já tocou no vídeo é trocado por outro da fila desse tipo
GRUPO_TIPO = {"hud": "hud", "clique": "click", "whoosh": "whoosh", "impacto": "impacto", "punch": "glitch", "subida": "subida",
              "transicao": "transicao", "camera": "camera", "zoom-lente": "zoom", "fogo": "fogo", "papel": "papel",
              "pop": "pop", "ding": "notificacao", "notificacao": "notificacao", "mensagem": "notificacao", "glitch": "glitch",
              "sucesso": "sucesso", "brilho": "brilho", "teclado": "type", "escrita": "type", "blip": "pulse", "beep": "pulse",
              "tique": "tick", "contagem": "contagem", "tempo": "contagem", "dinheiro": "dinheiro", "scratch": "papel"}
# grupo do catálogo de EFEITOS -> tipo de som (efeito sem som casado toca um som do mesmo mundo: fogo com fogo, papel com papel)
EFEITO_TIPO = {"queima-vertical": "fogo", "queima-filme": "fogo", "papel-queimando": "papel", "papel-jornal": "papel",
               "flare": "brilho", "luz": "brilho", "luz-vazada": "brilho", "particulas": "brilho", "espectro": "brilho",
               "punch": "glitch", "trash": "glitch", "wipe": "troca", "leader": "contagem",
               "papel": "papel", "papel-rasgando": "papel", "chicote": "troca", "furo": "glitch", "pelicula": "brilho", "contagem": "contagem",
               "reflexo": "brilho", "filme-curto": "fogo", "rabisco": "papel", "tinta": "papel", "moldura-8mm": "camera"}


def mede(caminho):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(caminho), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    if r.returncode != 0:
        return None
    x = np.frombuffer(r.stdout, dtype=np.float32)
    if len(x) < SR * 0.02:
        return None
    b = int(0.005 * SR)
    nb = len(x) // b
    rms = np.sqrt((x[: nb * b].reshape(nb, b) ** 2).mean(axis=1) + 1e-20)
    db = 20 * np.log10(rms)
    pico = db.max()
    pf = int(np.where(db >= pico - 1.0)[0][0])
    ini = int(np.where(db >= pico - 20.0)[0][0])            # onde o som "começa" (20 dB abaixo do pico)
    fim = min(nb, pf + int(0.8 / 0.005))
    return {"ataque_s": round((pf + 0.5) * 0.005, 3), "subida_s": round((pf - ini) * 0.005, 3),
            "ruido_db": round(float(np.percentile(db[db > -100], 5) - pico), 1),   # piso do arquivo (o chiado não cai)
            "cabeca_db": round(float(db[:ini].mean() - pico), 1) if ini > 2 else -60.0,
            "estouro": round(float((np.abs(x) >= 0.999).mean()), 5), "util_s": round((fim - ini) * 0.005, 3),
            "duracao_s": round(len(x) / SR, 3), "pico_dbfs": round(float(20 * np.log10(np.abs(x).max() + 1e-9)), 1)}


def nota(m, ataque_max):
    # ataque cedo (relativo ao teto do tipo), subida seca, pouco ruído, janela útil curta
    return round(2.0 * (1 - m["ataque_s"] / ataque_max) + 1.0 * (1 - min(1, m["subida_s"] / max(0.05, ataque_max)))
                 + 1.5 * min(1, -m["ruido_db"] / 60) + 0.5 * (1 - min(1, m["util_s"] / 1.6)), 3)


FORA = re.compile(r"erro|alerta|interferencia|falha|fail|wrong", re.I)   # som de erro só quando a cena pede pelo nome


def candidatos(itens, grupos, filtro):
    rx = re.compile(filtro, re.I) if filtro else None
    return [i for i in itens if i.get("grupo") in grupos and (not rx or rx.search(i["id"] + " " + i.get("papel", "")))
            and not FORA.search(i["id"])]


def fila(itens, grupos, filtro, ataque_max, cache, piso=-40):
    ok, fora = [], []
    for i in candidatos(itens, grupos, filtro):
        m = cache.get(i["caminho"]) or mede(i["caminho"])
        if not m:
            fora.append((Path(i["arquivo"]).stem, "não abre"))
            continue
        cache[i["caminho"]] = m
        motivo = ("ataque tarde" if m["ataque_s"] > ataque_max else "ruído de fundo" if m["ruido_db"] > piso
                  else "estouro na fonte" if m["estouro"] > 0.001 else None)
        if motivo:
            fora.append((Path(i["arquivo"]).stem, motivo))
        else:
            ok.append({"som": Path(i["arquivo"]).stem, "banco": i["banco"], "nota": nota(m, ataque_max), **m})
    ok.sort(key=lambda s: -s["nota"])
    return ok, fora


def main():
    if "--ver" in sys.argv:
        for t, f in json.loads(SAIDA.read_text(encoding="utf-8"))["estudio"].items():
            print(f"  {t:12} {len(f):2}  " + ", ".join(s["som"] for s in f))
        return
    todos = [i for i in catalogo("sons") if i["banco"] == "estudio" and i.get("grupo") != "casado"]
    proprios = [i for i in todos if i["id"].startswith("es-som-")]
    livres = [i for i in todos if not i["id"].startswith("es-som-")]
    cache, saida = {}, {"versao": 2, "feito_por": "scripts/rodizio_sons.py", "estudio": {}, "descartados": {}, "grupo_tipo": GRUPO_TIPO}
    for tipo, (amax, gp, fp, gl, fl) in FONTES.items():
        piso = -18 if tipo in TEXTURA else -40
        p_ok, p_fora = fila(proprios, gp, fp, amax, cache, piso)
        l_ok, _ = fila(livres, gl, fl, max(amax, 0.3), cache, piso)    # CC0 é curto: teto um pouco mais solto
        f = p_ok[:MAX_PROPRIOS] + l_ok[:MAX_FILA - min(MAX_PROPRIOS, len(p_ok))]
        # reserva: os CC0 que não couberam. Só entram onde faltam os próprios (banco anterior, ainda sem a troca); com o banco novo a fila é a de cima
        nomes = {x["som"] for x in f}
        reserva = [{**x, "reserva": True} for x in l_ok[:MAX_FILA] if x["som"] not in nomes]
        saida["estudio"][tipo] = f + reserva
        saida["descartados"][tipo] = [f"{n} ({m})" for n, m in p_fora][:40]
        print(f"{tipo:12} {len(f):2} na fila · {sum(x['som'] in {Path(i['arquivo']).stem for i in proprios} for x in f)} próprios")
    SAIDA.write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"✓ {SAIDA.relative_to(SKILL)} · {len(cache)} arquivos medidos")


if __name__ == "__main__":
    main()
