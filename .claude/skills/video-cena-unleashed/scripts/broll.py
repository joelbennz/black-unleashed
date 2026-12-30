#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""BANCO GRÁTIS · busca B-roll de uso livre no Pixabay ou Pexels (só biblioteca padrão).
Uso:
  broll.py --termo "maos a digitar num portatil" --fonte pixabay --saida ./broll --orientacao vertical
Chaves: PIXABAY_API_KEY / PEXELS_API_KEY (ou --chave). Sem chave, explica e sai com código 2.
"""
from __future__ import annotations
import argparse, json, os, sys, time, urllib.parse, urllib.request
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def get_json(url, headers=None, timeout=30):
    req = urllib.request.Request(url, headers=headers or {"User-Agent": "BLACK-VIDEO/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def baixar(url, destino, headers=None):
    req = urllib.request.Request(url, headers=headers or {"User-Agent": "BLACK-VIDEO/1.0"})
    tmp = str(destino) + ".part"
    with urllib.request.urlopen(req, timeout=120) as r, open(tmp, "wb") as f:
        while True:
            b = r.read(1024 * 256)
            if not b:
                break
            f.write(b)
    os.replace(tmp, destino)


def escolher_pixabay(hits, orientacao):
    opcoes = []
    for h in hits:
        videos = h.get("videos") or {}
        for nome in ("large", "medium", "small", "tiny"):
            v = videos.get(nome)
            if not v or not v.get("url"):
                continue
            w, hgt = int(v.get("width") or 0), int(v.get("height") or 0)
            if orientacao == "vertical" and w >= hgt:
                continue
            if orientacao == "horizontal" and hgt > w:
                continue
            if w > 2300:
                continue
            opcoes.append((abs(w - 1080) if orientacao == "vertical" else abs(w - 1920), w, hgt, h, v))
            break
    opcoes.sort(key=lambda x: x[0])
    return opcoes


def buscar_pixabay(termo, chave, orientacao, n, saida, baixar_n):
    url = "https://pixabay.com/api/videos/?" + urllib.parse.urlencode(
        {"key": chave, "q": termo, "per_page": max(20, n * 3), "safesearch": "true"})
    dados = get_json(url)
    opcoes = escolher_pixabay(dados.get("hits", []), orientacao)
    res = []
    for i, (_, w, hgt, hit, v) in enumerate(opcoes[:n]):
        item = {"fonte": "pixabay", "id": hit.get("id"), "pagina": hit.get("pageURL"), "autor": hit.get("user"),
                "licenca": "Pixabay Content License", "largura": w, "altura": hgt, "duracao": hit.get("duration"),
                "url": v.get("url"), "tamanho_bytes": v.get("size"), "ficheiro": None}
        if i < baixar_n:
            destino = Path(saida) / ("pixabay-%s.mp4" % hit.get("id"))
            baixar(v["url"], destino)
            item["ficheiro"] = str(destino)
        res.append(item)
    return res


def buscar_pexels(termo, chave, orientacao, n, saida, baixar_n):
    params = {"query": termo, "per_page": max(20, n * 3)}
    if orientacao == "vertical":
        params["orientation"] = "portrait"
    elif orientacao == "horizontal":
        params["orientation"] = "landscape"
    url = "https://api.pexels.com/videos/search?" + urllib.parse.urlencode(params)
    dados = get_json(url, headers={"Authorization": chave, "User-Agent": "BLACK-VIDEO/1.0"})
    opcoes = []
    for v in dados.get("videos", []):
        for f in v.get("video_files") or []:
            w, hgt = int(f.get("width") or 0), int(f.get("height") or 0)
            if not f.get("link") or w > 2300 or w < 540:
                continue
            if orientacao == "vertical" and w >= hgt:
                continue
            if orientacao == "horizontal" and hgt > w:
                continue
            opcoes.append((abs(w - 1080) if orientacao == "vertical" else abs(w - 1920), w, hgt, v, f))
            break
    opcoes.sort(key=lambda x: x[0])
    res = []
    for i, (_, w, hgt, v, f) in enumerate(opcoes[:n]):
        item = {"fonte": "pexels", "id": v.get("id"), "pagina": v.get("url"), "autor": (v.get("user") or {}).get("name"),
                "licenca": "Pexels License", "largura": w, "altura": hgt, "duracao": v.get("duration"),
                "url": f.get("link"), "tamanho_bytes": None, "ficheiro": None}
        if i < baixar_n:
            destino = Path(saida) / ("pexels-%s.mp4" % v.get("id"))
            baixar(f["link"], destino)
            item["ficheiro"] = str(destino)
        res.append(item)
    return res


def main():
    ap = argparse.ArgumentParser(description="Busca B-roll grátis no Pixabay ou Pexels")
    ap.add_argument("--termo", required=True, help="Descreve a IMAGEM concreta (ex.: 'maos a digitar num portatil'), não a ideia")
    ap.add_argument("--fonte", default="pixabay", choices=["pixabay", "pexels"])
    ap.add_argument("--orientacao", default="vertical", choices=["vertical", "horizontal", "qualquer"])
    ap.add_argument("--n", type=int, default=3)
    ap.add_argument("--baixar", type=int, default=1)
    ap.add_argument("--saida", default="broll")
    ap.add_argument("--chave")
    a = ap.parse_args()
    chave = a.chave or os.environ.get(("PIXABAY_API_KEY" if a.fonte == "pixabay" else "PEXELS_API_KEY"))
    if not chave:
        print(json.dumps({"ok": False, "erro": "Chave ausente", "como": "Define %s no ambiente ou passa --chave. A chave nunca vai no chat." % (
            "PIXABAY_API_KEY" if a.fonte == "pixabay" else "PEXELS_API_KEY")}, ensure_ascii=False, indent=2))
        return 2
    saida = Path(a.saida)
    saida.mkdir(parents=True, exist_ok=True)
    try:
        if a.fonte == "pixabay":
            itens = buscar_pixabay(a.termo, chave, a.orientacao, a.n, saida, min(a.baixar, a.n))
        else:
            itens = buscar_pexels(a.termo, chave, a.orientacao, a.n, saida, min(a.baixar, a.n))
    except Exception as e:
        print(json.dumps({"ok": False, "erro": str(e)}, ensure_ascii=False, indent=2))
        return 1
    recibo = {"ok": True, "termo": a.termo, "fonte": a.fonte, "orientacao": a.orientacao,
              "consultado_em": time.strftime("%Y-%m-%dT%H:%M:%S"), "itens": itens}
    (saida / "recibo.json").write_text(json.dumps(recibo, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(recibo, ensure_ascii=False, indent=2))
    return 0 if itens else 3


if __name__ == "__main__":
    sys.exit(main())
