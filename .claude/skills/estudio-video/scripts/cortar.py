"""Corte medido na onda: tira pausas, respiros e trechos marcados como erro.

Aceita vídeo ou só áudio (m4a, mp3, wav): com áudio, grava corte.m4a e o resto do fluxo segue igual.

Uso: python cortar.py <video-ou-audio> <projeto> [--pausa 0.18] [--folga-ini 0.02] [--folga-fim 0.02]
Lê   <projeto>/transcricao.json e, se existir, <projeto>/trechos.json (a lista de trechos escolhida pelo agente):
     {"fontes": {"b": "/caminho/tomada2.mp4"},          só se houver outro arquivo além do <video> ("principal")
      "trechos": [{"id": "gancho", "fonte": "principal", "de": 0.8, "ate": 3.4, "papel": "gancho",
                   "fala": "Eu escrevi uma frase e eu ganhei uma página.", "motivo": "abre com o resultado",
                   "ganho_db": 0}, ...]}
     Os trechos saem NA ORDEM DA LISTA (pode reordenar e juntar arquivos). "de" e "ate" em segundos da fonte, tirados
     da transcrição; o corte acha a onda dentro de cada trecho e pode parti-lo nas pausas, mas os avisos falam
     sempre no "id" que o agente escreveu. Cada fonte extra precisa de transcricao-<fonte>.json
     (transcrever.py <arquivo> <projeto> --fonte <fonte>).
     Sem trechos.json, o arquivo inteiro é um trecho só, e vale o <projeto>/ajustes.json antigo:
     {"remover": [[i0, i1], ...]}   índices de palavras que saem (erro, retomada)
     {"pausa_antes": [i, ...]}      pausa intencional (a dramática antes da virada): o silêncio antes da palavra i
                                    fica inteiro (até 1,5 s) e o juiz não reprova esse silêncio
Grava <projeto>/corte.mp4, corte.json (trechos e mapa de tempo) e palavras_corte.json (palavras no tempo do corte)

Regras da onda (por fonte):
  · limiar de pausa = chão de ruído (percentil 10) + 14 dB, preso entre 28 e 20 dB abaixo da fala forte (percentil 90);
  · um trecho só começa num som que dure 0,04 s (estalo isolado não abre trecho);
  · a cabeça recua até 0,20 s e a cauda estica até 0,20 s enquanto houver consoante fraca (acima do maior entre
    chão + 6 dB e limiar - 12 dB); a cauda para se o som voltar a subir 3 dB na média de 30 ms (a próxima palavra);
  · sobra de onda menor que 0,08 s sai; menor que 0,35 s sem nenhum pico 13 dB acima do limiar sai;
  · um pedaço de onda só fica se tiver alguma palavra transcrita dentro (respiro e ruído não têm palavra).
"""
import argparse
import math
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from comum import (JANELA, confere_vertical, energia_db, grava_json, info_video, le_json, le_onda,  # noqa: E402
                   piso_de_ruido, roda, tamanho_na_tela, tem_video)
from palavras_onda import aplica as palavras_na_onda  # noqa: E402
import hdr  # noqa: E402

ACIMA_DO_CHAO = 14.0
MAX_ABAIXO_DA_FALA, MIN_ABAIXO_DA_FALA = 28.0, 20.0
SOM_MINIMO = 0.04
EXTENSAO = 0.20
VOLTA_A_SUBIR = 3.0
SOBRA_MINIMA, SOBRA_CURTA, PICO_DA_CURTA = 0.08, 0.35, 13.0


def limiar_da_fonte(ruido, fala):
    return min(max(ruido + ACIMA_DO_CHAO, fala - MAX_ABAIXO_DA_FALA), fala - MIN_ABAIXO_DA_FALA)


def regioes_de_fala(db, limiar, junta=0.12):
    """Trechos de onda acima do limiar (índices de janela), juntando buracos curtos dentro da palavra.
    A região começa no primeiro som que dura 0,04 s; região só de estalos sai."""
    ativo = db > limiar
    corridas, ini = [], None
    for i, a in enumerate(ativo):
        if a and ini is None:
            ini = i
        elif not a and ini is not None:
            corridas.append([ini, i]); ini = None
    if ini is not None:
        corridas.append([ini, len(ativo)])
    som = int(round(SOM_MINIMO / JANELA))
    juntas = []
    for c in corridas:
        if juntas and (c[0] - juntas[-1]["fim"]) * JANELA < junta:
            juntas[-1]["fim"] = c[1]
            juntas[-1]["corridas"].append(c)
        else:
            juntas.append({"fim": c[1], "corridas": [c]})
    regioes = []
    for j in juntas:
        sustentada = next((c for c in j["corridas"] if c[1] - c[0] >= som), None)
        if sustentada is None:
            continue
        r0, r1 = sustentada[0], j["fim"]
        dur = (r1 - r0) * JANELA
        if dur < SOBRA_MINIMA:
            continue
        if dur < SOBRA_CURTA and db[r0:r1].max() < limiar + PICO_DA_CURTA:
            continue
        regioes.append([r0, r1])
    return regioes


def cabeca(db, i, fraca, limite):
    """Recua o começo enquanto houver consoante fraca (até 0,20 s, sem passar de 'limite')."""
    n = int(round(EXTENSAO / JANELA))
    j = i
    while j - 1 >= max(limite, i - n) and db[j - 1] > fraca:
        j -= 1
    return j


def cauda(db, i, fraca, limite):
    """Estica o fim pela mesma régua; para se o som voltar a subir 3 dB (a próxima palavra). A subida é medida na
    média de 30 ms: em 10 ms a cauda de uma vogal oscila 3 dB sozinha e a regra cortava o fim da palavra."""
    n = int(round(EXTENSAO / JANELA))
    media = np.convolve(db, np.ones(3) / 3, mode="same")
    j, minimo = i, media[i - 1] if i > 0 else media[i]
    while j < min(limite, i + n, len(db)) and db[j] > fraca:
        if media[j] > minimo + VOLTA_A_SUBIR:
            break
        minimo = min(minimo, media[j])
        j += 1
    return j


class Fonte:
    def __init__(self, chave, caminho, transcricao, inicio_indice):
        self.chave, self.caminho = chave, str(caminho)
        self.palavras = transcricao["palavras"]
        self.base = inicio_indice                      # índice global da primeira palavra desta fonte
        self.db = energia_db(le_onda(caminho))
        self.ruido, self.fala = piso_de_ruido(self.db)
        self.limiar = limiar_da_fonte(self.ruido, self.fala)
        self.fraca = max(self.ruido + 6.0, self.limiar - 12.0)
        self.dur = len(self.db) * JANELA
        self.regioes = regioes_de_fala(self.db, self.limiar)
        self.ini_onda, self.metodo, self.onda = palavras_na_onda(self.db, self.palavras, self.limiar)


def carrega_pedidos(proj, video, a):
    """Lista de trechos do agente (trechos.json) ou, sem ela, o arquivo inteiro como um trecho (modo antigo)."""
    tr = le_json(proj / "transcricao.json")
    arq = proj / "trechos.json"
    ajustes = le_json(proj / "ajustes.json") if (proj / "ajustes.json").exists() else {}
    fontes = {"principal": Fonte("principal", video, tr, 0)}
    if arq.exists():
        plano = le_json(arq)
        base = len(tr["palavras"])
        for chave, caminho in plano.get("fontes", {}).items():
            tf = proj / f"transcricao-{chave}.json"
            if not tf.exists():
                sys.exit(f"✖ fonte '{chave}' sem {tf.name}: rode transcrever.py {caminho} {proj} --fonte {chave}")
            if tem_video(video) and tem_video(caminho):
                confere_vertical(caminho)
            fontes[chave] = Fonte(chave, caminho, le_json(tf), base)
            base += len(fontes[chave].palavras)
        pedidos, vistos = [], set()
        for k, t in enumerate(plano["trechos"]):
            tid = str(t.get("id", f"t{k + 1}"))
            if tid in vistos:
                sys.exit(f"✖ trechos.json: id '{tid}' repetido")
            vistos.add(tid)
            f = t.get("fonte", "principal")
            if f not in fontes:
                sys.exit(f"✖ trecho '{tid}': fonte '{f}' não está em \"fontes\"")
            if float(t["ate"]) <= float(t["de"]):
                sys.exit(f"✖ trecho '{tid}': 'ate' precisa ser maior que 'de'")
            pedidos.append({"id": tid, "fonte": f, "de": float(t["de"]), "ate": float(t["ate"]),
                            "papel": t.get("papel", ""), "fala": t.get("fala", ""), "motivo": t.get("motivo", ""),
                            "ganho_db": max(-12.0, min(12.0, float(t.get("ganho_db", 0))))})
        return fontes, pedidos, set(), set(), True
    removidas = set()
    for i0, i1 in ajustes.get("remover", []):
        removidas.update(range(i0, i1 + 1))
    f = fontes["principal"]
    pedidos = [{"id": "t1", "fonte": "principal", "de": 0.0, "ate": f.dur, "papel": "", "fala": "", "motivo": "",
                "ganho_db": 0.0}]
    return fontes, pedidos, removidas, set(ajustes.get("pausa_antes", [])), False


FOLGA_DO_PEDIDO = 0.25


def faixa_do_pedido(ped, pedidos):
    """Até onde a onda de um trecho pode ir: 0,25 s além de "de" e "ate" (o Whisper erra a borda), sem passar do
    meio do vão até outro trecho da mesma fonte (cada pedaço de onda pertence a um trecho só)."""
    lo, hi = ped["de"] - FOLGA_DO_PEDIDO, ped["ate"] + FOLGA_DO_PEDIDO
    for o in pedidos:
        if o is ped or o["fonte"] != ped["fonte"]:
            continue
        if o["ate"] <= ped["ate"] and o["ate"] > lo and o["de"] < ped["de"]:
            lo = max(lo, (o["ate"] + ped["de"]) / 2)
        if o["de"] >= ped["de"] and o["de"] < hi and o["ate"] > ped["ate"]:
            hi = min(hi, (ped["ate"] + o["de"]) / 2)
    return lo, hi


def pedacos_do_pedido(f, ped, pedidos, removidas, pausa_antes, pausa, tol=0.12):
    """Pedaços de onda (com palavra) dentro de um trecho do agente, juntados quando a pausa é curta."""
    lo, hi = faixa_do_pedido(ped, pedidos)
    d0, d1 = max(0, int(lo / JANELA)), min(len(f.db), int(math.ceil(hi / JANELA)))
    p0, p1 = ped["de"] / JANELA, ped["ate"] / JANELA
    mantidas = []
    for r0, r1 in f.regioes:
        if r1 <= max(d0, p0) or r0 >= min(d1, p1):      # precisa tocar o trecho pedido
            continue
        r0, r1 = max(r0, d0), min(r1, d1)
        t0, t1 = r0 * JANELA, r1 * JANELA
        idx = [i for i, p in enumerate(f.palavras)            # palavra do trecho: começa dentro dele (cada uma num só)
               if p["ini"] < t1 + tol and p["fim"] > t0 - tol and max(lo, ped["de"] - tol) <= p["ini"] < min(hi, ped["ate"])]
        if not idx or all(i + f.base in removidas for i in idx):
            continue
        mantidas.append({"r0": r0, "r1": r1, "palavras": idx})
    pedacos, intencionais = [], []
    for m in mantidas:
        vao = (m["r0"] - pedacos[-1]["r1"]) * JANELA if pedacos else 0
        intencional = pedacos and min(m["palavras"]) + f.base in pausa_antes and vao <= 1.5
        if pedacos and (vao < pausa or intencional):
            if intencional:
                intencionais.append((pedacos[-1]["r1"] * JANELA, m["r0"] * JANELA))
            pedacos[-1]["r1"] = m["r1"]
            pedacos[-1]["palavras"] += m["palavras"]
        else:
            pedacos.append(dict(m))
    # cabeça e cauda pela consoante fraca, sem invadir o pedaço vizinho nem sair da faixa do trecho
    for k, p in enumerate(pedacos):
        antes = pedacos[k - 1]["r1"] if k else d0
        depois = pedacos[k + 1]["r0"] if k + 1 < len(pedacos) else d1
        p["fala_ini"] = cabeca(f.db, p["r0"], f.fraca, antes) * JANELA
        p["fala_fim"] = cauda(f.db, p["r1"], f.fraca, depois) * JANELA
    # as extensões podem encostar: aí é um pedaço só
    juntos = []
    for p in pedacos:
        if juntos and p["fala_ini"] <= juntos[-1]["fala_fim"] + 0.02:
            juntos[-1]["fala_fim"] = p["fala_fim"]
            juntos[-1]["palavras"] += p["palavras"]
        else:
            juntos.append(p)
    return juntos, intencionais


def codec_corte():
    """Corte é intermediário (o render final recodifica): VideoToolbox (hardware) se houver, senão x264 veryfast.
    Modo intermediário/básico (modo.py): sempre x264."""
    from modo import codec_h264
    return codec_h264("16M", 16, preset="veryfast")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("projeto")
    ap.add_argument("--pausa", type=float, default=0.18, help="silêncio a partir do qual corta")
    ap.add_argument("--folga-ini", type=float, default=0.02)
    ap.add_argument("--folga-fim", type=float, default=0.02)
    a = ap.parse_args()
    proj = Path(a.projeto)
    com_video = tem_video(a.video)
    if com_video:
        confere_vertical(a.video)
    fontes, pedidos, removidas, pausa_antes, com_lista = carrega_pedidos(proj, a.video, a)
    for f in fontes.values():
        o = f.onda
        print(f"· fonte {f.chave}: chão {f.ruido:.1f} dB · fala forte {f.fala:.1f} dB · limiar {f.limiar:.1f} dB · "
              f"consoante fraca acima de {f.fraca:.1f} dB")
        print(f"  palavras na onda: {o['medidas']}/{o['total']} com borda medida · {o['movidas_005']} andaram 0,05 s "
              f"ou mais ({o['desl_min']:+.2f} a {o['desl_max']:+.2f} s)")

    trechos, intencionais, perdidas = [], [], []
    for ped in pedidos:
        f = fontes[ped["fonte"]]
        pedacos, inten = pedacos_do_pedido(f, ped, pedidos, removidas, pausa_antes, a.pausa)
        intencionais += [(f.chave, x0, x1) for x0, x1 in inten]
        if not pedacos:
            print(f"  ⚠ trecho '{ped['id']}' ({ped['de']:.2f}–{ped['ate']:.2f} s) ficou sem onda com palavra: saiu inteiro")
        lo, hi = faixa_do_pedido(ped, pedidos)
        esperadas = [i for i, p in enumerate(f.palavras) if max(lo, ped["de"] - 0.12) <= p["ini"] < min(hi, ped["ate"])
                     and i + f.base not in removidas]
        ped["palavras"] = [i + f.base for i in esperadas]
        # cada palavra pertence a um pedaço só: o de maior sobreposição (perto da emenda ela toca os dois)
        def sobrepoe(i, p):
            w = f.palavras[i]
            return min(w["fim"], p["fala_fim"]) - max(w["ini"], p["fala_ini"])
        for i in {i for p in pedacos for i in p["palavras"]}:
            dono = max((p for p in pedacos if i in p["palavras"]), key=lambda p: sobrepoe(i, p))
            for p in pedacos:
                if p is not dono and i in p["palavras"]:
                    p["palavras"] = [x for x in p["palavras"] if x != i]
        for p in pedacos:
            p["palavras"] = sorted(set(p["palavras"]))
        cobertas = {i for p in pedacos for i in p["palavras"]}
        perdidas += [(ped["id"], f.palavras[i]["w"]) for i in esperadas if i not in cobertas]
        for k, p in enumerate(pedacos):
            q = 1 / 30           # quadro inteiro, arredondando para fora: nunca morde a palavra
            ini = max(0.0, p["fala_ini"] - a.folga_ini)
            fim = min(f.dur, p["fala_fim"] + a.folga_fim)
            trechos.append({"id": ped["id"], "parte": k + 1, "fonte": f.chave,
                            "ini": round(math.floor(ini / q + 1e-6) * q, 4), "fim": round(math.ceil(fim / q - 1e-6) * q, 4),
                            "fala_ini": p["fala_ini"], "fala_fim": p["fala_fim"], "palavras": p["palavras"],
                            "ganho_db": ped["ganho_db"]})
    if not trechos:
        sys.exit("✖ nenhum trecho com fala: confira o trechos.json")
    for k in range(1, len(trechos)):          # mesmo arquivo em sequência: o arredondamento não pode sobrepor
        a0, a1 = trechos[k - 1], trechos[k]
        if a0["fonte"] == a1["fonte"] and a0["fim"] > a1["ini"] and a1["ini"] > a0["ini"]:
            a0["fim"] = a1["ini"]

    # mapa de tempo: origem -> corte
    acum, mapa = 0.0, []
    for t in trechos:
        mapa.append({"id": t["id"], "parte": t["parte"], "fonte": t["fonte"], "orig_ini": t["ini"], "orig_fim": t["fim"],
                     "corte_ini": round(acum, 4), "ganho_db": t["ganho_db"]})
        acum += t["fim"] - t["ini"]

    def para_corte(fonte, x, so_trecho=None):
        for m in mapa:
            if m["fonte"] == fonte and (so_trecho is None or m is so_trecho) and m["orig_ini"] - 1e-6 <= x <= m["orig_fim"] + 1e-6:
                return round(m["corte_ini"] + x - m["orig_ini"], 3)
        return None

    # cada palavra vai para o pedaço em que caiu, com o começo medido na onda (palavras_onda.py)
    pc = []
    for t, m in zip(trechos, mapa):
        f = fontes[t["fonte"]]
        for i in t["palavras"]:
            p = f.palavras[i]
            ini = min(max(f.ini_onda[i], t["fala_ini"]), t["fala_fim"] - 0.04)
            fim = min(max(p["fim"], ini + 0.08), t["fim"])
            ci, cf = para_corte(f.chave, ini, m), para_corte(f.chave, fim, m)
            if ci is not None and cf is not None:
                pc.append({"i": i + f.base, "w": p["w"], "ini": ci, "fim": cf, "trecho": t["id"],
                           "onda": f.metodo[i], "ini_whisper": para_corte(f.chave, p["ini"], m),
                           "ini_whisper_orig": p["ini"]})
    pc.sort(key=lambda x: x["ini"])
    for k in range(1, len(pc)):           # nada de palavra começando antes da anterior
        pc[k]["ini"] = max(pc[k]["ini"], pc[k - 1]["ini"] + 0.02)

    # render do corte: trims + concat, com fade de 6 ms em cada emenda (sem estalo)
    # Uma ENTRADA por trecho, com busca (-ss/-t) na entrada: o ffmpeg só decodifica o pedaço de cada um. A versão antiga
    # abria a fonte uma vez e dividia em N `trim`: cada trim recebia todos os quadros (O(N x quadros)): 5 min para 162 s.
    v = info_video(a.video) if com_video else None
    w, h = tamanho_na_tela(a.video) if com_video else (0, 0)
    partes, fil, entradas = [], [], []
    mq = 1 / 60
    for k, t in enumerate(trechos):
        d = t["fim"] - t["ini"]
        s0 = max(0.0, t["ini"] - 0.5)                      # margem de busca; o trim abaixo é relativo a ela
        entradas += ["-ss", f"{s0:.5f}", "-t", f"{t['fim'] - s0 + 0.5:.5f}", "-i", fontes[t["fonte"]].caminho]
        if com_video:
            # meio quadro antes: em vídeo de 30 quadros/s exatos, o quadro que cai na borda entrava ou não conforme
            # o arredondamento, e o concat completava o som com silêncio (0,13 s em 12 trechos, palavras curtas mudas)
            fil.append(f"[{k}:v]trim={max(0.0, t['ini'] - mq - s0):.5f}:{t['fim'] - mq - s0:.5f},setpts=PTS-STARTPTS,"
                       f"scale={w}:{h},setsar=1,fps=30[v{k}]")
        ganho = f"volume={t['ganho_db']}dB," if t["ganho_db"] else ""
        fil.append(f"[{k}:a]atrim={t['ini'] - s0:.5f}:{t['fim'] - s0:.5f},asetpts=PTS-STARTPTS,aresample=48000,{ganho}"
                   f"afade=t=in:d=0.006,afade=t=out:st={max(0, d - 0.006):.4f}:d=0.006[a{k}]")
        partes.append(f"[v{k}][a{k}]" if com_video else f"[a{k}]")
    if com_video:
        sdr = hdr.filtro_sdr(a.video)                         # iPhone HDR (HLG/PQ) -> SDR BT.709; '' se já for SDR
        if sdr:
            print(f"· HDR ({hdr.tipo_hdr(a.video)}) convertido para SDR BT.709")
        fil.append("".join(partes) + f"concat=n={len(trechos)}:v=1:a=1[vc][a]")
        fil.append(f"[vc]{sdr or 'null'}[v]")
        saida = proj / "corte.mp4"
        roda(["ffmpeg", "-y", "-v", "error", *entradas, "-filter_complex", ";".join(fil), "-map", "[v]", "-map", "[a]",
              *codec_corte(), "-pix_fmt", "yuv420p", *hdr.tags_bt709(), "-c:a", "aac", "-b:a", "192k",
              "-ar", "48000", str(saida)])
    else:
        fil.append("".join(partes) + f"concat=n={len(trechos)}:v=0:a=1[a]")
        saida = proj / "corte.m4a"
        roda(["ffmpeg", "-y", "-v", "error", *entradas, "-filter_complex", ";".join(fil), "-map", "[a]",
              "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(saida)])

    for ped in pedidos:
        mm = [m for m in mapa if m["id"] == ped["id"]]
        ped["corte_ini"] = mm[0]["corte_ini"] if mm else None
        ped["corte_fim"] = round(mm[-1]["corte_ini"] + mm[-1]["orig_fim"] - mm[-1]["orig_ini"], 4) if mm else None
        ped["partes"] = len(mm)
    principal = fontes["principal"]
    grava_json(proj / "corte.json", {
        "origem": str(Path(a.video).resolve()), "arquivo": saida.name, "tem_video": com_video,
        "dur_origem": round(sum(f.dur for f in fontes.values()), 3), "dur_corte": round(acum, 3), "video": v,
        "limiar_db": round(principal.limiar, 1), "ruido_db": round(principal.ruido, 1), "fala_db": round(principal.fala, 1),
        "fontes": {c: {"caminho": str(Path(f.caminho).resolve()), "limiar_db": round(f.limiar, 1), "ruido_db": round(f.ruido, 1),
                       "fala_db": round(f.fala, 1), "indice_inicial": f.base, "palavras": len(f.palavras),
                       "palavras_onda": f.onda} for c, f in fontes.items()},
        "lista_do_agente": com_lista,
        "parametros": {"pausa": a.pausa, "folga_ini": a.folga_ini, "folga_fim": a.folga_fim},
        "trechos": mapa, "pedidos": pedidos, "removidas_por_ajuste": sorted(removidas),
        "pausas_intencionais": [[para_corte(c, x0), para_corte(c, x1)] for c, x0, x1 in intencionais],
        "palavras_fora_da_onda": [w for _, w in perdidas]})
    grava_json(proj / "palavras_corte.json", pc)
    partidos = sum(1 for p in pedidos if p["partes"] > 1)
    print(f"✓ corte: {sum(f.dur for f in fontes.values()):.1f} s → {acum:.1f} s em {len(trechos)} pedaços "
          f"de {len(pedidos)} trecho(s)" + (f" ({partidos} partido(s) nas pausas)" if partidos else ""))
    if perdidas:
        print(f"  ⚠ {len(perdidas)} palavra(s) sem onda: " + ", ".join(f"{w} ('{tid}')" for tid, w in perdidas[:10]))


if __name__ == "__main__":
    main()
