"""Formato 3 · passos 3 e 4: ajusta as bordas dos cortes, mostra a lista com nota e grava a aprovação.

Uso:
  python shorts/candidatos.py <projeto>                         # ajusta, confere, gera folha e TABELA DE CORTES
  python shorts/candidatos.py <projeto> --aprovar 1,3,5         # o usuário marcou estes; o resto roda sem parar
  python shorts/candidatos.py <projeto> --aprovar 1,3 --plano-a-plano   # só se o usuário pedir: aprova cada plano

Lê fonte/candidatos.json (escrito pelo agente com a shorts/rubrica.md) e fonte/transcricao.json.
Grava fonte/cortes.json (bordas ajustadas, nota, avisos), fonte/tabela-cortes.md, fonte/folha-cortes-N.jpg
e, com --aprovar, fonte/aprovacao.json.

Bordas: o começo vai para o início da frase mais perto (até 2 s) ou da palavra; o fim vai até o ponto final mais
perto (até 3 s depois) ou o fim da palavra; folga de 0,3 s sem invadir a palavra vizinha. Ideia e regras do
snap_boundaries.py do Claude Shorts (Daniel Agrici, MIT, licencas/LICENSE-claude-shorts.txt), reescritas aqui.
A conferência em quadro (um quadro no começo, meio e fim de cada corte) é ideia do Clipify (Louise de Sadeleer, MIT).
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "scripts"))
sys.path.insert(0, str(AQUI))
from comum import AMBIENTE, grava_json, le_json  # noqa: E402
from rostos import detecta  # noqa: E402

PESOS = {"gancho": 0.30, "sozinho": 0.25, "emocao": 0.20, "valor": 0.15, "fecho": 0.10}
PISO = 60
DUR_MIN, DUR_MAX, DUR_BOA = 15, 90, 60
FIM_DE_FRASE = tuple(".?!…")
COMECO_PENDURADO = [r"^como (eu )?(te )?(disse|falei)", r"^voltando", r"^(isso|aquilo) que (eu )?(falei|disse)",
                    r"^como (a gente )?(viu|vimos)", r"^(ele|ela|eles|elas) (disse|falou|fez)",
                    r"^(e |mas |então )?(isso|aquilo|esse|essa|esses|essas|disso|nisso)\b"]


def segundos(x):
    if isinstance(x, (int, float)):
        return float(x)
    partes = [float(p) for p in str(x).strip().split(":")]
    s = 0.0
    for p in partes:
        s = s * 60 + p
    return s


def mmss(t):
    t = int(round(t))
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60:02d}:{t % 60:02d}"


def ajusta_comeco(prop, palavras, frases, janela_frase=2.0, janela_palavra=1.5, folga=0.3):
    perto = [f for f in frases if abs(f["ini"] - prop) <= janela_frase]
    if perto:
        ini = min(perto, key=lambda f: abs(f["ini"] - prop))["ini"]
    else:
        pp = [p for p in palavras if abs(p["ini"] - prop) <= janela_palavra]
        ini = min(pp, key=lambda p: abs(p["ini"] - prop))["ini"] if pp else prop
    # a frase do serviço pode começar um pouco antes da primeira palavra: encosta na palavra
    primeira = next((p for p in palavras if p["fim"] > ini), None)
    if primeira and primeira["ini"] - ini < 0.6:
        ini = primeira["ini"]
    anterior = [p for p in palavras if p["fim"] <= ini + 1e-3]
    limite = anterior[-1]["fim"] + 0.02 if anterior else 0.0
    return round(max(limite, ini - folga, 0.0), 3)


def ajusta_fim(prop, palavras, frases, antes=1.5, depois=3.0, folga=0.3, dur=None):
    pontos = [f for f in frases if f["texto"].rstrip().endswith(FIM_DE_FRASE) and prop - antes <= f["fim"] <= prop + depois]
    adiante = [f for f in pontos if f["fim"] >= prop - 0.5]
    if adiante:
        fim = min(adiante, key=lambda f: f["fim"])["fim"]
    elif pontos:
        fim = max(pontos, key=lambda f: f["fim"])["fim"]
    else:
        pp = [p for p in palavras if abs(p["fim"] - prop) <= 1.5]
        fim = min(pp, key=lambda p: abs(p["fim"] - prop))["fim"] if pp else prop
    # termina no fim da última palavra que cabe (a frase do serviço às vezes passa um pouco)
    dentro = [p for p in palavras if p["ini"] < fim and p["fim"] <= fim + 0.25]
    if dentro:
        fim = dentro[-1]["fim"]
    seguinte = next((p for p in palavras if p["ini"] >= fim - 1e-3), None)
    limite = seguinte["ini"] - 0.02 if seguinte else fim + folga
    fim = min(fim + folga, limite)
    return round(min(fim, dur) if dur else fim, 3)


def ajusta(cortes, tr, dur):
    pal, fr = tr["palavras"], tr["frases"]
    saida = []
    for c in cortes:
        de, ate = segundos(c["de"]), segundos(c["ate"])
        nde = ajusta_comeco(de, pal, fr)
        nate = ajusta_fim(ate, pal, fr, dur=dur)
        notas = c.get("notas", {})
        nota = round(sum(PESOS[k] * float(notas.get(k, 0)) for k in PESOS))
        dentro = [p for p in pal if p["ini"] >= nde - 1e-3 and p["fim"] <= nate + 1e-3]
        fala = round(sum(p["fim"] - p["ini"] for p in dentro), 1)
        saida.append({**c, "id": int(c["id"]), "de": nde, "ate": nate, "dur": round(nate - nde, 2),
                      "de_pedido": de, "ate_pedido": ate, "nota": nota, "fala_s": fala,
                      "comeca": " ".join(p["w"] for p in dentro[:8]), "termina": " ".join(p["w"] for p in dentro[-6:])})
    return saida


def confere(cortes):
    """Avisos (⚠) e reprovações (✖) de cada corte."""
    por_id = {}
    for c in cortes:
        av = []
        if c["dur"] < DUR_MIN or c["dur"] > DUR_MAX:
            av.append(f"✖ {c['dur']:.0f} s (fora de {DUR_MIN}–{DUR_MAX} s)")
        elif c["dur"] > DUR_BOA * 1.1:
            av.append(f"⚠ {c['dur']:.0f} s: longo para Reels (fica ~{c['fala_s']:.0f} s de fala depois do corte de pausas)")
        if c["nota"] < PISO:
            av.append(f"✖ nota {c['nota']} abaixo do piso {PISO}")
        falta = [k for k in PESOS if k not in c.get("notas", {})]
        if falta:
            av.append(f"✖ sem nota de {', '.join(falta)}")
        if not c.get("gancho"):
            av.append("⚠ sem texto de gancho")
        if any(re.search(r, c["comeca"].lower()) for r in COMECO_PENDURADO):
            av.append(f"⚠ começa pendurado: \"{c['comeca'][:40]}\"")
        por_id[c["id"]] = av
    ordem = sorted(cortes, key=lambda c: c["de"])
    for a, b in zip(ordem, ordem[1:]):
        if b["de"] < a["ate"] - 0.05:
            por_id[b["id"]].append(f"✖ sobrepõe o corte {a['id']}")
    ids = [c["id"] for c in cortes]
    for i in {i for i in ids if ids.count(i) > 1}:
        por_id[i].append("✖ id repetido")
    for c in cortes:
        c["avisos"] = por_id[c["id"]]
        c["reprovado"] = any(x.startswith("✖") for x in c["avisos"])
    return cortes


def quadro(video, t, largura=360):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t):.2f}", "-i", str(video), "-frames:v", "1",
                        "-vf", f"scale={largura}:-2", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
    if not r.stdout:
        return Image.new("RGB", (largura, largura * 9 // 16), "black")
    import io
    return Image.open(io.BytesIO(r.stdout)).convert("RGB")


def fonte_tipo(tamanho):
    for p in sorted((AMBIENTE / "fontes").glob("*.ttf")) + [Path("/System/Library/Fonts/Supplemental/Arial.ttf")]:
        try:
            return ImageFont.truetype(str(p), tamanho)
        except OSError:
            continue
    return ImageFont.load_default()


def folha(cortes, video, fonte_dir, com_rosto, por_pagina=6):
    """Uma linha por corte: rótulo + quadros no começo, meio e fim. Confere se há rosto logo no começo."""
    f_tit, f_txt = fonte_tipo(22), fonte_tipo(17)
    paginas = []
    for n in range(0, len(cortes), por_pagina):
        grupo = cortes[n:n + por_pagina]
        linhas = []
        for c in grupo:
            ims = [quadro(video, t) for t in (c["de"] + 0.6, (c["de"] + c["ate"]) / 2, c["ate"] - 0.6)]
            if com_rosto:
                bgr = np.array(ims[0])[:, :, ::-1].copy()
                if not detecta(bgr, minimo=0.03):
                    c["avisos"].append("⚠ sem rosto achado no começo")
            alt = max(i.height for i in ims)
            linha = Image.new("RGB", (3 * 360 + 4 * 10, alt + 74), (18, 18, 18))
            d = ImageDraw.Draw(linha)
            cor = (255, 110, 90) if c["reprovado"] else (255, 195, 81)
            d.text((10, 8), f"#{c['id']}  {mmss(c['de'])}–{mmss(c['ate'])}  ·  {c['dur']:.0f} s  ·  nota {c['nota']}  ·  "
                            f"{c.get('titulo', '')}", font=f_tit, fill=cor)
            d.text((10, 40), f"\"{c['comeca'][:60]}…\"  →  \"…{c['termina'][-40:]}\"", font=f_txt, fill=(200, 200, 200))
            for k, im in enumerate(ims):
                linha.paste(im, (10 + k * 370, 70))
            linhas.append(linha)
        pag = Image.new("RGB", (linhas[0].width, sum(l.height for l in linhas)), (10, 10, 10))
        y = 0
        for l in linhas:
            pag.paste(l, (0, y))
            y += l.height
        destino = fonte_dir / f"folha-cortes-{len(paginas) + 1}.jpg"
        pag.save(destino, quality=82)
        paginas.append(destino)
    for velha in fonte_dir.glob("folha-cortes-*.jpg"):
        if velha not in paginas:
            velha.unlink()
    return paginas


def tabela(cortes):
    t = ["| # | tempo | dur | nota | título | gancho na tela | por quê | avisos |", "|---|---|---|---|---|---|---|---|"]
    for c in sorted(cortes, key=lambda c: -c["nota"]):
        t.append(f"| {c['id']} | {mmss(c['de'])}–{mmss(c['ate'])} | {c['dur']:.0f} s | **{c['nota']}** | {c.get('titulo', '')} | "
                 f"{c.get('gancho', '')} | {c.get('por_que', '')} | {'; '.join(c['avisos']) or '—'} |")
    return "\n".join(t)


def assinatura(c):
    campos = {k: c[k] for k in ("id", "de", "ate", "titulo", "gancho") if k in c}
    return hashlib.sha1(json.dumps(campos, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("projeto")
    ap.add_argument("--aprovar", help="ids que o usuário marcou, separados por vírgula (ex.: 1,3,5)")
    ap.add_argument("--plano-a-plano", action="store_true", help="só se o usuário pedir: aprova o plano de cada corte")
    a = ap.parse_args()
    fonte = Path(a.projeto).expanduser().resolve() / "fonte"
    an = le_json(fonte / "analise.json")

    if a.aprovar:
        cortes = le_json(fonte / "cortes.json")["cortes"]
        ids = [int(x) for x in re.split(r"[,\s]+", a.aprovar.strip()) if x]
        por_id = {c["id"]: c for c in cortes}
        faltam = [i for i in ids if i not in por_id]
        if faltam:
            sys.exit(f"✖ não existe corte {faltam}; rode o candidatos.py sem --aprovar e confira a tabela")
        ruins = [i for i in ids if por_id[i]["reprovado"]]
        if ruins:
            sys.exit(f"✖ corte(s) {ruins} reprovado(s) na conferência: {[por_id[i]['avisos'] for i in ruins]}")
        grava_json(fonte / "aprovacao.json", {"ids": ids, "modo": "plano-a-plano" if a.plano_a_plano else "lote",
                                              "assinaturas": {str(i): assinatura(por_id[i]) for i in ids}})
        print(f"✓ {len(ids)} corte(s) aprovado(s): {ids} ({'plano a plano' if a.plano_a_plano else 'o resto roda sem parar'})")
        print(f"  próximo: shorts/recortar.py {a.projeto}")
        return

    tr = le_json(fonte / "transcricao.json")
    cand = le_json(fonte / "candidatos.json")["cortes"]
    cortes = confere(ajusta(cand, tr, an["dur"]))
    paginas = folha(sorted(cortes, key=lambda c: c["de"]), Path(an["origem"]), fonte, an["tipo"] != "sem-rosto")
    for c in cortes:
        c["reprovado"] = any(x.startswith("✖") for x in c["avisos"])
    grava_json(fonte / "cortes.json", {"origem": an["origem"], "cortes": cortes})
    tab = tabela(cortes)
    (fonte / "tabela-cortes.md").write_text(tab + "\n", encoding="utf-8")
    bons = [c for c in cortes if not c["reprovado"]]
    print(f"✓ {len(cortes)} corte(s), {len(bons)} sem reprovação; folha: {', '.join(p.name for p in paginas)}")
    for c in sorted(cortes, key=lambda c: c["de"]):
        dif = f"começo {1000 * (c['de'] - c['de_pedido']):+.0f} ms, fim {1000 * (c['ate'] - c['ate_pedido']):+.0f} ms"
        print(f"  #{c['id']}: {dif}")
    print("\nTABELA DE CORTES (mostre ao usuário com a folha; ele marca os que quer, e o resto roda sem parar):\n" + tab)


if __name__ == "__main__":
    main()
