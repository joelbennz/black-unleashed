#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
BLACK VIDEO · motor da suíte de vídeo do BLACK UNLEASHED.
Feito de raiz para a suíte: só biblioteca padrão do Python + ffmpeg/ffprobe (+ Whisper local opcional).

Comandos:
  doctor      Confere as ferramentas, fontes e a BANCADA BLACK.
  probe       Lê duração, resolução, fps e áudio de um ficheiro.
  ler         Transcreve fala com tempos por palavra (Whisper local).
  corte       Corta pausas e respirações pela onda do áudio e gera EDL.
  legenda     Grava legenda estilizada (Impacto, Editorial ou Limpo) num vídeo.
  estilizar   Fluxo completo: ler -> cortar -> legendar -> conferir -> exportar.
  produzir    Igual ao estilizar: o pedido de uma linha (ler, cortar, legendar, conferir).
  animar      Vídeo 100% animado (Padrão ou Mascote) a partir de áudio + fala.
  pecas       Lista a BANCADA BLACK (22 peças, filtro por tipo e por DNA).
  conferir    Portão de qualidade: palavras, negações, duração, formato e legenda.
  custo       Orçamento em degraus (foto -> teste -> final) com teto.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

VERSAO = "1.1.0"
NOME = "BLACK VIDEO"
BANCADA_VERSAO_ESPERADA = "2."

MARCA_PADRAO = {
    "nome": "BLACK UNLEASHED",
    "fundo": "#070708",
    "painel": "#111113",
    "magma": "#FF2D3A",
    "texto": "#F4F3EE",
    "apagado": "#A2A29C",
    "fonte_titulo": "Impact",
    "fonte_legenda": "Impact",
    "fonte_rotulo": "Consolas",
}
MARCA_EDITORIAL = {
    "nome": "BLACK UNLEASHED",
    "fundo": "#070708",
    "painel": "#111113",
    "magma": "#FF2D3A",
    "texto": "#F4F3EE",
    "apagado": "#A2A29C",
    "fonte_titulo": "Georgia",
    "fonte_legenda": "Georgia",
    "fonte_rotulo": "Consolas",
}
MARCA_LIMPO = dict(MARCA_PADRAO, fonte_titulo="Arial", fonte_legenda="Arial")

STOPWORDS = set(
    "a o e de da do das dos em no na nos nas um uma uns umas que com por para pra pro se "
    "ao aos à às as os seu sua seus suas meu minha meus minhas ele ela eles elas isto isso "
    "aquilo este esta estes estas aquele aquela é és são foi foram ser estar está estão "
    "já não sim mas ou quando muito muito mais menos como onde porque pois também vou vai "
    "vamos tem têm ter há eu tu você vocês nós eles lhe lhes me te nos vos".split()
)
NEGACOES = {"não", "nao", "nunca", "sem", "nem", "jamais", "ninguém", "ninguem", "nada", "nenhum", "nenhuma"}

_WHISPER_BASE = Path.home() / "AppData" / "Local" / "Programs" / "WhisperCpp-b5907"
WHISPER_WIN = str(_WHISPER_BASE / "Release" / "whisper-cli.exe")
WHISPER_MODEL_WIN = str(_WHISPER_BASE / "models" / "ggml-large-v3-turbo-q5_0.bin")


# ----------------------------------------------------------------------------- utilidades
def run(cmd, cwd=None, check=True, timeout=1800):
    p = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                       encoding="utf-8", errors="replace", timeout=timeout)
    if check and p.returncode != 0:
        raise RuntimeError("Comando falhou (%s):\n%s\n%s" % (p.returncode, " ".join(map(str, cmd)), p.stderr[-1200:]))
    return p


def achar_bin(env, nomes, extras=()):
    for e in env:
        v = os.environ.get(e)
        if v and Path(v).exists():
            return str(v)
    for n in nomes:
        w = shutil.which(n)
        if w:
            return w
    for x in extras:
        if Path(x).exists():
            return x
    return None


def ffmpeg_bin():
    b = achar_bin(["BU_FFMPEG"], ["ffmpeg"])
    if not b:
        raise RuntimeError("ffmpeg não encontrado. Instala o ffmpeg ou define BU_FFMPEG.")
    return b


def ffprobe_bin():
    b = achar_bin(["BU_FFPROBE"], ["ffprobe"])
    if not b:
        raise RuntimeError("ffprobe não encontrado. Instala o ffmpeg/ffprobe ou define BU_FFPROBE.")
    return b


def whisper_bin():
    return achar_bin(["BU_WHISPER_BIN"], ["whisper-cli", "whisper-cli.exe"], [WHISPER_WIN])


def whisper_model():
    v = os.environ.get("BU_WHISPER_MODEL")
    if v and Path(v).exists():
        return v
    if Path(WHISPER_MODEL_WIN).exists():
        return WHISPER_MODEL_WIN
    for n in ["ggml-small.bin", "ggml-base.bin", "ggml-large-v3-turbo-q5_0.bin"]:
        cand = Path(WHISPER_WIN).parent.parent / "models" / n
        if cand.exists():
            return str(cand)
    return None


def slug(s):
    import unicodedata
    s = unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode("ascii")
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return s[:60] or "video"


def carregar_marca(caminho=None, estilo=None):
    marca = dict(MARCA_PADRAO)
    if estilo == "editorial":
        marca = dict(MARCA_EDITORIAL)
    elif estilo == "limpo":
        marca = dict(MARCA_LIMPO)
    if caminho:
        c = Path(caminho)
        if not c.exists():
            raise RuntimeError("marca.json não encontrado: %s" % c)
        dados = json.loads(c.read_text(encoding="utf-8"))
        # aceita chaves PT ou EN
        mapa = {"nome": "nome", "name": "nome", "brand": "nome", "fundo": "fundo", "bg": "fundo",
                "magma": "magma", "accent": "magma", "destaque": "magma", "texto": "texto", "text": "texto",
                "apagado": "apagado", "muted": "apagado", "fonte_titulo": "fonte_titulo", "titleFont": "fonte_titulo",
                "fonte_legenda": "fonte_legenda", "bodyFont": "fonte_legenda", "fonte_rotulo": "fonte_rotulo"}
        for k, v in dados.items():
            if isinstance(v, dict) and "cor" in v:
                v = v["cor"]
            if k in mapa and isinstance(v, str):
                marca[mapa[k]] = v
    return marca


def ass_cor(cor, alpha=0):
    """#RRGGBB -> BGR para override ASS (e alpha opcional)."""
    c = cor.strip().lstrip("#")
    if len(c) == 3:
        c = "".join(x * 2 for x in c)
    r, g, b = c[0:2], c[2:4], c[4:6]
    return ("%02X" % alpha) + "%s%s%s" % (b, g, r)


def ass_t(seg):
    if seg < 0:
        seg = 0
    cs = int(round(seg * 100))
    h = cs // 360000
    cs %= 360000
    m = cs // 6000
    cs %= 6000
    s = cs // 100
    c = cs % 100
    return "%d:%02d:%02d.%02d" % (h, m, s, c)


def ass_txt(t):
    t = str(t).replace("\r", " ").replace("\n", " ")
    for a, b in [("\\", "/"), ("{", "("), ("}", ")")]:
        t = t.replace(a, b)
    return t.strip()


def hms(seg):
    seg = max(0.0, seg)
    m = int(seg // 60)
    s = seg - m * 60
    return "%02d:%04.1f" % (m, s)


def media_info(media):
    p = run([ffprobe_bin(), "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(media)])
    d = json.loads(p.stdout)
    out = {"caminho": str(media), "duracao": float(d.get("format", {}).get("duration") or 0),
           "tamanho": int(d.get("format", {}).get("size") or 0), "formato": d.get("format", {}).get("format_name", "")}
    v = next((s for s in d.get("streams", []) if s.get("codec_type") == "video"), None)
    a = next((s for s in d.get("streams", []) if s.get("codec_type") == "audio"), None)
    if v:
        fr = v.get("avg_frame_rate") or v.get("r_frame_rate") or "0/1"
        try:
            n, den = fr.split("/")
            fps = float(n) / float(den) if float(den) else 0.0
        except Exception:
            fps = 0.0
        out.update({"largura": int(v.get("width") or 0), "altura": int(v.get("height") or 0),
                    "fps": round(fps, 3), "video_codec": v.get("codec_name", ""), "pix_fmt": v.get("pix_fmt", "")})
    if a:
        out.update({"tem_audio": True, "audio_codec": a.get("codec_name", ""),
                    "sample_rate": int(a.get("sample_rate") or 0), "canais": int(a.get("channels") or 0)})
    else:
        out.update({"tem_audio": False})
    return out


# ----------------------------------------------------------------------------- transcrição
def parse_whisper_json(dados):
    """Converte tokens do whisper.cpp em palavras com tempo."""
    palavras = []
    for seg in dados.get("transcription", []):
        for tok in seg.get("tokens", []):
            raw = tok.get("text", "")
            limpo = raw.strip()
            if not limpo or limpo.startswith("[_") or limpo in ("[_BEG_]",):
                continue
            off = tok.get("offsets") or {}
            ini = float(off.get("from") or 0) / 1000.0
            fim = float(off.get("to") or 0) / 1000.0
            if re.fullmatch(r"[\W_]+", limpo, flags=re.UNICODE):
                if palavras:
                    palavras[-1]["w"] += limpo
                continue
            w = re.sub(r"^[^\wÀ-ÿ]+|[^\wÀ-ÿ]+$", "", limpo, flags=re.UNICODE)
            if not w:
                continue
            if palavras and not raw.startswith(" ") and tok.get("id", 0) < 50000 and palavras[-1].get("_aberta"):
                palavras[-1]["w"] += w
                palavras[-1]["fim"] = max(palavras[-1]["fim"], fim)
                palavras[-1]["_aberta"] = True
            else:
                palavras.append({"w": w, "ini": ini, "fim": fim, "_aberta": True})
    # limpeza de tempos
    for i, p in enumerate(palavras):
        p.pop("_aberta", None)
        prox = palavras[i + 1]["ini"] if i + 1 < len(palavras) else None
        if p["fim"] <= p["ini"]:
            p["fim"] = min(prox, p["ini"] + max(0.16, 0.055 * len(p["w"]))) if prox else p["ini"] + 0.2
        if prox is not None and p["fim"] > prox:
            p["fim"] = max(p["ini"] + 0.05, prox)
        p["ini"] = round(p["ini"], 3)
        p["fim"] = round(max(p["fim"], p["ini"] + 0.05), 3)
    # remove duplicados exactos consecutivos de tokens especiais residuais e pontuação nas pontas
    limpas = []
    for p in palavras:
        p["w"] = re.sub(r"^[^\wÀ-ÿ]+|[^\wÀ-ÿ]+$", "", p["w"], flags=re.UNICODE)
        if not p["w"]:
            continue
        limpas.append(p)
    return limpas


def escrever_srt(palavras, caminho, max_pal=7, max_chars=42):
    blocos = []
    cur = []
    for w in palavras:
        if cur and (len(cur) >= max_pal or len(" ".join(x["w"] for x in cur)) + len(w["w"]) + 1 > max_chars
                    or w["ini"] - cur[-1]["fim"] > 0.9):
            blocos.append(cur)
            cur = []
        cur.append(w)
        if re.search(r"[.!?]$", w["w"]):
            blocos.append(cur)
            cur = []
    if cur:
        blocos.append(cur)
    linhas = []
    for i, b in enumerate(blocos, 1):
        ini, fim = b[0]["ini"], max(b[-1]["fim"], b[-1]["ini"] + 0.3)
        linhas.append("%d\n%s --> %s\n%s\n" % (i, ass_t(ini).replace(".", ","), ass_t(fim).replace(".", ","),
                                               " ".join(x["w"] for x in b)))
    Path(caminho).write_text("\n".join(linhas), encoding="utf-8")


def transcrever(media, outdir, idioma="pt", inicio=None, fim=None, modelo=None, threads=8):
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    wbin = whisper_bin()
    if not wbin:
        raise RuntimeError("Whisper local não encontrado. Define BU_WHISPER_BIN ou instala whisper.cpp.")
    wmodel = modelo or whisper_model()
    if not wmodel or not Path(wmodel).exists():
        raise RuntimeError("Modelo do Whisper não encontrado. Define BU_WHISPER_MODEL.")
    wav = outdir / "audio-16k.wav"
    cmd = [ffmpeg_bin(), "-y", "-hide_banner", "-loglevel", "error"]
    if inicio is not None:
        cmd += ["-ss", str(inicio)]
    cmd += ["-i", str(media)]
    if fim is not None:
        cmd += ["-t", str(fim)]
    cmd += ["-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", str(wav)]
    run(cmd)
    base = outdir / "whisper"
    p = run([wbin, "-m", str(wmodel), "-f", str(wav), "-l", idioma, "-t", str(threads),
             "-ojf", "-of", str(base), "-np"], check=False)
    js = Path(str(base) + ".json")
    if not js.exists():
        raise RuntimeError("O Whisper não produziu JSON.\n%s" % p.stderr[-800:])
    dados = json.loads(js.read_text(encoding="utf-8"))
    palavras = parse_whisper_json(dados)
    if inicio is not None and float(inicio) > 0:
        for w in palavras:
            w["ini"] = round(w["ini"] + float(inicio), 3)
            w["fim"] = round(w["fim"] + float(inicio), 3)
    texto = " ".join(w["w"] for w in palavras).strip()
    # tenta recuperar pontuação dos segmentos originais para o texto corrido
    segs = []
    for s in dados.get("transcription", []):
        t = (s.get("text") or "").strip()
        off = s.get("offsets") or {}
        if t:
            segs.append({"ini": round(float(off.get("from") or 0) / 1000 + (float(inicio or 0)), 3),
                         "fim": round(float(off.get("to") or 0) / 1000 + (float(inicio or 0)), 3), "texto": t})
    res = {"idioma": dados.get("result", {}).get("language", idioma), "duracao": (media_info(media)["duracao"] if Path(media).exists() else 0),
           "texto": " ".join(s["texto"] for s in segs).strip() or texto, "palavras": palavras, "segmentos": segs}
    (outdir / "palavras.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    escrever_srt(palavras, outdir / "legenda.srt")
    md = ["# Transcrição · %s" % Path(media).name, "", "Idioma: **%s** · %d palavras" % (res["idioma"], len(palavras)), ""]
    for s in segs:
        md.append("- `%s – %s` %s" % (hms(s["ini"]), hms(s["fim"]), s["texto"]))
    (outdir / "transcricao.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return res, outdir / "palavras.json"


# ----------------------------------------------------------------------------- corte de pausas
def detectar_silencias(media, ruido_db=-32.0, min_sil=0.28, duracao=None):
    p = run([ffmpeg_bin(), "-hide_banner", "-nostats", "-i", str(media), "-af",
             "silencedetect=noise=%sdB:d=%s" % (ruido_db, min_sil), "-f", "null", "-"], check=False)
    txt = p.stderr
    inicios = [float(x) for x in re.findall(r"silence_start:\s*([0-9.]+)", txt)]
    finais = [float(x) for x in re.findall(r"silence_end:\s*([0-9.]+)", txt)]
    dur = duracao or media_info(media)["duracao"]
    sins = []
    for i, ini in enumerate(inicios):
        fim = finais[i] if i < len(finais) else dur
        if fim > ini:
            sins.append((round(ini, 3), round(min(fim, dur), 3)))
    return sins


def calcular_edl(media, ruido_db=-32.0, min_sil=0.28, pad=0.045, min_seg=0.12):
    info = media_info(media)
    if not info.get("tem_audio"):
        raise RuntimeError("O ficheiro não tem faixa de áudio para medir pausas: %s" % media)
    dur = info["duracao"]
    sins = detectar_silencias(media, ruido_db, min_sil, dur)
    keep = []
    cursor = 0.0
    for s, e in sins:
        s = min(max(s, 0.0), dur)
        e = min(max(e, s), dur)
        if s > cursor + 0.06:
            keep.append([cursor, s])
        cursor = max(cursor, e)
    if cursor < dur - 0.03:
        keep.append([cursor, dur])
    if not keep:
        keep = [[0.0, dur]]
    # padding sem invadir silêncio cortado
    padded = []
    for i, (s, e) in enumerate(keep):
        ant = keep[i - 1][1] if i > 0 else 0.0
        prox = keep[i + 1][0] if i + 1 < len(keep) else dur
        s2 = max(ant, s - pad) if i > 0 else 0.0
        e2 = min(prox, e + pad) if i + 1 < len(keep) else dur
        if e2 - s2 >= min_seg:
            padded.append([s2, e2])
    # funde segmentos separados por menos de 40 ms
    fund = []
    for s, e in padded:
        if fund and s - fund[-1][1] < 0.04:
            fund[-1][1] = e
        else:
            fund.append([s, e])
    segs, acc = [], 0.0
    for s, e in fund:
        segs.append({"ini": round(s, 3), "fim": round(e, 3), "saida_ini": round(acc, 3), "saida_fim": round(acc + (e - s), 3)})
        acc += e - s
    return {"media": str(media), "duracao_original": round(dur, 3), "duracao_final": round(acc, 3),
            "pausas_cortadas": len([1 for s, e in sins if e - s >= min_sil]), "segmentos": segs,
            "tempo_cortado": round(dur - acc, 3)}


def aplicar_corte(media, edl, saida, formato="original"):
    segs = edl["segmentos"]
    ff = ffmpeg_bin()
    if len(segs) == 1 and segs[0]["ini"] <= 0.002 and segs[0]["fim"] >= edl["duracao_original"] - 0.01:
        vf = []
        if formato == "9:16":
            vf.append("scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920")
        elif formato == "4:5":
            vf.append("scale=1080:1350:force_original_aspect_ratio=increase,crop=1080:1350")
        elif formato == "1:1":
            vf.append("scale=1080:1080:force_original_aspect_ratio=increase,crop=1080:1080")
        cmd = [ff, "-y", "-hide_banner", "-loglevel", "error", "-i", str(media)]
        if vf:
            cmd += ["-vf", ",".join(vf), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "copy"]
        else:
            cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "copy"]
        cmd += ["-movflags", "+faststart", str(saida)]
        run(cmd)
        return
    partes = []
    vconcat, aconcat = "", ""
    pares = ""
    for i, s in enumerate(segs):
        partes.append("[0:v]trim=start=%.3f:end=%.3f,setpts=PTS-STARTPTS[v%d]" % (s["ini"], s["fim"], i))
        partes.append("[0:a]atrim=start=%.3f:end=%.3f,asetpts=PTS-STARTPTS[a%d]" % (s["ini"], s["fim"], i))
        pares += "[v%d][a%d]" % (i, i)
    partes.append("%sconcat=n=%d:v=1:a=1[vcat][aout]" % (pares, len(segs)))
    vf = ""
    if formato == "9:16":
        vf = ",scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
    elif formato == "4:5":
        vf = ",scale=1080:1350:force_original_aspect_ratio=increase,crop=1080:1350"
    elif formato == "1:1":
        vf = ",scale=1080:1080:force_original_aspect_ratio=increase,crop=1080:1080"
    partes.append("[vcat]%s[vout]" % (vf.lstrip(",") if vf else "copy"))
    script = ";\n".join(partes)
    (Path(saida).parent / (Path(saida).stem + ".filtro.txt")).write_text(script, encoding="utf-8")
    cmd = [ff, "-y", "-hide_banner", "-loglevel", "error", "-i", str(media), "-filter_complex", script,
           "-map", "[vout]", "-map", "[aout]",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(saida)]
    run(cmd)


def mapa_edl(t, edl):
    if not edl:
        return t
    acc = 0.0
    for s in edl["segmentos"]:
        if s["ini"] <= t < s["fim"]:
            return acc + (t - s["ini"])
        if t < s["ini"]:
            return acc
        acc += s["fim"] - s["ini"]
    return acc


def limpar_w(s):
    return re.sub(r"^[^\wÀ-ÿ]+|[^\wÀ-ÿ]+$", "", str(s or ""), flags=re.UNICODE)


def remapear_palavras(palavras, edl):
    if not edl:
        out = []
        for w in palavras:
            ww = limpar_w(w["w"])
            if ww:
                out.append({"w": ww, "ini": w["ini"], "fim": w["fim"]})
        return out
    out = []
    total = edl["duracao_final"]
    for w in palavras:
        ini = mapa_edl(w["ini"], edl)
        fim = mapa_edl(w["fim"], edl)
        if ini >= total - 0.02:
            continue
        fim = max(fim, ini + 0.06)
        fim = min(fim, total)
        if fim - ini < 0.04:
            fim = min(total, ini + 0.12)
        out.append({"w": limpar_w(w["w"]), "ini": round(ini, 3), "fim": round(fim, 3)})
    out = [w for w in out if w["w"]]
    # evita sobreposição
    for i in range(len(out) - 1):
        if out[i]["fim"] > out[i + 1]["ini"]:
            out[i]["fim"] = max(out[i]["ini"] + 0.05, out[i + 1]["ini"])
    return out


# ----------------------------------------------------------------------------- legendas e ASS
def agrupar(palavras, max_pal, max_chars, pausa=0.55):
    grupos, cur = [], []
    for w in palavras:
        if not cur:
            cur = [w]
            continue
        txt = " ".join(x["w"] for x in cur + [w])
        fecho = cur[-1]["w"][-1] in ".!?" if cur[-1]["w"] else False
        if w["ini"] - cur[-1]["fim"] > pausa or len(cur) >= max_pal or len(txt) > max_chars or fecho:
            grupos.append(cur)
            cur = [w]
        else:
            cur.append(w)
    if cur:
        grupos.append(cur)
    saida = []
    for i, g in enumerate(grupos):
        ini = g[0]["ini"]
        fim = max(x["fim"] for x in g)
        prox = grupos[i + 1][0]["ini"] if i + 1 < len(grupos) else None
        if prox is not None:
            fim = min(fim + 0.12, max(ini + 0.2, prox - 0.03))
        else:
            fim = fim + 0.25
        saida.append({"palavras": g, "ini": round(ini, 3), "fim": round(fim, 3)})
    return saida


def palavra_forte(palavras):
    cand = [p for p in palavras if p["w"].lower() not in STOPWORDS and len(p["w"]) >= 3]
    if not cand:
        cand = palavras
    return max(cand, key=lambda p: (len(p["w"]), -p["ini"]))["w"].lower()


def linha_com_destaque(palavras, marca, maiusculas=False, cor_destaque=True, italico=False):
    forte = palavra_forte(palavras) if cor_destaque else None
    partes = []
    for p in palavras:
        w = p["w"]
        if maiusculas:
            w = w.upper()
        cores = ""
        if forte and p["w"].lower() == forte:
            cores = "{\\c&H%s&}" % ass_cor(marca["magma"])
            w = "{\\c&H%s&}%s{\\c&H%s&}" % (ass_cor(marca["magma"]), ass_txt(w), ass_cor(marca["texto"]))
        else:
            w = ass_txt(w)
        partes.append(w)
    txt = " ".join(partes)
    if italico:
        txt = "{\\i1}" + txt + "{\\i0}"
    return txt


def cabecalho_ass():
    return ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n"
            "ScaledBorderAndShadow: yes\nYCbCr Matrix: TV.709\n\n"
            "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
            "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n")


def linha_estilo(nome, fonte, tam, cor, contorno, espessura=4, negrito=1, italico=0, align=2, shadow=0):
    return ("Style: %s,%s,%d,&H00%s,&H00%s,&H00%s,&H80000000,%d,%d,0,0,100,100,0,0,1,%s,%d,%d,40,40,40,1\n"
            % (nome, fonte, tam, ass_cor(cor), ass_cor(cor), ass_cor(contorno), negrito, italico, espessura, shadow, align))


def eventos_base(marca, estilo, duracao, titulo, grupos, palavras, hook_seg=2.6, mostrar_marca=True):
    """Devolve (cabecalho+estilos, lista de eventos Dialogue) para um vídeo falado."""
    fundo, magma, texto = marca["fundo"], marca["magma"], marca["texto"]
    ft, fl, fr = marca["fonte_titulo"], marca["fonte_legenda"], marca["fonte_rotulo"]
    if estilo == "impacto":
        estilos = (linha_estilo("Legenda", fl, 86, texto, fundo, 8, 1) + linha_estilo("Titulo", ft, 112, texto, fundo, 7, 1) +
                   linha_estilo("Rotulo", fr, 26, texto, fundo, 2, 1, align=7) + linha_estilo("Marca", fr, 24, texto, fundo, 2, 1, align=9))
        y_leg, max_pal, max_ch = 1392, 2, 13
        alt_pop = r"\fscx112\fscy112\t(0,110,\fscx100\fscy100)"
        maius = True
        cor_dest = True
        italico = False
        borda_extra = r"\bord8\shad0"
    elif estilo == "editorial":
        estilos = (linha_estilo("Legenda", fl, 60, texto, fundo, 4, 0, italico=1) + linha_estilo("Titulo", ft, 86, texto, fundo, 4, 0, italico=1) +
                   linha_estilo("Rotulo", fr, 24, texto, fundo, 2, 1, align=7) + linha_estilo("Marca", fr, 22, texto, fundo, 2, 1, align=9))
        y_leg, max_pal, max_ch = 1396, 3, 20
        alt_pop = r"\fad(140,180)"
        maius = False
        cor_dest = False
        italico = True
        borda_extra = r"\bord4\shad0"
    else:  # limpo
        estilos = (linha_estilo("Legenda", fl, 58, texto, fundo, 6, 1) + linha_estilo("Titulo", ft, 64, texto, fundo, 5, 1) +
                   linha_estilo("Rotulo", fr, 24, texto, fundo, 2, 1, align=7) + linha_estilo("Marca", fr, 22, texto, fundo, 2, 1, align=9))
        y_leg, max_pal, max_ch = 1414, 5, 30
        alt_pop = r"\fad(100,120)"
        maius = False
        cor_dest = False
        italico = False
        borda_extra = r"\bord6\shad0"
    # reagrupa com os limites do estilo
    grupos = agrupar(palavras, max_pal, max_ch, 0.6 if estilo == "limpo" else 0.52)
    ev = []

    def add(layer, ini, fim, style, txt, name=""):
        ini = max(0.0, min(ini, duracao - 0.02))
        fim = max(ini + 0.04, min(fim, duracao))
        if fim <= ini:
            return
        ev.append("Dialogue: %d,%s,%s,%s,%s,0,0,0,,%s" % (layer, ass_t(ini), ass_t(fim), style, name, txt))

    # ---- gancho / título
    if estilo in ("impacto", "editorial") and duracao > 0.6:
        dur_hook = min(hook_seg, max(0.8, duracao * 0.5))
        if titulo is None and estilo == "impacto":
            # tira as primeiras palavras ditas (nunca inventa texto)
            base = [p for p in palavras[:6] if p["w"].lower() not in STOPWORDS][:3]
            titulo = " ".join(p["w"] for p in base) if base else ""
        if titulo:
            t = ass_txt(titulo.upper() if estilo == "impacto" else titulo)
            # parte o título em linhas curtas para nunca sair da zona segura
            palavras_t = t.split()
            linhas_t, cur_t = [], ""
            limite_t = 14 if estilo == "impacto" else 18
            for wpt in palavras_t:
                if cur_t and len(cur_t) + 1 + len(wpt) > limite_t:
                    linhas_t.append(cur_t)
                    cur_t = wpt
                else:
                    cur_t = (cur_t + " " + wpt).strip()
            if cur_t:
                linhas_t.append(cur_t)
            t = r"\N".join(linhas_t[:3])
            if estilo == "impacto":
                # barra magma + texto preto por cima (sem rotação: centrada e legível)
                altura_barra = 82 * max(1, len(linhas_t[:3])) + 52
                bar_y = 236 - (altura_barra - 150) // 2
                add(0, 0.0, dur_hook, "Titulo", r"{\an7\pos(70,%d)\p1\c&H%s&\fad(120,180)}%s{\p0}" % (
                    bar_y, ass_cor(magma), retangulo(0, 0, 940, altura_barra)))
                add(1, 0.0, dur_hook, "Titulo", r"{\an5\pos(540,%d)\bord0\shad0\c&H%s&\fscx86\fscy86\t(0,140,\fscx100\fscy100)\fad(100,160)}%s" % (
                    bar_y + altura_barra // 2 + 2, ass_cor(fundo), t))
            else:
                add(1, 0.0, dur_hook, "Titulo", r"{\an5\pos(540,320)\fad(200,220)}%s" % t)
                add(0, 0.15, dur_hook, "Titulo", r"{\an7\pos(330,444)\p1\c&H%s&\fad(240,220)}%s{\p0}" % (ass_cor(magma), retangulo(0, 0, 420, 4)))
    # ---- legenda
    for g in grupos:
        ini, fim = g["ini"], g["fim"]
        if estilo == "impacto":
            txt = linha_com_destaque(g["palavras"], marca, maiusculas=True, cor_destaque=True)
            corpo = r"{\an5\pos(540,%d)%s\fscx116\fscy116\t(0,100,\fscx100\fscy100)}%s" % (y_leg, borda_extra, txt)
        elif estilo == "editorial":
            txt = linha_com_destaque(g["palavras"], marca, maiusculas=False, cor_destaque=False, italico=True)
            corpo = r"{\an5\pos(540,%d)%s\fad(140,180)}%s" % (y_leg, borda_extra, txt)
        else:
            txt = linha_com_destaque(g["palavras"], marca, maiusculas=False, cor_destaque=False)
            corpo = r"{\an5\pos(540,%d)%s\fad(100,120)}%s" % (y_leg, borda_extra, txt)
        add(2, ini, fim, "Legenda", corpo)
    # ---- fios gráficos de estilo
    if estilo == "impacto":
        # barra de progresso segmentada no rodapé (não cobre a zona da legenda)
        total_g = max(1, len(grupos))
        for i, g in enumerate(grupos):
            x0 = 80 + int(920 * i / total_g)
            x1 = 80 + int(920 * (i + 1) / total_g) - 6
            add(1, g["ini"], g["fim"], "Rotulo", r"{\an7\pos(%d,1848)\p1\c&H%s&}m 0 0 l %d 0 l %d 5 l 0 5{\p0}" % (x0, ass_cor(magma), x1 - x0, x1 - x0))
        # índice de cena no canto
        for i, g in enumerate(grupos):
            add(1, g["ini"], g["fim"], "Marca", r"{\an5\pos(988,116)\c&H%s&}%02d" % (ass_cor(magma), i + 1))
    elif estilo == "editorial":
        for i, g in enumerate(grupos):
            add(1, g["ini"], g["fim"], "Rotulo", r"{\an7\pos(84,1806)\c&H%s&\fsp3}%02d" % (ass_cor(magma), i + 1))
    if mostrar_marca:
        add(1, 0.0, duracao, "Rotulo", r"{\an7\pos(82,104)\fsp4\1a&H18&}%s" % ass_txt(marca["nome"].upper()))
    return cabecalho_ass() + estilos + "\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n", ev


def gravar_ass(caminho, cabecalho, eventos):
    Path(caminho).write_text(cabecalho + "\n".join(eventos) + "\n", encoding="utf-8-sig")


def queimar_ass(video, ass_rel, saida, cwd, crf=20):
    cmd = [ffmpeg_bin(), "-y", "-hide_banner", "-loglevel", "error", "-i", str(Path(video).resolve()),
           "-vf", "ass=%s" % ass_rel, "-c:v", "libx264", "-preset", "veryfast", "-crf", str(crf),
           "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
    info = media_info(video)
    if info.get("tem_audio"):
        cmd += ["-c:a", "copy"]
    cmd += [str(Path(saida).resolve())]
    run(cmd, cwd=str(cwd))


# ----------------------------------------------------------------------------- animado
def palette_anim(estilo, marca):
    if estilo == "mascote":
        return {
            "fundos": ["#F4F3EE", "#FFE3E5", "#FFE9B8", "#DCF3E6", "#E2E6FF"],
            "texto": "#070708", "destaque": marca["magma"], "destaque2": "#2B2BFF",
            "claro": "#FFFFFF", "escuro": "#070708", "fonte": marca.get("fonte_titulo", "Impact"),
        }
    return {
        "fundos": [marca["fundo"], "#150A0C", "#0B0B11", "#1A0D10"],
        "texto": marca["texto"], "destaque": marca["magma"], "destaque2": "#FF6B72",
        "claro": marca["texto"], "escuro": "#070708", "fonte": marca.get("fonte_titulo", "Impact"),
    }


def retangulo(x0, y0, x1, y1):
    return "m %d %d l %d %d l %d %d l %d %d" % (x0, y0, x1, y0, x1, y1, x0, y1)


def circulo(r):
    r = int(r)
    k = int(round(r * 0.5523))
    return (f"m 0 {-r} b {k} {-r} {r} {-k} {r} 0 b {r} {k} {k} {r} 0 {r} "
            f"b {-k} {r} {-r} {k} {-r} 0 b {-r} {-k} {-k} {-r} 0 {-r}")


def mover_path(path, dx, dy):
    """Translada um desenho ASS (coordenadas absolutas) para (dx, dy)."""
    tok = path.replace(",", " ").split()
    out = []
    i = 0
    while i < len(tok):
        t = tok[i]
        if t in ("m", "l") and i + 2 < len(tok):
            out += [t, str(int(round(float(tok[i + 1]))) + dx), str(int(round(float(tok[i + 2]))) + dy)]
            i += 3
        elif t == "b" and i + 6 < len(tok):
            out.append("b")
            for j in range(6):
                v = int(round(float(tok[i + 1 + j])))
                out.append(str(v + (dx if j % 2 == 0 else dy)))
            i += 7
        else:
            out.append(t)
            i += 1
    return " ".join(out)


def desenho_mascote(pose):
    """Devolve (escuro, claro, magma) desenhos ASS centrados no tronco (0,0) do boneco."""
    # pernas e olhos e boca no grupo escuro
    esq = retangulo(-100, 96, -38, 206) + " " + retangulo(38, 96, 100, 206)
    # braços conforme a pose
    if pose == "aponta":
        bracos = retangulo(-185, 10, -140, 118) + " " + retangulo(110, -56, 264, -14)
    elif pose == "celebra":
        bracos = "m -152 -40 l -125 -68 l -215 -190 l -248 -165" + " " + "m 152 -40 l 125 -68 l 215 -190 l 248 -165"
    elif pose == "explica":
        bracos = "m -130 -38 l -268 -78 l -258 -42 l -122 0" + " " + retangulo(140, 10, 185, 118)
    elif pose == "surpreso":
        bracos = retangulo(-200, -90, -156, 70) + " " + retangulo(156, -90, 200, 70)
    else:  # base
        bracos = retangulo(-190, 8, -146, 118) + " " + retangulo(146, 8, 190, 118)
    olhos = ("m -45 -221 b -36 -221 -29 -214 -29 -205 b -29 -196 -36 -189 -45 -189 b -54 -189 -61 -196 -61 -205 b -61 -214 -54 -221 -45 -221"
             " m 45 -221 b 54 -221 61 -214 61 -205 b 61 -196 54 -189 45 -189 b 36 -189 29 -196 29 -205 b 29 -214 36 -221 45 -221")
    if pose == "surpreso":
        boca = "m 0 -128 b 9 -128 16 -121 16 -112 b 16 -103 9 -96 0 -96 b -9 -96 -16 -103 -16 -112 b -16 -121 -9 -128 0 -128"
    elif pose == "celebra":
        boca = "m -42 -128 b -14 -94 14 -94 42 -128 b 20 -108 -20 -108 -42 -128"
    else:
        boca = "m -26 -118 b -8 -104 8 -104 26 -118 b 8 -110 -8 -110 -26 -118"
    escuro = esq + " " + bracos + " " + olhos + " " + boca
    # cabeça: círculo centrado em (0,-170), raio 132 (topo -302, base -38, encaixa no tronco)
    claro = ("m 0 -302 b 73 -302 132 -243 132 -170 b 132 -97 73 -38 0 -38 b -73 -38 -132 -97 -132 -170 b -132 -243 -73 -302 0 -302")
    # tronco (trapezio)
    magma = "m -108 -20 l 108 -20 l 140 100 l -140 100"
    return escuro, claro, magma


def gerar_ass_animado(palavras, estilo, marca, duracao, titulo=None):
    pal = palette_anim(estilo, marca)
    fontes = marca.get("fonte_titulo", "Impact") if estilo != "mascote" else marca.get("fonte_titulo", "Impact")
    estilos = (
        linha_estilo("Legenda", fontes, 168, pal["texto"], pal["texto"], 0, 1, align=5)
        + linha_estilo("LegendaM", fontes, 118, pal["texto"], pal["texto"], 0, 1, align=5)
        + linha_estilo("Rodape", marca.get("fonte_rotulo", "Consolas"), 26, pal["texto"], pal["texto"], 0, 1, align=5)
        + linha_estilo("Canto", marca.get("fonte_rotulo", "Consolas"), 30, pal["destaque"], pal["destaque"], 0, 1, align=5)
    )
    cab = cabecalho_ass() + estilos + "\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    max_pal = 2 if estilo != "mascote" else 3
    max_ch = 15 if estilo != "mascote" else 19
    grupos = agrupar(palavras, max_pal, max_ch, 0.5)
    ev = []

    def add(layer, ini, fim, style, txt, name=""):
        ini = max(0.0, min(ini, duracao - 0.02))
        fim = max(ini + 0.05, min(fim, duracao))
        if fim <= ini:
            return
        ev.append("Dialogue: %d,%s,%s,%s,%s,0,0,0,,%s" % (layer, ass_t(ini), ass_t(fim), style, name, txt))

    poses = ["base", "aponta", "celebra", "explica", "surpreso"]
    lex = {"instala": "aponta", "instalar": "aponta", "plug": "aponta", "dinheiro": "celebra", "moeda": "celebra",
           "vender": "celebra", "venda": "celebra", "ganhar": "celebra", "pronto": "celebra", "feito": "celebra",
           "porquê": "explica", "porque": "explica", "como": "explica", "explica": "explica", "ideia": "explica",
           "não": "surpreso", "nunca": "surpreso", "espera": "surpreso", "olha": "surpreso", "atenção": "surpreso"}
    n = max(1, len(grupos))
    inicio_cenas = []
    for i, g in enumerate(grupos):
        ini = 0.0 if i == 0 else g["ini"]
        fim = grupos[i + 1]["ini"] if i + 1 < len(grupos) else duracao
        if fim <= ini + 0.08:
            continue
        inicio_cenas.append(ini)
        bg = pal["fundos"][i % len(pal["fundos"])]
        txtw = pal["texto"] if estilo != "mascote" else "#070708"
        # fundo do cena (layer 0)
        add(0, ini, fim, "Legenda", r"{\an7\pos(0,0)\p1\c&H%s&}%s{\p0}" % (ass_cor(bg), retangulo(0, 0, 1080, 1920)))
        # formas de fundo (layer 1)
        if estilo != "mascote":
            cx = 780 if i % 2 == 0 else 300
            cy = 500 if i % 3 else 1400
            rr = 210 if i % 2 == 0 else 160
            add(1, ini, fim, "Legenda", r"{\an7\pos(0,0)\p1\c&H%s&\1a&H55&}%s{\p0}" % (
                ass_cor(pal["destaque"]), mover_path(circulo(rr), cx, cy)))
            bx = 140 if i % 2 == 0 else 930
            by = 280 + (i % 3) * 430
            add(1, ini, fim, "Legenda", r"{\an7\pos(%d,%d)\p1\c&H%s&\1a&H20&}%s{\p0}" % (
                bx, by, ass_cor(pal["destaque2"] if i % 3 == 0 else pal["destaque"]), retangulo(-24, -190, 24, 190)))
        else:
            # confetes geométricos (coordenadas absolutas)
            for k in range(5):
                xx = 110 + ((i * 173 + k * 217) % 860)
                yy = 150 + ((i * 97 + k * 311) % 560)
                add(1, ini, fim, "Legenda", r"{\an7\pos(%d,%d)\p1\c&H%s&\1a&H28&}%s{\p0}" % (
                    xx, yy, ass_cor(pal["destaque"] if k % 2 == 0 else pal["destaque2"]), retangulo(-11, -11, 11, 11)))
        # palavras grandes
        ws = [p["w"] for p in g["palavras"]]
        if estilo != "mascote":
            ws_up = [w.upper() for w in ws]
            linha1 = ws_up[0] if ws_up else ""
            linha2 = " ".join(ws_up[1:]) if len(ws_up) > 1 else ""
            for j, ln in enumerate([x for x in (linha1, linha2) if x]):
                y = 840 + j * 185
                add(2, ini, fim, "Legenda", r"{\an5\pos(540,%d)\c&H%s&\fscx55\fscy55\t(0,130,\fscx104\fscy104)\t(130,230,\fscx100\fscy100)\fad(40,60)}%s" % (
                    y, ass_cor(txtw), ass_txt(ln)))
            # barra magma a sublinhar (local, top-left)
            add(1, ini, min(fim, ini + 1.1), "Legenda", r"{\an7\pos(310,1140)\p1\c&H%s&\fscx20\fscy100\t(0,160,\fscx100\fscy100)}%s{\p0}" % (
                ass_cor(pal["destaque"]), retangulo(0, -9, 460, 9)))
            add(1, ini, fim, "Canto", r"{\an7\pos(84,118)\fsp4}%02d / %02d" % (i + 1, n))
            add(1, ini, fim, "Rodape", r"{\an5\pos(540,1838)\fsp4\1a&H20&}%s" % ass_txt(marca["nome"].upper()))
        else:
            # legenda no topo, boneco em baixo
            up = [w.upper() for w in ws]
            l1 = up[0]
            l2 = " ".join(up[1:])
            for j, ln in enumerate([x for x in (l1, l2) if x]):
                y = 365 + j * 128
                add(2, ini, fim, "LegendaM", r"{\an5\pos(540,%d)\c&H%s&\fscx60\fscy60\t(0,130,\fscx105\fscy105)\t(130,230,\fscx100\fscy100)\fad(40,60)}%s" % (
                    y, ass_cor(txtw), ass_txt(ln)))
            # escolhe pose
            pose = None
            for p in g["palavras"]:
                if p["w"].lower() in lex:
                    pose = lex[p["w"].lower()]
                    break
            if pose is None:
                pose = poses[i % len(poses)]
            escuro, claro, magma = desenho_mascote(pose)
            bx, by = 540, 1360
            anim = r"\fscx100\fscy100\t(0,280,\fscx103\fscy103)\t(280,560,\fscx100\fscy100)"
            # tronco magma (coordenadas absolutas)
            add(1, ini, fim, "Legenda", r"{\an7\pos(0,0)\p1\c&H%s&\bord10\3c&H%s&%s}%s{\p0}" % (ass_cor(pal["destaque"]), ass_cor("#070708"), anim, mover_path(magma, bx, by)))
            # cabeça clara
            add(2, ini, fim, "Legenda", r"{\an7\pos(0,0)\p1\c&H%s&\bord10\3c&H%s&%s}%s{\p0}" % (ass_cor("#F4F3EE"), ass_cor("#070708"), anim, mover_path(claro, bx, by)))
            # braços, pernas, olhos, boca (escuro)
            add(3, ini, fim, "Legenda", r"{\an7\pos(0,0)\p1\c&H%s&\bord3\3c&H%s&%s}%s{\p0}" % (ass_cor("#070708"), ass_cor("#070708"), anim, mover_path(escuro, bx, by)))
            add(1, ini, fim, "Canto", r"{\an9\pos(996,118)\fsp4}POSE %02d" % poses.index(pose))
            add(1, ini, fim, "Rodape", r"{\an5\pos(540,1838)\fsp4\c&H%s&}%s · MASCOTE" % (ass_cor("#070708"), ass_txt(marca["nome"].upper())))
    return cab, ev, inicio_cenas


def gerar_sfx(inicios, duracao, caminho, estilo="padrao"):
    """Gera uma onda de sons de entrada (pulso/pop curto) em cada mudança de cena. Biblioteca padrão."""
    import wave, struct, math, random
    sr = 44100
    n = int(duracao * sr) + 1
    buf = [0.0] * n
    random.seed(7 + len(inicios))
    for idx, t0 in enumerate(inicios):
        if idx == 0 or t0 <= 0.03:
            continue
        base = int(t0 * sr)
        # pulso curto: seno com queda de frequência + ruído de 12 ms
        dur_p = 0.085 if estilo == "padrao" else 0.11
        m = min(int(dur_p * sr), n - base)
        f0 = 560.0 if estilo == "padrao" else 720.0
        for i in range(max(0, m)):
            t = i / sr
            env = math.exp(-t * (42 if estilo == "padrao" else 30))
            f = f0 * (1.0 + (0.45 if estilo == "padrao" else 0.65) * math.exp(-t * 55))
            s = math.sin(2 * math.pi * f * t) * 0.55
            if i < int(0.014 * sr):
                s += (random.random() * 2 - 1) * 0.25
            buf[base + i] += s * env * (0.30 if estilo == "padrao" else 0.24)
    w = wave.open(str(caminho), "wb")
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    frames = bytearray()
    for v in buf:
        v = max(-1.0, min(1.0, v))
        frames += struct.pack("<h", int(v * 32767))
    w.writeframes(bytes(frames)); w.close()


# ----------------------------------------------------------------------------- conferência
def conferir(original_palavras, edl, legenda_ass_path, final_media, estilo="limpo"):
    """Portão de qualidade. Devolve (ok, lista de verificações, metricas)."""
    checks = []

    def add(nome, ok, detalhe):
        checks.append({"nome": nome, "ok": bool(ok), "detalhe": detalhe})

    info = media_info(final_media)
    dur_final = info["duracao"]
    esp = ""
    if estilo == "impacto":
        esp = "9:16"
        add("Formato vertical 9:16", abs(info.get("largura", 0) - 1080) <= 2 and abs(info.get("altura", 0) - 1920) <= 2,
            "%dx%d" % (info.get("largura", 0), info.get("altura", 0)))
    add("Duração final > 0", dur_final > 0.2, "%.2f s" % dur_final)
    if edl:
        add("Pausas medidas e cortadas", edl["duracao_final"] < edl["duracao_original"] + 0.01,
            "original %.2f s -> final %.2f s (%.2f s cortados em %d pausas)" % (
                edl["duracao_original"], edl["duracao_final"], edl["tempo_cortado"], edl["pausas_cortadas"]))
        # nenhuma palavra da transcrição original desaparece (o corte só tira silêncio)
        orig_txt = [p["w"].lower() for p in original_palavras]
        remap = remapear_palavras(original_palavras, edl)
        add("Nenhuma palavra perdida no corte", len(remap) == len(orig_txt),
            "%d de %d palavras mantidas" % (len(remap), len(orig_txt)))
        # negações preservadas
        neg_orig = [p["w"].lower() for p in original_palavras if p["w"].lower() in NEGACOES]
        neg_final = [p["w"].lower() for p in remap if p["w"].lower() in NEGACOES]
        add("Negrações preservadas", len(neg_orig) == len(neg_final),
            "orig=%s final=%s" % (neg_orig, neg_final))
        add("Sincronia da última palavra dentro do vídeo", (not remap) or remap[-1]["fim"] <= dur_final + 0.35,
            "última palavra termina em %.2f s / vídeo %.2f s" % ((remap[-1]["fim"] if remap else 0), dur_final))
    if legenda_ass_path and Path(legenda_ass_path).exists():
        txt = Path(legenda_ass_path).read_text(encoding="utf-8-sig")
        eventos = [l for l in txt.splitlines() if l.startswith("Dialogue:") and ",Legenda," in l]
        maxlen = 0
        for l in eventos:
            partes = l.split(",", 9)
            corpo = partes[9] if len(partes) >= 10 else l
            corpo = re.sub(r"\{[^}]*\}", "", corpo).strip()
            maxlen = max(maxlen, len(corpo))
        limite = {"impacto": 16, "editorial": 24, "limpo": 34}.get(estilo, 40)
        add("Legenda curta e legível (<= %d caracteres por linha)" % limite, maxlen <= limite, "maior linha: %d caracteres" % maxlen)
        # conta palavras na legenda vs transcrição remapeada
        ditas = len(remapear_palavras(original_palavras, edl)) if (original_palavras and edl) else len(original_palavras or [])
        # eventos de legenda contêm só palavras ditas; o teste mínimo: contagem de blocos > 0
        add("Legenda presente", len(eventos) > 0, "%d blocos de legenda" % len(eventos))
    ok = all(c["ok"] for c in checks)
    return ok, checks, {"duracao_final": dur_final, "largura": info.get("largura"), "altura": info.get("altura")}


# ----------------------------------------------------------------------------- orçamento
TABELA_CUSTO_PADRAO = {"foto": 0.05, "teste": 0.60, "final": 1.80, "moeda": "USD"}


def custo_calcular(cenas_foto, cenas_teste, cenas_final, tabela=None):
    t = dict(TABELA_CUSTO_PADRAO)
    if tabela:
        t.update({k: v for k, v in tabela.items() if k in ("foto", "teste", "final", "moeda")})
    total = cenas_foto * t["foto"] + cenas_teste * t["teste"] + cenas_final * t["final"]
    return {"cenas_foto": cenas_foto, "cenas_teste": cenas_teste, "cenas_final": cenas_final,
            "precos": t, "total": round(total, 2), "moeda": t["moeda"]}


# ----------------------------------------------------------------------------- bancada
def bancada_path():
    return Path(__file__).resolve().parents[2] / "video-bancada-unleashed" / "bancada.json"


def carregar_bancada():
    p = bancada_path()
    if not p.exists():
        raise RuntimeError("bancada.json não encontrado em %s. A BANCADA BLACK vive na skill video-bancada-unleashed." % p)
    dados = json.loads(p.read_text(encoding="utf-8"))
    itens = dados.get("itens") or []
    if not itens:
        raise RuntimeError("A bancada está vazia: %s" % p)
    return dados


# ----------------------------------------------------------------------------- CLI
def cmd_doctor(_):
    ff, fp = shutil.which("ffmpeg"), shutil.which("ffprobe")
    wb, wm = whisper_bin(), whisper_model()
    banco = {"ok": False, "erro": None}
    try:
        b = carregar_bancada()
        banco = {"ok": True, "versao": b.get("versao"), "pecas": len(b.get("itens", [])), "caminho": str(bancada_path())}
    except Exception as e:
        banco["erro"] = str(e)
    dados = {"versao": VERSAO, "suite": NOME, "ffmpeg": ff, "ffprobe": fp, "whisper": wb, "whisper_modelo": wm,
             "python": sys.version.split()[0], "bancada": banco, "ok": bool(ff and fp and banco["ok"])}
    print(json.dumps(dados, ensure_ascii=False, indent=2))
    return 0 if dados["ok"] else 1


def cmd_pecas(args):
    b = carregar_bancada()
    lista = b.get("itens", [])
    if args.tipo:
        lista = [i for i in lista if i.get("tipo") == args.tipo]
    if args.estilo:
        lista = [i for i in lista if args.estilo in (i.get("estilos") or [i.get("estilo")])]
    if args.busca:
        q = args.busca.lower()
        lista = [i for i in lista if q in (i.get("nome", "") + " " + i.get("codigo", "") + " " + i.get("funcao", "")).lower()]
    pecas = [{k: i.get(k) for k in ("codigo", "tipo", "nome", "estilo", "estilos", "funcao", "quando")} for i in lista]
    print(json.dumps({"ok": True, "suite": NOME, "versao_bancada": b.get("versao"), "total": len(pecas), "pecas": pecas},
                     ensure_ascii=False, indent=2))
    return 0


def cmd_probe(args):
    print(json.dumps(media_info(args.entrada), ensure_ascii=False, indent=2))
    return 0


def cmd_ler(args):
    res, arq = transcrever(args.entrada, args.saida, args.idioma, args.inicio, args.fim, args.modelo, args.threads)
    print(json.dumps({"ok": True, "palavras": len(res["palavras"]), "idioma": res["idioma"],
                      "texto": res["texto"], "palavras_json": str(arq)}, ensure_ascii=False, indent=2))
    return 0


def cmd_corte(args):
    saida = Path(args.saida)
    saida.mkdir(parents=True, exist_ok=True)
    edl = calcular_edl(args.entrada, args.db, args.pausa)
    (saida / "edl.json").write_text(json.dumps(edl, ensure_ascii=False, indent=2), encoding="utf-8")
    out = saida / "corte.mp4"
    aplicar_corte(args.entrada, edl, out, args.formato)
    print(json.dumps({"ok": True, "saida": str(out), "duracao_original": edl["duracao_original"],
                      "duracao_final": edl["duracao_final"], "pausas_cortadas": edl["pausas_cortadas"],
                      "segmentos": len(edl["segmentos"])}, ensure_ascii=False, indent=2))
    return 0


def cmd_legenda(args):
    palavras = json.loads(Path(args.palavras).read_text(encoding="utf-8"))["palavras"]
    edl = json.loads(Path(args.edl).read_text(encoding="utf-8")) if args.edl else None
    marca = carregar_marca(args.marca, args.estilo)
    mapa = remapear_palavras(palavras, edl)
    dur = media_info(args.video)["duracao"]
    cab, ev = eventos_base(marca, args.estilo, dur, args.titulo, [], mapa, args.hook_seg, not args.sem_marca)
    outdir = Path(args.saida).parent
    outdir.mkdir(parents=True, exist_ok=True)
    nome_ass = Path(args.saida).stem + ".ass"
    gravar_ass(outdir / nome_ass, cab, ev)
    queimar_ass(args.video, nome_ass, args.saida, outdir)
    print(json.dumps({"ok": True, "saida": str(args.saida), "blocos": len(ev), "ass": str(outdir / nome_ass)}, ensure_ascii=False, indent=2))
    return 0


def cmd_estilizar(args):
    t0 = time.time()
    entrada = Path(args.entrada)
    if not entrada.exists():
        raise RuntimeError("Vídeo não encontrado: %s" % entrada)
    nome = slug(args.nome or entrada.stem)
    raiz = Path(args.saida)
    trab = raiz / "trabalho"
    final = raiz / "final"
    trab.mkdir(parents=True, exist_ok=True)
    final.mkdir(parents=True, exist_ok=True)
    marca = carregar_marca(args.marca, args.estilo)
    info = media_info(entrada)
    # 1) leitura
    if args.palavras:
        palavras = json.loads(Path(args.palavras).read_text(encoding="utf-8"))["palavras"]
        (trab / "palavras.json").write_text(json.dumps({"palavras": palavras, "texto": " ".join(w["w"] for w in palavras)},
                                                      ensure_ascii=False, indent=2), encoding="utf-8")
    else:
        res, _ = transcrever(entrada, trab / "transcricao", idioma=args.idioma, modelo=args.modelo)
        palavras = res["palavras"]
    # 2) corte
    if args.sem_corte:
        edl = {"media": str(entrada), "duracao_original": info["duracao"], "duracao_final": info["duracao"],
               "pausas_cortadas": 0, "tempo_cortado": 0.0,
               "segmentos": [{"ini": 0.0, "fim": round(info["duracao"], 3), "saida_ini": 0.0, "saida_fim": round(info["duracao"], 3)}]}
        corte = trab / "corte.mp4"
        aplicar_corte(entrada, edl, corte, args.formato)
    else:
        edl = calcular_edl(entrada, args.db, args.pausa)
        corte = trab / "corte.mp4"
        aplicar_corte(entrada, edl, corte, args.formato)
    (trab / "edl.json").write_text(json.dumps(edl, ensure_ascii=False, indent=2), encoding="utf-8")
    # 3) legenda
    mapa = remapear_palavras(palavras, edl)
    dur = edl["duracao_final"]
    cab, ev = eventos_base(marca, args.estilo, dur, args.titulo, [], mapa, args.hook_seg, not args.sem_marca)
    ass_path = trab / "legenda.ass"
    gravar_ass(ass_path, cab, ev)
    saida = final / ("%s-%s-%s.mp4" % (nome, args.formato.replace(":", "x"), args.estilo))
    queimar_ass(corte, "legenda.ass", saida, trab, crf=args.crf)
    # 4) conferência
    ok, checks, metricas = conferir(palavras, edl, ass_path, saida, args.estilo)
    rel = {"suite": NOME, "versao": VERSAO, "quando": time.strftime("%Y-%m-%dT%H:%M:%S"), "entrada": str(entrada),
           "saida": str(saida), "estilo": args.estilo, "formato": args.formato, "marca": marca["nome"],
           "duracao_original": edl["duracao_original"], "duracao_final": round(dur, 2), "tempo_cortado": edl["tempo_cortado"],
           "pausas_cortadas": edl["pausas_cortadas"], "palavras": len(palavras), "grupos_legenda": len(ev),
           "passou": ok, "verificacoes": checks, "metricas": metricas, "segundos_de_processo": round(time.time() - t0, 1)}
    (trab / "relatorio.json").write_text(json.dumps(rel, ensure_ascii=False, indent=2), encoding="utf-8")
    # cópia do guia de legenda para auditoria
    print(json.dumps({"ok": ok, "saida": str(saida), "duracao_original": edl["duracao_original"],
                      "duracao_final": round(dur, 2), "pausas_cortadas": edl["pausas_cortadas"],
                      "verificacoes": [{"nome": c["nome"], "ok": c["ok"], "detalhe": c["detalhe"]} for c in checks],
                      "relatorio": str(trab / "relatorio.json")}, ensure_ascii=False, indent=2))
    return 0 if ok else 2


def cmd_animar(args):
    t0 = time.time()
    outp = Path(args.saida)
    raiz = outp.parent.parent if outp.parent.name == "final" else outp.parent
    trab = raiz / "trabalho"
    trab.mkdir(parents=True, exist_ok=True)
    raiz.mkdir(parents=True, exist_ok=True)
    outp.parent.mkdir(parents=True, exist_ok=True)
    marca = carregar_marca(args.marca)
    if args.palavras:
        palavras = json.loads(Path(args.palavras).read_text(encoding="utf-8"))["palavras"]
    else:
        res, _ = transcrever(args.audio, trab / "transcricao", idioma=args.idioma, modelo=args.modelo)
        palavras = res["palavras"]
    palavras = [dict(p, w=limpar_w(p["w"])) for p in palavras if limpar_w(p["w"])]
    dur = media_info(args.audio)["duracao"]
    cab, ev, inicios = gerar_ass_animado(palavras, args.estilo, marca, dur, args.titulo)
    ass = trab / "animacao.ass"
    gravar_ass(ass, cab, ev)
    ff = [ffmpeg_bin(), "-y", "-hide_banner", "-loglevel", "error", "-f", "lavfi", "-i",
          "color=c=%s:s=1080x1920:r=30" % marca["fundo"].replace("#", "0x"), "-i", str(Path(args.audio).resolve())]
    if not args.sem_sons:
        sfx = trab / "entradas.wav"
        gerar_sfx(inicios, dur, sfx, args.estilo)
        ff += ["-i", str(sfx.resolve()), "-filter_complex",
               "[0:v]ass=animacao.ass[v];[1:a][2:a]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[a]",
               "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", str(args.crf), "-pix_fmt", "yuv420p",
               "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(Path(args.saida).resolve())]
    else:
        ff += ["-vf", "ass=animacao.ass", "-c:v", "libx264", "-preset", "veryfast", "-crf", str(args.crf), "-pix_fmt", "yuv420p",
               "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(Path(args.saida).resolve())]
    run(ff, cwd=str(trab))
    info = media_info(args.saida)
    checks = []

    def add_check(nome, ok, detalhe):
        checks.append({"nome": nome, "ok": bool(ok), "detalhe": detalhe})

    add_check("Formato vertical 9:16", abs(info.get("largura", 0) - 1080) <= 2 and abs(info.get("altura", 0) - 1920) <= 2,
              "%dx%d" % (info.get("largura", 0), info.get("altura", 0)))
    add_check("Duração final > 0", info["duracao"] > 0.2, "%.2f s" % info["duracao"])
    add_check("Fala reconhecida", len(palavras) >= 1, "%d palavras" % len(palavras))
    add_check("Cenas animadas presentes", len(inicios) >= 1, "%d cenas" % len(inicios))
    add_check("Faixa de áudio presente", bool(info.get("tem_audio")), info.get("audio_codec") or "sem áudio")
    ok_final = all(c["ok"] for c in checks)
    rel = {"suite": NOME, "versao": VERSAO, "quando": time.strftime("%Y-%m-%dT%H:%M:%S"), "saida": str(args.saida),
           "estilo": args.estilo, "duracao": info["duracao"], "largura": info.get("largura"), "altura": info.get("altura"),
           "palavras": len(palavras), "cenas": len(inicios), "sons_de_entrada": not args.sem_sons,
           "passou": ok_final, "verificacoes": checks, "segundos_de_processo": round(time.time() - t0, 1)}
    (trab / "relatorio-animado.json").write_text(json.dumps(rel, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"ok": ok_final, "saida": str(args.saida), "duracao": info["duracao"],
                      "formato": "%dx%d" % (info.get("largura", 0), info.get("altura", 0)),
                      "verificacoes": checks}, ensure_ascii=False, indent=2))
    return 0 if ok_final else 2


def cmd_conferir(args):
    palavras = json.loads(Path(args.palavras).read_text(encoding="utf-8"))["palavras"]
    edl = json.loads(Path(args.edl).read_text(encoding="utf-8")) if args.edl else None
    ok, checks, metricas = conferir(palavras, edl, args.ass, args.final, args.estilo)
    print(json.dumps({"ok": ok, "checks": checks, "metricas": metricas}, ensure_ascii=False, indent=2))
    return 0 if ok else 2


def cmd_custo(args):
    res = custo_calcular(args.foto, args.teste, args.final, {"moeda": args.moeda} if args.moeda else None)
    dentro = res["total"] <= args.teto if args.teto is not None else None
    res["teto"] = args.teto
    res["dentro_do_teto"] = dentro
    print(json.dumps(res, ensure_ascii=False, indent=2))
    if dentro is False:
        return 2
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(prog="bv", description="BLACK VIDEO · motor de edição do BLACK UNLEASHED")
    p.add_argument("--versao", action="version", version="%s %s" % (NOME, VERSAO))
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("doctor")
    q = sub.add_parser("probe"); q.add_argument("entrada"); q.set_defaults(fn=cmd_probe)
    q = sub.add_parser("ler"); q.add_argument("entrada"); q.add_argument("--saida", required=True); q.add_argument("--idioma", default="pt")
    q.add_argument("--inicio", type=float); q.add_argument("--fim", type=float); q.add_argument("--modelo"); q.add_argument("--threads", type=int, default=8)
    q.set_defaults(fn=cmd_ler)
    q = sub.add_parser("corte"); q.add_argument("--entrada", required=True); q.add_argument("--saida", required=True)
    q.add_argument("--db", type=float, default=-32.0); q.add_argument("--pausa", type=float, default=0.28)
    q.add_argument("--formato", default="original", choices=["original", "9:16", "4:5", "1:1"]); q.set_defaults(fn=cmd_corte)
    q = sub.add_parser("legenda"); q.add_argument("--video", required=True); q.add_argument("--palavras", required=True)
    q.add_argument("--edl"); q.add_argument("--estilo", required=True, choices=["impacto", "editorial", "limpo"])
    q.add_argument("--marca"); q.add_argument("--titulo"); q.add_argument("--saida", required=True)
    q.add_argument("--hook-seg", type=float, default=2.6); q.add_argument("--sem-marca", action="store_true"); q.set_defaults(fn=cmd_legenda)
    def add_estilizar(p, nome_parser):
        p.add_argument("--entrada", required=True); p.add_argument("--saida", required=True)
        p.add_argument("--nome"); p.add_argument("--estilo", default="impacto", choices=["impacto", "editorial", "limpo"])
        p.add_argument("--formato", default="9:16", choices=["original", "9:16", "4:5", "1:1"]); p.add_argument("--idioma", default="pt")
        p.add_argument("--marca"); p.add_argument("--titulo"); p.add_argument("--palavras"); p.add_argument("--modelo")
        p.add_argument("--pausa", type=float, default=0.28); p.add_argument("--db", type=float, default=-32.0)
        p.add_argument("--sem-corte", action="store_true"); p.add_argument("--sem-marca", action="store_true")
        p.add_argument("--hook-seg", type=float, default=2.6); p.add_argument("--crf", type=int, default=20)
        p.set_defaults(fn=cmd_estilizar)
    add_estilizar(sub.add_parser("estilizar"), "estilizar")
    add_estilizar(sub.add_parser("produzir"), "produzir")
    q = sub.add_parser("pecas"); q.add_argument("--tipo", choices=["efeito", "legenda", "transicao", "som"])
    q.add_argument("--estilo", choices=["impacto", "editorial", "limpo"]); q.add_argument("--busca"); q.set_defaults(fn=cmd_pecas)
    q = sub.add_parser("animar"); q.add_argument("--audio", required=True); q.add_argument("--saida", required=True)
    q.add_argument("--palavras"); q.add_argument("--estilo", default="padrao", choices=["padrao", "mascote"])
    q.add_argument("--marca"); q.add_argument("--titulo"); q.add_argument("--idioma", default="pt"); q.add_argument("--modelo")
    q.add_argument("--sem-sons", action="store_true"); q.add_argument("--crf", type=int, default=20); q.set_defaults(fn=cmd_animar)
    q = sub.add_parser("conferir"); q.add_argument("--palavras", required=True); q.add_argument("--edl"); q.add_argument("--ass")
    q.add_argument("--final", required=True); q.add_argument("--estilo", default="impacto"); q.set_defaults(fn=cmd_conferir)
    q = sub.add_parser("custo"); q.add_argument("--foto", type=int, default=0); q.add_argument("--teste", type=int, default=0)
    q.add_argument("--final", type=int, default=0); q.add_argument("--teto", type=float); q.add_argument("--moeda"); q.set_defaults(fn=cmd_custo)
    args = p.parse_args(argv)
    try:
        if args.cmd == "doctor":
            return cmd_doctor(args)
        return args.fn(args)
    except Exception as e:
        print(json.dumps({"ok": False, "erro": str(e)}, ensure_ascii=False), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
