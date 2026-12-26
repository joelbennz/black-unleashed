"""Junta blocos gravados separados (modelo Oxigênio: gancho + meio + CTA) num projeto só, sem conversa.

Uso: python juntar_blocos.py <projeto> [--gancho g.mp4 --meio m.mp4 [--meio m2.mp4] [--cta cta.mp4]] [--cache PASTA] [--dica "..."]
Sem --gancho/--meio, lê <projeto>/blocos.pedido.json ([["gancho", "/caminho/g.mp4"], ["meio", ...], ["cta", ...]], na
ordem em que entram no vídeo; o lote_criativos.py grava esse arquivo a partir do combinacoes.csv). O meio pode vir em
várias partes (corpo gravado em dois pedaços): cada uma vira um trecho "meio-1", "meio-2"..., todas com papel "meio".

O que grava (o resto do fluxo segue igual: cortar.py, conferir_corte.py, rosto.py, plano_padrao.py):
  · transcricao.json (o primeiro bloco, a fonte "principal") e transcricao-<papel>.json (os outros);
  · trechos.json: um trecho por bloco, o arquivo inteiro, com "papel" = gancho/meio/cta (contrato com o
    plano_padrao.py). O cortar.py tira as pausas
    de cada bloco e junta na ordem; o corte.json guarda onde cada papel começa e termina (o plano padrão usa isso);
  · blocos.json (por último: é o sinal de pronto da etapa), com tamanho e data de cada bloco usado.
Cache: um bloco aparece em vários criativos (o mesmo corpo em 10); com --cache cada arquivo é transcrito uma vez só
(chave = caminho + tamanho + data do arquivo + dica) e copiado para cada projeto. Dois processos com o mesmo bloco não
transcrevem em dobro (trava por bloco). Duração: a que a história pede; o lote escolhe o formato do plano pela duração
do corte (reels-15, reels-30 ou criativo-longo).
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

try:
    import fcntl
except ImportError:                                      # Windows: sem trava (o pior caso é transcrever duas vezes)
    fcntl = None

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from comum import grava_json, le_json  # noqa: E402

PAPEIS = ("gancho", "meio", "cta")


def duracao(caminho):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(caminho)],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        sys.exit(f"✖ não consegui ler a duração de {caminho}")


def chave_cache(caminho, dica):
    st = Path(caminho).stat()
    h = hashlib.sha1(f"{Path(caminho).resolve()}|{st.st_size}|{int(st.st_mtime)}|{dica or ''}".encode()).hexdigest()[:10]
    return f"{Path(caminho).stem}-{h}"


def transcreve(caminho, destino, cache, dica):
    """Grava a transcrição de `caminho` em `destino`, pelo cache se houver."""
    cmd_base = [sys.executable, str(AQUI / "transcrever.py"), str(caminho)]
    extra = ["--dica", dica] if dica else []
    if not cache:
        tmp = destino.parent / f".transcrevendo-{destino.stem}"
        r = subprocess.run(cmd_base + [str(tmp), *extra])
        if r.returncode != 0:
            sys.exit(f"✖ transcrição falhou: {caminho}")
        shutil.move(str(tmp / "transcricao.json"), destino)
        shutil.rmtree(tmp, ignore_errors=True)
        return False
    pasta = Path(cache) / chave_cache(caminho, dica)
    pasta.mkdir(parents=True, exist_ok=True)
    pronto = pasta / "transcricao.json"
    with open(pasta / ".lock", "w") as lk:
        if fcntl:
            fcntl.flock(lk, fcntl.LOCK_EX)
        usou = pronto.exists()
        if not usou:
            r = subprocess.run(cmd_base + [str(pasta), *extra])
            if r.returncode != 0 or not pronto.exists():
                sys.exit(f"✖ transcrição falhou: {caminho}")
    shutil.copy(pronto, destino)
    return usou


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("projeto")
    ap.add_argument("--gancho", help="arquivo do bloco de gancho")
    ap.add_argument("--meio", action="append", help="arquivo do meio (repita para um meio em várias partes)")
    ap.add_argument("--cta", help="arquivo do bloco de CTA (opcional)")
    ap.add_argument("--cache", help="pasta do cache de transcrição (o lote usa <lote>/.blocos-cache)")
    ap.add_argument("--dica", help="nomes de marca e termos, separados por vírgula")
    a = ap.parse_args()
    proj = Path(a.projeto).resolve()
    proj.mkdir(parents=True, exist_ok=True)
    if a.gancho or a.meio:
        if not (a.gancho and a.meio):
            sys.exit("✖ precisa de --gancho e --meio (o --cta é opcional)")
        blocos = [["gancho", str(Path(a.gancho).resolve())]] + [["meio", str(Path(m).resolve())] for m in a.meio]
        blocos += [["cta", str(Path(a.cta).resolve())]] if a.cta else []
        (proj / "blocos.pedido.json").write_text(json.dumps(blocos, ensure_ascii=False, indent=1), encoding="utf-8")
    elif (proj / "blocos.pedido.json").exists():
        blocos = le_json(proj / "blocos.pedido.json")
    else:
        sys.exit("✖ sem blocos: passe --gancho/--meio/--cta ou grave <projeto>/blocos.pedido.json")
    if len(blocos) < 2:
        sys.exit("✖ um bloco só não precisa de junção: ponha o vídeo direto na pasta do lote")
    papeis = [p for p, _ in blocos]
    if papeis[0] != "gancho" or any(p not in PAPEIS for p in papeis) or papeis.count("gancho") > 1 or papeis.count("cta") > 1:
        sys.exit(f"✖ blocos fora do contrato (um gancho primeiro, meio em uma ou mais partes, no máximo um cta): {papeis}")
    for _, c in blocos:
        if not Path(c).exists():
            sys.exit(f"✖ bloco não encontrado: {c}")
    dica = a.dica
    if not dica and (proj / "dica.txt").exists():
        dica = (proj / "dica.txt").read_text(encoding="utf-8").strip().replace("\n", ", ")

    n_meio = papeis.count("meio")
    fontes, trechos, contagem = {}, [], {}
    for k, (papel, caminho) in enumerate(blocos):
        contagem[papel] = contagem.get(papel, 0) + 1
        tid = f"meio-{contagem[papel]}" if papel == "meio" and n_meio > 1 else papel
        fonte = "principal" if k == 0 else tid
        destino = proj / ("transcricao.json" if k == 0 else f"transcricao-{tid}.json")
        usou = transcreve(caminho, destino, a.cache, dica)
        n = len(le_json(destino).get("palavras", []))
        print(f"· {tid}: {Path(caminho).name} · {n} palavras" + (" (cache)" if usou else ""))
        if n == 0:
            sys.exit(f"✖ bloco {tid} sem fala: {caminho}")
        if k:
            fontes[fonte] = caminho
        trechos.append({"id": tid, "fonte": fonte, "de": 0.0, "ate": round(duracao(caminho), 3), "papel": papel,
                        "motivo": f"bloco {tid} ({Path(caminho).name})"})
    grava_json(proj / "trechos.json", {"fontes": fontes, "trechos": trechos, "blocos": True})
    feito = [[papel, c, Path(c).stat().st_size, int(Path(c).stat().st_mtime)] for papel, c in blocos]   # o lote confere se o bloco mudou
    tmp = proj / ".blocos.json.tmp"
    tmp.write_text(json.dumps(feito, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, proj / "blocos.json")
    bruto = sum(t["ate"] for t in trechos)
    print(f"✓ blocos juntos: {' + '.join(papeis)} · {bruto:.1f} s de bruto → {proj / 'trechos.json'} (o cortar.py junta e tira as pausas)")


if __name__ == "__main__":
    main()
