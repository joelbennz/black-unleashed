"""CLONAR ESTRUTURA: leva o esqueleto de um criativo decomposto (decompor-criativo) para a fala do dono.

Uso:  python3 clonar_estrutura.py <projeto> <pasta-da-decomposicao | TIMELINE.md> [--modo papel|proporcional]
Pré-requisitos: o projeto já passou por transcrever + cortar (tem palavras_corte.json). A referência tem TIMELINE.md
com a seção 3 (fala por frase) e a seção 4 (eventos por sistema) preenchidas pelo agente.

O que faz (só lê e escreve no projeto; não renderiza):
  · lê os eventos da referência (tempo, sistema, o que entra, palavra que dispara) e o ritmo dela;
  · leva cada evento para o tempo equivalente na fala do dono. Modo `papel` (padrão): os blocos da referência vêm da tabela
    "Estrutura do argumento" do ANALISE.md e os nossos do `papel` de cada trecho do trechos.json (gancho, promessa, problema,
    virada, prova, chamada); o evento vai para o bloco de mesmo papel, na mesma posição relativa. Sem par: proporcional à
    duração. Depois cai no início da palavra forte (4+ letras) mais próxima, num raio de 0,8 s;
  · grava <projeto>/esqueleto.json (batidas para o monta_cena() da direção) e <projeto>/esqueleto.md (tabela lado a lado
    referência × nosso, para o storyboard e o ticket).
Não copia fala, marca nem imagem do concorrente: copia tempos, sistemas e o tipo de palavra que dispara. O texto de cada peça
sai da fala do dono (coluna `palavra_nossa`).
"""
import json
import re
import sys
from pathlib import Path


def ler_tabela(texto, titulo):
    """Linhas (listas de células) da primeira tabela depois do cabeçalho que começa com `titulo`."""
    linhas, dentro, achou_tabela = [], False, False
    for ln in texto.splitlines():
        if ln.startswith("## "):
            if dentro and achou_tabela:
                break
            dentro = ln[3:].strip().startswith(titulo)
            continue
        if not dentro:
            continue
        if ln.startswith("|"):
            achou_tabela = True
            cel = [c.strip() for c in ln.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-+:?", c) for c in cel if c):
                continue
            linhas.append(cel)
        elif achou_tabela and ln.strip() and not ln.startswith(">"):
            break
    return linhas[1:] if linhas else []  # tira o cabeçalho


def num(s):
    m = re.search(r"-?\d+(?:[.,]\d+)?", s or "")
    return float(m.group(0).replace(",", ".")) if m else None


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    modo = "papel"
    if "--modo" in sys.argv:
        modo = sys.argv[sys.argv.index("--modo") + 1]
        args = [a for a in args if a != modo]
    if len(args) < 2:
        print(__doc__)
        sys.exit(2)
    proj, ref = Path(args[0]), Path(args[1])
    tl = ref / "TIMELINE.md" if ref.is_dir() else ref
    if not tl.exists():
        sys.exit(f"Não achei {tl}. Rode o decompor-criativo antes (skill do Espião).")
    pc_path = proj / "palavras_corte.json"
    if not pc_path.exists():
        sys.exit(f"Não achei {pc_path}. Rode transcrever.py e cortar.py no bruto do dono antes.")

    texto = tl.read_text(encoding="utf-8")
    eventos = []
    for c in ler_tabela(texto, "4."):
        if len(c) < 4 or num(c[0]) is None:
            continue
        eventos.append({"t_ref": num(c[0]), "sistema": c[1], "o_que": c[2], "palavra_ref": c[3]})
    if not eventos:
        sys.exit("A seção 4 da TIMELINE está vazia. Preencha os eventos por sistema (passo 2 do decompor-criativo) antes de clonar.")
    frases = [(num(c[0]), num(c[1]), c[2]) for c in ler_tabela(texto, "3.") if len(c) >= 3 and num(c[0]) is not None]
    dur_ref = num(re.search(r"Duração\s*\|\s*([\d.,]+)", texto).group(1)) if re.search(r"Duração\s*\|\s*([\d.,]+)", texto) else None
    if not dur_ref:
        dur_ref = max([f[1] for f in frases if f[1]] + [e["t_ref"] for e in eventos]) + 0.5

    pal = json.loads(pc_path.read_text(encoding="utf-8"))
    pal = [p for p in pal if p.get("w")]
    dur_nossa = max(p["fim"] for p in pal)

    # blocos de papel. Referência: tabela "Estrutura do argumento" do ANALISE.md (Bloco, De, Até). Nosso: o `papel` de cada
    # trecho do trechos.json (as palavras trazem o id do trecho). Cada evento vai para o bloco de mesmo papel do nosso lado,
    # na mesma posição relativa; os trechos do mesmo papel contam como um bloco só (emendados na ordem).
    def canon(rot):
        r = (rot or "").lower()
        for c, chaves in (("chamada", ("cta", "chamada")), ("gancho", ("gancho", "abertura")), ("promessa", ("promessa",)),
                          ("problema", ("problema", "dor")), ("prova", ("prova", "demonstra", "resultado", "depoimento")),
                          ("virada", ("virada", "mecanismo", "explica", "passo", "solu", "como"))):
            if any(k in r for k in chaves):
                return c
        return None

    analise = tl.parent / "ANALISE.md"
    blocos_ref = []
    if analise.exists():
        for c in ler_tabela(analise.read_text(encoding="utf-8"), "Estrutura do argumento"):
            if len(c) >= 3 and num(c[1]) is not None and num(c[2]) is not None and canon(c[0]):
                blocos_ref.append((canon(c[0]), num(c[1]), num(c[2])))

    papel_de = {}
    tr = proj / "trechos.json"
    if tr.exists():
        d = json.loads(tr.read_text(encoding="utf-8"))
        for x in (d.get("trechos", []) if isinstance(d, dict) else d):
            papel_de[x.get("id")] = canon(x.get("papel"))
    corridas = {}                                   # papel -> [(ini, fim), ...] na ordem
    for q in pal:
        pp = papel_de.get(q.get("trecho"))
        if not pp:
            continue
        lst = corridas.setdefault(pp, [])
        if lst and lst[-1][2] == q.get("trecho"):
            lst[-1] = (lst[-1][0], q["fim"], lst[-1][2])
        elif lst and abs(q["ini"] - lst[-1][1]) < 0.6:
            lst[-1] = (lst[-1][0], q["fim"], q.get("trecho"))
        else:
            lst.append((q["ini"], q["fim"], q.get("trecho")))

    def no_bloco_nosso(pp, x):
        cs = corridas[pp]
        tot = sum(f - i for i, f, _ in cs)
        alvo = x * tot
        for i, f, _ in cs:
            if alvo <= f - i:
                return i + alvo
            alvo -= f - i
        return cs[-1][1]

    if modo == "papel" and not (blocos_ref and corridas):
        print("AVISO: sem a tabela 'Estrutura do argumento' no ANALISE.md ou sem `papel` no trechos.json; caí no modo proporcional.")
        modo = "proporcional"

    def leva(t):
        if modo == "papel":
            cands = [bl for bl in blocos_ref if bl[1] <= t <= bl[2] and bl[0] in corridas]
            if cands:
                pp, a, b = min(cands, key=lambda bl: bl[2] - bl[1])     # o bloco mais estreito que contém o evento
                return no_bloco_nosso(pp, (t - a) / (b - a) if b > a else 0.0), pp
        return t * dur_nossa / dur_ref, None

    def forte(alvo):
        """Palavra mais próxima, preferindo as de 4+ letras num raio de 0,8 s (batida não cai em "é", "de", "no")."""
        perto = [q for q in pal if abs(q["ini"] - alvo) <= 0.8 and len(re.sub(r"\W", "", q["w"])) >= 4]
        return min(perto or pal, key=lambda q: abs(q["ini"] - alvo))

    batidas = []
    for e in eventos:
        alvo, bloco = leva(e["t_ref"])
        p = forte(alvo)
        antes = e["t_ref"] < 0.3 and "antes" in e["palavra_ref"].lower()
        batidas.append({
            "t_ref": e["t_ref"], "sistema": e["sistema"], "o_que_ref": e["o_que"], "palavra_ref": e["palavra_ref"],
            "t": 0.0 if antes else round(p["ini"], 2), "palavra_nossa": "(antes da fala)" if antes else p["w"],
            "trecho": p.get("trecho"), "bloco": bloco or "(proporcional)",
        })
    br = [list(bl) for bl in blocos_ref]
    bn = {k: [(i, f) for i, f, _ in v] for k, v in corridas.items()}
    batidas.sort(key=lambda b: b["t"])

    ts = sorted({b["t"] for b in batidas} | {0.0, round(dur_nossa, 2)})
    maior_vao = max(b - a for a, b in zip(ts, ts[1:]))
    tipos = sorted({b["sistema"] for b in batidas})
    out = {
        "referencia": str(tl), "modo": modo, "dur_ref": dur_ref, "dur_nossa": round(dur_nossa, 2),
        "blocos_ref": br, "blocos_nossos": bn, "tipos": tipos, "maior_vao": round(maior_vao, 2), "batidas": batidas,
    }
    (proj / "esqueleto.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    md = [f"# Esqueleto clonado · {proj.name}", "", f"Referência: `{tl}` · modo `{modo}` · {dur_ref:.1f} s → {dur_nossa:.1f} s", "",
          "| Ref (s) | Sistema | O que entra (ref) | Palavra ref | Nosso (s) | Palavra do dono |", "|--:|---|---|---|--:|---|"]
    for b in batidas:
        md.append(f"| {b['t_ref']:.1f} | {b['sistema']} | {b['o_que_ref'][:70]} | {b['palavra_ref']} | {b['t']:.2f} | {b['palavra_nossa']} |")
    md += ["", f"Tipos de sistema: {len(tipos)} · maior vão entre batidas: {maior_vao:.1f} s"]
    (proj / "esqueleto.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    print(f"esqueleto: {len(batidas)} batidas, {len(tipos)} sistemas, maior vão {maior_vao:.1f} s, modo {modo}")
    print(f"gravado: {proj/'esqueleto.json'} · {proj/'esqueleto.md'}")
    if maior_vao > 3.2:
        print(f"AVISO: vão de {maior_vao:.1f} s > 3,2 s. A referência é mais lenta que a régua de densidade: complete com "
              "batidas da direção (marca-texto, chip, punch-in) até o portão passar. A régua vence o clone.")
    if len(tipos) < 6:
        print(f"AVISO: só {len(tipos)} sistemas na referência; o portão pede 6+ tipos de peça. Complete na direção.")


if __name__ == "__main__":
    main()
