#!/usr/bin/env python3
"""B-roll grátis de banco para o gerar-video: busca, mostra opções e baixa com recibo. Funciona com mais de um banco
(hoje Pixabay e Pexels) e usa o que a pessoa tiver conectado, para não depender de um site só.
A chave é de cada pessoa e fica no ambiente (PIXABAY_API_KEY, PEXELS_API_KEY), nunca no chat. Só biblioteca padrão do Python (+ ffmpeg para a folha).

  python3 broll_gratis.py fontes
  python3 broll_gratis.py buscar "woman typing laptop night" [--formato em-pe|deitado|quadrado] [--n 5] [--min 4] [--max 30] [--fonte pixabay|pexels] [--folha opcoes.jpg]
  python3 broll_gratis.py baixar <fonte>:<id> <pasta> [--formato em-pe] [--busca "o termo usado"]

fontes: diz quais bancos estão conectados e como conectar os que faltam.
buscar: devolve em JSON as opções e, com --folha, uma imagem com as prévias na ordem. Clipe deitado que cobre o formato em pé entra marcado "precisa_cortar".
baixar: grava <fonte>-<id>.mp4 (o arquivo mais leve que cobre o formato) e <fonte>-<id>.txt (recibo: página, autor, data, termo, licença)."""
import argparse, datetime, hashlib, json, os, pathlib, subprocess, sys, tempfile, time, urllib.error, urllib.parse, urllib.request
for _f in (sys.stdout, sys.stderr):                          # Windows: nome de autor fora do cp1252 quebrava a saída
    try: _f.reconfigure(encoding="utf-8", errors="replace")
    except Exception: pass
ALVO = {"em-pe": (1080, 1920), "deitado": (1920, 1080), "quadrado": (1080, 1080)}; UA = {"User-Agent": "black-unleashed-gerar-video/1.0"}
FONTES = {
 "pixabay": {"env": "PIXABAY_API_KEY", "conta": "pixabay.com/api/docs (entre na conta; a chave aparece na própria página)", "licenca": "Licença de Conteúdo do Pixabay (pixabay.com/service/license)"},
 "pexels": {"env": "PEXELS_API_KEY", "conta": "pexels.com/api (peça a chave com a conta)", "licenca": "Licença do Pexels (pexels.com/license)"},
}
def chave(f): return os.environ.get(FONTES[f]["env"], "").strip()
def conectadas(): return [f for f in FONTES if chave(f)]
def pede(url, cab=None, guarda=True):
    cache = pathlib.Path(tempfile.gettempdir()) / "broll-gratis" / (hashlib.sha1(url.split("key=")[0].encode() + url.split("&", 1)[-1].encode()).hexdigest() + ".json")
    if guarda and cache.exists() and time.time() - cache.stat().st_mtime < 86400: return json.loads(cache.read_text())   # os bancos pedem para guardar a busca por 24 h
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={**UA, **(cab or {})}), timeout=30) as f: d = json.load(f)
    except urllib.error.HTTPError as e:
        sys.exit({400: "O banco recusou o pedido (400). Confira a chave e o termo.", 401: "O banco recusou a chave (401). Confira se ela foi copiada inteira.", 429: "Limite de buscas atingido. Espere um pouco ou use outra fonte (--fonte)."}.get(e.code, f"O banco respondeu erro {e.code}. Tente outra fonte (--fonte)."))
    except urllib.error.URLError as e: sys.exit(f"Não consegui falar com o banco ({e.reason}). Tente outra fonte (--fonte).")
    if guarda: cache.parent.mkdir(exist_ok=True); cache.write_text(json.dumps(d))
    return d
def escolhe(arqs, formato):                                   # arqs: [{w,h,url}] -> o mais leve que cobre o formato; senão o maior
    w0, h0 = ALVO[formato]; arqs = [a for a in arqs if a.get("url") and a.get("w") and a.get("h")]
    bons = sorted((a for a in arqs if a["w"] >= w0 and a["h"] >= h0), key=lambda a: a["w"] * a["h"])
    return (bons[0], True) if bons else ((sorted(arqs, key=lambda a: -a["w"] * a["h"])[0], False) if arqs else (None, False))
def item(fonte, id_, dur, autor, pagina, previa, arqs, formato):
    a, cobre = escolhe(arqs, formato)
    if not a: return None
    nativo = (a["h"] > a["w"]) == (formato == "em-pe") if formato != "quadrado" else True
    return {"ref": f"{fonte}:{id_}", "dur": dur, "baixa": f"{a['w']}x{a['h']}", "cobre_o_formato": cobre, "precisa_cortar": cobre and not nativo, "autor": autor, "pagina": pagina, "previa": previa, "_url": a["url"]}
def do_pixabay(v, formato):
    arqs = [{"w": x.get("width"), "h": x.get("height"), "url": x.get("url")} for x in v.get("videos", {}).values()]
    previa = next((x.get("thumbnail") for k in ("small", "medium", "tiny", "large") if (x := v["videos"].get(k)) and x.get("thumbnail")), None)
    return item("pixabay", v["id"], v.get("duration"), v.get("user"), v.get("pageURL"), previa, arqs, formato)
def do_pexels(v, formato):
    arqs = [{"w": f.get("width"), "h": f.get("height"), "url": f.get("link")} for f in v["video_files"] if (f.get("file_type") or "").endswith("mp4")]
    return item("pexels", v["id"], v["duration"], v["user"]["name"], v["url"], v["image"], arqs, formato)
def busca(fonte, termo, formato):
    if fonte == "pixabay":
        d = pede("https://pixabay.com/api/videos/?" + urllib.parse.urlencode({"q": termo[:100], "video_type": "film", "safesearch": "true", "per_page": 80, "min_width": 1080, "key": chave(fonte)}))
        return [x for v in d.get("hits", []) if (x := do_pixabay(v, formato))], d.get("totalHits")
    ori = {"em-pe": "portrait", "deitado": "landscape", "quadrado": "square"}[formato]
    d = pede("https://api.pexels.com/v1/videos/search?" + urllib.parse.urlencode({"query": termo, "orientation": ori, "size": "medium", "per_page": 40}), {"Authorization": chave(fonte)})
    return [x for v in d.get("videos", []) if (x := do_pexels(v, formato))], d.get("total_results")
def um(fonte, id_, formato):
    if fonte == "pixabay":
        d = pede("https://pixabay.com/api/videos/?" + urllib.parse.urlencode({"id": id_, "key": chave(fonte)})); return do_pixabay(d["hits"][0], formato) if d.get("hits") else None
    return do_pexels(pede(f"https://api.pexels.com/v1/videos/videos/{id_}", {"Authorization": chave(fonte)}), formato)
a = argparse.ArgumentParser(); s = a.add_subparsers(dest="cmd", required=True); s.add_parser("fontes")
b = s.add_parser("buscar"); b.add_argument("termo"); b.add_argument("--formato", default="em-pe", choices=ALVO); b.add_argument("--n", type=int, default=5); b.add_argument("--min", type=float, default=4); b.add_argument("--max", type=float, default=30); b.add_argument("--fonte", choices=FONTES); b.add_argument("--folha")
d = s.add_parser("baixar"); d.add_argument("ref"); d.add_argument("pasta"); d.add_argument("--formato", default="em-pe", choices=ALVO); d.add_argument("--busca", default="")
a = a.parse_args()
if a.cmd == "fontes":
    print(json.dumps({f: {"conectada": bool(chave(f)), "variavel": FONTES[f]["env"], "onde_criar_a_chave": FONTES[f]["conta"]} for f in FONTES}, ensure_ascii=False, indent=1)); sys.exit(0)
if a.cmd == "buscar":
    fonte = a.fonte or (conectadas() or [None])[0]
    if not fonte or not chave(fonte): sys.exit("Nenhum banco grátis conectado" + (f" ({a.fonte} sem chave)" if a.fonte else "") + ". Rode `fontes` para ver onde criar a chave; ela fica no ambiente, nunca no chat.")
    ops, achados = busca(fonte, a.termo, a.formato)
    ops = [o for o in ops if o["dur"] and a.min <= o["dur"] <= a.max]
    ops = sorted(ops, key=lambda o: (not o["cobre_o_formato"], o["precisa_cortar"]))[:a.n]                # primeiro o que já vem no formato; depois o que dá para cortar
    if a.folha and ops:
        t = pathlib.Path(tempfile.mkdtemp()); ent = []
        for i, o in enumerate(ops):
            with urllib.request.urlopen(urllib.request.Request(o["previa"], headers=UA), timeout=30) as f: (t / f"{i}.jpg").write_bytes(f.read())
            ent += ["-i", str(t / f"{i}.jpg")]
        w, h = {"em-pe": (270, 480), "deitado": (480, 270), "quadrado": (360, 360)}[a.formato]; corta = f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}"
        fc = ("".join(f"[{i}]{corta}[v{i}];" for i in range(len(ops))) + "".join(f"[v{i}]" for i in range(len(ops))) + f"hstack=inputs={len(ops)}") if len(ops) > 1 else f"[0]{corta}"
        pathlib.Path(a.folha).expanduser().resolve().parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", *ent, "-filter_complex", fc, "-frames:v", "1", "-q:v", "3", a.folha], check=True)
    for o in ops: o.pop("_url")
    print(json.dumps({"fonte": fonte, "termo": a.termo, "formato": a.formato, "achados": achados, "folha": a.folha if ops else None, "opcoes": ops, "outras_fontes_conectadas": [f for f in conectadas() if f != fonte]}, ensure_ascii=False, indent=1))
else:
    fonte, _, id_ = a.ref.partition(":")
    if fonte not in FONTES or not id_: sys.exit("Use <fonte>:<id>, como veio na busca (ex.: pixabay:12345).")
    if not chave(fonte): sys.exit(f"Falta a chave de {fonte} ({FONTES[fonte]['env']}).")
    o = um(fonte, id_, a.formato)
    if not o: sys.exit("Não achei esse vídeo no banco.")
    P = pathlib.Path(a.pasta); P.mkdir(parents=True, exist_ok=True); mp4 = P / f"{fonte}-{id_}.mp4"
    with urllib.request.urlopen(urllib.request.Request(o["_url"], headers=UA), timeout=180) as e, open(mp4, "wb") as sai:
        while (c := e.read(1 << 20)): sai.write(c)
    (P / f"{fonte}-{id_}.txt").write_text(f"origem: {fonte} (banco gratuito)\npagina: {o['pagina']}\nautor: {o['autor']}\nbaixado_em: {datetime.date.today().isoformat()}\ntermo_da_busca: {a.busca}\narquivo: {o['baixa']}, {o['dur']} s\nlicenca: {FONTES[fonte]['licenca']}\n", encoding="utf-8")
    print(json.dumps({"arquivo": str(mp4), "recibo": str(P / f"{fonte}-{id_}.txt"), "tamanho": o["baixa"], "dur": o["dur"], "precisa_cortar": o["precisa_cortar"], "mb": round(mp4.stat().st_size / 1e6, 1)}, ensure_ascii=False))
