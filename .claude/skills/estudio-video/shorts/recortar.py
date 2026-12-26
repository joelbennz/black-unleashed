"""Formato 3 · passo 5: cada corte aprovado vira um projeto do Formato 1, já em pé e com a transcrição pronta.

Uso: python shorts/recortar.py <projeto> [--modo auto|rosto|quem-fala|dividida|inteiro] [--so 3]

Lê fonte/cortes.json e fonte/aprovacao.json (recusa corte que mudou depois de aprovado).
Para cada corte aprovado cria <projeto>/curtos/NN-titulo/ com:
  fonte.mp4          o trecho em 1080x1920 (shorts/enquadrar.py), recortado no quadro certo (reencodado:
                     recortar sem reencodar começa no quadro-chave anterior e desfaz o ajuste das bordas)
  transcricao.json   as palavras do trecho, tiradas da transcrição do vídeo inteiro (sem pagar outra chamada)
  corte_origem.json  de onde veio: tempo no original, título, gancho, nota, modo de enquadramento
Corte já recortado com os mesmos dados é pulado (rodar de novo retoma).
Depois: shorts/lote.py <projeto> --preparar (corte de pausas, juiz e rosto de todos).
"""
import argparse
import re
import sys
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "scripts"))
sys.path.insert(0, str(AQUI))
from candidatos import assinatura  # noqa: E402
from comum import grava_json, le_json  # noqa: E402
from enquadrar import MODOS, enquadra  # noqa: E402


def slug(txt, n=40):
    t = unicodedata.normalize("NFD", txt.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:n].strip("-") or "corte"


def pasta_do_corte(proj, c):
    return proj / "curtos" / f"{c['id']:02d}-{slug(c.get('titulo', ''))}"


def fatia(tr, de, ate):
    """Palavras e frases do trecho, com o tempo contado a partir do começo do trecho."""
    pal = [{"w": p["w"], "ini": round(p["ini"] - de, 3), "fim": round(p["fim"] - de, 3)}
           for p in tr["palavras"] if p["ini"] >= de - 1e-3 and p["fim"] <= ate + 1e-3]
    fr = [{"ini": round(max(0, f["ini"] - de), 3), "fim": round(min(ate, f["fim"]) - de, 3), "texto": f["texto"]}
          for f in tr["frases"] if f["fim"] > de and f["ini"] < ate]
    return {"texto": " ".join(p["w"] for p in pal), "palavras": pal, "frases": fr,
            "provedor": f"{tr['provedor']} (fatia de fonte/transcricao.json)", "idioma": tr["idioma"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("projeto")
    ap.add_argument("--modo", choices=MODOS, default="auto")
    ap.add_argument("--so", type=int, help="recorta só este corte (id)")
    a = ap.parse_args()
    proj = Path(a.projeto).expanduser().resolve()
    fonte = proj / "fonte"
    apr = fonte / "aprovacao.json"
    if not apr.exists():
        sys.exit("✖ nenhum corte aprovado: mostre a tabela ao usuário e rode shorts/candidatos.py --aprovar <ids>")
    apr = le_json(apr)
    cortes = {c["id"]: c for c in le_json(fonte / "cortes.json")["cortes"]}
    origem = le_json(fonte / "cortes.json")["origem"]
    tr = le_json(fonte / "transcricao.json")
    ids = [i for i in apr["ids"] if a.so in (None, i)]
    mudou = [i for i in ids if i not in cortes or assinatura(cortes[i]) != apr["assinaturas"][str(i)]]
    if mudou:
        sys.exit(f"✖ corte(s) {mudou} mudaram depois da aprovação: mostre a tabela de novo e aprove outra vez")
    feitos = []
    for i in ids:
        c = cortes[i]
        p = pasta_do_corte(proj, c)
        p.mkdir(parents=True, exist_ok=True)
        dados = {"origem": origem, "id": i, "de": c["de"], "ate": c["ate"], "titulo": c.get("titulo", ""),
                 "gancho": c.get("gancho", ""), "por_que": c.get("por_que", ""), "nota_corte": c["nota"],
                 "modo_pedido": a.modo, "aprovacao": apr["modo"]}
        velho = le_json(p / "corte_origem.json") if (p / "corte_origem.json").exists() else {}
        if (p / "fonte.mp4").exists() and {k: velho.get(k) for k in dados} == dados:
            print(f"  ✓ #{i} já recortado: {p.name}")
            feitos.append(p)
            continue
        print(f"· #{i} {c.get('titulo', '')} ({c['dur']:.0f} s)")
        rel = enquadra(origem, p / "fonte.mp4", c["de"], c["ate"] - c["de"], a.modo)
        grava_json(p / "transcricao.json", fatia(tr, c["de"], c["ate"]))
        grava_json(p / "corte_origem.json", {**dados, "enquadramento": rel})
        modos = sorted({pl["modo"] for pl in rel["planos"]}) or [rel["modo"]]
        print(f"  ✓ {p.name}: {', '.join(modos)}" + (f", {rel['trocas_quem_fala']} troca(s) de quem fala"
                                                     if rel.get("trocas_quem_fala") else ""))
        feitos.append(p)
    print(f"✓ {len(feitos)} corte(s) prontos em {proj / 'curtos'}")
    print(f"  próximo: shorts/lote.py {a.projeto} --preparar")


if __name__ == "__main__":
    main()
