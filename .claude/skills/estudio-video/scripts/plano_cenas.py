"""Plano de cenas da direção de arte (reference/direcao-de-arte.md, D2/D3): valida o saida/plano-de-cenas.json,
mede a densidade com a mesma régua do --so-plano, gera o pedido à Página e a folha de quadros base.

Uso:  PY plano_cenas.py <P | P/saida/plano-de-cenas.json> [--so-medir] [--video <corte.mp4>] [--pagina <pasta do código da página>]

  · valida: campos obrigatórios, `peca` em efeito:/componente:/motor:, `palavra` e `batidas` com tempo medido
    (palavras_corte.json do projeto, a mesma fonte de todas as âncoras), caixa da peça dentro da zona segura declarada;
  · mede: maior vão sem novidade, tipos de peça, texto atrás (regras de cenas/preset-densidade.json, as do nota.py) e avisa
    quando o portão vai REPROVAR; grava a tabela em saida/medicao-plano-de-cenas.md (vai no topo do plano-de-cenas.md);
  · sem erro e sem reprovação: grava saida/pedido-pecas.md (só as cenas quem=pagina, com a linha const T pronta);
  · sempre que houver corte: saida/quadros-base/<id>.jpg (o quadro do corte na palavra de cada cena, fundo da Página) e
    saida/folha-quadros-base.jpg (todas as cenas com id, tempo, zona segura e caixa).
  --so-medir: só valida e mede (não grava nada).

Saída: 0 = ok · 1 = plano inválido (nada gravado além da medição) · 2 = válido mas a densidade reprova (sem pedido).
Não aprova nada: a parada 2 continua na assinatura do plano-direcao.md da direção montada (D7, protocolo.py). Tudo local, R$ 0.
"""
import json
import re
import subprocess
import sys
import time
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SKILL = AQUI.parent
sys.path.insert(0, str(AQUI))

ORIGENS = ("efeito", "componente", "motor")
QUEM = ("pagina", "editor")
CAMADAS = ("por-cima", "atras", "tela-cheia", "bolha")
ZONA_PADRAO = (140, 940, 230, 1530)                 # x0, x1, y0, y1 (reference/direcao-de-arte.md, D5)
TOL_T = 0.05                                         # a âncora tem de cair no começo medido da palavra (±0,05 s, pouco mais de 1 quadro)


def sem_acento(s):
    return unicodedata.normalize("NFKD", str(s).lower()).encode("ascii", "ignore").decode()


def limpa(s):
    return re.sub(r"[^a-z0-9]", "", sem_acento(s))


def regras(dna=None, proj=None):
    """A régua da trava `densidade` (a mesma do protocolo.grava_plano e do nota.py): (vão máximo, tipos mínimos, texto atrás
    exigido). O DNA é resolvido como no portão: o do protocolo.json do projeto vence; sem ele, o do plano de cenas."""
    try:
        from protocolo import dna_do_projeto, regua_densidade
        r = regua_densidade(dna=dna_do_projeto(proj) or dna)
        return r["vao_max"], r["tipos_min"], r["atras_min"] >= 1
    except Exception:  # noqa: BLE001
        return 3.2, 6, True


def pecas_do_motor():
    nomes = set()
    try:
        nomes |= {p["id"] for p in json.loads((SKILL / "cenas" / "catalogo-pecas.json").read_text(encoding="utf-8"))["pecas"]}
    except Exception:  # noqa: BLE001
        pass
    try:
        nomes |= set(json.loads((SKILL / "cenas" / "preset-densidade.json").read_text(encoding="utf-8"))["tipos_de_peca"])
    except Exception:  # noqa: BLE001
        pass
    return nomes


def zona_de(plano, cena):
    """Zona segura declarada: `proibido` da cena ("fora da zona segura x 140-940 y 230-1530") → `zona_segura` do plano → padrão."""
    for item in cena.get("proibido") or []:
        m = re.search(r"x\s*(\d+)\s*[-–a]+\s*(\d+)\s*,?\s*y\s*(\d+)\s*[-–a]+\s*(\d+)", str(item))
        if m and "zona" in sem_acento(item):
            return tuple(int(v) for v in m.groups()), "cena"
    z = plano.get("zona_segura")
    if isinstance(z, dict) and len(z.get("x") or []) == 2 and len(z.get("y") or []) == 2:
        return (int(z["x"][0]), int(z["x"][1]), int(z["y"][0]), int(z["y"][1])), "plano"
    return ZONA_PADRAO, "padrão"


def carrega(arg):
    p = Path(arg).expanduser().resolve()
    if p.is_dir():
        proj, arq = p, p / "saida" / "plano-de-cenas.json"
    else:
        arq = p
        proj = p.parent.parent if p.parent.name == "saida" else p.parent
    if not arq.exists():
        sys.exit(f"✖ não achei o plano de cenas: {arq}")
    try:
        plano = json.loads(arq.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit(f"✖ {arq.name} não é JSON válido: {e}")
    return proj, arq, plano


def palavras_do(proj):
    for c in (proj / "palavras_corte.json", proj / "saida" / "palavras_corte.json"):
        if c.exists():
            d = json.loads(c.read_text(encoding="utf-8"))
            return (d.get("palavras") if isinstance(d, dict) else d) or [], c
    return None, None


def acha_palavra(pal, texto, t):
    """A palavra medida cujo começo cai em t (±TOL_T) e cujo texto bate. Devolve (palavra, problema)."""
    alvo = limpa(texto)
    perto = [p for p in pal if abs(float(p["ini"]) - float(t)) <= TOL_T]
    for p in perto:
        if limpa(p["w"]) == alvo:
            return p, None
    mesmo = [p for p in pal if limpa(p["w"]) == alvo]
    if mesmo:
        mais = min(mesmo, key=lambda p: abs(float(p["ini"]) - float(t)))
        return None, f"\"{texto}\" em {t:.2f} s não bate com o tempo medido ({mais['ini']:.2f} s): use o tempo do palavras_corte.json"
    if perto:
        return None, f"em {t:.2f} s a palavra medida é \"{perto[0]['w']}\", não \"{texto}\""
    return None, f"\"{texto}\" não está na fala medida"


def valida(plano, pal, arq_pal):
    erros, avisos = [], []
    for k in ("video", "formato", "cenas"):
        if not plano.get(k):
            erros.append(f"plano sem `{k}`")
    for k in ("marca", "ideia_visual"):
        if not plano.get(k):
            avisos.append(f"plano sem `{k}` (D2: o topo diz a marca e a ideia visual única)")
    fmt = plano.get("formato") or {}
    W, H = int(fmt.get("w") or 1080), int(fmt.get("h") or 1920)
    if not (fmt.get("w") and fmt.get("h") and fmt.get("fps")):
        erros.append("`formato` precisa de w, h e fps")
    if pal is None:
        erros.append("sem palavras_corte.json no projeto: rode o corte (cortar.py mede a palavra na onda) antes do plano")
    motor = pecas_do_motor()
    ids, cenas = set(), plano.get("cenas") or []
    for n, c in enumerate(cenas, 1):
        cid = c.get("id") or f"#{n}"
        e = lambda m: erros.append(f"{cid}: {m}")         # noqa: E731
        a = lambda m: avisos.append(f"{cid}: {m}")        # noqa: E731
        if not c.get("id"):
            e("sem `id`")
        elif cid in ids:
            e("`id` repetido")
        ids.add(cid)
        de, ate = c.get("de"), c.get("ate")
        if not isinstance(de, (int, float)) or not isinstance(ate, (int, float)):
            e("`de` e `ate` têm de ser números (segundos do corte)")
            continue
        if ate <= de:
            e(f"`ate` ({ate}) não passa de `de` ({de})")
        for k in ("acontece", "peca", "quem", "camada"):
            if not c.get(k):
                e(f"sem `{k}`")
        peca = str(c.get("peca") or "")
        orig, _, nome = peca.partition(":")
        if peca and (orig not in ORIGENS or not nome.strip()):
            e(f"`peca` \"{peca}\" fora das três origens (efeito:<chave>, componente:<nome>, motor:<peça>)")
        elif orig == "efeito" and not (SKILL / "efeitos" / nome).is_dir():
            a(f"efeito \"{nome}\" ainda não existe em efeitos/{nome}/ (a Página não tem de onde copiar)")
        elif orig == "motor" and motor and nome not in motor:
            a(f"peça do motor \"{nome}\" não está no catálogo (cenas/catalogo-pecas.json, preset-densidade.json)")
        if c.get("quem") and c["quem"] not in QUEM:
            e(f"`quem` \"{c['quem']}\" (vale pagina ou editor)")
        if c.get("camada") and c["camada"] not in CAMADAS:
            e(f"`camada` \"{c['camada']}\" (vale {', '.join(CAMADAS)})")
        for k in ("texto_na_tela", "som", "proibido", "batidas"):
            if k in c and not isinstance(c[k], list):
                e(f"`{k}` tem de ser lista")
        # âncoras: palavra e batidas com o tempo medido, dentro da cena, nada de palavra de até 3 letras
        anc = []
        p0 = c.get("palavra")
        if not (isinstance(p0, dict) and p0.get("texto") and isinstance(p0.get("t"), (int, float))):
            e("`palavra` precisa de {texto, t}")
        else:
            anc.append(("palavra", p0))
            if not (de - TOL_T <= p0["t"] <= ate):
                e(f"a palavra \"{p0['texto']}\" ({p0['t']:.2f} s) cai fora da cena {de:.2f}–{ate:.2f}")
        for b in c.get("batidas") or [] if isinstance(c.get("batidas"), list) else []:
            if not (isinstance(b, dict) and b.get("texto") and isinstance(b.get("t"), (int, float))):
                e("batida sem {texto, t}")
                continue
            anc.append(("batida", b))
            if not (de <= b["t"] <= ate):
                e(f"a batida \"{b['texto']}\" ({b['t']:.2f} s) cai fora da cena {de:.2f}–{ate:.2f}")
        for tipo, x in anc:
            if len(limpa(x["texto"])) <= 3:
                e(f"{tipo} \"{x['texto']}\" tem até 3 letras: não é âncora")
            elif pal is not None:
                _, prob = acha_palavra(pal, x["texto"], x["t"])
                if prob:
                    e(f"{tipo}: {prob}")
        # lugar: zona declarada dentro do quadro; caixa da peça (quando dada) dentro da zona
        zona, origem = zona_de(plano, c)
        x0, x1, y0, y1 = zona
        if not (0 <= x0 < x1 <= W and 0 <= y0 < y1 <= H):
            e(f"zona segura ({origem}) x {x0}-{x1} y {y0}-{y1} sai do quadro {W}×{H}")
        cx = c.get("caixa")
        if cx is not None:
            if not (isinstance(cx, list) and len(cx) == 4 and all(isinstance(v, (int, float)) for v in cx) and cx[0] < cx[2] and cx[1] < cx[3]):
                e("`caixa` tem de ser [x0, y0, x1, y1] no quadro do vídeo")
            elif c.get("camada") != "tela-cheia" and (cx[0] < x0 or cx[2] > x1 or cx[1] < y0 or cx[3] > y1):
                e(f"caixa {cx} fora da zona segura ({origem}) x {x0}-{x1} y {y0}-{y1}")
        elif c.get("quem") == "pagina" and c.get("camada") != "tela-cheia":
            a("sem `caixa`: a Página não sabe onde pode desenhar (a zona segura vale inteira)")
        # saída da peça (só para a Página)
        if c.get("quem") == "pagina":
            s = c.get("saida")
            if not (isinstance(s, dict) and all(k in s for k in ("w", "h", "alfa", "duracao"))):
                e("cena da Página sem `saida` {w, h, alfa, duracao}")
            elif isinstance(s.get("duracao"), (int, float)) and abs(s["duracao"] - (ate - de)) > 0.1:
                a(f"saida.duracao {s['duracao']} ≠ duração da cena {ate - de:.2f} s")
            if not c.get("texto_na_tela") and c.get("texto_na_tela") != []:
                a("sem `texto_na_tela` (use [] quando a peça não tem texto)")
    return erros, avisos


def mede(plano, pal, proj=None):
    """O mesmo cálculo do protocolo.grava_plano, com as entradas de cena como peças (cada render entra como um evento na
    direção montada). As batidas contam à parte, só como informação: dentro de um render elas não viram evento no nota.py."""
    cenas = sorted([c for c in plano.get("cenas") or [] if isinstance(c.get("de"), (int, float))], key=lambda c: c["de"])
    dur = float(plano.get("dur") or 0) or max([float(c.get("ate") or 0) for c in cenas] + [float(pal[-1]["fim"]) if pal else 0.0])
    vao_max, tipos_min, exige_atras = regras(plano.get("dna"), proj)
    plano_caminho = plano.get("caminho") == "plano"
    if plano_caminho:
        vao_max = 6.0                                    # caminho plano (VSL, aula): peça nova a cada 4 a 6 s
    ons = sorted({0.0, *[float(c["de"]) for c in cenas], dur})
    vao, vao_em = max(((b - a, a) for a, b in zip(ons, ons[1:])), default=(0.0, 0.0))
    ons_b = sorted(set(ons) | {float(b["t"]) for c in cenas for b in (c.get("batidas") or []) if isinstance(b, dict) and isinstance(b.get("t"), (int, float))})
    vao_b = max((b - a for a, b in zip(ons_b, ons_b[1:])), default=0.0)
    tipos = sorted({tipo_no_portao(c) for c in cenas if c.get("peca")} - {"mira"})
    pecas = sorted({str(c.get("peca")) for c in cenas if c.get("peca")})
    # no portão, texto atrás é o evento `texto_atras_da_pessoa`, que só o atras() do Editor grava; render da Página entra como efeito_clipe
    atras = [c.get("id") for c in cenas if c.get("camada") == "atras" and c.get("quem") == "editor"]
    atras_pag = [c.get("id") for c in cenas if c.get("camada") == "atras" and c.get("quem") == "pagina"]
    basico = plano.get("modo") == "basico"
    falhas = ([f"maior vão sem nada novo {vao:.1f} s em {vao_em:.1f} s (limite {vao_max:g})"] if vao > vao_max else [])
    if not plano_caminho:
        falhas += ([f"{len(tipos)} tipos de peça no portão (mínimo {tipos_min}; todo render da Página conta como um só, efeito_clipe)"]
                   if len(tipos) < tipos_min else []) \
            + ([f"sem texto atrás da pessoa feito pelo Editor (camada: atras, quem: editor)"
                + (f"; {', '.join(atras_pag)} é da Página e no portão conta como efeito_clipe" if atras_pag else "")]
               if exige_atras and not (atras or basico) else [])
    return {"dur": dur, "cenas": cenas, "vao": vao, "vao_em": vao_em, "vao_b": vao_b, "vao_max": vao_max, "tipos": tipos,
            "pecas": pecas, "tipos_min": tipos_min, "atras": atras, "atras_pag": atras_pag, "basico": basico,
            "caminho_plano": plano_caminho, "falhas": falhas}


def tipo_no_portao(c):
    """O tipo que a cena vira no eventos.json da direção montada (D7), que é o que a trava `densidade` do nota.py conta:
    render da Página e efeito do Editor entram pelo clipe() do direcao.py (efeito_clipe); peça do motor entra pelo nome."""
    orig, _, nome = str(c.get("peca") or "").partition(":")
    if c.get("quem") == "pagina" or orig in ("efeito", "componente"):
        return "efeito_clipe"
    return nome.strip() or orig


def tabela(m, proj):
    pag = sum(1 for c in m["cenas"] if c.get("quem") == "pagina")
    regua = "caminho plano (vão ≤ 6 s)" if m["caminho_plano"] else f"vão ≤ {m['vao_max']:g} s, {m['tipos_min']}+ tipos, texto atrás"
    ln = [f"## Medição do plano de cenas · {proj.name}", "",
          f"> Gerado por `plano_cenas.py` em {time.strftime('%Y-%m-%d %H:%M')} · régua: {regua} (a mesma do `--so-plano` e do `nota.py`).", "",
          "| Medida | Valor | Régua |", "|---|---|---|",
          f"| Duração | {m['dur']:.1f} s · {len(m['cenas'])} cenas ({pag} da Página) | |",
          f"| Maior vão sem novidade (entradas de cena) | {m['vao']:.1f} s em {m['vao_em']:.1f} s | ≤ {m['vao_max']:g} s |",
          f"| Maior vão contando as batidas | {m['vao_b']:.1f} s | informativo (batida dentro do render não vira evento) |",
          f"| Tipos de peça no portão | {len(m['tipos'])}: {', '.join(m['tipos'])} | " + ("— |" if m["caminho_plano"] else f"≥ {m['tipos_min']} |"),
          f"| Peças do plano | {len(m['pecas'])}: {', '.join(m['pecas'])} | informativo (render da Página e efeito contam como um tipo só) |",
          f"| Texto atrás da pessoa (do Editor) | {', '.join(m['atras']) or 'nenhum'}"
          + (f" · da Página: {', '.join(m['atras_pag'])} (não conta)" if m["atras_pag"] else "") + " | "
          + ("dispensado (caminho plano) |" if m["caminho_plano"] else "dispensado (modo básico) |" if m["basico"] else "≥ 1 momento forte |"), ""]
    ln.append(f"**✖ O portão (trava densidade do nota.py) vai REPROVAR este plano:** {'; '.join(m['falhas'])}. Corrija o plano antes de pedir as peças."
              if m["falhas"] else "✓ Densidade dentro do portão.")
    return "\n".join(ln) + "\n"


def pedido(plano, arq, proj, pagina):
    rel = lambda p: str(p.relative_to(proj)) if str(p).startswith(str(proj)) else str(p)   # noqa: E731
    marca = proj / str(plano.get("marca") or "marca.json")
    fmt = plano.get("formato") or {}
    ln = [f"# Pedido de peças · {plano.get('video', proj.name)}", "",
          f"> Gerado por `plano_cenas.py` do `{rel(arq)}` em {time.strftime('%Y-%m-%d %H:%M')}. Só as cenas `quem: pagina`. "
          "Contrato: `reference/direcao-de-arte.md` (D3 a D5) da estudio-video.", "",
          f"- **Projeto (\\$P):** `{proj}`",
          f"- **Plano de cenas:** `{rel(arq)}` · **Marca:** `{rel(marca)}`" + ("" if marca.exists() else " (✖ ainda não existe)"),
          f"- **Código da página do cliente:** `{pagina}`" if pagina else "- **Código da página do cliente:** — (sem página: peças só da biblioteca `efeitos/`)",
          f"- **Formato do vídeo:** {fmt.get('w')} × {fmt.get('h')} a {fmt.get('fps')} fps · **Ideia visual:** {plano.get('ideia_visual', '—')}",
          "- **Quadros base:** `saida/quadros-base/<id>.jpg` (o quadro do corte na palavra de cada cena) e a folha `saida/folha-quadros-base.jpg`",
          "- **Entrega:** projeto HyperFrames em `$P/pecas/` (uma `compositions/<id>.html` por cena, fundo transparente, cores só do marca.json, "
          "nada de rede no render) + `$P/pecas/folha/folha-vNNN.jpg` sobre os quadros base. A peça sai **muda** (o som é do Editor).", ""]
    for c in [c for c in plano.get("cenas") or [] if c.get("quem") == "pagina"]:
        de = float(c["de"])
        T = {"palavra": round(float(c["palavra"]["t"]) - de, 2)}
        for k, b in enumerate(c.get("batidas") or [], 1):
            chave = limpa(b["texto"])[:16] or f"b{k}"
            T[chave if chave not in T else f"{chave}{k}"] = round(float(b["t"]) - de, 2)
        s = c.get("saida") or {}
        zona, origem = zona_de(plano, c)
        ln += [f"## {c['id']} · {de:.2f}–{float(c['ate']):.2f} s · `{c.get('peca')}`", "",
               f"- **Acontece:** {c.get('acontece')}",
               f"- **Palavra:** \"{c['palavra']['texto']}\" em {c['palavra']['t']:.2f} s"
               + ("" if not c.get("batidas") else " · **batidas:** " + ", ".join(f"\"{b['texto']}\" {b['t']:.2f} s" for b in c["batidas"])),
               f"- **Linha do topo da composição:** `const T = {json.dumps(T, ensure_ascii=False)};` (segundos desde o início da cena)",
               f"- **Texto na tela (literal):** " + (" · ".join(f"\"{t}\"" for t in c.get("texto_na_tela") or []) or "nenhum"),
               f"- **Camada:** {c.get('camada')} · **saída:** {s.get('w')} × {s.get('h')}, alfa {'sim' if s.get('alfa') else 'não'}, {s.get('duracao')} s",
               f"- **Onde pode desenhar:** zona segura ({origem}) x {zona[0]}–{zona[1]} y {zona[2]}–{zona[3]}"
               + (f" · caixa {c['caixa']}" if c.get("caixa") else ""),
               f"- **Proibido:** " + ("; ".join(c.get("proibido") or []) or "—"),
               f"- **Som (do Editor, para a Página saber o que marca):** " + ("; ".join(c.get("som") or []) or "—"),
               f"- **Transição de saída:** {c.get('transicao_saida', '—')} · **quadro base:** `saida/quadros-base/{c['id']}.jpg`", ""]
    ln += ["## Prazo", "", "No tempo do agente: folha da volta 1 em horas, não em dias (snapshot e render pelo Mac Antigo pela Ponte "
           "enquanto a conta 1 estiver no limite). No máximo 2 voltas de crítica (D5).", ""]
    return "\n".join(ln)


def quadro(video, t, W, H):
    from PIL import Image
    import io
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0.0, t):.2f}", "-i", str(video), "-frames:v", "1",
                        "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True)
    try:
        return Image.open(io.BytesIO(r.stdout)).convert("RGB")
    except Exception:  # noqa: BLE001
        return None


def quadros_base(plano, proj, video):
    from PIL import Image, ImageDraw
    from protocolo import _fonte
    fmt = plano.get("formato") or {}
    W, H = int(fmt.get("w") or 1080), int(fmt.get("h") or 1920)
    cenas = sorted([c for c in plano.get("cenas") or [] if isinstance(c.get("de"), (int, float))], key=lambda c: c["de"])
    pasta = proj / "saida" / "quadros-base"
    pasta.mkdir(parents=True, exist_ok=True)
    tw, cols = 216, 6
    th = round(tw * H / W)
    rows = max(1, -(-len(cenas) // cols))
    folha = Image.new("RGB", (cols * tw, rows * (th + 34) + 40), (14, 14, 14))
    d = ImageDraw.Draw(folha)
    d.text((8, 10), f"{proj.name} · quadros base · {len(cenas)} cenas · zona segura em amarelo, caixa da peça em ciano",
           fill=(240, 240, 240), font=_fonte(20))
    faltou = 0
    for k, c in enumerate(cenas):
        t = float((c.get("palavra") or {}).get("t", c["de"]))
        im = quadro(video, t, W, H)
        if im is None:
            faltou += 1
            im = Image.new("RGB", (W, H), (24, 24, 24))
        else:
            im.save(pasta / f"{c.get('id', k + 1)}.jpg", quality=90)
        mini = im.copy()
        dm = ImageDraw.Draw(mini)
        x0, x1, y0, y1 = zona_de(plano, c)[0]
        dm.rectangle([x0, y0, x1, y1], outline=(255, 200, 61), width=6)
        if isinstance(c.get("caixa"), list) and len(c["caixa"]) == 4:
            dm.rectangle(c["caixa"], outline=(80, 220, 255), width=8)
        x, y = (k % cols) * tw, 40 + (k // cols) * (th + 34)
        folha.paste(mini.resize((tw, th)), (x, y))
        cor = (255, 200, 61) if c.get("quem") == "pagina" else (170, 170, 170)
        d.text((x + 4, y + th + 2), f"{c.get('id')} {t:.2f}s {c.get('quem', '')}", fill=cor, font=_fonte())
        d.text((x + 4, y + th + 17), str(c.get("peca", ""))[:30], fill=(170, 170, 170), font=_fonte(13))
    folha.save(proj / "saida" / "folha-quadros-base.jpg", quality=85)
    return len(cenas) - faltou, faltou


def main():
    args = sys.argv[1:]
    if not args or args[0].startswith("-"):
        sys.exit(__doc__)
    opt = lambda k: args[args.index(k) + 1] if k in args and args.index(k) + 1 < len(args) else None   # noqa: E731
    proj, arq, plano = carrega(args[0])
    pal, arq_pal = palavras_do(proj)
    erros, avisos = valida(plano, pal, arq_pal)
    m = mede(plano, pal or [], proj)
    tab = tabela(m, proj)
    print(tab)
    for a in avisos:
        print(f"  ⚠ {a}")
    for e in erros:
        print(f"  ✖ {e}")
    if "--so-medir" in args:
        sys.exit(1 if erros else 2 if m["falhas"] else 0)
    sai = proj / "saida"
    sai.mkdir(exist_ok=True)
    (sai / "medicao-plano-de-cenas.md").write_text(tab, encoding="utf-8")
    print(f"✓ medição: {sai / 'medicao-plano-de-cenas.md'} (cole no topo do plano-de-cenas.md)")
    video = Path(opt("--video")).expanduser() if opt("--video") else next(
        (v for v in (proj / "corte.mp4", proj / "saida" / "corte.mp4") if v.exists()), None)
    if video and video.exists() and not any("`de` e `ate`" in e for e in erros):
        ok, faltou = quadros_base(plano, proj, video)
        print(f"✓ quadros base: {ok} em {sai / 'quadros-base'} + {sai / 'folha-quadros-base.jpg'}" + (f" (✖ {faltou} sem quadro)" if faltou else ""))
    else:
        print("⚠ sem corte.mp4 no projeto (nem --video): folha de quadros base não gerada")
    if erros:
        print(f"✖ plano de cenas inválido ({len(erros)} erro(s)): corrija antes de pedir as peças. Pedido não gerado.")
        sys.exit(1)
    if m["falhas"]:
        print(f"✖ o portão vai REPROVAR este plano na densidade: {'; '.join(m['falhas'])}. Pedido não gerado.")
        sys.exit(2)
    (sai / "pedido-pecas.md").write_text(pedido(plano, arq, proj, opt("--pagina")), encoding="utf-8")
    n = sum(1 for c in plano["cenas"] if c.get("quem") == "pagina")
    print(f"✓ pedido à Página: {sai / 'pedido-pecas.md'} ({n} cenas)")


if __name__ == "__main__":
    main()
