"""Juiz do corte. Não sabe como o corte foi feito: mede só o arquivo cortado.

Uso: python conferir_corte.py <projeto> [--max-silencio 0.25] [--sem-ouvir]
Lê <projeto>/corte.mp4 (e corte.json só para comparar duração e saber os trechos). Grava <projeto>/conferencia_corte.json.
Reprova se houver: silêncio >= 0,25 s entre falas, estalo em emenda, imagem e som de tamanhos diferentes,
palavra transcrita que sumiu do corte, ou NEGAÇÃO engolida ("não", "nunca", "sem", "nem", "jamais",
"nenhum", "ninguém"): cortar um "não" inverte o sentido da frase, então nenhuma pode sumir nem ficar muda.
A pausa marcada como intencional em ajustes.json ("pausa_antes") não é reprovada.

Também (avisos, não reprovam):
  · ouve o corte de novo (retranscreve no Groq, com a mesma dica de nomes) e imprime, trecho a trecho, o que devia
    ser dito e o que se ouve, marcando o que falta e o que sobra. Palavra que falta na borda do trecho = mordida;
  · volume por trecho: RMS só da fala de cada trecho contra a mediana pesada pelo tempo de fala; 5 dB ou mais fora
    ganha um "ganho_db" sugerido (até 12 dB) para pôr no trechos.json, sempre no id que o agente escreveu;
  · negação logo fora de um trecho (até 0,6 s da borda): a ressalva pode ter ficado de fora.
"""
import argparse
import difflib
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from comum import JANELA, arquivo_do_corte, energia_db, grava_json, info_video, le_json, le_onda, norm, roda, tem_video  # noqa: E402
from modo import perfil  # noqa: E402

NEGACOES = {"nao", "nunca", "sem", "nem", "jamais", "nenhum", "nenhuma", "ninguem"}
# formas faladas que o Whisper escreve de um jeito ou de outro: comparadas já abertas
ABRE = {"pro": ["para", "o"], "pra": ["para"], "pros": ["para", "os"], "pras": ["para", "as"], "ta": ["esta"],
        "to": ["estou"], "tava": ["estava"], "ce": ["voce"], "cê": ["voce"], "num": ["em", "um"], "numa": ["em", "uma"],
        "dum": ["de", "um"], "duma": ["de", "uma"], "tô": ["estou"], "tá": ["esta"]}
DESVIO_VOLUME, GANHO_MAX = 5.0, 12.0


def abre(palavras):
    out = []
    for w in palavras:
        n = norm(w)
        if n:
            out += ABRE.get(n, [n])
    return out


def compara(devia, ouvi):
    """Faltas e sobras entre o texto esperado e o ouvido (listas de palavras normalizadas)."""
    sm = difflib.SequenceMatcher(a=devia, b=ouvi, autojunk=False)
    faltam, sobram, borda = [], [], []
    for op, i0, i1, j0, j1 in sm.get_opcodes():
        if op in ("delete", "replace"):
            faltam += devia[i0:i1]
            if i0 == 0 or i1 == len(devia):
                borda += devia[i0:i1]
        if op in ("insert", "replace"):
            sobram += ouvi[j0:j1]
    return faltam, sobram, borda


def transcricoes(proj, corte):
    """Palavras de todas as fontes, pelo índice global que o cortar.py usa."""
    por_indice = {}
    for chave, f in corte.get("fontes", {"principal": {"indice_inicial": 0}}).items():
        arq = proj / ("transcricao.json" if chave == "principal" else f"transcricao-{chave}.json")
        if arq.exists():
            for k, p in enumerate(le_json(arq)["palavras"]):
                por_indice[f["indice_inicial"] + k] = {**p, "fonte": chave}
    return por_indice


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("projeto")
    ap.add_argument("--max-silencio", type=float, default=0.25)
    ap.add_argument("--sem-ouvir", action="store_true", help="não retranscreve o corte (sem internet)")
    a = ap.parse_args()
    proj = Path(a.projeto)
    arq = arquivo_do_corte(proj)
    onda = le_onda(arq)
    db = energia_db(onda)
    fala = float(np.percentile(db, 90))
    # silêncio medido de forma independente: 26 dB abaixo do nível da fala
    limiar = fala - 26.0
    quieto = db < limiar
    silencios, ini = [], None
    for i, s in enumerate(quieto):
        if s and ini is None:
            ini = i
        elif not s and ini is not None:
            silencios.append((ini * JANELA, i * JANELA))
            ini = None
    dur_audio = len(db) * JANELA
    # silêncio no começo e no fim do arquivo não conta como pausa entre falas
    corte = le_json(proj / "corte.json") if (proj / "corte.json").exists() else {}
    intencionais = [(a0 - 0.05, a1 + 0.05) for a0, a1 in corte.get("pausas_intencionais", []) if a0 is not None and a1 is not None]
    meio = [(s, e) for s, e in silencios if s > 0.05 and e < dur_audio - 0.05
            and not any(s >= a0 and e <= a1 for a0, a1 in intencionais)]
    longos = [(round(s, 2), round(e - s, 2)) for s, e in meio if e - s >= a.max_silencio]

    # estalo: salto de amostra muito acima do normal da fala
    dif = np.abs(np.diff(onda))
    ref = float(np.percentile(dif, 99.9)) + 1e-6
    estalos = [round(i / 16000, 2) for i in np.where(dif > ref * 4)[0][:20]]

    # imagem x som (só quando há vídeo)
    dif_dur = 0.0
    if tem_video(arq):
        r = roda(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                  "stream=nb_read_packets", "-of", "csv=p=0", str(arq)])
        quadros = int(r.stdout.strip().split(",")[0])
        dif_dur = abs(quadros / 30 - info_video(arq)["dur"])

    # palavras: todas as mantidas precisam ter onda no corte
    pc = le_json(proj / "palavras_corte.json")
    mudas = []
    for p in pc:
        i0, i1 = int(p["ini"] / JANELA), max(int(p["ini"] / JANELA) + 1, int(p["fim"] / JANELA))
        if i0 < len(db) and db[i0:i1].max() < limiar:
            mudas.append(p["w"])

    # negação: toda palavra de negação que devia estar no corte precisa estar lá, com som
    tr = transcricoes(proj, corte)
    pedidos = corte.get("pedidos", [])
    com_lista = corte.get("lista_do_agente", False)
    no_corte = {p["i"]: p for p in pc}
    mudas_idx = {p["i"] for p in pc if p["w"] in mudas}
    if com_lista:
        devidas = sorted({i for ped in pedidos for i in ped.get("palavras", [])})
    else:
        devidas = sorted(tr)                    # modo antigo: o "remover" também não pode levar um "não"
    engolidas = []
    for i in devidas:
        p = tr.get(i)
        if p and norm(p["w"]) in NEGACOES and (i not in no_corte or i in mudas_idx):
            ctx = " ".join(tr[j]["w"] for j in range(i - 3, i + 4) if j in tr and tr[j]["fonte"] == p["fonte"])
            engolidas.append(f"\"{p['w']}\" (palavra {i}: …{ctx}…)")
    ressalvas = []
    if com_lista:
        dentro = set(devidas)
        for ped in pedidos:
            for i, p in tr.items():
                if p["fonte"] != ped["fonte"] or i in dentro or norm(p["w"]) not in NEGACOES:
                    continue
                if ped["de"] - 0.6 <= p["fim"] <= ped["de"] or ped["ate"] <= p["ini"] <= ped["ate"] + 0.6:
                    ressalvas.append(f"\"{p['w']}\" em {p['ini']:.2f} s, logo fora do trecho '{ped['id']}'")

    # volume por trecho do agente (no id que ele escreveu, nunca no pedaço depois de partir)
    volume = []
    if com_lista and len(pedidos) > 1:
        medidas = []
        for ped in pedidos:
            jan = []
            for m in corte["trechos"]:
                if m["id"] != ped["id"]:
                    continue
                i0 = int(m["corte_ini"] / JANELA)
                i1 = int((m["corte_ini"] + m["orig_fim"] - m["orig_ini"]) / JANELA)
                jan.append(db[i0:i1])
            x = np.concatenate(jan) if jan else np.array([])
            x = x[x > limiar]
            if len(x):
                medidas.append((ped, float(10 * np.log10(np.mean(10 ** (x / 10)))), len(x) * JANELA))
        if medidas:
            ordem = sorted(medidas, key=lambda m: m[1])
            total, acum, ref_db = sum(m[2] for m in ordem), 0.0, ordem[-1][1]
            for m in ordem:                       # mediana pesada pelo tempo de fala
                acum += m[2]
                if acum >= total / 2:
                    ref_db = m[1]
                    break
            for ped, nivel, seg in medidas:
                desvio = nivel - ref_db
                item = {"id": ped["id"], "nivel_db": round(nivel, 1), "desvio_db": round(desvio, 1), "fala_s": round(seg, 2)}
                if abs(desvio) >= DESVIO_VOLUME:
                    atual = ped.get("ganho_db", 0)
                    item["ganho_sugerido"] = round(max(-GANHO_MAX, min(GANHO_MAX, atual - desvio)), 1)
                volume.append(item)
            volume_ref = round(ref_db, 1)

    # ouvir de novo: o que devia ser dito × o que se ouve, trecho a trecho
    ouvido, faltas_borda = [], []
    if not a.sem_ouvir and pedidos and not os.environ.get("GROQ_API_KEY") and perfil()["modo"] != "completo":
        print("· ouvir de novo: pulado (sem chave do Groq, e retranscrever no Whisper local dobra o tempo num PC modesto; é só aviso)")
    elif not a.sem_ouvir and pedidos:
        from transcrever import transcreve
        tp = le_json(proj / "transcricao.json") if (proj / "transcricao.json").exists() else {}
        re_ = transcreve(arq, tp.get("idioma", "pt"), tp.get("dica", ""))["palavras"]
        grava_json(proj / "transcricao_do_corte.json", {"palavras": re_})
        for ped in pedidos:
            if ped.get("corte_ini") is None:
                continue
            c0, c1 = ped["corte_ini"], ped["corte_fim"]
            # o Whisper às vezes estica a última palavra além do fim do arquivo
            ouvi = abre([p["w"] for p in re_ if c0 <= (p["ini"] + min(p["fim"], dur_audio)) / 2 < c1 + 1e-3])
            devia = abre([tr[i]["w"] for i in ped.get("palavras", []) if i in tr])
            faltam, sobram, borda = compara(devia, ouvi)
            ouvido.append({"id": ped["id"], "papel": ped.get("papel", ""), "devia": " ".join(devia), "ouvi": " ".join(ouvi),
                           "faltam": faltam, "sobram": sobram, "borda": borda})
            faltas_borda += [(ped["id"], w) for w in borda]

    problemas = []
    if engolidas:
        problemas.append(f"{len(engolidas)} negação(ões) engolida(s) pelo corte: " + "; ".join(engolidas[:5]) +
                         ". Confira o trechos.json (ou o ajustes.json): tirar um \"não\" inverte o sentido")
    if longos:
        problemas.append(f"{len(longos)} silêncio(s) de {a.max_silencio} s ou mais: " +
                         ", ".join(f"{d} s em {t} s" for t, d in longos[:8]))
    if estalos:
        problemas.append(f"{len(estalos)} possível(is) estalo(s) em: {estalos[:8]}")
    if dif_dur > 0.1:
        problemas.append(f"imagem e som com tamanhos diferentes ({dif_dur:.2f} s)")
    if len(mudas) > 2:
        problemas.append(f"{len(mudas)} palavra(s) sem som no corte: {', '.join(mudas[:8])}")
    avisos = [f"ressalva fora do corte? {r}" for r in ressalvas]
    avisos += [f"volume do trecho '{v['id']}' {v['desvio_db']:+.1f} dB da referência: ponha \"ganho_db\": "
               f"{v['ganho_sugerido']} nele no trechos.json" for v in volume if "ganho_sugerido" in v]
    avisos += [f"trecho '{tid}' pode ter mordido \"{w}\" na borda (não se ouve no corte)" for tid, w in faltas_borda]
    resultado = {"passou": not problemas, "problemas": problemas, "avisos": avisos, "silencios_longos": longos,
                 "maior_silencio": round(max((e - s for s, e in meio), default=0), 3),
                 "estalos": estalos, "palavras_mudas": mudas, "negacoes_engolidas": engolidas,
                 "pausas_intencionais": corte.get("pausas_intencionais", []), "duracao": round(dur_audio, 2),
                 "volume": volume, "ouvido": ouvido,
                 "palavras_faltando": sum(len(o["faltam"]) for o in ouvido), "mordidas_na_borda": len(faltas_borda)}
    if volume:
        resultado["volume_ref_db"] = volume_ref
    grava_json(proj / "conferencia_corte.json", resultado)
    if ouvido:
        print("TRECHO A TRECHO (devia → ouvi):")
        for o in ouvido:
            marca = "✓" if not o["faltam"] and not o["sobram"] else "≠"
            print(f"  {marca} {o['id']}{' · ' + o['papel'] if o['papel'] else ''}: {o['devia']}")
            if marca == "≠":
                print(f"      ouvi: {o['ouvi']}")
                print(f"      falta: {' '.join(o['faltam']) or '—'} · sobra: {' '.join(o['sobram']) or '—'}")
    print(("✓ PASSOU" if resultado["passou"] else "✖ REPROVOU") +
          f" · maior silêncio {resultado['maior_silencio']} s · {len(estalos)} estalo(s) · {len(mudas)} palavra(s) muda(s)"
          f" · {len(engolidas)} negação(ões) engolida(s)" +
          (f" · {resultado['palavras_faltando']} palavra(s) não ouvida(s), {len(faltas_borda)} na borda" if ouvido else ""))
    for p in problemas:
        print("  ·", p)
    for av in avisos:
        print("  ⚠", av)
    sys.exit(0 if resultado["passou"] else 1)


if __name__ == "__main__":
    main()
