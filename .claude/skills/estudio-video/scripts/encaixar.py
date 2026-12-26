"""Encaixa UMA peça do catálogo no plano (Onda 6 · T19 e T21).

Uso: python encaixar.py <projeto> <peça> --de <âncora> [--ate <âncora>] [--json '{"texto": "..."}'] [--depois <âncora>]
  peça     id do cenas/catalogo-pecas.json (gancho, destaque, lista, fundo, palavra_gigante, ...)
  âncoras  como no plano: "palavra", "palavra#2", "palavra+0.3", "i:117", "w:68" ou segundos; "--depois" muda o ponto
           a partir do qual a palavra é procurada (padrão: começo do vídeo). Âncoras dentro do --json também valem.
O que o comando faz, na ordem:
  1. monta a cena com os parâmetros padrão do catálogo + o --json, e confere o que a peça exige;
  2. resolve as âncoras na fala (palavras_corte.json) e grava SEGUNDOS no plano, com a âncora original em "fala"
     (assim a ordem das camadas fica livre);
  3. regras de encaixe: duração mínima = piso do catálogo (efeito no mínimo 1,2 s); peça de janela espera a janela
     fechar (~0,7 s) antes do primeiro conteúdo; transição fica centrada no corte mais perto; peça que termina a até
     0,25 s do fim da fala segura até o último quadro (+0,8 s);
  4. peça numérica (T21) só entra com número dito na fala perto dela; sem número, recusa (nada de número de exemplo);
  5. põe a cena na camada certa (fundo e efeito embaixo, janela e tela no meio, por cima no alto) e liga o extra que
     a peça usa ("extras" do plano). Imprime o que mudou e os avisos.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from comum import SKILL, grava_json, le_json, norm  # noqa: E402

CAMADA = {"fundo": 0, "efeito": 1, "transicao": 2, "tela_cheia": 3, "janela": 3, "por_cima": 4}
MODO = {"janela": "janela", "tela_cheia": "cheia", "efeito": "efeito", "fundo": "efeito", "por_cima": "rosto"}
NUMEROS = {"um", "uma", "dois", "duas", "tres", "quatro", "cinco", "seis", "sete", "oito", "nove", "dez", "cem", "mil",
           "milhao", "milhoes", "metade", "dobro", "vinte", "trinta", "quarenta", "cinquenta", "sessenta", "setenta",
           "oitenta", "noventa", "cento", "duzentos", "trezentos", "quinhentos"}
JANELA_FECHA, SEGURA_FIM, MIN_EFEITO = 0.7, 0.8, 1.2


def catalogo():
    return {p["id"]: p for p in le_json(SKILL / "cenas" / "catalogo-pecas.json")["pecas"]}


def mescla(a, b):
    out = json.loads(json.dumps(a))
    for k, v in b.items():
        out[k] = mescla(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("projeto")
    ap.add_argument("peca")
    ap.add_argument("--de", required=True)
    ap.add_argument("--ate")
    ap.add_argument("--json", default="{}")
    ap.add_argument("--depois", default="0")
    a = ap.parse_args()
    proj = Path(a.projeto)
    cat = catalogo()
    if a.peca not in cat:
        sys.exit(f"✖ peça '{a.peca}' não está no catálogo: {', '.join(sorted(cat))}")
    p = cat[a.peca]
    from montar import Ancoras
    pc = le_json(proj / "palavras_corte.json")
    anc = Ancoras(pc)
    cursor = anc.resolve(a.depois, 0)
    cena = mescla({k: v for k, v in p["parametros"].items()}, json.loads(a.json))
    cena["tipo"] = a.peca
    avisos = []

    # 1. o que a peça exige
    for e in p.get("exige", []):
        v = cena
        for k in e.split("."):
            v = v.get(k) if isinstance(v, dict) else None
        if v in (None, "", [], [{"texto": "", "em": ""}]):
            sys.exit(f"✖ '{a.peca}' exige '{e}' (veja o catálogo)")

    # 2. âncoras → segundos (a original fica em "fala")
    de = anc.resolve(a.de, cursor)
    ate = anc.resolve(a.ate, de) if a.ate else de + (p.get("duracao_padrao") or 2.0)
    fala = {"de": a.de, "ate": a.ate}
    for k, v in list((cena.get("ancoras") or {}).items()):
        if v not in (None, ""):
            fala[f"ancoras.{k}"] = v
            cena["ancoras"][k] = round(c if (c := anc.resolve(v, de)) is not None else de, 3) if v != "de" else round(de, 3)
        else:
            cena["ancoras"].pop(k)
    for lista in ("itens",):
        for i, it in enumerate(cena.get(lista) or []):
            if it.get("em"):
                fala[f"{lista}.{i}"] = it["em"]
                it["em"] = round(anc.resolve(it["em"], de), 3)

    # 3. regras de encaixe
    piso = p.get("piso") or 0
    if p["familia"] == "efeito" and a.peca != "grade":
        piso = max(piso, MIN_EFEITO)
    if piso and ate - de < piso:
        avisos.append(f"durava {ate - de:.2f} s, abaixo do piso de {piso} s: esticada até {de + piso:.2f} s")
        ate = de + piso
    arq = proj / "plano.json"
    plano = le_json(arq) if arq.exists() else {"cenas": []}
    vizinhas = [c for c in plano["cenas"] if c.get("camada") == CAMADA[p["familia"]] and isinstance(c.get("ate"), (int, float))]
    antes = max((c for c in vizinhas if c["de"] < de), key=lambda c: c["ate"], default=None)
    ja_em_janela = p["familia"] == "janela" and antes is not None and antes.get("modo") == "janela" and antes["ate"] >= de - JANELA_FECHA
    if p["familia"] == "janela" and not ja_em_janela:
        primeiros = [it["em"] for it in cena.get("itens", []) if isinstance(it.get("em"), (int, float))]
        primeiros += [v for v in (cena.get("ancoras") or {}).values() if isinstance(v, (int, float))]
        if primeiros and min(primeiros) - de < JANELA_FECHA:
            novo = max(0.0, min(primeiros) - JANELA_FECHA)
            avisos.append(f"a janela leva ~{JANELA_FECHA} s para fechar: a peça começa em {novo:.2f} s (era {de:.2f})")
            de = novo
    if antes is not None and antes["ate"] > de:          # não sobrepõe peça da mesma camada
        avisos.append(f"encosta em '{antes['tipo']}' (que vai até {antes['ate']:.2f} s): começa ali" +
                      (" (a janela já está aberta)" if ja_em_janela else ""))
        de = antes["ate"]
        if ate <= de + (piso or 0.5):
            sys.exit(f"✖ não sobra tempo para '{a.peca}' depois de '{antes['tipo']}' (até {antes['ate']:.2f} s)")
    if p["familia"] == "transicao":
        corte = le_json(proj / "corte.json")
        emendas = [m["corte_ini"] for m in corte["trechos"][1:]]
        if emendas:
            e = min(emendas, key=lambda x: abs(x - de))
            dur = ate - de
            de, ate = e - dur / 2, e + dur / 2
            avisos.append(f"transição centrada no corte de {e:.2f} s")
    fim_fala = pc[-1]["fim"]
    if ate >= fim_fala - 0.25:
        ate = fim_fala + SEGURA_FIM
        avisos.append(f"termina junto com a fala: segura até o último quadro ({ate:.2f} s)")

    # 4. peça numérica: só com número dito perto
    if p.get("numerica"):
        perto = [w for w in pc if de - 2.0 <= w["ini"] <= ate + 1.0]
        tem = [w["w"] for w in perto if re.search(r"\d", w["w"]) or norm(w["w"]) in NUMEROS]
        if not tem:
            sys.exit(f"✖ '{a.peca}' mostra número, e não há número na fala entre {de - 2:.1f} e {ate + 1:.1f} s. "
                     f"Sem número dito, use um destaque (nunca o número de exemplo).")
        if cena.get("valor") in (None, ""):
            sys.exit(f"✖ diga o 'valor' (a fala tem: {', '.join(tem)})")

    cena.update({"de": round(de, 3), "ate": round(ate, 3), "fala": fala, "modo": cena.get("modo", MODO[p["familia"]]),
                 "camada": CAMADA[p["familia"]]})
    if "esconde_legenda" not in cena:
        cena["esconde_legenda"] = p.get("esconde_legenda", True)
    if p.get("aviso"):
        avisos.append(p["aviso"])

    # 5. plano: camada certa e extra ligado
    if p.get("extra") and p["extra"] not in plano.setdefault("extras", []):
        plano["extras"].append(p["extra"])
    plano["cenas"].append(cena)
    plano["cenas"].sort(key=lambda c: (c.get("camada", 4), c["de"] if isinstance(c["de"], (int, float)) else 0))
    grava_json(arq, plano)
    print(f"✓ {a.peca} de {de:.2f} a {ate:.2f} s (camada {cena['camada']}, modo {cena['modo']}) → {arq}")
    for av in avisos:
        print("  ⚠", av)


if __name__ == "__main__":
    main()
