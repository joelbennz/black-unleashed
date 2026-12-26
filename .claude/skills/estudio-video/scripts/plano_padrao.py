"""Plano padrao por formato, sem conversa (modo lote).

Uso: python plano_padrao.py <projeto> --formato reels-15|reels-30|criativo-longo [--com-fundo]
Le <projeto>/palavras_corte.json (cortar.py), rosto.json (rosto.py, so confere que existe) e o preset
cenas/plano-padrao-<formato>.json, e escreve <projeto>/plano.json (o anterior vai para plano.anterior.json):
  · gancho nos primeiros ~2 s com a frase de abertura (so palavras ditas, nada inventado);
  · destaque na palavra de enfase do meio (numero -> negacao -> palavra de conteudo mais alta, como o camera.py;
    sem audio, a palavra de conteudo mais longa), nunca digito nem numero, ancora de 4+ letras;
  · CTA no fim, so se a fala tiver chamada ('clica', 'link', 'comenta'...);
  · legenda padrao, camera viva, trilha do preset, "automatico": true;
  · SEM cena 'fundo' (recorte RVM desligado) a menos que --com-fundo.
Criativo por BLOCOS (gancho + meio + CTA gravados separados e juntados pelo lote, duracao livre ate ~75 s):
  se os trechos do corte.json tiverem "papel" gancho / meio / cta, o gancho fica dentro do bloco de gancho,
  os destaques se espalham no meio (um a cada ~10 s, ate o teto do preset) e a chamada do CTA e procurada no
  bloco de CTA inteiro. Sem "papel" (um arquivo so), vale a regra por tempo de cima.
Cada peca entra pelo encaixar.py (mesmas regras: piso, camada, janela, recusa de numero sem numero na fala).
Nada sobre olhos/boca: o montar.py posiciona e o nota.py confere.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from comum import SKILL, arquivo_do_corte, grava_json, le_json, norm  # noqa: E402
from camera import NEGACOES, NUMEROS, UM, VAZIAS, energia_das_palavras  # noqa: E402

CHAMADAS = {"clica", "clique", "comenta", "comente", "link", "bio", "chama", "chame", "manda", "mande", "segue",
            "siga", "salva", "salve", "compartilha", "compartilhe", "acesse", "acessa", "garanta", "garante",
            "inscreva", "direct", "cadastre", "baixa", "baixe", "toca", "toque", "agende", "agenda"}
PY = sys.executable


def limpa(w):
    return re.sub(r"^[^\wÀ-ÿ]+|[^\wÀ-ÿ%$]+$", "", w).strip()


def texto_de(pc, i0, i1, marca=None, maxc=None):
    ws = [limpa(pc[k]["w"]).upper() for k in range(i0, i1 + 1)]
    if marca is not None:
        ws[marca - i0] = f"[{ws[marca - i0]}]"
    return " ".join(w for w in ws if w)


def fim_de_frase(w):
    return bool(re.search(r"[.!?…]$", w))


def janela_destaque(pc, k, max_pal, max_chars):
    """Janela de ate max_pal palavras em volta de k, dentro da frase, sem comecar em artigo/preposicao (negacao pode abrir)
    e sem terminar em palavra pendurada (artigo, preposicao, negacao): nunca corta uma ressalva ao meio."""
    i0, i1 = k, k
    while i1 - i0 + 1 < max_pal:
        # tenta a palavra de antes e a de depois; fica com a que existe na mesma frase
        ant = i0 - 1 >= 0 and not fim_de_frase(pc[i0 - 1]["w"])
        dep = i1 + 1 < len(pc) and not fim_de_frase(pc[i1]["w"])
        if ant and norm(pc[i0 - 1]["w"]) in NEGACOES:
            i0 -= 1
        elif dep and norm(pc[i1 + 1]["w"]) not in VAZIAS | NEGACOES:
            i1 += 1
        elif ant and norm(pc[i0 - 1]["w"]) not in VAZIAS:
            i0 -= 1
        else:
            break
    while len(texto_de(pc, i0, i1)) > max_chars and i1 > i0:
        if i1 > k:
            i1 -= 1
        else:
            i0 += 1
    return i0, i1


def ancora(pc, k):
    return f"i:{pc[k]['i']}"


def escolhe_enfase(pc, arq, lo, hi):
    """Indice (em pc) da palavra de enfase entre lo e hi, ou None. Sem digito/numero, 4+ letras."""
    cand = [k for k in range(lo, hi + 1) if len(norm(pc[k]["w"])) >= 4 and not re.search(r"\d", pc[k]["w"])
            and norm(pc[k]["w"]) not in NUMEROS and norm(pc[k]["w"]) not in UM]
    if not cand:
        return None
    negs = [k for k in cand if norm(pc[k]["w"]) in NEGACOES]
    if negs:
        return negs[0]
    cont = [k for k in cand if norm(pc[k]["w"]) not in VAZIAS]
    if not cont:
        return None
    try:
        nivel = energia_das_palavras(arq, pc)
        return max(cont, key=lambda k: nivel[k])
    except (SystemExit, Exception):                      # sem audio (teste a seco): a mais longa
        return max(cont, key=lambda k: len(norm(pc[k]["w"])))


PAPEIS = ("gancho", "meio", "cta")


def blocos_do_corte(proj):
    """{papel: [ini, fim]} no tempo do corte, pelos trechos do corte.json com papel gancho/meio/cta; {} se nao houver.
    Varios trechos com o mesmo papel (corpo gravado em duas partes) viram um bloco so, do primeiro ao ultimo."""
    try:
        pedidos = le_json(proj / "corte.json").get("pedidos", [])
    except Exception:
        return {}
    out = {}
    for p in pedidos:
        papel = str(p.get("papel") or "").lower()
        if papel not in PAPEIS or p.get("corte_ini") is None or p.get("corte_fim") is None:
            continue
        b = out.setdefault(papel, [p["corte_ini"], p["corte_fim"]])
        b[0], b[1] = min(b[0], p["corte_ini"]), max(b[1], p["corte_fim"])
    return out


def indices_no_bloco(pc, bloco):
    """(primeiro, ultimo) indice de pc cujo inicio cai no bloco [ini, fim], ou (None, None)."""
    if not bloco:
        return None, None
    ks = [k for k, p in enumerate(pc) if bloco[0] - 0.05 <= p["ini"] < bloco[1]]
    return (ks[0], ks[-1]) if ks else (None, None)


def encaixa(proj, peca, de, ate, cena_json, avisos):
    cmd = [PY, str(Path(__file__).parent / "encaixar.py"), str(proj), peca, "--de", de, "--json", json.dumps(cena_json, ensure_ascii=False)]
    if ate:
        cmd += ["--ate", ate]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        avisos.append(f"{peca} nao entrou: {(r.stdout + r.stderr).strip().splitlines()[-1] if (r.stdout + r.stderr).strip() else 'erro'}")
        return False
    for ln in r.stdout.splitlines():
        if "⚠" in ln:
            avisos.append(f"{peca}: {ln.strip(' ⚠')}")
    return True


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("projeto")
    ap.add_argument("--formato", required=True, choices=["reels-15", "reels-30", "criativo-longo"])
    ap.add_argument("--com-fundo", action="store_true", help="liga a cena 'fundo' (recorte da pessoa, RVM); padrao: desligado")
    a = ap.parse_args()
    proj = Path(a.projeto).resolve()
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import protocolo                                     # briefing + referência antes do plano (ou automático explícito)
    sem_conversa = protocolo.exige_briefing(proj)
    pre = le_json(SKILL / "cenas" / f"plano-padrao-{a.formato}.json")
    if not (proj / "palavras_corte.json").exists():
        sys.exit("✖ falta palavras_corte.json: rode cortar.py antes")
    if not (proj / "rosto.json").exists():
        sys.exit("✖ falta rosto.json: rode rosto.py antes")
    pc = le_json(proj / "palavras_corte.json")
    if len(pc) < 5:
        sys.exit("✖ fala curta demais (menos de 5 palavras) para o plano padrao")
    try:
        arq = arquivo_do_corte(proj)
        arq = arq if arq.exists() else None
    except Exception:
        arq = None
    fim = pc[-1]["fim"]
    avisos, pecas = [], []
    blocos = blocos_do_corte(proj)                       # criativo por blocos: {papel: [ini, fim]} (vazio = um arquivo so)

    base = {"formato_lote": a.formato, "extras": [], "cenas": [], "som": dict(pre["som"]),
            "legenda": dict(pre["legenda"]), "camera_viva": pre["camera_viva"], "automatico": sem_conversa}
    if (proj / "plano.json").exists():
        (proj / "plano.anterior.json").write_text((proj / "plano.json").read_text(encoding="utf-8"), encoding="utf-8")
    grava_json(proj / "plano.json", base)

    # gancho: frase de abertura (primeiras palavras, ate o fim da primeira frase se couber)
    g = pre["gancho"]
    _, ult_g = indices_no_bloco(pc, blocos.get("gancho"))
    teto_g = min(len(pc), g["max_palavras"], (ult_g + 1) if ult_g is not None else len(pc))
    dura_g = g["dura"]
    if blocos.get("gancho"):                             # o titulo do gancho nao passa para o meio
        dura_g = max(1.2, min(dura_g, blocos["gancho"][1] - pc[0]["ini"]))
    j = 0
    while j + 1 < teto_g and not re.search(r"[.!?…]$", pc[j]["w"]):
        j += 1
    while j > 2 and norm(pc[j]["w"]) in VAZIAS | NEGACOES and not fim_de_frase(pc[j]["w"]):
        j -= 1                                           # nao termina em artigo/preposicao/negacao pendurada
    marca = escolhe_enfase(pc, arq, 0, j)
    if encaixa(proj, "gancho", ancora(pc, 0), f"{pc[0]['ini'] + dura_g:.3f}",
               {"texto": texto_de(pc, 0, j, marca), "ancoras": {"entra": ancora(pc, 0)}}, avisos):
        pecas.append(("gancho", pc[0]["ini"], pc[0]["ini"] + dura_g))

    # destaques: palavras de enfase do meio, espacadas
    d = pre["destaque"]
    if blocos.get("meio"):                               # so dentro do meio, com 1 s de folga de cada emenda
        d_ini = max(d["inicio_min_s"] if not blocos.get("gancho") else 0.0, blocos["meio"][0] + 1.0)
        util = blocos["meio"][1] - 1.0 - d_ini
    else:
        d_ini = d["inicio_min_s"]
        util = fim - d["fim_folga_s"] - d["inicio_min_s"]
    n_dest = 0 if util < 3 else min(pre["destaques_max"], 1 + int(util // 10) if pre["destaques_max"] > 1 else 1)
    n_dest = min(n_dest, pre["pecas_max"] - 1 - 1)
    feitos = 0
    for q in range(n_dest):
        a0 = d_ini + util * q / max(1, n_dest)
        a1 = d_ini + util * (q + 1) / n_dest
        lo = next((k for k, p in enumerate(pc) if p["ini"] >= a0), None)
        hi = max((k for k, p in enumerate(pc) if p["fim"] <= a1), default=None)
        if lo is None or hi is None or hi < lo:
            continue
        k = escolhe_enfase(pc, arq, lo, hi)
        if k is None:
            continue
        i0, i1 = janela_destaque(pc, k, d["max_palavras"], d["max_chars"])
        if any(abs(pc[k]["ini"] - (p[1] + p[2]) / 2) < pre["entre_pecas_s"] / 2 + 0.5 for p in pecas):
            continue
        de_t = pc[i0]["ini"]
        if any(de_t < p[2] + 1.0 and de_t + d["dura"] > p[1] - 1.0 for p in pecas):
            continue
        if encaixa(proj, "destaque", ancora(pc, i0), f"{de_t + d['dura']:.3f}",
                   {"texto": texto_de(pc, i0, i1, k), "ancoras": {"entra": ancora(pc, i0)}}, avisos):
            pecas.append(("destaque", de_t, de_t + d["dura"]))
            feitos += 1

    # CTA: so com chamada dita nos ultimos X% da fala
    c = pre["cta"]
    if blocos.get("cta"):                                # o bloco de CTA inteiro vale (CVI de 8 a 15 s)
        corte_t = blocos["cta"][0] - 0.05
    else:
        corte_t = fim - (fim - pc[0]["ini"]) * c["so_nos_ultimos_pct"] / 100
    kc = next((k for k, p in enumerate(pc) if p["ini"] >= corte_t and norm(p["w"]) in CHAMADAS), None)
    if kc is not None:
        i0 = kc
        for back in (1, 2):                                # "me chama", "clica no link": ate 2 palavras antes, na mesma frase
            if kc - back >= 0 and not fim_de_frase(pc[kc - back]["w"]) and pc[kc - back]["ini"] >= corte_t - 0.5:
                i0 = kc - back
            else:
                break
        i1 = i0
        while i1 + 1 < len(pc) and i1 - i0 + 1 < c["max_palavras"] and not fim_de_frase(pc[i1]["w"]):
            i1 += 1
        while (i1 > i0 + 1 and norm(pc[i1]["w"]) in VAZIAS and not fim_de_frase(pc[i1]["w"])
               and norm(pc[i1 - 1]["w"]) != "saiba"):     # nao termina pendurado ("clica no"), mas "Saiba mais" fica inteiro
            i1 -= 1
        de_t = pc[i0]["ini"]
        if all(de_t >= p[2] + 0.5 for p in pecas):
            if encaixa(proj, "cta", ancora(pc, i0), None, {"texto": texto_de(pc, i0, i1)}, avisos):
                pecas.append(("cta", de_t, de_t + c["dura"]))
    else:
        avisos.append("sem chamada na fala: sem CTA (nao invento)")

    plano = le_json(proj / "plano.json")
    plano.update({k: base[k] for k in ("formato_lote", "som", "legenda", "camera_viva", "automatico")})
    if a.com_fundo:
        plano["cenas"].insert(0, {"tipo": "fundo", "de": 0, "ate": round(fim + 0.8, 3), "cenario": "estudio-escuro",
                                  "modo": "efeito", "camada": 0, "esconde_legenda": False})
    if blocos:
        plano["blocos_lote"] = {k: [round(v[0], 3), round(v[1], 3)] for k, v in blocos.items()}
    plano["avisos_plano_padrao"] = avisos
    grava_json(proj / "plano.json", plano)
    nomes = ", ".join(f"{t} {x:.1f}s" for t, x, _ in pecas) or "nenhuma peca"
    if blocos:
        nomes += " · blocos " + " + ".join(f"{k} {v[1] - v[0]:.1f}s" for k, v in blocos.items())
    print(f"✓ plano padrao {a.formato}: {nomes}" + (" + fundo (RVM ligado)" if a.com_fundo else " · sem fundo (RVM desligado)") + f" → {proj / 'plano.json'}")
    for av in avisos:
        print("  ⚠", av)


if __name__ == "__main__":
    main()
