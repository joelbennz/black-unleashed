"""Protocolo obrigatório da edição: briefing + referência → plano de direção aprovado → render →
portão comparando com a referência. Sem conversa só quando o usuário pediu com todas as letras ("faz no automático") ou o lote já
teve o plano aprovado.

Uso (`<P>` = pasta do projeto; no lote, a pasta do lote `L` vale para todos os vídeos dentro dela):
  PY protocolo.py <P> --regua                                    lista os criativos aprovados (régua) para propor 2 ou 3 de referência
  PY protocolo.py <P> --briefing --objetivo "..." --publico "..." --duracao "30 s" --formato "reels 9:16" --referencia <vídeo|pasta|nome da régua|nenhuma>
                                                                 --referencia nenhuma: o usuário não tem referência e deixou a escolha com você;
                                                                 o plano e a comparação usam a régua do DNA ou do formato
  PY protocolo.py <P> --dna editorial|impacto                    reel: o DNA escolhido; a régua de densidade do portão é a dele
  PY direcao_auto.py <P> --so-plano  (ou PY direcao_<video>.py <P> --so-plano)
                                                                 grava saida/plano-direcao.md + .json + folha-estilo.jpg, sem renderizar
  PY protocolo.py <P> --aprovar-plano <assinatura> --ok "<frase do usuário>" [--lote]
                                                                 depois do ok do usuário ao plano mostrado: a assinatura é a que está no topo
                                                                 do plano-direcao.md que ele viu (recusa se a pasta tiver outro plano); --lote: vale para o lote todo
  PY protocolo.py <P> --automatico "<frase do usuário>"           só com pedido explícito; grava a frase como prova
  PY protocolo.py <P> --comparar                                 depois do render: folha referência × nosso (comparacao-referencia.jpg/.md)
  PY protocolo.py <P> --veredito igual|acima|abaixo --nota "..." grava o resultado da comparação (o exportar.py exige igual ou acima)
  PY protocolo.py <P> --status

Quem chama: `direcao.py` (rodar: --so-plano e a trava do render), `plano_padrao.py` (exige briefing), `lote_criativos.py`
(--preparar e --previas), `exportar.py` (exige a comparação). Tudo local, R$ 0.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SKILL = AQUI.parent
ARQ = "protocolo.json"
VEREDITOS_OK = ("igual", "acima")


def _fonte(tam=15):
    from PIL import ImageFont
    try:
        return ImageFont.truetype(str(SKILL / "fontes" / "barlow-condensed" / "BarlowCondensed-ExtraBold.ttf"), tam)
    except Exception:  # noqa: BLE001
        return ImageFont.load_default()


# ------------------------------------------------------------------ estado
def _le(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}


def _grava(p, d):
    Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def carrega(proj):
    """Protocolo do projeto somado ao do lote (pasta de cima com "lote": true). O do projeto vence no que repetir."""
    proj = Path(proj).resolve()
    lote = _le(proj.parent / ARQ)
    lote = lote if lote.get("lote") else {}
    pr = _le(proj / ARQ)
    out = {**{k: v for k, v in lote.items() if k != "lote"}, **pr}
    out["_lote"] = bool(lote)
    return out


def automatico(prot):
    return bool((prot.get("automatico") or {}).get("pedido"))


def lote_aprovado(prot):
    return bool(prot.get("lote_aprovado"))


def _parar(msg):
    sys.exit("✖ PROTOCOLO: " + msg + "\n  Passo a passo: SKILL.md, \"Protocolo obrigatório\". Sem conversa só com pedido explícito: "
             "protocolo.py <P> --automatico \"<frase do usuário>\".")


# ------------------------------------------------------------------ travas chamadas pelos outros scripts
def exige_briefing(proj):
    """plano_padrao.py e lote --preparar: briefing com referência (ou automático explícito). Devolve True se for automático."""
    prot = carrega(proj)
    if automatico(prot) or lote_aprovado(prot):
        return True
    b = prot.get("briefing") or {}
    falta = [k for k in ("objetivo", "publico", "duracao", "formato") if not b.get(k)]
    if falta:
        _parar(f"sem briefing ({', '.join(falta)}) em {Path(proj) / ARQ}. Pergunte ao usuário e rode protocolo.py <P> --briefing ...")
    if not prot.get("referencia"):
        _parar("sem referência. Peça ao usuário um criativo validado (dele ou do banco); sem nenhum, proponha 2 ou 3 da régua "
               "(protocolo.py <P> --regua) e grave a escolhida com --referencia. Se ele não tiver e deixar a escolha com você "
               "(ou a régua estiver vazia), grave --referencia nenhuma: vale a régua do DNA ou do formato.")
    return False


def exige_lote(lote, fase):
    """lote_criativos.py: --preparar pede o briefing do lote; --previas pede o plano de uma amostra aprovado para o lote."""
    p = _le(Path(lote) / ARQ)
    if automatico(p):
        return
    if fase == "preparar":
        b = p.get("briefing") or {}
        if not (p.get("lote") and all(b.get(k) for k in ("objetivo", "publico", "duracao", "formato")) and p.get("referencia")):
            _parar(f"lote sem briefing e referência em {Path(lote) / ARQ}. Rode protocolo.py <L> --lote --briefing ... --referencia ...")
    elif fase == "previas" and not lote_aprovado(p):
        _parar("o plano do lote não foi aprovado. Numa amostra: montar.py <L>/<amostra> --so-preparar --motor nativo, "
               "direcao_auto.py <L>/<amostra> --so-plano, mostre o plano e a folha de estilo, e com o ok "
               "protocolo.py <L>/<amostra> --aprovar-plano <assinatura> --ok \"<frase>\" --lote.")


def assinatura(eventos, cues, extra=None):
    base = {"eventos": [[round(e["de"], 2), round(e["ate"], 2), e["tipo"], e.get("nome", "")] for e in sorted(eventos, key=lambda e: (e["de"], e["tipo"]))],
            "cues": [[round(c["t"], 2), c.get("type"), c.get("som"), c.get("nivel")] for c in sorted(cues, key=lambda c: c["t"])],
            "extra": extra or {}}
    return hashlib.sha1(json.dumps(base, ensure_ascii=False, sort_keys=True, default=str).encode()).hexdigest()[:16]


def exige_plano(proj, eventos, cues, extra=None):
    """direcao.rodar(): só renderiza o plano que o usuário aprovou (mesma assinatura), ou com automático explícito / lote aprovado."""
    prot = carrega(proj)
    if automatico(prot):
        print(f"· protocolo: automático pedido pelo usuário (\"{prot['automatico']['pedido'][:70]}\")")
        return
    if lote_aprovado(prot):
        print(f"· protocolo: lote com plano aprovado ({prot['lote_aprovado'].get('amostra', '?')})")
        return
    ap = prot.get("plano_aprovado") or {}
    agora = assinatura(eventos, cues, extra)
    if not ap:
        _parar("o plano de direção não foi aprovado. Rode a direção com --so-plano, mostre saida/plano-direcao.md e "
               "saida/folha-estilo.jpg ao usuário, espere o ok e rode protocolo.py <P> --aprovar-plano <assinatura> --ok \"<frase do usuário>\".")
    if ap.get("assinatura") != agora:
        _parar(f"o plano mudou depois do ok (aprovado {ap.get('assinatura')}, agora {agora}). Rode --so-plano de novo, mostre e aprove.")
    print(f"· protocolo: plano aprovado em {ap.get('em')} ({agora})")


def exige_comparacao(proj):
    """exportar.py: projeto com protocolo precisa da comparação com a referência (igual ou acima). Lote aprovado e automático passam."""
    proj = Path(proj).resolve()
    if not (proj / ARQ).exists() and not carrega(proj)["_lote"]:
        return                                     # projeto de antes do protocolo, animado, Studio: o portão de sempre
    prot = carrega(proj)
    if automatico(prot) or lote_aprovado(prot):
        return
    c = prot.get("comparacao") or {}
    if c.get("veredito") not in VEREDITOS_OK:
        _parar("falta o portão contra a referência: protocolo.py <P> --comparar, olhe a folha com o usuário e grave "
               f"--veredito igual|acima (agora: {c.get('veredito') or 'nenhum'}). Abaixo da referência volta para a Revisão.")
    if not c.get("video") or c.get("video") != assinatura_video(proj):
        _parar("o veredito contra a referência é de outro render (o saida/video.mp4 mudou depois). "
               "Rode protocolo.py <P> --comparar de novo, olhe a folha com o usuário e grave o --veredito deste vídeo.")


def assinatura_video(proj):
    """Hash do saida/video.mp4: o veredito vale só para o vídeo que foi comparado."""
    v = Path(proj) / "saida" / "video.mp4"
    if not v.exists():
        return None
    h = hashlib.sha1()
    with open(v, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()[:16]


DNAS = ("editorial", "impacto")


def dna_do_projeto(proj):
    """O DNA do reel: o gravado no protocolo.json (--dna); sem ele, o do saida/plano-de-cenas.json. None = sem DNA (régua padrão)."""
    if not proj:
        return None
    proj = Path(proj)
    d = carrega(proj).get("dna") or _le(proj / "saida" / "plano-de-cenas.json").get("dna")
    d = str(d or "").strip().lower()
    return d if d in DNAS else None


def regua_densidade(proj=None, dna=None):
    """A régua da trava `densidade`, a mesma para o plano_cenas.py, o grava_plano e o nota.py. Um preset por DNA:
    cenas/preset-densidade-<dna>.json quando existe; senão cenas/preset-densidade.json (a régua de criativo de venda, a do Impacto).
    Sem arquivo nenhum, 3,2 s, 6 tipos e 1 texto atrás."""
    dna = (str(dna).strip().lower() if dna else None) or dna_do_projeto(proj)
    cenas = Path(__file__).resolve().parent.parent / "cenas"
    out = {"vao_max": 3.2, "tipos_min": 6, "atras_min": 1, "dna": dna, "arquivo": None}
    for arq in ([cenas / f"preset-densidade-{dna}.json"] if dna in DNAS else []) + [cenas / "preset-densidade.json"]:
        try:
            r = json.loads(arq.read_text(encoding="utf-8"))["regras"]
            out.update({"vao_max": float(r["vao_max_sem_novidade_s"]), "tipos_min": int(r["tipos_de_peca_min"]),
                        "atras_min": int(r.get("texto_atras_da_pessoa_min", 1)), "arquivo": arq.name})
            break
        except Exception:  # noqa: BLE001
            continue
    return out


def regras_densidade(proj=None, dna=None):
    """(vão máximo, tipos mínimos) da régua do DNA do projeto; quem precisa do texto atrás usa regua_densidade()."""
    r = regua_densidade(proj, dna)
    return r["vao_max"], r["tipos_min"]


# ------------------------------------------------------------------ régua e referência
def regua():
    """Linhas da tabela "Peças aprovadas" do base/INDICE.md: [(nome, ensina, onde, vídeo ou None)]."""
    ind = SKILL / "base" / "INDICE.md"
    if not ind.exists():
        return []
    txt = ind.read_text(encoding="utf-8")
    sec = txt.split("## Peças aprovadas", 1)[-1].split("\n## ", 1)[0]
    out = []
    for ln in sec.splitlines():
        cel = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cel) < 3 or cel[0] in ("Peça", "") or set(cel[0]) <= set("-: "):
            continue
        mp4 = re.search(r"`(05-Midia/[^`]+\.mp4)`", cel[2])
        out.append((cel[0], cel[1], cel[2], mp4.group(1) if mp4 else None))
    return out


def _real(caminho):
    try:
        from caminhos import real
        return Path(real(caminho))
    except Exception:  # noqa: BLE001
        return Path(caminho).expanduser()


SEM_REFERENCIA = ("nenhuma", "nenhum", "sem", "sem referencia", "sem referência", "nao tenho", "não tenho")


def resolve_referencia(txt):
    if txt.strip().lower() in SEM_REFERENCIA:      # o usuário não tem referência: vale a régua do DNA ou do formato
        return {"origem": "nenhuma", "nome": "sem referência (régua do DNA ou do formato)", "video": None}
    p = Path(txt).expanduser()
    if not p.exists():
        p = _real(txt)
    if p.exists():
        if p.is_dir():
            vid = next(iter(sorted(p.glob("*.mp4")) + sorted(p.glob("*.mov")) + sorted(p.glob("*.MOV"))), None)
            return {"origem": "usuario", "caminho": str(p), "video": str(vid) if vid else None,
                    "decomposicao": str(p / "TIMELINE.md") if (p / "TIMELINE.md").exists() else None}
        return {"origem": "usuario", "caminho": str(p), "video": str(p)}
    import unicodedata
    sem = lambda x: unicodedata.normalize("NFKD", x.lower()).encode("ascii", "ignore").decode()
    alvo = sem(txt)
    for nome, ensina, onde, mp4 in regua():
        if alvo in sem(nome):
            return {"origem": "regua", "nome": nome, "ensina": ensina, "onde": onde, "video": str(_real(mp4)) if mp4 else None}
    sys.exit(f"✖ referência não achada: {txt} (nem arquivo/pasta, nem nome da régua; veja --regua)")


# ------------------------------------------------------------------ plano de direção (chamado pelo direcao.rodar com --so-plano)
def _quadro_do_corte(proj, t):
    from PIL import Image
    import io
    corte = next((c for c in (proj / "corte.mp4", proj / "saida" / "corte.mp4") if c.exists()), None)
    if not corte:
        return Image.new("RGB", (1080, 1920), (24, 24, 24))
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t):.2f}", "-i", str(corte), "-frames:v", "1", "-vf", "scale=1080:1920",
                        "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
    try:
        return Image.open(io.BytesIO(r.stdout)).convert("RGB")
    except Exception:  # noqa: BLE001
        return Image.new("RGB", (1080, 1920), (24, 24, 24))


def _fala(palavras, a, b):
    return " ".join(p["w"] for p in palavras if p["ini"] < b and p["fim"] > a).strip()


def _som_de(cues, t0, t1):
    s = [c for c in cues if t0 - 0.15 <= c["t"] <= t1 and c["t"] <= t0 + 0.4]
    return ", ".join(f"{c.get('som') or c.get('type')} ({c.get('nivel')})" for c in s) or "—"


TRANSICOES = ("vidro", "transic", "efeito_clipe", "glitch", "iris", "corte_")


def grava_plano(proj, estado, eventos, cues, desenha_quadro, fps=30, extra=None):
    from PIL import Image, ImageDraw
    proj = Path(proj)
    sai = proj / "saida"
    sai.mkdir(exist_ok=True)
    pal = estado["palavras"]
    dur = estado["dur"]
    evs = sorted(eventos, key=lambda e: e["de"])
    prot = carrega(proj)
    camera = ((estado.get("dados") or {}).get("camera") or {}).get("aproxima") or []
    atras = estado.get("atras") or []
    clipes = estado.get("clipes") or []
    tipos = sorted({e["tipo"] for e in evs})
    # o mesmo cálculo da trava `densidade` do nota.py: peças + punch-ins, do 0 ao fim do vídeo
    ons = sorted({0.0, *[e["de"] for e in evs], *[float(a["t"]) for a in camera if isinstance(a.get("t"), (int, float))], float(dur)})
    vao = max(b - a for a, b in zip(ons, ons[1:]))
    rg = regua_densidade(proj)
    vao_max, tipos_min = rg["vao_max"], rg["tipos_min"]
    tipos_n = [t for t in tipos if t != "mira"]
    tem_atras = any(e["tipo"] == "texto_atras_da_pessoa" for e in evs)
    basico = estado.get("modo") == "basico" or rg["atras_min"] < 1 or not __import__("recorte_env").tem_recorte()
    falhas = ([f"maior vão sem nada novo {vao:.1f} s (limite {vao_max:g})"] if vao > vao_max else []) \
        + ([f"{len(tipos_n)} tipos de peça (mínimo {tipos_min})"] if len(tipos_n) < tipos_min else []) \
        + (["sem texto atrás da pessoa"] if not (tem_atras or basico) else [])
    ass = assinatura(eventos, cues, extra)

    linhas = [f"# Plano de direção · {proj.name}", "",
              f"> Assinatura `{ass}` · gerado {time.strftime('%Y-%m-%d %H:%M')} · ainda **não renderizado**. Mostre isto e a "
              f"`saida/folha-estilo.jpg` ao usuário e espere o ok; depois `protocolo.py <P> --aprovar-plano {ass} --ok \"<frase do usuário>\"`.", ""]
    b = prot.get("briefing") or {}
    ref = prot.get("referencia") or {}
    linhas += ["## Briefing e referência", "",
               f"- **Objetivo:** {b.get('objetivo', '—')} · **Público:** {b.get('publico', '—')} · **Duração:** {b.get('duracao', '—')} · **Formato:** {b.get('formato', '—')}",
               f"- **Referência:** {ref.get('nome') or ref.get('caminho') or '— (falta: peça uma ou proponha 2–3 da régua)'}", ""]
    punch = ", ".join(f"{float(a.get('t', a.get('em', 0)) or 0):.1f}s" for a in camera[:12])
    txt_atras = ", ".join(f"{c.get('de')}–{c.get('ate')} s" for c in atras) or "nenhum"
    trans = ", ".join(f"{e['tipo']} {e['de']:.1f}s" for e in evs if any(x in e["tipo"] for x in TRANSICOES)) or "nenhuma"
    linhas += ["## Resumo", "",
               f"- Duração {dur:.1f} s · {len(evs)} peças · {len(tipos)} tipos ({', '.join(tipos)}) · maior vão sem novidade {vao:.1f} s",
               f"- Trilha: {estado.get('trilha') or '—'} (abaixo {estado.get('abaixo_db', '—')} dB) · sons: {len(cues)} cues · paleta: "
               + ", ".join(f"{k} {tuple(v)}" for k, v in (estado.get('pal') or {}).items()),
               f"- Fontes: {', '.join(Path(str(v)).stem for v in (estado.get('fontes') or {}).values())} · cor do vídeo: {estado.get('grade') or 'sem grade'}",
               f"- Câmera: {len(camera)} punch-ins ({punch})",
               f"- Texto atrás da pessoa: {txt_atras}",
               f"- Transições e efeitos: {trans}" + (f" · clipes do banco: {len(clipes)}" if clipes else ""),
               (f"- **✖ O portão (trava densidade do nota.py) vai REPROVAR este plano:** {'; '.join(falhas)}. Corrija a direção antes de pedir o ok."
                if falhas else f"- ✓ Densidade dentro do portão (vão ≤ {vao_max:g} s, {len(tipos_n)} tipos, texto atrás"
                               + (" não exigido pela régua do DNA)" if rg["atras_min"] < 1 and not tem_atras
                                  else " dispensado no modo básico)" if basico and not tem_atras else ")")
                               + (f" · régua do DNA {rg['dna']}" if rg["dna"] else "")), ""]
    linhas += ["## Cena a cena (texto, motion e som por tempo)", "",
               "| SC | de–até | peça (motion) | texto/nome | som | fala no trecho |", "|---|---|---|---|---|---|"]
    for k, e in enumerate(evs, 1):
        linhas.append(f"| {k:02d} | {e['de']:.1f}–{e['ate']:.1f} | {e['tipo']} | {str(e.get('nome', '')).replace('|', '/')[:40]} | "
                      f"{_som_de(cues, e['de'], e['ate'])} | {_fala(pal, e['de'], e['ate'])[:60]} |")
    linhas += ["", "Legenda: palavra a palavra do `prepara_legenda` (some onde o grafismo repete a palavra).", ""]
    (sai / "plano-direcao.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    _grava(sai / "plano-direcao.json", {"assinatura": ass, "dur": dur, "eventos": evs, "cues": sorted(cues, key=lambda c: c["t"]),
                                         "camera": camera, "atras": atras, "trilha": estado.get("trilha"), "extra": extra or {}})

    # folha de estilo: uma miniatura por peça (o quadro do corte no meio da peça + a camada de motion), 6 por linha
    tw, th, cols = 216, 384, 6
    mostra = evs[:36]
    rows = max(1, -(-len(mostra) // cols))
    folha = Image.new("RGB", (cols * tw, rows * (th + 34) + 40), (14, 14, 14))
    d = ImageDraw.Draw(folha)
    d.text((8, 10), f"{proj.name} · plano {ass} · {len(evs)} peças · {len(tipos)} tipos · vão máx {vao:.1f}s"
           + (" · ✖ REPROVA NA DENSIDADE: " + "; ".join(falhas) if falhas else " · ✓ densidade"),
           fill=(255, 90, 90) if falhas else (240, 240, 240), font=_fonte(20))
    for k, e in enumerate(mostra):
        t = min(dur - 0.05, e["de"] + min(0.6, (e["ate"] - e["de"]) / 2))
        fundo = _quadro_do_corte(proj, t).convert("RGBA")
        try:
            fundo.alpha_composite(desenha_quadro(int(round(t * fps))))
        except Exception:  # noqa: BLE001
            pass
        x, y = (k % cols) * tw, 40 + (k // cols) * (th + 34)
        folha.paste(fundo.convert("RGB").resize((tw, th)), (x, y))
        d.text((x + 4, y + th + 2), f"SC{k + 1:02d} {e['de']:.1f}s {e['tipo'][:18]}", fill=(255, 200, 61), font=_fonte())
        d.text((x + 4, y + th + 17), _som_de(cues, e["de"], e["ate"])[:30], fill=(170, 170, 170), font=_fonte(13))
    folha.save(sai / "folha-estilo.jpg", quality=85)
    p = _le(proj / ARQ)
    p["plano_gerado"] = {"assinatura": ass, "em": time.strftime("%Y-%m-%d %H:%M"), "densidade_ok": not falhas}
    p.pop("comparacao", None)                      # plano novo: o veredito do render anterior não vale mais
    _grava(proj / ARQ, p)
    print(f"✓ plano de direção {ass}: {sai / 'plano-direcao.md'} + {sai / 'folha-estilo.jpg'} ({len(evs)} peças, {len(tipos)} tipos, vão {vao:.1f}s)")
    if falhas:
        print(f"✖ o portão vai REPROVAR este plano na densidade: {'; '.join(falhas)}. Corrija a direção antes de mostrar.")
    copia = sai / "planos" / f"plano-direcao-{ass}.md"          # cada plano fica guardado: o que o usuário viu não some se outro sobrescrever
    copia.parent.mkdir(exist_ok=True)
    copia.write_text((sai / "plano-direcao.md").read_text())
    print(f"  mostre os dois ao usuário, espere o ok e rode protocolo.py <P> --aprovar-plano {ass} --ok \"<frase do usuário>\" (nada foi renderizado)")


# ------------------------------------------------------------------ comparação com a referência (depois do render)
def _duracao(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)], capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def _trocas(v):
    """Trocas de quadro (cena nova) por 10 s, pelo detector de cena do ffmpeg: mede o ritmo dos dois vídeos do mesmo jeito."""
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", str(v), "-vf", "scale=270:480,select='gt(scene,0.06)',showinfo", "-an", "-f", "null", "-"],
                       capture_output=True, text=True)
    n = r.stderr.count("pts_time:")
    d = _duracao(v)
    return round(10 * n / d, 1) if d else 0.0


def _quadro(v, t, w=270, h=480):
    from PIL import Image
    import io
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(v), "-frames:v", "1", "-vf", f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2",
                        "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
    try:
        return Image.open(io.BytesIO(r.stdout)).convert("RGB")
    except Exception:  # noqa: BLE001
        return Image.new("RGB", (w, h), (30, 30, 30))


def comparar(proj):
    from PIL import Image, ImageDraw
    proj = Path(proj).resolve()
    prot = carrega(proj)
    ref = prot.get("referencia") or {}
    nosso = proj / "saida" / "video.mp4"
    if not nosso.exists():
        sys.exit("✖ sem saida/video.mp4: renderize antes de comparar")
    rv = Path(ref["video"]) if ref.get("video") and Path(ref["video"]).exists() else None
    n, w, h = 6, 270, 480
    folha = Image.new("RGB", (n * w, 2 * h + 70), (14, 14, 14))
    d = ImageDraw.Draw(folha)
    dn, dr = _duracao(nosso), (_duracao(rv) if rv else 0.0)
    for k in range(n):
        u = (k + 0.5) / n
        if rv:
            folha.paste(_quadro(rv, u * dr, w, h), (k * w, 24))
        folha.paste(_quadro(nosso, u * dn, w, h), (k * w, h + 60))
    sem_ref = ref.get("origem") == "nenhuma"
    d.text((6, 6), "SEM REFERÊNCIA · confira o nosso contra a régua do DNA ou do formato" if sem_ref else
           f"REFERÊNCIA · {ref.get('nome') or ref.get('caminho') or 'sem vídeo (decomposição/projeto)'}", fill=(255, 200, 61), font=_fonte(18))
    d.text((6, h + 40), f"NOSSO · {proj.name}", fill=(255, 200, 61), font=_fonte(18))
    ev = _le(proj / "saida" / "eventos.json").get("eventos", [])
    tipos = len({e["tipo"] for e in ev})
    tn = _trocas(nosso)
    tr = _trocas(rv) if rv else None
    folha.save(proj / "saida" / "comparacao-referencia.jpg", quality=85)
    md = [f"# Comparação com a referência · {proj.name}", "",
          f"Folha: `saida/comparacao-referencia.jpg` (em cima a referência, embaixo o nosso, nos mesmos pontos do vídeo).", "",
          "| Medida | Referência | Nosso |", "|---|---|---|",
          f"| Duração | {dr:.1f} s | {dn:.1f} s |" if rv else f"| Duração | — | {dn:.1f} s |",
          f"| Mudanças de quadro por 10 s (detector de cena; só indicativo: não mede a riqueza da peça) | {tr if tr is not None else '—'} | {tn} |",
          f"| Peças da direção / tipos | — | {len(ev)} / {tipos} |", "",
          "## Conferência (preencha olhando as duas, junto com o usuário)", "",
          "| Item | Referência | Nosso | igual / acima / abaixo |", "|---|---|---|---|"]
    md += [f"| {i} | | | |" for i in ("Ritmo (algo novo a cada quanto)", "Motions (entradas, peso, variedade)", "Transições e efeitos",
                                        "Texto na tela e legenda", "Som (efeitos casados, trilha)", "Acabamento (cor, rosto livre, zona segura)")]
    if sem_ref:
        rg = regua_densidade(proj)
        troca = {"Folha: ": "Folha: `saida/comparacao-referencia.jpg` (só o nosso: o usuário não trouxe referência).",
                 "## Conferência": "## Conferência (sem referência: preencha contra a régua, junto com o usuário)",
                 "| Item | Referência": "| Item | Régua | Nosso | igual / acima / abaixo |"}
        md = [next((v for k, v in troca.items() if ln.startswith(k)), ln) for ln in md]
        md.insert(3, f"Régua desta peça: {'DNA ' + rg['dna'] + ' (`editor-reels/DNAs.md`), ' if rg['dna'] else ''}"
                     f"algo novo a cada {rg['vao_max']:g} s no máximo, {rg['tipos_min']}+ tipos de peça"
                     + (", texto atrás da pessoa" if rg["atras_min"] else "") + "; no caminho plano, a regra da skill do formato. "
                     "`igual` = cumpre a régua; `abaixo` = volta para a Revisão.")
        md.insert(4, "")
    md += ["", "O número é apoio; o veredito é do olho, item a item, com o usuário. Veredito: `protocolo.py <P> --veredito igual|acima|abaixo --nota \"...\"`. Abaixo em qualquer item → Revisão (`reference/portao.md`) e volta ao plano.", ""]
    (proj / "saida" / "comparacao-referencia.md").write_text("\n".join(md), encoding="utf-8")
    p = _le(proj / ARQ)
    p["comparado"] = {"video": assinatura_video(proj), "em": time.strftime("%Y-%m-%d %H:%M")}
    p.pop("comparacao", None)                      # comparação nova: o veredito é dado de novo, olhando esta folha
    _grava(proj / ARQ, p)
    if tr is not None and tr > 0 and tn < 0.7 * tr:
        print(f"⚠ ritmo medido abaixo da referência: {tn} mudanças/10 s contra {tr} (confira no olho)")
    print(f"✓ {proj / 'saida' / 'comparacao-referencia.jpg'} + .md (nosso {tn} trocas/10 s · referência {tr if tr is not None else '—'})")


# ------------------------------------------------------------------ CLI
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("projeto")
    ap.add_argument("--regua", action="store_true")
    ap.add_argument("--briefing", action="store_true")
    ap.add_argument("--objetivo"); ap.add_argument("--publico"); ap.add_argument("--duracao"); ap.add_argument("--formato")
    ap.add_argument("--referencia", help="vídeo, pasta ou nome da régua; \"nenhuma\" quando o usuário não tem e deixou a escolha com você")
    ap.add_argument("--dna", choices=list(DNAS), help="reel: o DNA escolhido (a régua de densidade do portão é a dele)")
    ap.add_argument("--aprovar-plano", metavar="ASSINATURA", help="a assinatura do plano que o usuário viu (topo do plano-direcao.md)")
    ap.add_argument("--ok", metavar="FRASE", help="com --aprovar-plano: a frase do usuário que aprovou, gravada como prova")
    ap.add_argument("--lote", action="store_true", help="com --briefing/--automatico: <P> é a pasta do lote; com --aprovar-plano: <P> é a amostra e o ok sobe para a pasta de cima (o lote)")
    ap.add_argument("--automatico", metavar="FRASE")
    ap.add_argument("--comparar", action="store_true")
    ap.add_argument("--veredito", choices=["igual", "acima", "abaixo"])
    ap.add_argument("--nota", default="")
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args()
    proj = Path(a.projeto).expanduser().resolve()
    proj.mkdir(parents=True, exist_ok=True)
    agora = time.strftime("%Y-%m-%d %H:%M")

    if a.regua:
        r = regua()
        if not r:
            print("Este cofre ainda não tem régua de criativos aprovados (base/INDICE.md). Peça ao usuário 2 ou 3 anúncios que já vendem no nicho "
                  "dele (arquivo, pasta ou um vídeo que ele mesmo aprovou) e grave o escolhido com --referencia <caminho>.")
            return
        print("Criativos aprovados (régua): proponha 2 ou 3 ao usuário quando ele não trouxer referência")
        for k, (nome, ensina, onde, mp4) in enumerate(r, 1):
            print(f" {k}. {nome}\n    ensina: {ensina}\n    vídeo: {mp4 or '(sem export; ver ' + onde[:80] + ')'}")
        return
    if a.status:
        print(json.dumps(carrega(proj), ensure_ascii=False, indent=1))
        return

    alvo = proj / ARQ
    p = _le(alvo)
    if a.briefing or a.referencia:
        if a.lote:
            p["lote"] = True
        if a.briefing:
            p["briefing"] = {k: v for k, v in {"objetivo": a.objetivo, "publico": a.publico, "duracao": a.duracao, "formato": a.formato}.items() if v}
            p["briefing"]["em"] = agora
        if a.referencia:
            p["referencia"] = resolve_referencia(a.referencia)
        p.pop("plano_aprovado", None)
        _grava(alvo, p)
        print(f"✓ briefing/referência gravados em {alvo}")
    if a.dna:
        p["dna"] = a.dna
        p.pop("plano_aprovado", None)              # régua nova: o plano é medido (--so-plano) e aprovado de novo
        p.pop("plano_gerado", None)
        _grava(alvo, p)
        print(f"✓ DNA {a.dna} gravado em {alvo} (régua: {regua_densidade(proj)['arquivo']})")
    if a.automatico:
        if len(a.automatico.strip()) < 8:
            sys.exit("✖ escreva a frase do usuário que pediu o automático (ex.: \"faz no automático, não precisa me mostrar\")")
        p["automatico"] = {"pedido": a.automatico.strip(), "em": agora}
        if a.lote:
            p["lote"] = True
        _grava(alvo, p)
        print(f"✓ automático registrado ({'lote' if a.lote else 'projeto'}): \"{a.automatico.strip()}\"")
    if a.aprovar_plano:
        g = p.get("plano_gerado")
        if not g or not (proj / "saida" / "plano-direcao.md").exists():
            sys.exit("✖ não há plano de direção gerado: rode a direção com --so-plano e mostre ao usuário antes")
        if a.aprovar_plano.strip() != g["assinatura"]:
            visto = proj / "saida" / "planos" / f"plano-direcao-{a.aprovar_plano.strip()}.md"
            sys.exit(f"✖ o usuário aprovou o plano {a.aprovar_plano.strip()}, mas o plano gerado nesta pasta agora é o {g['assinatura']} "
                     f"(outra execução do --so-plano gravou por cima{'; o que ele viu está em ' + str(visto) if visto.exists() else ''}). "
                     "Mostre o plano atual e aprove com a assinatura dele, ou refaça a direção do plano que ele aprovou.")
        if not a.ok or len(a.ok.strip()) < 2:
            sys.exit("✖ escreva a frase do usuário que aprovou o plano: --ok \"<frase>\" (ex.: --ok \"pode renderizar\")")
        if g.get("densidade_ok") is False:
            sys.exit("✖ este plano reprova na densidade do portão (ver o ✖ em saida/plano-direcao.md): corrija a direção, "
                     "rode --so-plano de novo e mostre antes de aprovar")
        p["plano_aprovado"] = {"assinatura": g["assinatura"], "ok": a.ok.strip(), "em": agora}
        p.pop("comparacao", None)                  # plano novo aprovado: o veredito do render anterior não vale mais
        _grava(alvo, p)
        if a.lote:
            L = proj.parent / ARQ
            lp = _le(L)
            lp.update({"lote": True, "lote_aprovado": {"amostra": proj.name, "assinatura": g["assinatura"], "ok": a.ok.strip(), "em": agora}})
            _grava(L, lp)
            print(f"✓ plano {g['assinatura']} aprovado como plano do lote ({L}): os outros vídeos seguem sem parar")
        else:
            print(f"✓ plano {g['assinatura']} aprovado: pode renderizar (rode a direção sem --so-plano)")
    if a.comparar:
        comparar(proj)
    if a.veredito:
        p = _le(alvo)
        sig = assinatura_video(proj)
        if not sig or not (proj / "saida" / "comparacao-referencia.jpg").exists() or (p.get("comparado") or {}).get("video") != sig:
            sys.exit("✖ sem comparação deste vídeo: rode protocolo.py <P> --comparar (depois do render), olhe a folha "
                     "saida/comparacao-referencia.jpg com o usuário e só então grave o --veredito")
        p["comparacao"] = {"veredito": a.veredito, "nota": a.nota, "em": agora, "video": sig}
        _grava(alvo, p)
        print(f"✓ veredito contra a referência: {a.veredito}" + ("" if a.veredito in VEREDITOS_OK else " → Revisão e volta ao plano (o export recusa)"))


if __name__ == "__main__":
    main()
