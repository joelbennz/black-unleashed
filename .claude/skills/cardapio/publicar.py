#!/usr/bin/env python3
# BLACK UNLEASHED · cardápio · publicar para a área do aluno · código original (OPR-144, pai OPR-142)
"""Gera o pacote do Cardápio para a área do aluno: catalogo.json (um objeto por item) + miniaturas leves em previas/
+ volume.md (o que vai subir, medido ANTES de subir). Não sobe nada: o upload (R2) é o ticket B, com o seu ok.

Chamado pelo cardapio.py:
  python3 .claude/skills/cardapio/cardapio.py publicar [--saida <pasta>] [--sem-render] [--workers N]
Saída padrão: 01-Base/Cardapio/publicar/ (lógico; mora na gêmea pelo caminhos.pesado, OPR-148; fora do zip do aluno).

Prévias: reaproveita o que já existe (as mesmas do Cardapio.html) e só converte (ffmpeg) o que passa de ~300 KB.
As 31 peças HTML do estudio-video (Peças Unleashed) viram clip webm 480p + capa, cortados de UM render do projeto de
cache do gerador (o mesmo que o Cardapio.html monta), para o aluno não rodar JS pesado. Incremental: arquivo de saída
mais novo que a fonte não é refeito.
"""
import datetime
import gzip
import json
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

LIMITE_MINI = 300_000          # bytes: acima disso a prévia é convertida
LIMITE_CATALOGO_GZ = 1_500_000 # bytes (gzip)
LIMITE_TOTAL = 5_000_000_000   # bytes: acima disso, para e avisa o Diretor de Tecnologia
NIVEL = "aluno"
PROIBIDO = re.compile(r"/Users/|/home/|~/|[A-Za-z]:\\\\|Produto-Cofre|Gemea", re.I)
EXT_VIDEO = {".webm", ".mp4", ".mov"}
FUNDO_PECA = "#16161a"          # fundo escuro neutro das Peças Unleashed no catálogo
EXT_IMG = {".png", ".jpg", ".jpeg", ".webp", ".svg", ".gif"}


def _slug(s):
    s = str(s or "").lower()
    for a, b in (("áàâãä", "a"), ("éèêë", "e"), ("íìîï", "i"), ("óòôõö", "o"), ("úùûü", "u"), ("ç", "c")):
        for ch in a:
            s = s.replace(ch, b)
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s)).strip("-")


def chave(codigo, ext, sufixo=""):
    """video:icone-3d:rocket -> previas/video/icone-3d/rocket.png (dois-pontos viram pasta: seguro em URL e em disco)."""
    return "previas/" + codigo.replace(":", "/") + sufixo + ext


# ---------------------------------------------------------------- ffmpeg
def _probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=codec_name,pix_fmt:stream_tags=alpha_mode", "-of", "json", str(p)],
                       capture_output=True, text=True)
    try:
        s = json.loads(r.stdout)["streams"][0]
    except (ValueError, KeyError, IndexError):
        return {}
    return {"codec": s.get("codec_name"), "alfa": (s.get("tags") or {}).get("alpha_mode") == "1"
            or "a" in (s.get("pix_fmt") or "").replace("yuv", "")}


def _decoder(p, info):
    if p.suffix.lower() == ".webm" and info.get("alfa"):
        return ["-c:v", "libvpx-vp9" if info.get("codec") == "vp9" else "libvpx"]
    return []


def _ff(args):
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args], capture_output=True, text=True)
    return r.returncode == 0, r.stderr.strip()[-300:]


def video_leve(src, dest, ss=0.0, t=3.0):
    """Clip webm VP9 480 px de largura, até 3 s, sem som, mantendo a transparência se a fonte tiver."""
    info = _probe(src)
    alfa = info.get("alfa")
    vf = "scale='min(480,iw)':-2,fps=24"
    args = [*_decoder(src, info), "-ss", f"{ss:.3f}", "-t", f"{t:.3f}", "-i", str(src), "-vf", vf, "-an",
            "-c:v", "libvpx-vp9", "-b:v", "0", "-crf", "42", "-deadline", "good", "-cpu-used", "4", "-row-mt", "1",
            "-pix_fmt", "yuva420p" if alfa else "yuv420p", str(dest)]
    ok, err = _ff(args)
    if ok and dest.stat().st_size > LIMITE_MINI:          # ainda grande: aperta mais
        args[args.index("-crf") + 1] = "50"
        args[args.index(vf)] = "scale='min(360,iw)':-2,fps=20"
        ok, err = _ff(args)
    return ok, err


def quadro(src, dest, ss=0.5):
    """Um quadro do vídeo como miniatura 320 px: jpg (ou png quando a prévia tem transparência)."""
    info = _probe(src)
    cod = ["-c:v", "png"] if dest.suffix == ".png" else ["-c:v", "mjpeg", "-q:v", "5"]
    return _ff([*_decoder(src, info), "-ss", f"{ss:.3f}", "-i", str(src), "-frames:v", "1",
                "-vf", "scale='min(320,iw)':-2", *cod, str(dest)])


def imagem_leve(src, dest):
    cod = ["-c:v", "png"] if dest.suffix == ".png" else ["-c:v", "mjpeg", "-q:v", "5"]
    return _ff(["-i", str(src), "-vf", "scale='min(640,iw)':-2", *cod, str(dest)])


def audio_leve(src, dest):
    return _ff(["-i", str(src), "-t", "6", "-vn", "-c:a", "libopus", "-b:a", "48k", str(dest)])


# ---------------------------------------------------------------- peças HTML (Peças Unleashed)
def render_pecas(cardapio, itens_peca, sem_render, log):
    """Devolve {codigo: (mp4, inicio, duracao)} a partir de UM render do projeto de cache do gerador do cardápio."""
    if not itens_peca:
        return {}
    proj = cardapio.cache() / "projeto"
    cenas_p = proj / "cenas.json"
    if not cenas_p.exists():                               # do zero: monta as peças na marca padrão (como o gerar)
        log("• projeto das peças não existe no cache: montando (cardapio.monta_pecas)")
        marca = json.loads(cardapio.acha_marca(None).read_text(encoding="utf-8"))
        cardapio.monta_pecas(itens_peca, marca)
    if not cenas_p.exists():
        log("  ! sem projeto das peças: as 31 peças saem sem prévia nesta rodada")
        return {}
    pasta = cardapio.cache() / "publicar-render"
    pasta.mkdir(parents=True, exist_ok=True)
    mp4 = pasta / "pecas-fundo.mp4"
    # As peças são transparentes (vão por cima do vídeo): no catálogo elas aparecem sobre um fundo escuro neutro.
    # Cópia do index.html só do publicar (o gerar continua usando o index.html dele).
    idx = (proj / "index.html").read_text(encoding="utf-8")
    pub = re.sub(r"(html, body \{[^}]*?)background: transparent;", r"\1background: " + FUNDO_PECA + ";", idx, count=1)
    pub_p = proj / "index-publicar.html"
    if not pub_p.exists() or pub_p.read_text(encoding="utf-8") != pub:
        pub_p.write_text(pub, encoding="utf-8")
    if not mp4.exists() or mp4.stat().st_mtime < max(cenas_p.stat().st_mtime, pub_p.stat().st_mtime):
        if sem_render:
            log("  ! --sem-render e o render das peças está velho ou não existe: peças sem prévia nesta rodada")
            return {}
        if not shutil.which("npx"):
            log("  ! sem node/npx para renderizar as peças (HyperFrames): peças sem prévia nesta rodada")
            return {}
        log(f"• renderizando as peças (HyperFrames, rascunho 15 fps; uns 2 minutos) -> {mp4}")
        r = subprocess.run(["npx", "--yes", "hyperframes", "render", ".", "-c", pub_p.name, "-o", str(mp4), "-q", "draft",
                            "-f", "15", "--quiet"], cwd=proj, capture_output=True, text=True)
        if r.returncode or not mp4.exists():
            log("  ! render das peças falhou: " + (r.stderr or r.stdout)[-400:])
            return {}
    cenas = {c["chave"]: c for c in json.loads(cenas_p.read_text(encoding="utf-8"))}
    saida = {}
    for it in itens_peca:
        ch = it["previa"].get("peca") or it["codigo"].rsplit(":", 1)[1]
        c = cenas.get(ch)
        if c:
            saida[it["codigo"]] = (mp4, float(c["inicio"]), float(c["duracao"]))
    return saida


# ---------------------------------------------------------------- catálogo
def _precisa(cardapio, it):
    """O bloco `precisa` (o que o bruto precisa ter) do parametros.json da peça, quando existe (lido pelo checa-bruto)."""
    cands = [cardapio.RAIZ / it["onde"] / "parametros.json"]
    if it["previa"].get("tipo") == "peca-html":
        cands.append(cardapio.EFEITOS / (it["previa"].get("peca") or it["codigo"].rsplit(":", 1)[1]) / "parametros.json")
    for p in cands:
        if p.is_file():
            try:
                pr = json.loads(p.read_text(encoding="utf-8")).get("precisa")
            except ValueError:
                pr = None
            if isinstance(pr, dict):
                return {k: v for k, v in pr.items() if not k.startswith("_")}
    return None


def _vitrine(cardapio):
    """Itens que a pessoa ligou na vitrine (publico=true). Arquivo opcional: .claude/skills/cardapio/vitrine.json."""
    p = cardapio.AQUI / "vitrine.json"
    if not p.exists():
        return set()
    return set(json.loads(p.read_text(encoding="utf-8")).get("publicos", []))


def monta(cardapio, abas, saida, sem_render=False, workers=8, log=print):
    """Monta catalogo.json + previas/ em `saida`. Devolve (catalogo, problemas_de_midia)."""
    itens = [it for a in abas.values() for it in a["itens"]]
    titulos = {k: abas[k]["titulo"] for k in abas}
    vitrine = _vitrine(cardapio)
    pecas = render_pecas(cardapio, [it for it in itens if it["previa"].get("tipo") == "peca-html"], sem_render, log)
    jobs, por_fonte, cat, falhas = [], {}, [], []

    def junta(src, key, tipo, **kw):
        """Agenda a cópia/conversão de `src` para `key`; a mesma fonte usada por vários itens sai uma vez só."""
        src = Path(src)
        if (str(src), tipo, kw.get("ss")) in por_fonte:
            return por_fonte[(str(src), tipo, kw.get("ss"))]
        por_fonte[(str(src), tipo, kw.get("ss"))] = key
        jobs.append((src, saida / key, tipo, kw))
        return key

    for it in itens:
        pv, cod = it["previa"], it["codigo"]
        tipo_pv, previa, mini, extra = "nenhuma", None, None, {}
        src = cardapio.fisico(pv["arquivo"]) if pv.get("arquivo") else None
        if src is not None and not src.exists():
            src = None
        if pv.get("tipo") == "peca-html":
            if cod in pecas:
                mp4, ini, dur = pecas[cod]
                ss = ini + max(0.0, min(1.0, dur - 3.0))
                tipo_pv = "video"
                previa = junta(mp4, chave(cod, ".webm"), "video", ss=ss, t=min(3.0, dur))
                mini = junta(mp4, chave(cod, ".jpg", "-mini"), "quadro", ss=ss + min(1.5, dur / 2))
        elif src is not None:
            ext = src.suffix.lower()
            if pv.get("tipo") == "audio":
                tipo_pv = "audio"
                previa = junta(src, chave(cod, ext if src.stat().st_size <= LIMITE_MINI else ".webm"), "audio")
                if pv.get("onda") and cardapio.fisico(pv["onda"]).exists():
                    o = cardapio.fisico(pv["onda"])
                    mini = junta(o, chave(cod, o.suffix.lower(), "-onda"), "imagem")
            elif ext in EXT_VIDEO:
                tipo_pv = "video"
                previa = junta(src, chave(cod, ".webm" if ext != ".webm" or src.stat().st_size > LIMITE_MINI else ext),
                               "video", t=3.0)
                capa = cardapio.fisico(pv["capa"]) if pv.get("capa") else None
                if capa is not None and capa.exists():
                    mini = junta(capa, chave(cod, capa.suffix.lower(), "-mini"), "imagem")
                else:
                    mini = junta(src, chave(cod, ".png" if pv.get("alfa") else ".jpg", "-mini"), "quadro", ss=0.5)
            elif ext in EXT_IMG:
                tipo_pv = "imagem"
                leve = ext if src.stat().st_size <= LIMITE_MINI else (".png" if ext == ".png" else ".jpg")
                previa = junta(src, chave(cod, leve), "imagem")
                mini = previa
                if pv.get("tipo") == "lut" and pv.get("antes") and cardapio.fisico(pv["antes"]).exists():
                    a = cardapio.fisico(pv["antes"])
                    extra["previa_antes"] = junta(a, "previas/_comum/lut-antes" + a.suffix.lower(), "imagem")
        if pv.get("formato"):
            extra["formato"] = pv["formato"]
        if pv.get("alfa"):
            extra["alfa"] = True
        if pv.get("dur_total_s"):
            extra["duracao_s"] = pv["dur_total_s"]
        sub = it.get("subaba")
        if it["aba"] == "pagina":
            categoria, subcategoria = it["categoria"], None
        else:
            categoria, subcategoria = (sub or titulos[it["aba"]]), it["categoria"]
        tags = []
        for t in [*(it.get("palavras_chave") or []), _slug(categoria), _slug(subcategoria)]:
            t = _slug(t)
            if t and t not in tags:
                tags.append(t)
        cat.append({"codigo": cod, "nome": it["nome"], "aba": it["aba"], "categoria": categoria,
                    "subcategoria": subcategoria, "o_que_faz": it.get("o_que_faz", ""),
                    "quando_usar": it.get("quando_usar", ""), "onde": it["onde"], "tags": tags,
                    "precisa": _precisa(cardapio, it), "tipo_previa": tipo_pv, "previa": previa, "miniatura": mini,
                    **extra, "publico": cod in vitrine, "nivel": NIVEL})

    def faz(job):
        src, dest, tipo, kw = job
        if dest.exists() and dest.stat().st_mtime >= src.stat().st_mtime and dest.stat().st_size > 0:
            return None
        dest.parent.mkdir(parents=True, exist_ok=True)
        tmp = dest.with_name(".tmp-" + dest.name)
        if tipo == "quadro":
            ok, err = quadro(src, tmp, kw.get("ss", 0.5))
        elif tipo == "video" and (src.suffix.lower() != dest.suffix.lower() or "ss" in kw
                                  or src.stat().st_size > LIMITE_MINI):
            ok, err = video_leve(src, tmp, kw.get("ss", 0.0), kw.get("t", 3.0))
        elif tipo == "imagem" and src.suffix.lower() != dest.suffix.lower():
            ok, err = imagem_leve(src, tmp)
        elif tipo == "audio" and src.suffix.lower() != dest.suffix.lower():
            ok, err = audio_leve(src, tmp)
        else:
            shutil.copy2(src, tmp)
            ok, err = True, ""
        if ok and tmp.exists():
            os.replace(tmp, dest)
            return None
        tmp.unlink(missing_ok=True) if tmp.exists() else None
        return f"{dest.relative_to(saida)}: ffmpeg falhou ({err})"

    log(f"• {len(cat)} itens, {len(jobs)} arquivos de prévia (copiar ou converter) -> {saida / 'previas'}")
    with ThreadPoolExecutor(max_workers=workers) as ex:
        for r in ex.map(faz, jobs):
            if r:
                falhas.append(r)
    feitas = {k for k in por_fonte.values() if (saida / k).exists()}
    # Arquivo de rodada anterior que nenhum item usa mais não pode subir: sai de previas/ para publicar-_orfaos/ (nunca apaga)
    orfaos = [p for p in (saida / "previas").rglob("*") if p.is_file() and p.relative_to(saida).as_posix() not in feitas]
    if orfaos:
        bk = saida.parent / f"{saida.name}-_orfaos" / datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        for p in orfaos:
            d = bk / p.relative_to(saida)
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(p), str(d))
        log(f"• {len(orfaos)} arquivo(s) sem item tirados de previas/ -> {bk}")
    for c in cat:                                          # o que não saiu vira "nenhuma" (não aponta para vazio)
        if c["previa"] and c["previa"] not in feitas:
            c["previa"], c["tipo_previa"] = None, "nenhuma"
        if c["miniatura"] and c["miniatura"] not in feitas:
            c["miniatura"] = None
        if c.get("previa_antes") and c["previa_antes"] not in feitas:
            c.pop("previa_antes")
    return cat, falhas


def catalogo_doc(cat, abas):
    ordem = []
    for k, a in abas.items():
        cats = []
        for c in cat:
            if c["aba"] == k and c["categoria"] not in [x["nome"] for x in cats]:
                cats.append({"nome": c["categoria"], "subcategorias": []})
            if c["aba"] == k and c["subcategoria"]:
                alvo = next(x for x in cats if x["nome"] == c["categoria"])
                if c["subcategoria"] not in alvo["subcategorias"]:
                    alvo["subcategorias"].append(c["subcategoria"])
        ordem.append({"id": k, "titulo": a["titulo"], "categorias": cats, "itens": sum(c["aba"] == k for c in cat)})
    return {"versao": 1, "gerado": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
            "total": len(cat), "abas": ordem, "itens": cat}


# ---------------------------------------------------------------- checagem (também usada pelo valida e pelo teste)
def verifica(doc, saida):
    """Problemas do pacote: código único, prévia/miniatura apontam para arquivo que existe, nível em todos, sem caminho
    do Mac nem dado pessoal, tamanhos. Lista vazia = ok."""
    prob, vistos = [], set()
    for c in doc.get("itens", []):
        cod = c.get("codigo")
        if not cod:
            prob.append("item sem código")
            continue
        if cod in vistos:
            prob.append(f"{cod}: código repetido")
        vistos.add(cod)
        if not c.get("nivel"):
            prob.append(f"{cod}: sem nivel")
        if cod.startswith("banco:"):
            prob.append(f"{cod}: código de banco (a aba Bancos de mídia não vai para o aluno)")
        for k in ("previa", "miniatura", "previa_antes"):
            v = c.get(k)
            if v and (v.startswith("/") or ".." in v or not (saida / v).is_file()):
                prob.append(f"{cod}: {k} '{v}' não existe no pacote")
        if c.get("tipo_previa") not in ("video", "imagem", "audio", "html", "nenhuma"):
            prob.append(f"{cod}: tipo_previa '{c.get('tipo_previa')}' inválido")
        if c.get("tipo_previa") != "nenhuma" and not c.get("previa"):
            prob.append(f"{cod}: tipo_previa {c.get('tipo_previa')} sem previa")
        if not isinstance(c.get("publico"), bool):
            prob.append(f"{cod}: publico não é true/false")
        txt = json.dumps(c, ensure_ascii=False)
        m = PROIBIDO.search(txt)
        if m:
            prob.append(f"{cod}: tem caminho do Mac ou dado pessoal ('{m.group(0)}')")
    return prob


def mede(doc, saida):
    """Dados do volume.md: total, por aba, maiores, sem prévia, acima do limite."""
    arqs = {}
    for c in doc["itens"]:
        for k in ("previa", "miniatura", "previa_antes"):
            v = c.get(k)
            if v and v not in arqs and (saida / v).is_file():
                arqs[v] = ((saida / v).stat().st_size, c["aba"], c["categoria"])
    cat_bytes = (saida / "catalogo.json").stat().st_size
    cat_gz = len(gzip.compress((saida / "catalogo.json").read_bytes(), 9))
    return arqs, cat_bytes, cat_gz


def _mb(b):
    return f"{b / 1e9:.2f} GB" if b >= 1e9 else f"{b / 1e6:.1f} MB" if b >= 1e5 else f"{b / 1e3:.0f} KB"


def escreve_volume(doc, saida, falhas):
    arqs, cat_b, cat_gz = mede(doc, saida)
    total = sum(s for s, _, _ in arqs.values()) + cat_b
    por_aba, por_cat = {}, {}
    for s, aba, cat in arqs.values():
        por_aba[aba] = por_aba.get(aba, 0) + s
        por_cat[(aba, cat)] = por_cat.get((aba, cat), 0) + s
    n_aba = {}
    for c in doc["itens"]:
        n_aba[c["aba"]] = n_aba.get(c["aba"], 0) + 1
    sem = [c for c in doc["itens"] if c["tipo_previa"] == "nenhuma"]
    acima = sorted(((s, k) for k, (s, _, _) in arqs.items() if s > LIMITE_MINI), reverse=True)
    linhas = [
        "---", "tipo: medicao", "ticket: OPR-144", f"gerado: {doc['gerado']}", "---", "",
        "# Volume do pacote do Cardápio (antes de subir)", "",
        f"- **Total: {_mb(total)}** em {len(arqs) + 1} arquivos ({len(arqs)} prévias/miniaturas + catalogo.json). "
        f"Limite de alerta: 5 GB → {'**PASSOU: parar e avisar o Diretor de Tecnologia**' if total > LIMITE_TOTAL else 'ok, bem abaixo'}.",
        f"- catalogo.json: {_mb(cat_b)} cru, **{_mb(cat_gz)} com gzip** (meta < 1,5 MB: "
        f"{'ok' if cat_gz < LIMITE_CATALOGO_GZ else 'PASSOU'}).",
        f"- Itens: {doc['total']} ({', '.join(f'{k} {v}' for k, v in n_aba.items())}); sem prévia: {len(sem)}; "
        f"arquivos acima de 300 KB: {len(acima)}.",
        f"- Falhas de conversão nesta rodada: {len(falhas)}.", "",
        "## Por aba", "", "| Aba | Itens | Prévias |", "|---|--:|--:|",
        *[f"| {k} | {n_aba.get(k, 0)} | {_mb(v)} |" for k, v in sorted(por_aba.items(), key=lambda x: -x[1])], "",
        "## Por categoria", "", "| Aba | Categoria | Prévias |", "|---|---|--:|",
        *[f"| {a} | {c} | {_mb(v)} |" for (a, c), v in sorted(por_cat.items(), key=lambda x: -x[1])], "",
        "## 20 maiores arquivos", "", "| Arquivo | Tamanho |", "|---|--:|",
        *[f"| `{k}` | {_mb(s)} |" for s, k in sorted(((s, k) for k, (s, _, _) in arqs.items()), reverse=True)[:20]], "",
        "## Acima de 300 KB", "", *([f"- `{k}` ({_mb(s)})" for s, k in acima] or ["- nenhum"]), "",
        "## Itens sem prévia", "", *([f"- `{c['codigo']}` · {c['nome']}" for c in sem] or ["- nenhum"]), "",
    ]
    if falhas:
        linhas += ["## Falhas de conversão", "", *[f"- {f}" for f in falhas], ""]
    (saida / "volume.md").write_text("\n".join(linhas), encoding="utf-8")
    return total, cat_gz


def cmd_publicar(cardapio, a):
    abas, problemas = cardapio.carrega()
    if problemas:
        print("✗ itens.json com problema (rode cardapio.py valida):\n  " + "\n  ".join(problemas[:20]))
        return 1
    if not shutil.which("ffmpeg"):
        print("✗ publicar precisa do ffmpeg (brew install ffmpeg)")
        return 1
    saida = Path(a.saida).expanduser() if a.saida else cardapio.caminhos.pesado(
        cardapio.RAIZ / "01-Base" / "Cardapio" / "publicar", cardapio.RAIZ)   # OPR-148: pesado mora na gêmea
    if not saida.is_absolute():
        saida = cardapio.RAIZ / saida
    saida.mkdir(parents=True, exist_ok=True)
    print(f"• saída: {saida}")
    cat, falhas = monta(cardapio, abas, saida, a.sem_render, a.workers)
    doc = catalogo_doc(cat, abas)
    (saida / "catalogo.json").write_text(json.dumps(doc, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    total, cat_gz = escreve_volume(doc, saida, falhas)
    prob = verifica(doc, saida)
    print(f"✓ catalogo.json: {doc['total']} itens, {cat_gz / 1e3:.0f} KB com gzip · total {_mb(total)} · "
          f"volume.md em {saida / 'volume.md'}")
    for f in falhas[:10]:
        print("  ! " + f)
    if total > LIMITE_TOTAL:
        print("✗ passou de 5 GB: NÃO suba. Avise o Diretor de Tecnologia (que avisa o Arquiteto).")
        return 2
    if prob:
        print("✗ pacote com problema:\n  " + "\n  ".join(prob[:30]))
        return 1
    print("✓ pacote ok (códigos únicos, prévias existem, nível em todos, sem caminho do Mac)")
    return 0


def valida_pacote(cardapio, saida=None):
    """Para o `cardapio.py valida`: confere o pacote publicado, se existir. Devolve lista de problemas (ou None)."""
    try:
        saida = saida or cardapio.caminhos.pesado(cardapio.RAIZ / "01-Base" / "Cardapio" / "publicar", cardapio.RAIZ)
    except SystemExit:
        return None
    p = saida / "catalogo.json"
    if not p.exists():
        return None
    return verifica(json.loads(p.read_text(encoding="utf-8")), saida)
