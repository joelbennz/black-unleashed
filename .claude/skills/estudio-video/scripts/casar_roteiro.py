"""Casa a transcrição dos brutos com o roteiro, uma linha por fala, e já escreve o trechos.json do cortar.py.

Feito para VSL longa gravada em várias tomadas: o plano de corte sai em minutos depois dos brutos.

Uso:
  python casar_roteiro.py molde <pacote.md> <projeto>
      Lê as tabelas linha a linha do pacote de edição (parte 1: colunas "# | Fala | ...") e grava
      <projeto>/roteiro-linhas.json: id, bloco, fala, âncoras de começo e fim, marcações (T…/U…/K-…) e tipo
      (fala · sem-fala · opcional). Rode de novo sempre que o pacote mudar.
  python casar_roteiro.py casar <projeto> [--min 0.72] [--pausa-fim 1.2]
      Lê <projeto>/roteiro-linhas.json e todas as transcrições do projeto (transcricao.json = fonte "principal",
      transcricao-<fonte>.json = as outras, do transcrever.py --fonte). Para cada linha acha todas as tomadas
      (o começo da fala no texto transcrito) e fica com a ÚLTIMA tomada completa (achou o fim da fala).
      Grava <projeto>/trechos.json (contrato do cortar.py, na ordem do roteiro), <projeto>/casamento.json (todas
      as tomadas de cada linha, com nota) e <projeto>/plano-corte.md (a tabela que vai para a nota do pacote).
      Linha não achada ou só com tomada incompleta sai marcada ⚠️ para o agente decidir na mão.

O casamento compara palavras normalizadas (sem acento, sem pontuação, minúsculas) com SequenceMatcher numa janela
do tamanho da âncora. Fala com "…" no pacote é resumo: vale o pedaço antes do "…" como começo e o pedaço depois do
último "…" como fim. Sem âncora de fim, a fala acaba na pausa >= --pausa-fim ou no começo da linha seguinte.
Nunca corta negação: o trecho vai da primeira à última palavra da fala, e o cortar.py só tira pausa e respiro.
"""
import argparse
import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from comum import grava_json, le_json  # noqa: E402

ID_LINHA = re.compile(r"^\|\s*([A-Z]{1,2}\d{1,2}[a-z]?|L[B-D])\b\s*(🔁)?\s*\|([^|]*)\|(.*)$")
MARCA = re.compile(r"\*\*((?:T|U)\d{1,2})\*\*|`(K-[A-Z]+)`")
ASPAS = re.compile(r"[\"“]([^\"”]+)[\"”]")


def normaliza(txt):
    t = unicodedata.normalize("NFD", txt.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = re.sub(r"\[[^\]]*\]", " ", t)                  # [PRODUTO DA DEMO], [F6]: placeholder não é fala
    return re.findall(r"[a-z0-9]+", t)


def ancoras(fala):
    """Pedaços citados da fala → (começo, fim, completa). Fim vazio quando a fala termina em "…"."""
    fala = re.sub(r'\s*/\s*\*\*\[B\]\*\*[^"”]*', "", fala)   # A/B da história: grava-se a A (recomendada)
    fora = re.sub(r"\([^)]*\)", " ", fala)                    # nota entre parênteses não é fala...
    if ASPAS.search(fora):                                     # ...a não ser que a fala inteira esteja nela (C1)
        fala = fora
    pedacos = [p.strip() for p in ASPAS.findall(fala)]
    if not pedacos:
        return [], [], False
    texto = " / ".join(pedacos)
    partes = re.split(r"…|\.\.\.", texto)
    ini = normaliza(partes[0])[:7]
    termina_aberta = bool(re.search(r"(…|\.\.\.)\s*[\"”]?\s*$", pedacos[-1]))
    fim = [] if termina_aberta else normaliza(partes[-1])[-6:]
    completa = len(partes) == 1
    return ini, fim, completa


def cmd_molde(pacote, proj):
    linhas, bloco = [], ""
    for ln in Path(pacote).read_text(encoding="utf-8").splitlines():
        if ln.startswith("#"):
            bloco = ln.lstrip("# ").strip()
            continue
        m = ID_LINHA.match(ln)
        if not m:
            continue
        lid, variante, fala, resto = m.group(1), m.group(2), m.group(3).strip(), m.group(4)
        if lid in {"LA"}:                                  # LA = "= L00 a L09", não é linha de fala
            continue
        if variante:                                       # 🔁 COM/SEM: grava-se a COM
            fala = re.sub(r"\*\*SEM:\*\*.*$", "", fala)
        marcas = sorted({a or b for a, b in MARCA.findall(resto)})
        ini, fim, completa = ancoras(fala)
        tipo = "fala" if ini else "sem-fala"
        if "(opcional)" in fala or "só se o dono gravar" in resto:
            tipo = "opcional" if ini else tipo
        n_pal = len(normaliza(" ".join(ASPAS.findall(fala)))) if completa else None
        linhas.append({"id": lid, "bloco": bloco, "fala": fala, "ancora_ini": ini, "ancora_fim": fim,
                       "fala_inteira": completa, "n_palavras": n_pal, "marcacao": marcas, "tipo": tipo})
    for x in linhas:                                       # duas linhas que começam igual (lead B e OF2)
        x["comeca_igual"] = [y["id"] for y in linhas if y is not x and x["ancora_ini"]
                             and y["ancora_ini"][:5] == x["ancora_ini"][:5]]
    Path(proj).mkdir(parents=True, exist_ok=True)
    grava_json(Path(proj) / "roteiro-linhas.json", {"pacote": str(pacote), "linhas": linhas})
    n = sum(1 for x in linhas if x["tipo"] != "sem-fala")
    print(f"{len(linhas)} linhas ({n} com fala) → {Path(proj) / 'roteiro-linhas.json'}")


def carrega_fontes(proj):
    fontes = {}
    for f in sorted(Path(proj).glob("transcricao*.json")):
        nome = f.stem
        if nome in {"transcricao_do_corte"}:
            continue
        chave = "principal" if nome == "transcricao" else nome.split("-", 1)[1]
        pal = le_json(f)["palavras"]
        fontes[chave] = [{"w": p["w"], "n": (normaliza(p["w"]) or [""])[0], "ini": p["ini"], "fim": p["fim"]}
                         for p in pal]
    return fontes


def acha(alvo, pal, de=0, ate=None, minimo=0.72):
    """Todas as posições em pal[de:ate] onde a sequência alvo aparece (nota >= minimo), sem sobreposição."""
    if not alvo:
        return []
    ate = len(pal) if ate is None else min(ate, len(pal))
    n, achados, i = len(alvo), [], de
    seq = [p["n"] for p in pal]
    while i <= ate - max(1, n - 1):
        melhor, mj = 0.0, None
        for larg in (n - 1, n, n + 1):
            if larg < 1 or i + larg > ate:
                continue
            r = difflib.SequenceMatcher(None, alvo, seq[i:i + larg], autojunk=False).ratio()
            if r > melhor:
                melhor, mj = r, i + larg
        if melhor >= minimo and seq[i] and (seq[i] == alvo[0] or melhor >= 0.85):
            ini = next((p for p in range(i, min(i + 3, mj)) if seq[p] == alvo[0]), i)   # a janela pode ter
            achados.append((ini, mj, round(melhor, 2)))                                # pegado 1 palavra antes
            i = mj
        else:
            i += 1
    return achados


def fim_por_pausa(pal, i, limite, pausa):
    j = i
    while j + 1 < limite and pal[j + 1]["ini"] - pal[j]["fim"] < pausa:
        j += 1
    return j


def cmd_casar(proj, minimo, pausa):
    proj = Path(proj)
    rot = le_json(proj / "roteiro-linhas.json")["linhas"]
    fontes = carrega_fontes(proj)
    if not fontes:
        sys.exit(f"nenhuma transcricao*.json em {proj}: rode transcrever.py antes")
    falas = [x for x in rot if x["tipo"] != "sem-fala"]
    # começos de todas as linhas em todas as fontes (servem de fronteira para quem não tem âncora de fim)
    comecos = {f: sorted(i for x in falas for i, _, _ in acha(x["ancora_ini"], pal, minimo=minimo))
               for f, pal in fontes.items()}
    casamento, trechos = [], []
    for x in falas:
        tomadas = []
        for f, pal in fontes.items():
            for i, j, nota in acha(x["ancora_ini"], pal, minimo=minimo):
                prox = next((c for c in comecos[f] if c >= j), len(pal))
                k, completa = None, False
                if x["ancora_fim"]:
                    # o começo de outra linha pode casar dentro desta (L03 tem os nomes do N5): o fim procura
                    # até o tamanho esperado da fala, não só até o próximo começo
                    alcance = int(x["n_palavras"] * 1.5) + 4 if x.get("n_palavras") else 80
                    fins = acha(x["ancora_fim"], pal, de=i, ate=max(prox + 2, i + alcance), minimo=minimo)
                    if fins:
                        k, completa = fins[0][1] - 1, True
                if k is None:
                    k = fim_por_pausa(pal, max(i, j - 1), prox, pausa)
                    completa = not x["ancora_fim"] and (k + 1 >= prox or pal[min(k + 1, len(pal) - 1)]["ini"]
                                                        - pal[k]["fim"] >= pausa)
                tomadas.append({"fonte": f, "i": i, "k": k, "de": round(pal[i]["ini"], 2),
                                "ate": round(pal[k]["fim"], 2), "nota": nota, "completa": completa,
                                "texto": " ".join(p["w"] for p in pal[i:k + 1])})
        boas = [t for t in tomadas if t["completa"]]
        escolhida = (boas or tomadas or [None])[-1]
        aviso = "" if boas else ("⚠️ só tomada incompleta" if tomadas else "⚠️ não achada")
        if tomadas and x.get("comeca_igual"):
            aviso = (aviso + " · " if aviso else "") + f"⚠️ começa igual a {', '.join(x['comeca_igual'])}: conferir"
        casamento.append({"id": x["id"], "tomadas": tomadas, "escolhida": escolhida, "aviso": aviso})
        if escolhida:
            trechos.append({"id": x["id"], "fonte": escolhida["fonte"], "de": escolhida["de"],
                            "ate": escolhida["ate"], "papel": x["bloco"], "fala": escolhida["texto"],
                            "motivo": f"última tomada {'completa' if boas else 'achada'} de {len(tomadas)}"})
    # fontes extras para o cortar.py: caminho do arquivo vem do dica/fontes.json se existir
    extras = le_json(proj / "fontes.json") if (proj / "fontes.json").exists() else {}
    grava_json(proj / "trechos.json", {"fontes": extras, "trechos": trechos})
    grava_json(proj / "casamento.json", casamento)
    escreve_tabela(proj, rot, casamento)
    faltam = [c["id"] for c in casamento if c["aviso"]]
    print(f"{len(trechos)}/{len(falas)} linhas casadas → trechos.json · plano-corte.md")
    if faltam:
        print("conferir na mão:", ", ".join(faltam))


def escreve_tabela(proj, rot, casamento):
    por_id = {c["id"]: c for c in casamento}
    out = ["| # | Trecho do roteiro | Arquivo · tomada | Entra (s) | Sai (s) | Marcação (K/T) | Obs. |",
           "|---|---|---|---|---|---|---|"]
    bloco = None
    for x in rot:
        if x["bloco"] != bloco:
            bloco = x["bloco"]
            out.append(f"| | **{bloco.replace('|', '/')}** | | | | | |")
        c = por_id.get(x["id"])
        marca = " ".join(f"`{m}`" for m in x["marcacao"]) or "—"
        fala = x["fala"].replace("|", "/")[:90]
        if x["tipo"] == "sem-fala":
            out.append(f"| {x['id']} | {fala} | — | — | — | {marca} | sem fala (motion/corte) |")
            continue
        e = c["escolhida"] if c else None
        if not e:
            out.append(f"| {x['id']} | {fala} | — | | | {marca} | {c['aviso'] if c else '⚠️'} |")
            continue
        n = len(c["tomadas"])
        out.append(f"| {x['id']} | {fala} | {e['fonte']} · {n} tomada{'s' if n > 1 else ''} | {e['de']:.2f} | "
                   f"{e['ate']:.2f} | {marca} | {c['aviso'] or 'ok'} |")
    (proj / "plano-corte.md").write_text("\n".join(out) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("molde")
    m.add_argument("pacote")
    m.add_argument("projeto")
    c = sub.add_parser("casar")
    c.add_argument("projeto")
    c.add_argument("--min", type=float, default=0.72)
    c.add_argument("--pausa-fim", type=float, default=1.2)
    a = ap.parse_args()
    if a.cmd == "molde":
        cmd_molde(a.pacote, a.projeto)
    else:
        cmd_casar(a.projeto, a.min, a.pausa_fim)


if __name__ == "__main__":
    main()
