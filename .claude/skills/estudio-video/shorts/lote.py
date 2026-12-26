"""Formato 3 · passos 6 a 8: roda o Formato 1 em todos os cortes, sem parar entre um e outro.

Uso:
  python shorts/lote.py <projeto> --preparar                    # corte de pausas, juiz do corte e rosto de cada um
  python shorts/lote.py <projeto> --folhas                      # folha de contato de cada plano (o agente confere)
  python shorts/lote.py <projeto> --finalizar <entrega> [--nome aula]   # render, nota e export de cada um

Aprovação "lote" (padrão): a lista de cortes que o usuário marcou vale pelos planos; o --finalizar grava o ok de
cada plano sozinho. Aprovação "plano-a-plano" (só quando o usuário pediu): o montar.py exige o ok de cada plano,
como no Formato 1. Um corte que falha não para os outros; o resumo no fim diz o que ficou para trás.
Arquivo entregue: <entrega>/<nome>-NN-titulo-v001.mp4 (nunca sobrescreve).
"""
import argparse
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SCRIPTS = AQUI.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
from comum import le_json  # noqa: E402


def roda(script, *args):
    r = subprocess.run([sys.executable, str(SCRIPTS / script), *map(str, args)], capture_output=True, text=True)
    return r.returncode == 0, (r.stdout + r.stderr).strip()


def cortes(proj):
    apr = le_json(proj / "fonte" / "aprovacao.json")
    pastas = []
    for i in apr["ids"]:
        achadas = sorted((proj / "curtos").glob(f"{i:02d}-*"))
        if achadas and (achadas[0] / "fonte.mp4").exists():
            pastas.append(achadas[0])
        else:
            print(f"  ✖ #{i}: não recortado (rode shorts/recortar.py)")
    return apr["modo"], pastas


def ultima(txt):
    linhas = [l for l in txt.splitlines() if l.strip()]
    return linhas[-1][:160] if linhas else ""


def preparar(pastas):
    resumo = []
    for p in pastas:
        ok, txt = roda("cortar.py", p / "fonte.mp4", p)
        if not ok:
            resumo.append((p.name, "✖ corte", ultima(txt)))
            continue
        cortado = ultima(txt)
        ok, txt = roda("conferir_corte.py", p)
        if not ok:
            resumo.append((p.name, "✖ juiz", ultima(txt) + "  → marque ajustes.json e rode o cortar.py desse corte"))
            continue
        ok, txt = roda("rosto.py", p)
        resumo.append((p.name, "✓" if ok else "✖ rosto", cortado if ok else ultima(txt)))
    return resumo


def folhas(pastas):
    resumo = []
    for p in pastas:
        if not (p / "plano.json").exists():
            resumo.append((p.name, "✖ sem plano", "escreva plano.json"))
            continue
        ok, txt = roda("montar.py", p, "--folha")
        folha = sorted((p / "saida").glob("*sheet*.jpg"))
        resumo.append((p.name, "✓" if ok else "✖ folha", str(folha[0]) if ok and folha else ultima(txt)))
    return resumo


def finalizar(pastas, modo, entrega, nome):
    resumo = []
    for p in pastas:
        if not (p / "plano.json").exists():
            resumo.append((p.name, "✖ sem plano", "escreva plano.json"))
            continue
        if modo == "lote":
            roda("montar.py", p, "--aprovar")     # a aprovação da lista de cortes vale pelo plano
        ok, txt = roda("montar.py", p)
        if not ok:
            resumo.append((p.name, "✖ render", ultima(txt)))
            continue
        ok, txt = roda("nota.py", p)
        nota = next((l for l in txt.splitlines() if "NOTA" in l), ultima(txt)).strip()
        if not ok:
            resumo.append((p.name, "✖ nota", nota + "  → corrija e rode --finalizar de novo"))
            continue
        ok, txt = roda("exportar.py", p, entrega, f"{nome}-{p.name}")
        resumo.append((p.name, "✓" if ok else "✖ export", f"{nota} · {ultima(txt)}"))
    return resumo


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("projeto")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--preparar", action="store_true")
    g.add_argument("--folhas", action="store_true")
    g.add_argument("--finalizar", metavar="ENTREGA")
    ap.add_argument("--nome", help="começo do nome dos arquivos (padrão: nome da pasta do projeto)")
    a = ap.parse_args()
    proj = Path(a.projeto).expanduser().resolve()
    modo, pastas = cortes(proj)
    if a.preparar:
        resumo = preparar(pastas)
    elif a.folhas:
        resumo = folhas(pastas)
    else:
        resumo = finalizar(pastas, modo, a.finalizar, a.nome or proj.name)
    for nome, st, det in resumo:
        print(f"  {st:<12} {nome:<36} {det}")
    falhas = [r for r in resumo if not r[1].startswith("✓")]
    print(f"{'✓' if not falhas else '·'} {len(resumo) - len(falhas)} de {len(resumo)} corte(s) ok")
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
