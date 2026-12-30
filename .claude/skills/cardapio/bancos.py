#!/usr/bin/env python3
# BLACK UNLEASHED · cardápio visual · aba Bancos de mídia · código original (OPR-83)
"""Bancos de mídia no cardápio: Banco-Estudio, Banco-Proprio e, em instalação anterior, Banco-Premium, item a item, com prévia.

Não entra no Cardapio.html (ia estourar): cada banco × categoria vira uma página própria em
01-Base/Cardapio/Bancos/<banco>-<categoria>.html, e as prévias são arquivos pequenos em Bancos/_previas/
(clip mudo de 3 s com quadro de capa, miniatura, amostra de áudio com a onda, LUT aplicada a um quadro neutro).
A página só põe o src quando o cartão chega perto da tela (lazy de verdade, nada de iframe).

Códigos: banco:<premium|estudio|proprio>:<categoria>:<slug>  (ex.: banco:estudio:overlay:reflexo-anel).
Chamado pelo cardapio.py (gerar, busca, valida); sozinho: python3 bancos.py [--so premium] [--limite N]
"""
import csv
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PRODUTO = Path.home() / "Cofres" / "Produto-Cofre"   # cofre mestre: só existe na máquina do dono
MIDIA = {".png", ".jpg", ".jpeg", ".ogg", ".wav", ".mp3", ".flac", ".aiff", ".mp4", ".webm", ".mov", ".blend", ".fbx"}
SOM = {".ogg", ".wav", ".mp3", ".flac", ".aiff"}
AVISO_PREMIUM = ""   # Banco-Premium: só em instalação anterior
AVISO_PROPRIO = "Cru, sem tratamento e uso interno. Para entrar num vídeo, trate e leve ao Banco-Estudio com recibo."

BANCOS = [("premium", "Banco-Premium"), ("estudio", "Banco-Estudio"), ("proprio", "Banco-Proprio")]
CATEGORIAS = {  # (banco, categoria): título da página, na ordem em que aparecem
    "premium": [("overlay", "Overlays"), ("transicao", "Transições"), ("lut", "LUTs (.cube)"), ("moldura", "Molduras"),
                ("textura", "Texturas"), ("som", "Sons")],
    "estudio": [("3d", "Ícones 3D"), ("som", "Sons"), ("trilha", "Trilhas"), ("fonte", "Fontes"),
                ("objeto", "Objetos 3D e b-roll"), ("overlay", "Overlays"), ("transicao", "Transições"), ("lut", "LUTs (.cube)"),
                ("moldura", "Molduras"), ("textura", "Texturas")],
    "proprio": [("som", "Sons crus"), ("trilha", "Trilhas candidatas")],
}


def slug(s):
    s = s.lower()
    for a, b in (("áàâãä", "a"), ("éèêë", "e"), ("íìîï", "i"), ("óòôõö", "o"), ("úùûü", "u"), ("ç", "c")):
        for ch in a:
            s = s.replace(ch, b)
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s)).strip("-") or "item"


def sem_grupo_repetido(s, grupo):
    """es-overlay-reflexo-anel → reflexo-anel (o id do catálogo repete o grupo no começo do nome)."""
    g = slug(grupo) if grupo else ""
    return s[len(g) + 1:] if g and s.startswith(f"{g}-{g}") else s


def _cache():
    """OPR-148: o cache (sha do Banco-Proprio, bruto da pessoa) mora na gêmea; o caminho vem do cardapio.cache()."""
    import cardapio
    return cardapio.cache()


def _midia_de(raiz):
    """OPR-259: a mídia mora na gêmea (midia_dir do config.md); sem isso, <cofre>/05-Midia."""
    import sys
    sys.path.insert(0, str(Path(raiz) / ".claude/skills/estudio-video/scripts"))
    from caminhos import midia
    return midia(raiz)


def raiz_banco(raiz, nome):
    """Onde ler a lista do banco: o mestre (Produto-Cofre, versão mais nova) se existir, senão 05-Midia do cofre."""
    for p in (PRODUTO / nome, _midia_de(raiz) / "Bancos" / nome, _midia_de(raiz) / nome):
        if p.is_dir():
            return p
    return None


def onde(raiz, nome, rel, mestre):
    """Caminho para o agente: o do cofre (05-Midia) se o arquivo está lá; senão o do Produto-Cofre (absoluto)."""
    v = _midia_de(raiz) / nome / rel
    if v.exists() or (_midia_de(raiz) / "Bancos" / nome / rel).exists():
        return f"05-Midia/{nome}/{rel}", ""   # OPR-259: nome lógico; quem usa resolve por caminhos.real()
    return str(mestre / rel), f"Só no Produto-Cofre ({nome} v1.1): falta copiar para 05-Midia/{nome}."


# ---------------------------------------------------------------- listas
def _le(p):
    return json.loads(p.read_text(encoding="utf-8"))["itens"] if p.exists() else []


def lista_premium(raiz):
    m = raiz_banco(raiz, "Banco-Premium")
    if not m:
        return []
    out = []
    for it in _le(m / "catalogo" / "efeitos.json") + _le(m / "catalogo" / "luts.json") + _le(m / "catalogo" / "sons.json"):
        tipo = it["tipo"]
        ond, av = onde(raiz, "Banco-Premium", it["arquivo"], m)
        ext = Path(it["arquivo"]).suffix.lower()
        if tipo == "lut":
            pv = "lut"
        elif tipo == "som":
            pv = "audio"
        elif ext in (".mp4", ".webm", ".mov"):
            pv = "video"
        else:
            pv = "imagem"
        aviso = AVISO_PREMIUM
        if it.get("nao_usar_em_celular") or it.get("grupo") == "log":
            aviso = ("LUT de conversão de câmera (log): nunca em vídeo de celular. " + aviso).strip()
        if av:
            aviso = (aviso + " " + av).strip()
        nome = it.get("papel") or Path(it["arquivo"]).stem
        if tipo == "lut" and it.get("faz"):
            nome = f"{Path(it['arquivo']).stem} · {it['faz']}"
        out.append({
            "codigo": f"banco:premium:{tipo}:{sem_grupo_repetido(slug(it['id'].removeprefix('pr-').removeprefix('lut-')), it.get('grupo', ''))}",
            "nome": nome, "banco": "premium", "categoria": tipo, "grupo": it.get("grupo", ""),
            "quando_usar": it.get("quando_usar", ""), "aviso": aviso, "onde": ond, "id_catalogo": it["id"],
            "fonte": str(m / it["arquivo"]), "previa": pv, "dur": it.get("duracao_s"),
            "mistura": it.get("mistura"), "alfa": bool(it.get("transparencia")), "ativo": it.get("ativo"),
            "ponto_forte": it.get("ponto_forte_s"), "nivel": it.get("nivel"),
            "chaves": it.get("palavras_chave", []),
        })
    return out


def lista_estudio(raiz):
    m = raiz_banco(raiz, "Banco-Estudio")
    if not m:
        return []
    out, vistos = [], set()

    def poe(it, cat, pv, nome, grupo="", **extra):
        ond, av = onde(raiz, "Banco-Estudio", it["arquivo"], m)
        vistos.add(it["arquivo"])
        cid = it.get("id") or slug(Path(it["arquivo"]).stem)
        for pre in ("3d-", "som-", "trilha-", "objetos-", "broll-"):
            cid = cid.removeprefix(pre)
        out.append(dict({
            "codigo": f"banco:estudio:{cat}:{slug(cid)}", "nome": nome, "banco": "estudio", "categoria": cat,
            "grupo": grupo, "quando_usar": it.get("quando_usar", ""), "aviso": av, "onde": ond,
            "id_catalogo": it.get("id", ""), "fonte": str(m / it["arquivo"]), "previa": pv,
            "dur": it.get("duracao_s"), "chaves": it.get("palavras_chave", []), "licenca": it.get("licenca", ""),
        }, **extra))

    for it in _le(m / "catalogo" / "3d.json"):
        poe(it, "3d", "imagem", it["papel"].removeprefix("ícone 3D: "), it.get("estilo", ""))
    for it in _le(m / "catalogo" / "sons.json"):
        poe(it, "som", "audio", it["papel"], it.get("grupo", ""), ponto_forte=it.get("ponto_forte_s"), nivel=it.get("nivel"))
    for it in _le(m / "catalogo" / "trilhas.json"):
        poe(it, "trilha", "audio", f"{it.get('titulo_original', '')} · {it['papel']}", it.get("clima", ""),
            enche=it.get("enche_aos_s"), nivel="trilha")
    for it in _le(m / "catalogo" / "objetos.json"):
        ext = Path(it["arquivo"]).suffix.lower()
        poe(it, "objeto", "video" if ext in (".mp4", ".webm") else "imagem", it["papel"],
            "b-roll" if it.get("tipo") == "broll" else ("com transparência" if ext in (".webm", ".png") else ""),
            alfa=ext in (".webm", ".png"), mistura="normal")
    for it in _le(m / "catalogo" / "efeitos.json") + _le(m / "catalogo" / "luts.json"):      # feitos por nós
        tipo, ext, stem = it["tipo"], Path(it["arquivo"]).suffix.lower(), Path(it["arquivo"]).stem
        poe({**it, "id": stem}, tipo, "lut" if tipo == "lut" else "video" if ext in (".mp4", ".webm") else "imagem",
            f"{stem} · {it['faz']}" if tipo == "lut" and it.get("faz") else it["papel"], it.get("grupo", ""), id_catalogo=it["id"],
            mistura=it.get("mistura"), alfa=bool(it.get("transparencia")), ativo=it.get("ativo"),
            **({"aviso": "LUT de conversão de câmera (log): nunca em vídeo de celular."} if it.get("nao_usar_em_celular") else {}))
    # o que está na pasta e ainda não tem ficha no catálogo (ex.: ícones e fontes que entraram na v1.1)
    for p in sorted((m / "3d").rglob("*.png")):
        rel = str(p.relative_to(m))
        if rel not in vistos:
            nome = p.stem.replace("-", " ")
            poe({"arquivo": rel, "quando_usar": f"quando a fala cita {p.parent.name.replace('-', ' ')} (sem ficha no catálogo)"},
                "3d", "imagem", nome, "sem ficha")
    for p in sorted((m / "fontes").rglob("*")):
        if p.suffix.lower() in (".ttf", ".otf", ".woff2"):
            rel = str(p.relative_to(m))
            fam = re.sub(r"[-_ ](Regular|Variable|var.*)$", "", p.stem, flags=re.I)
            poe({"arquivo": rel, "quando_usar": "título, legenda ou rótulo do vídeo (licença OFL na pasta)"},
                "fonte", "fonte", fam.replace("-", " "), p.suffix[1:].upper())
    return out


def _sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def separa_proprio(raiz):
    """Cada arquivo de mídia do Banco-Proprio numa classe: duplicado do Banco-Estudio (sha256 igual ao original ou
    ao tratado do manifesto), original do 3dicons, cru de um objeto do Estudio, teste/folha, ou próprio (fica no
    cardápio). Devolve (linhas, raiz_do_banco)."""
    bp = PRODUTO / "Banco-Proprio"
    if not bp.is_dir():
        return [], None
    est = raiz_banco(raiz, "Banco-Estudio")
    ref = {}
    for nome in ("Banco-Estudio", "Banco-Premium"):
        mf = (PRODUTO / nome / "_manifesto.jsonl")
        if not mf.exists():
            continue
        for ln in mf.read_text(encoding="utf-8").splitlines():
            d = json.loads(ln)
            for k in ("sha256", "sha256_original"):
                if d.get(k):
                    ref.setdefault(d[k], (nome, d["arquivo"]))
    CACHE = _cache()
    cache_p = CACHE / "proprio-sha.json"
    try:
        cache = json.loads(cache_p.read_text())
    except (OSError, ValueError):
        cache = {}
    arqs = [p for p in sorted(bp.rglob("*")) if p.is_file() and p.suffix.lower() in MIDIA and "/three/" not in str(p)]

    def h(p):
        rel, st = str(p.relative_to(bp)), p.stat()
        c = cache.get(rel)
        if c and c[0] == st.st_size and c[1] == int(st.st_mtime):
            return c[2]
        return _sha(p)
    with ThreadPoolExecutor(8) as ex:
        hs = list(ex.map(h, arqs))
    est3d = {p.name: str(p.relative_to(est)) for p in (est / "3d").rglob("*.png")} if est else {}
    estobj = {p.stem: str(p.relative_to(est)) for p in (est / "objetos").glob("*")} if est else {}
    linhas, unicos = [], {}
    for p, sh in zip(arqs, hs):
        rel, st = str(p.relative_to(bp)), p.stat()
        cache[rel] = [st.st_size, int(st.st_mtime), sh]
        cl, gemeo = "proprio", ""
        if sh in ref:
            cl, gemeo = "duplicado-" + ref[sh][0].lower(), f"{ref[sh][0]}/{ref[sh][1]}"
        elif rel.startswith("originais-3dicons/") or "/3dicons-1024/" in rel:
            cl = "original-3dicons"
            alvo = est3d.get(p.name) or next((v for k, v in est3d.items() if p.parent.name in v), "")
            gemeo = f"Banco-Estudio/{alvo}" if alvo else ""
        elif "/crus/higgsfield/" in rel:
            base = re.sub(r"^E-\d+[a-z]?-", "", p.stem)
            cl, gemeo = "cru-de-objeto-estudio", f"Banco-Estudio/{estobj.get(base, 'objetos/' + base + '.webm')}"
        elif "/frente2/" not in rel and "/crus/trilhas/" not in rel:
            cl = "teste-ou-folha"
        elif sh in unicos:
            cl, gemeo = "duplicado-interno", "Banco-Proprio/" + unicos[sh]
        if cl == "proprio":
            unicos[sh] = rel
        linhas.append({"arquivo": rel, "classe": cl, "gemeo": gemeo, "sha256": sh})
    CACHE.mkdir(parents=True, exist_ok=True)
    cache_p.write_text(json.dumps(cache))
    return linhas, bp


def lista_proprio(raiz, linhas=None, bp=None):
    if linhas is None:
        linhas, bp = separa_proprio(raiz)
    out = []
    for ln in linhas:
        if ln["classe"] != "proprio":
            continue
        p = bp / ln["arquivo"]
        trilha = "/crus/trilhas/" in ln["arquivo"]
        if p.suffix.lower() not in SOM:
            continue
        pasta = p.parent.name
        grupo = {"k-interface-sounds": "Kenney interface", "k-ui-audio": "Kenney UI", "k-rpg-audio": "Kenney RPG",
                 "k-music-jingles": "Kenney jingles", "oga-sfx": "OpenGameArt", "frente2": "avulsos"}.get(pasta, pasta)
        if trilha:
            nome = re.sub(r"^\d+\s*", "", p.stem).replace("HoliznaCC0 - ", "") + " (HoliznaCC0)"
            grupo = "HoliznaCC0"
        else:
            nome = p.stem.replace("_", " ").replace("-", " ")
            if pasta == "frente2" and p.stem.startswith("bsb-"):
                grupo = "BigSoundBank"
        out.append({
            "codigo": f"banco:proprio:{'trilha' if trilha else 'som'}:" + (
                slug("holizna-" + re.sub(r"^\d+\s*", "", p.stem).replace("HoliznaCC0 - ", "")) if trilha
                else slug(('' if pasta == 'frente2' else pasta + '-') + p.stem)),
            "nome": nome, "banco": "proprio", "categoria": "trilha" if trilha else "som", "grupo": grupo,
            "quando_usar": "candidato que não entrou no Banco-Estudio: ouça e, se servir, trate e leve com recibo",
            "aviso": AVISO_PROPRIO, "onde": str(p), "id_catalogo": "", "fonte": str(p), "previa": "audio",
            "dur": None, "nivel": "trilha" if trilha else "curto", "chaves": [],
        })
    return out


def itens(raiz, so=None):
    """Todos os itens dos bancos (para busca, valida e gerar). Códigos repetidos ganham -2, -3."""
    linhas, bp = ([], None)
    todos = []
    if so in (None, "premium"):
        todos += lista_premium(raiz)
    if so in (None, "estudio"):
        todos += lista_estudio(raiz)
    if so in (None, "proprio"):
        linhas, bp = separa_proprio(raiz)
        todos += lista_proprio(raiz, linhas, bp)
    vistos = {}
    for it in todos:
        c = it["codigo"]
        if c in vistos:
            vistos[c] += 1
            it["codigo"] = f"{c}-{vistos[c]}"
        else:
            vistos[c] = 1
    return todos, linhas


def resolve(it):
    return {"codigo": it["codigo"], "nome": it["nome"], "aba": "banco", "banco": dict(BANCOS)[it["banco"]],
            "categoria": it["categoria"], "grupo": it.get("grupo", ""), "quando_usar": it["quando_usar"],
            "aviso": it.get("aviso", ""), "onde": it["onde"], "id_catalogo": it.get("id_catalogo", ""),
            "arquivos": {Path(it["onde"]).name: it["onde"]},
            "como_usar": ("Arquivo pronto do banco: use o caminho de 'onde' direto na edição (o estudio-video também acha "
                          "pelo id_catalogo). Respeite o aviso. Cite o código no plano de cenas (peca: \"" + it["codigo"] +
                          "\") para o Revisor conferir.")}


# ---------------------------------------------------------------- prévias (ffmpeg)
W, H = 216, 384          # clip e capa (9:16)
WI, HI = 360, 640        # miniatura de imagem e LUT


def ff(*args):
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", *map(str, args)],
                       capture_output=True, text=True)
    return r.returncode == 0, r.stderr.strip()[-300:]


def quadro_neutro(prev):
    """O quadro neutro (um vídeo da própria pessoa, se existir; sem ele, b-roll de mãos no notebook do Banco-Estudio, ou um degradê) + uma régua de cinza embaixo."""
    q = prev / "_quadro"
    q.mkdir(parents=True, exist_ok=True)
    a, b = q / f"neutro-{W}.jpg", q / f"neutro-{WI}.jpg"
    if a.exists() and b.exists():
        return a, b
    br = next((p / "broll" / "maos-digitando-notebook.mp4" for p in (PRODUTO / "Banco-Estudio",) if (p / "broll").is_dir()), None)
    jp = _cache() / "_midia" / "quadro-neutro.mp4"   # OPR-86: um vídeo da própria pessoa (opcional) mostra a LUT na pele de verdade
    for w, h, alvo in ((W, H, a), (WI, HI, b)):
        rh = h // 8
        if jp.exists():
            src = ["-ss", "0.3", "-i", jp]
            pega = f"[0:v]scale={w}:{h - rh}:force_original_aspect_ratio=increase,crop={w}:{h - rh},setsar=1[f]"
        elif br and br.exists():
            src = ["-ss", "2", "-i", br]
            pega = f"[0:v]scale={w}:{h - rh}:force_original_aspect_ratio=increase,crop={w}:{h - rh},setsar=1[f]"
        else:
            src = ["-f", "lavfi", "-i", f"gradients=s={w}x{h - rh}:c0=0x6b5a4e:c1=0xc9b8a6:n=2"]
            pega = "[0:v]setsar=1[f]"
        ok, err = ff(*src, "-f", "lavfi", "-i", f"color=c=gray:s={w}x{rh}",
                     "-filter_complex", pega + f";[1:v]geq=lum='X/W*255':cb=128:cr=128,setsar=1[r];[f][r]vstack,format=yuvj420p[v]",
                     "-map", "[v]", "-frames:v", "1", "-q:v", "3", alvo)
        if not ok:
            sys.exit(f"✗ quadro neutro: {err}")
    return a, b


def _novo(alvo, fonte):
    return not alvo.exists() or alvo.stat().st_mtime < Path(fonte).stat().st_mtime


def faz_previa(it, prev, neutros):
    """Gera a prévia do item (se ainda não existe) e devolve {p, po, w} relativos a Bancos/."""
    base = Path(it["banco"]) / it["categoria"] / it["codigo"].split(":")[-1]
    src = Path(it["fonte"])
    nW, nI = neutros
    r = {}
    if it["previa"] == "video":
        mp4, jpg = prev / base.with_suffix(".mp4"), prev / base.with_suffix(".jpg")
        mp4.parent.mkdir(parents=True, exist_ok=True)
        at = it.get("ativo") or {}
        de = float(at.get("de_s") or 0)
        dur = float(it.get("dur") or 3)
        t = max(0.5, min(3.0, (float(at.get("ate_s") or dur)) - de))
        if _novo(mp4, src):
            dec = ["-c:v", "libvpx-vp9"] if src.suffix == ".webm" else []
            fit = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1"
            mis = it.get("mistura") or "normal"
            if it.get("alfa"):
                fg = f"[0:v]fps=20,scale={W}:{H}:force_original_aspect_ratio=decrease,setsar=1,format=rgba[f]"
                g = fg + f";[1:v]fps=20,scale={W}:{H},setsar=1,format=rgba[b];[b][f]overlay=(W-w)/2:(H-h)/2:shortest=1,format=yuv420p[v]"
            elif mis in ("screen", "overlay", "lighten", "add"):
                modo = {"add": "addition"}.get(mis, mis)
                g = (f"[0:v]fps=20,{fit},format=gbrp[f];[1:v]fps=20,scale={W}:{H},setsar=1,format=gbrp[b];"
                     f"[b][f]blend=all_mode={modo}:shortest=1,format=yuv420p[v]")
            else:
                g = f"[0:v]fps=20,{fit},format=yuv420p[v]"
            ok, err = ff("-ss", de, "-t", t, *dec, "-i", src, "-loop", "1", "-t", t, "-i", nW, "-filter_complex", g,
                         "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "30",
                         "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-t", t, mp4)
            if not ok:
                return {"erro": err}
        if _novo(jpg, mp4):
            pico = (float(at.get("pico_s")) - de) if at.get("pico_s") is not None else t / 2
            ff("-ss", max(0, min(t - 0.1, pico)), "-i", mp4, "-frames:v", "1", "-q:v", "5", jpg)
        r = {"p": str(base.with_suffix(".mp4")), "po": str(base.with_suffix(".jpg"))}
    elif it["previa"] == "imagem":
        tresd = it["categoria"] == "3d"
        out = prev / base.with_suffix(".png" if tresd or (it["banco"] == "estudio" and src.suffix == ".png") else ".jpg")
        out.parent.mkdir(parents=True, exist_ok=True)
        if _novo(out, src):
            if out.suffix == ".png":
                lado = 192 if tresd else WI
                ok, err = ff("-i", src, "-vf", f"scale={lado}:{lado}:force_original_aspect_ratio=decrease", "-frames:v", "1", out)
            elif it.get("alfa"):
                ok, err = ff("-i", nI, "-i", src, "-filter_complex",
                             f"[1:v]scale={WI}:{HI}:force_original_aspect_ratio=decrease[f];[0:v][f]overlay=(W-w)/2:(H-h)/2,format=yuvj420p[v]",
                             "-map", "[v]", "-frames:v", "1", "-q:v", "4", out)
            else:
                ok, err = ff("-i", src, "-vf", f"scale={WI}:{HI}:force_original_aspect_ratio=increase,crop={WI}:{HI}",
                             "-frames:v", "1", "-q:v", "4", out)
            if not ok:
                return {"erro": err}
        r = {"p": str(out.relative_to(prev))}
    elif it["previa"] == "lut":
        out = prev / base.with_suffix(".jpg")
        out.parent.mkdir(parents=True, exist_ok=True)
        if _novo(out, src):
            # caminho escapado como valor de filtro (o ':' de 'C:' partia a opção no Windows, #3103)
            f = str(src).replace("\\", "/").replace(":", "\\\\:").replace("'", "\\\\\\'")
            for ch in ",;[]":
                f = f.replace(ch, "\\" + ch)
            ok, err = ff("-i", nI, "-vf", f"lut3d=file={f}", "-frames:v", "1", "-q:v", "4", out)
            if not ok:
                return {"erro": err}
        r = {"p": str(out.relative_to(prev)), "antes": f"_quadro/{nI.name}"}
    elif it["previa"] == "audio":
        mp3, png = prev / base.with_suffix(".mp3"), prev / base.with_suffix(".png")
        mp3.parent.mkdir(parents=True, exist_ok=True)
        if _novo(mp3, src):
            dur = it.get("dur")
            if not dur:
                pr = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(src)],
                                    capture_output=True, text=True).stdout.strip()
                dur = float(pr or 0) or 5.0
            if it.get("nivel") == "trilha":
                ini = float(it.get("enche") or 0)
                ini = ini if ini + 12 < dur else 0
                t = min(12.0, dur - ini)
            else:
                pf = float(it.get("ponto_forte") or 0)
                ini = max(0.0, pf - 1.5) if pf > 4 else 0.0
                t = min(5.0, dur - ini)
            fade = max(0.05, min(0.4, t / 4))
            ok, err = ff("-ss", ini, "-t", t, "-i", src, "-vn", "-ac", "1", "-ar", "32000", "-c:a", "libmp3lame", "-b:a", "48k",
                         "-af", f"afade=t=out:st={max(0, t - fade):.2f}:d={fade:.2f}", mp3)
            if not ok:
                return {"erro": err}
            it["_t"] = round(t, 1)
        if _novo(png, mp3):
            ff("-i", mp3, "-filter_complex", "showwavespic=s=480x80:colors=white:split_channels=0:scale=sqrt", "-frames:v", "1", png)
        r = {"p": str(base.with_suffix(".mp3")), "w": str(base.with_suffix(".png"))}
    elif it["previa"] == "fonte":
        out = prev / base.with_suffix(src.suffix)
        out.parent.mkdir(parents=True, exist_ok=True)
        if _novo(out, src):
            shutil.copy2(src, out)
        r = {"p": str(base.with_suffix(src.suffix))}
    return r


# ---------------------------------------------------------------- páginas
def gera(raiz, tema, marca_nome, saida_dir=None, so=None, limite=None, jobs=10, log=print, relativo_a=None):
    """Gera Bancos/<banco>-<cat>.html + Bancos/index.html + Bancos/proprio-separacao.csv.
    Devolve o resumo para a aba Bancos do Cardapio.html: [{banco, titulo, categorias:[{id, titulo, n, pagina, capas}]}]."""
    if not shutil.which("ffmpeg"):
        sys.exit("✗ as prévias dos bancos precisam do ffmpeg (brew install ffmpeg)")
    # OPR-148: sem --saida, os Bancos (páginas + _previas) moram na gêmea (lógico: 01-Base/Cardapio/Bancos)
    import cardapio
    pasta = Path(saida_dir) if saida_dir else cardapio.caminhos.pesado(raiz / "01-Base" / "Cardapio" / "Bancos", raiz)
    prev = pasta / "_previas"
    prev.mkdir(parents=True, exist_ok=True)
    neutros = quadro_neutro(prev)
    todos, linhas = itens(raiz, so)
    if limite:                                         # teste rápido: N por categoria
        cont, keep = {}, []
        for it in todos:
            k = (it["banco"], it["categoria"])
            cont[k] = cont.get(k, 0) + 1
            if cont[k] <= limite:
                keep.append(it)
        todos = keep
    log(f"• bancos: {len(todos)} itens; prévias em {prev}")
    feitos = [0]

    def um(it):
        r = faz_previa(it, prev, neutros)
        feitos[0] += 1
        if feitos[0] % 250 == 0:
            log(f"  … {feitos[0]}/{len(todos)} prévias")
        return r
    with ThreadPoolExecutor(jobs) as ex:
        pvs = list(ex.map(um, todos))
    erros = [(it["codigo"], r["erro"]) for it, r in zip(todos, pvs) if "erro" in r]
    for c, e in erros[:10]:
        log(f"  ✗ {c}: {e}")
    modelo = (AQUI / "bancos.html").read_text(encoding="utf-8")
    gerado = f"{datetime.datetime.now():%d/%m/%Y %H:%M}"
    resumo, paginas = [], []
    for b, btit in BANCOS:
        cats = []
        for c, ctit in CATEGORIAS[b]:
            sel = [(it, pv) for it, pv in zip(todos, pvs) if it["banco"] == b and it["categoria"] == c and "erro" not in pv]
            if not sel:
                continue
            nome = f"{b}-{c}.html"
            capas = [pv.get("po") or pv.get("w") or pv["p"] for it, pv in sel
                     if (pv.get("po") or pv.get("w") or pv["p"]).endswith((".jpg", ".png"))][:4]
            cats.append({"id": c, "titulo": ctit, "n": len(sel), "pagina": nome, "capas": capas,
                         "grupos": sorted({it["grupo"] for it, _ in sel if it["grupo"]}),
                         "tipo": sel[0][0]["previa"], "itens": sel})
        if cats:
            resumo.append({"banco": b, "titulo": btit, "categorias": cats})
    nav = [{"banco": r["titulo"], "cats": [{"titulo": c["titulo"], "n": c["n"], "href": c["pagina"]} for c in r["categorias"]]}
           for r in resumo]
    sep = {}
    for ln in linhas:
        sep[ln["classe"]] = sep.get(ln["classe"], 0) + 1
    for r in resumo:
        for c in r["categorias"]:
            its = [{"c": it["codigo"], "n": it["nome"], "g": it["grupo"], "q": it["quando_usar"], "a": it.get("aviso", ""),
                    "t": it["previa"], "o": it["onde"], "k": " ".join(it.get("chaves", [])),
                    "d": it.get("_t") or (round(it["dur"], 1) if it.get("dur") else None), **pv} for it, pv in c["itens"]]
            dados = {"modo": "pagina", "banco": r["titulo"], "cat": c["titulo"], "grupos": c["grupos"], "itens": its,
                     "nav": nav, "aqui": c["pagina"], "marca": marca_nome, "gerado": gerado}
            escreve(pasta / c["pagina"], modelo, tema, dados, f"{r['titulo']} · {c['titulo']}")
            paginas.append(c["pagina"])
    if linhas:
        with open(pasta / "proprio-separacao.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["arquivo", "classe", "gemeo", "sha256"])
            w.writeheader()
            w.writerows(linhas)
    idx = {"modo": "indice", "nav": nav, "marca": marca_nome, "gerado": gerado, "separacao": sep,
           "bancos": [{"titulo": r["titulo"], "banco": r["banco"],
                       "cats": [{"titulo": c["titulo"], "n": c["n"], "href": c["pagina"], "capas": c["capas"], "tipo": c["tipo"]}
                                for c in r["categorias"]]} for r in resumo]}
    escreve(pasta / "index.html", modelo, tema, idx, "Bancos de mídia")
    tam = sum(p.stat().st_size for p in pasta.rglob("*") if p.is_file())
    log(f"✓ {pasta}/index.html + {len(paginas)} páginas ({len(todos) - len(erros)} prévias, {len(erros)} falharam, {tam / 1e6:.0f} MB)")
    rel = os.path.relpath(pasta, relativo_a or raiz / "01-Base" / "Cardapio")
    return [{"banco": r["banco"], "titulo": r["titulo"],
             "categorias": [{"id": c["id"], "titulo": c["titulo"], "n": c["n"], "pagina": f"{rel}/{c['pagina']}",
                             "capas": [f"{rel}/_previas/{x}" for x in c["capas"]], "tipo": c["tipo"]} for c in r["categorias"]]}
            for r in resumo], erros


def escreve(arq, modelo, tema, dados, titulo):
    html = modelo
    for k, v in tema.items():
        html = html.replace(f"%%{k}%%", str(v))
    html = html.replace("%%TITULO%%", titulo).replace("%%DADOS%%", json.dumps(dados, ensure_ascii=False).replace("</", "<\\/"))
    arq.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    import argparse
    sys.path.insert(0, str(AQUI))
    import cardapio  # noqa: E402
    ap = argparse.ArgumentParser(description="Bancos de mídia do cardápio")
    ap.add_argument("--so", choices=[b for b, _ in BANCOS])
    ap.add_argument("--limite", type=int, help="só N itens por categoria (teste)")
    ap.add_argument("--marca")
    ap.add_argument("--saida")
    a = ap.parse_args()
    mp = cardapio.acha_marca(a.marca)
    m = json.loads(mp.read_text(encoding="utf-8"))
    gera(cardapio.RAIZ, cardapio.tema(m), m.get("nome", ""), a.saida, a.so, a.limite)
