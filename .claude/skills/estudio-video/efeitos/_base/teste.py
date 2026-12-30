# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Ensaio da biblioteca: monta os 8 efeitos e as 5 legendas com o parametros.json de exemplo de cada um,
nas duas marcas de teste, em dois projetos HyperFrames (um por marca), e roda o lint (e o check, se pedido).

Uso:
  python3 teste.py --lote 1 [--folha] [--check] [--so <chave> ...]      # v1: as 9 do lote 1 nas 3 marcas de exemplos/
  python3 teste.py --lote 2 [--folha] [--area 60 140 1020 940] [--marcas prumo]   # v1: as 18 do lote 2 + a 31ª
  python3 teste.py [--bruto <corte.mp4> --recorte <pessoa.mov> --rosto <rosto.json> [--trilha <trilha.json>]]
                   [--so <chave> ...] [--so-lint] [--check]

Sem bruto, gera um bruto de ensaio (fundo, tronco e cabeça desenhados com ffmpeg, 1080 x 1920, a pessoa
balançando, com corte seco de plano aos 5 s para o zoom-through) e o recorte dele com alfa. Com bruto real
(no Mac Antigo), passe os três (e a trilha de _base/trilha.py, para o pointer-callout seguir de verdade).
Os projetos saem em efeitos/_teste/<marca>/ (fora do git). A folha de quadros sai de _base/folha.py.
"""
import argparse
import json
import math
import os
import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
EFEITOS = AQUI.parent
sys.path.insert(0, str(AQUI))
sys.path.append(str(EFEITOS.parent / "scripts"))   # caminhos.py; depois do _base, que também tem montar.py
import caminhos  # noqa: E402
ENSAIO = caminhos.ensaio()   # efeitos/_teste mora no acervo (gêmea); sem acervo, na skill como antes
import montar  # noqa: E402

LOTE1 = ["two", "print-real", "pilha-de-valor", "preco-cta", "recibo", "janela-chat", "ilha-de-edicao", "antes-depois",
         "pagina-celular"]   # v1 lote 1 (SQB-15): peca.html, sem ffmpeg no ensaio
LOTE2 = ["navegador-espiao", "documento-campos", "medidor", "orbita", "super-cerebro", "grade-time", "instalar",
         "cards-caindo", "frutos-icone", "comparacao-riscada", "selo-garantia", "cards-categoria", "perguntas",
         "frase-sobre-broll", "emo", "pastas", "lista-x-check", "vinheta-final"]   # v1 lote 2 (SQB-18)
LOTE2_FFMPEG = ["pull-back-reveal"]   # a 31ª: o snapshot pede ffmpeg (tem <video>); aqui só monta e passa o lint
CHAVES = ["pull-back-reveal", "freeze-and-label", "pointer-callout", "timeline-burn", "before-after", "zoom-through",
          "ui-world", "phone-mockup", "legendas/vitrine", "legendas/rotulo-e-peso", "legendas/uma-palavra",
          "legendas/caderno", "legendas/assinatura"]
MARCAS = {"black-unleashed": EFEITOS / "exemplos" / "marca-black-unleashed.json",
          "teste-aurora": EFEITOS / "exemplos" / "marca-teste-aurora.json",
          "prumo": EFEITOS / "exemplos" / "marca-ficticia-prumo.json"}   # v1: a Prumo é a marca do reel de teste
ROSTO_ENSAIO = {"caixa": [400, 560, 280, 340], "zona": [352, 530, 728, 930], "olhos_boca": [430, 640, 650, 860],
                "queixo": 930, "topo_cabeca": 440}
VERSAO_MIDIA = "v3"   # troque para refazer o bruto de ensaio (nada é apagado)


def ensaio(pasta):
    """Bruto e recorte desenhados: cabeça [400,560,280,340] balançando 40 px; plano B (outra cor) a partir de 5 s."""
    pasta.mkdir(parents=True, exist_ok=True)
    bruto, recorte = pasta / f"bruto-{VERSAO_MIDIA}.mp4", pasta / f"recorte-{VERSAO_MIDIA}.mov"
    if bruto.exists() and recorte.exists():
        return bruto, recorte
    dx = "40*sin(2*t)"
    caixas = [(250, 1000, 580, 920, "0x2a2a30"), (470, 880, 140, 160, "0xc89a7c"), (400, 560, 280, 340, "0xd8a888"),
              (390, 470, 300, 150, "0x3a2a20"), (450, 690, 60, 24, "0x302020"), (570, 690, 60, 24, "0x302020"),
              (490, 800, 100, 20, "0x803030")]
    pessoa = ",".join(f"drawbox=x='{x}+{dx}':y={y}:w={w}:h={h}:color={c}:t=fill" for x, y, w, h, c in caixas)
    marca_t = "drawbox=x=60:y=1840:w=36:h=36:color=white@0.7:t=fill"   # marcador fixo (ffmpeg 9: t na expressao colide com a espessura)
    montar.ff("-f", "lavfi", "-i", "color=c=0x5d7480:s=1080x1920:r=30:d=5", "-f", "lavfi", "-i",
              "color=c=0x806a52:s=1080x1920:r=30:d=7", "-filter_complex",
              f"[0]drawbox=x=0:y=0:w=1080:h=700:color=0x7d93a0:t=fill,drawbox=x=760:y=300:w=240:h=600:color=0x40525c:t=fill[a0];"
              f"[1]drawbox=x=60:y=200:w=380:h=900:color=0x9e8466:t=fill[b0];[a0][b0]concat=n=2:v=1,{pessoa},{marca_t}",
              "-c:v", "libx264", "-g", 30, "-pix_fmt", "yuv420p", bruto)
    # recorte = o bruto com alfa só onde está a pessoa (máscara branca das mesmas caixas; drawbox não escreve alfa)
    mascara = ",".join(f"drawbox=x='{x}+{dx}':y={y}:w={w}:h={h}:color=white:t=fill" for x, y, w, h, _ in caixas)
    montar.ff("-i", bruto, "-f", "lavfi", "-i", "color=c=black:s=1080x1920:r=30:d=12", "-filter_complex",
              f"[1]{mascara},format=gray[m];[0]format=yuva444p10le[v];[v][m]alphamerge", "-t", 12,
              "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", recorte)
    return bruto, recorte


def troca(v, mapa):
    if isinstance(v, str):
        return mapa.get(v, v)
    if isinstance(v, list):
        return [troca(x, mapa) for x in v]
    if isinstance(v, dict):
        return {k: troca(x, mapa) for k, x in v.items()}
    return v


def resumo_check(proj):
    r = subprocess.run(["npx", "hyperframes", "check", "--json"], cwd=proj, capture_output=True, text=True)
    try:
        d = json.loads(r.stdout[r.stdout.index("{"):])
    except ValueError:
        print(r.stdout[-2000:] + r.stderr[-2000:])
        return 1
    n = 0
    for k in ("lint", "runtime", "layout", "contrast"):
        for f in d.get(k, {}).get("findings", []):
            if f["severity"] == "info":
                continue
            n += f["severity"] == "error"
            print(f"  {k} {f['severity']} {f['code']} {f.get('selector', '')} {f.get('text', '')} {f.get('message', '')[:140]}")
    print(f"  check: {'ok' if d.get('ok') else 'FALHOU'}")
    return 0 if d.get("ok") else 1


def midia_lote1(raiz, bruto_origem=None):
    """Mídia de ensaio do lote 1 (print e página neutros fotografados no Chrome, 6 quadros do bruto): _base/ensaio.mjs."""
    m = raiz / "_midia"
    if not (m / "quadro-6.jpg").exists() or not (m / "print-ensaio.png").exists():
        bruto = bruto_origem or acha_bruto_ensaio()
        r = subprocess.run(["node", str(AQUI / "ensaio.mjs"), str(bruto), str(m)])
        if r.returncode:
            sys.exit("✗ ensaio.mjs falhou")
    mapa = {"$PRINT": str(m / "print-ensaio.png"), "$PAGINA": str(m / "pagina-ensaio.png"), "$BRUTO": str(m / "bruto-ensaio.mp4")}
    mapa.update({f"$QUADRO{i}": str(m / f"quadro-{i}.jpg") for i in range(1, 7)})
    # lote 2: b-roll parado, miniaturas e logo de ensaio desenhados no Chrome (_base/ensaio2.mjs)
    m2 = raiz / "_midia2"
    if not (m2 / "logo-ensaio.svg").exists():
        if subprocess.run(["node", str(AQUI / "ensaio2.mjs"), str(m2)]).returncode:
            sys.exit("✗ ensaio2.mjs falhou")
    mapa.update({"$BROLL_ARVORE": str(m2 / "broll-arvore.jpg"), "$BROLL_RUA": str(m2 / "broll-rua.jpg"),
                 "$BROLL_QUENTE": str(m2 / "broll-quente.jpg"), "$MINI_ANUNCIO": str(m2 / "mini-anuncio.jpg"),
                 "$MINI_VIDEO": str(m2 / "mini-video.jpg"), "$LOGO": str(m2 / "logo-ensaio.svg")})
    return mapa


def acha_bruto_ensaio():
    """O bruto de ensaio da skill (só leitura): <ensaio>/_midia/bruto-v3.mp4 (no acervo; cai na skill)."""
    for c in (ENSAIO / "_midia" / f"bruto-{VERSAO_MIDIA}.mp4",
              EFEITOS / "_teste" / "_midia" / f"bruto-{VERSAO_MIDIA}.mp4"):
        if c.exists():
            return c
    sys.exit(f"✗ bruto de ensaio não achado ({ENSAIO}/_midia/bruto-{VERSAO_MIDIA}.mp4)")


def lote1(raiz, a, n=1):
    """Monta as peças do lote n (1: as 9; 2: as 18 + a 31ª) nas 3 marcas, roda o lint de cada projeto e, com --folha,
    a folha de cada marca (lote 2: a 31ª vai num projeto à parte, só lint, porque o snapshot dela pede ffmpeg)."""
    lista = a.so or (LOTE1 if n == 1 else LOTE2)
    mapa = midia_lote1(raiz, Path(a.bruto) if a.bruto else None)
    rosto = json.loads(Path(a.rosto).read_text()) if a.rosto else ROSTO_ENSAIO
    rosto = (rosto.get("trechos") or [rosto])[0]
    falhas = 0
    # Layout dividido: a pessoa desce 940 px (a folha desenha o bruto descido) e a peça ganha P.area.
    def desce(k, v):
        if k == "caixa":                                            # [x, y, w, h]: só o y desce
            return [v[0], v[1] + 940, v[2], v[3]]
        if isinstance(v, list):                                     # [x0, y0, x1, y1]
            return [v[0], v[1] + 940, v[2], v[3] + 940]
        return v + 940 if isinstance(v, (int, float)) else v
    rosto_area = {k: desce(k, v) for k, v in rosto.items()}
    for nome, marca_p in MARCAS.items():
        if a.marcas and nome not in a.marcas:
            continue
        marca = json.loads(marca_p.read_text())
        projs = [(raiz / f"{nome}-lote{n}", None)] + ([(raiz / f"{nome}-lote{n}-area", a.area)] if a.area else [])
        extras = [(raiz / f"{nome}-lote{n}-ffmpeg", None, c) for c in LOTE2_FFMPEG if n == 2 and not a.so]
        for proj, area, *so in projs + extras:
            for chave in so or lista:
                p = troca(json.loads((EFEITOS / chave / "parametros.json").read_text()), mapa)
                if p.get("rosto", "$ROSTO") == "$ROSTO":
                    p["rosto"] = rosto_area if area else rosto
                if area:
                    p["area"] = area
                if chave in LOTE2_FFMPEG and not shutil.which("ffmpeg"):   # sem ffmpeg: mídia como veio, só para o lint
                    p["midia"] = {k: dict(v if isinstance(v, dict) else {"src": v}, copia=True) for k, v in (p.get("midia") or {}).items()}
                    print(f"  ! sem ffmpeg: {chave} montada com a mídia inteira (copia), só lint; folha numa máquina com ffmpeg")
                montar.monta(chave, p, marca, proj, chave.replace("-", "_"))
                print(f"  ✓ {proj.name}: {chave}")
            r = subprocess.run(["npx", "hyperframes", "lint"], cwd=proj, capture_output=True, text=True)
            saida = (r.stdout + r.stderr).strip()
            print(f"── lint {proj.name} ──\n" + "\n".join(l for l in saida.splitlines() if "skills" not in l and "Run: npx" not in l)[-3000:])
            falhas += r.returncode != 0
        proj = projs[0][0]
        if a.check:
            falhas += resumo_check(proj)
        if a.folha:
            (EFEITOS / "_folhas").mkdir(exist_ok=True)
            v = 1
            while (EFEITOS / "_folhas" / f"lote-{n}-{nome}-v{v:03d}.jpg").exists():
                v += 1                                              # versão nova a cada rodada, nunca por cima
            r = subprocess.run(["node", str(AQUI / "folha.mjs"), ",".join(str(pp) for pp, _ in projs), mapa["$BRUTO"],
                                str(EFEITOS / "_folhas" / f"lote-{n}-{nome}-v{v:03d}.jpg"), marca.get("nome", nome)],
                               env=dict(os.environ, FX_LOTE=str(n)))
            falhas += r.returncode != 0
    return 1 if falhas else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bruto")
    ap.add_argument("--recorte")
    ap.add_argument("--rosto")
    ap.add_argument("--trilha")
    ap.add_argument("--so-lint", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--so", nargs="*", help="só estas chaves")
    ap.add_argument("--lote", type=int, help="1 = as 9 do lote 1 · 2 = as 18 do lote 2 + a 31ª (sem ffmpeg; projetos em _teste/<marca>-lote<n>/)")
    ap.add_argument("--folha", action="store_true", help="com --lote 1: faz a folha de cada marca em _folhas/ (folha.mjs)")
    ap.add_argument("--area", nargs=4, type=float, metavar=("X0", "Y0", "X1", "Y1"),
                    help="com --lote 1: também monta o layout dividido (P.area) em _teste/<marca>-lote1-area/, e a folha junta os dois")
    ap.add_argument("--marcas", nargs="*", help="só estas marcas (black-unleashed, teste-aurora, prumo)")
    a = ap.parse_args()
    raiz = ENSAIO
    if a.lote in (1, 2):
        sys.exit(lote1(raiz, a, a.lote))
    if a.bruto:
        bruto, recorte = Path(a.bruto), Path(a.recorte)
        rosto = json.loads(Path(a.rosto).read_text())
        rosto = (rosto.get("trechos") or [rosto])[0]
        trilha = json.loads(Path(a.trilha).read_text())["trilha_rosto"] if a.trilha else []
    else:
        bruto, recorte = ensaio(raiz / "_midia")
        rosto = ROSTO_ENSAIO
        trilha = [[round(k / 15, 3), round(540 + 40 * math.sin(2 * k / 15), 1), 730, 280] for k in range(15 * 12)]
    mapa = {"$BRUTO": str(bruto), "$RECORTE": str(recorte)}
    falhas = 0
    for nome, marca_p in MARCAS.items():
        proj = raiz / nome
        if not a.so_lint:
            marca = json.loads(marca_p.read_text())
            for chave in a.so or CHAVES:
                p = troca(json.loads((EFEITOS / chave / "parametros.json").read_text()), mapa)
                if p.get("rosto", "$ROSTO") == "$ROSTO":
                    p["rosto"] = rosto
                if p.get("trilha_rosto") == "$TRILHA":
                    p["trilha_rosto"] = trilha
                cid = chave.split("/")[-1].replace("-", "_")
                montar.monta(chave, p, marca, proj, cid)
                print(f"  ✓ {nome}: {chave}")
        r = subprocess.run(["npx", "hyperframes", "lint"], cwd=proj, capture_output=True, text=True)
        saida = (r.stdout + r.stderr).strip()
        print(f"── lint {nome} ──\n" + "\n".join(l for l in saida.splitlines() if "skills" not in l and "Run: npx" not in l)[-3000:])
        falhas += r.returncode != 0
        if a.check:
            falhas += resumo_check(proj)
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
