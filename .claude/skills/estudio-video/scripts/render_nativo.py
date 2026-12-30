"""Render nativo (ffmpeg + Pillow): o motor padrão do modo lote. Sem navegador, sem quadro a quadro.

Faz numa só passada de ffmpeg: câmera viva (zoom suave por bloco, centrado no rosto), legenda queimada, as peças de texto
(gancho, destaque, CTA), LUT de cor (se o plano tiver "cor") e o áudio mixado (som.mixar: voz, trilha e efeitos).
Meta: criativo de 30 s do corte ao export em poucos minutos (o hyperframes leva ~25 min por 65 s).

Quem chama: `montar.py <projeto> --motor nativo|auto` (o lote usa auto). Não é chamado direto.

O que o nativo NÃO faz (vai para o hyperframes, só peça de vitrine): troca de fundo (cena `fundo`), lista, passos, tela,
número, selo, objeção, quadro, logo, efeito, textura de cor. `motor_do_plano()` diz se o plano cabe no nativo.
"""
import math
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from comum import AMBIENTE, SKILL, arquivo_do_corte, grava_json, le_json, catalogo  # noqa: E402

W, H = 1080, 1920
TIPOS_NATIVOS = {"gancho", "destaque", "cta", "camada_atras", "clipe"}
FONTE = SKILL / "fontes" / "montserrat" / "Montserrat[wght].ttf"
GRAD = [(0xFF, 0xC3, 0x51), (0xFF, 0x4B, 0x29), (0xFF, 0x02, 0x96)]
ZONA_X0, ZONA_X1 = 140, 940


def motor_do_plano(plano):
    """('nativo', []) se todas as cenas cabem no nativo; senão ('hyperframes', [motivos])."""
    fora = sorted({c.get("tipo", "?") for c in plano.get("cenas", []) if c.get("tipo") not in TIPOS_NATIVOS})
    if plano.get("extras"):
        fora.append("extras")
    cor = plano.get("cor") or {}
    if cor.get("textura"):
        fora.append("textura")
    return ("hyperframes", fora) if fora else ("nativo", [])


# ------------------------------------------------------------------ texto -> PNG (Pillow)
def _fonte(tam):
    from PIL import ImageFont
    f = ImageFont.truetype(str(FONTE), tam)
    try:
        f.set_variation_by_axes([900])
    except Exception:
        pass
    return f


def _quebra(palavras, fonte, largura, draw, stroke):
    linhas, atual = [], []
    for w in palavras:
        teste = " ".join(x[0] for x in atual + [w])
        if atual and draw.textlength(teste, font=fonte) + 2 * stroke > largura:
            linhas.append(atual)
            atual = [w]
        else:
            atual.append(w)
    if atual:
        linhas.append(atual)
    return linhas


def texto_png(texto, tam, destino, largura=ZONA_X1 - ZONA_X0, marca=True, caixa_alta=True):
    """Desenha `texto` (com [palavra] em degradê) centrado, borda preta e sombra. Devolve (largura, altura) do PNG."""
    from PIL import Image, ImageDraw
    txt = texto.upper() if caixa_alta else texto
    medida0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    while tam > 40:                                          # a maior palavra tem que caber na zona segura (ex.: CONTINUAMENTE)
        f0 = _fonte(tam)
        if max((medida0.textlength(re.sub(r"[\[\]]", "", w), font=f0) for w in txt.split()), default=0) + 2 * max(3, tam // 11) <= largura:
            break
        tam -= 4
    fonte = _fonte(tam)
    stroke = max(3, tam // 11)
    palavras = []
    dentro = False                                           # [uma ou mais palavras] em degradê
    for tok in txt.split():
        abre, fecha = tok.startswith("["), tok.endswith("]")
        if abre:
            dentro = True
        palavras.append((tok.strip("[]"), dentro and marca))
        if fecha:
            dentro = False
    medida = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    linhas = _quebra(palavras, fonte, largura, medida, stroke)
    esp = medida.textlength(" ", font=fonte)
    alt_l = int(tam * 1.12)
    pad = stroke + 14
    Wp, Hp = largura + 2 * pad, alt_l * len(linhas) + 2 * pad
    img = Image.new("RGBA", (Wp, Hp), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, ln in enumerate(linhas):
        wl = sum(medida.textlength(w, font=fonte) for w, _ in ln) + esp * (len(ln) - 1)
        x, y = (Wp - wl) / 2, pad + i * alt_l
        for w, forte in ln:
            lw = medida.textlength(w, font=fonte)
            d.text((x + 3, y + 6), w, font=fonte, fill=(0, 0, 0, 150), stroke_width=stroke, stroke_fill=(0, 0, 0, 150))
            d.text((x, y), w, font=fonte, fill=(255, 255, 255, 255), stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
            if forte:
                mask = Image.new("L", (Wp, Hp), 0)
                ImageDraw.Draw(mask).text((x, y), w, font=fonte, fill=255)
                grad = Image.new("RGBA", (Wp, Hp), (0, 0, 0, 0))
                gp = grad.load()
                x0, x1 = int(x), int(x + lw) + 1
                for gx in range(max(0, x0), min(Wp, x1)):
                    u = (gx - x0) / max(1, x1 - x0)
                    a, b, f = (GRAD[0], GRAD[1], u * 2) if u < 0.5 else (GRAD[1], GRAD[2], (u - 0.5) * 2)
                    cor = tuple(int(a[k] + (b[k] - a[k]) * f) for k in range(3)) + (255,)
                    for gy in range(int(y), min(Hp, int(y + alt_l))):
                        gp[gx, gy] = cor
                img.paste(grad, (0, 0), mask)
            x += lw + esp
    img.save(destino)
    return Wp, Hp


def botao_png(texto, destino, larg=700, alt=120):
    from PIL import Image, ImageDraw
    pad = 30
    img = Image.new("RGBA", (larg + 2 * pad, alt + 2 * pad + 90), (0, 0, 0, 0))
    grad = Image.new("RGBA", (larg, alt))
    gp = grad.load()
    for gx in range(larg):
        u = gx / (larg - 1)
        a, b, f = (GRAD[0], GRAD[1], u * 2) if u < 0.5 else (GRAD[1], GRAD[2], (u - 0.5) * 2)
        cor = tuple(int(a[k] + (b[k] - a[k]) * f) for k in range(3)) + (255,)
        for gy in range(alt):
            gp[gx, gy] = cor
    m = Image.new("L", (larg, alt), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, larg - 1, alt - 1), radius=alt // 2, fill=255)
    img.paste(grad, (pad, pad), m)
    d = ImageDraw.Draw(img)
    f = _fonte(46)
    t = texto.upper()
    d.text((pad + larg / 2, pad + alt / 2), t, font=f, fill=(255, 255, 255, 255), anchor="mm")
    # seta para baixo
    cx, cy = pad + larg / 2, pad + alt + 20
    d.line([(cx, cy), (cx, cy + 50)], fill=(255, 255, 255, 255), width=8)
    d.line([(cx - 28, cy + 24), (cx, cy + 52), (cx + 28, cy + 24)], fill=(255, 255, 255, 255), width=8)
    img.save(destino)
    return img.size


# ------------------------------------------------------------------ camera viva (expressão de zoom no tempo)
def _suave(t0, dur):
    u = f"clip((t-{t0:.3f})/{dur:.3f},0,1)"
    return f"({u}*{u}*(3-2*{u}))"


def expr_zoom(camera):
    """z(t): 1.0/1.12 por bloco (rampa de 0,25 s na troca) + pulsos de aproximação."""
    termos, ant = [], 1.0
    for b in camera.get("blocos", []):
        z = float(b["zoom"])
        if abs(z - ant) > 1e-3:
            termos.append(f"({z - ant:.4f})*{_suave(b['de'], 0.04)}")
            ant = z
    if not camera.get("blocos"):
        alterna = float(camera.get("alterna", 1.0))
        for k, e in enumerate(camera.get("emendas", [])):
            z = alterna if (k + 1) % 2 else 1.0
            termos.append(f"({z - ant:.4f})*{_suave(e, 0.01)}")
            ant = z
    for a in camera.get("aproxima", []):
        t = a.get("t")
        if not isinstance(t, (int, float)):
            continue
        d = float(a.get("nivel", 1.2)) - 1.0
        if a.get("absoluto"):
            d = float(a.get("nivel", 1.2)) - ant
        dura, volta = float(a.get("dura", 1.0)), float(a.get("volta", 0.35))
        termos.append(f"({d:.4f})*({_suave(t, 0.18)}-{_suave(t + dura, volta)})")
    return "1+" + "+".join(termos) if termos else "1"


# ------------------------------------------------------------------ montagem do filtro
def monta(proj, dados, plano, rd, esc):
    """Devolve (entradas extras, filter_complex, rótulo do vídeo, resumo). `esc` escala final (1 = cheio)."""
    nd = rd / "nativo"
    nd.mkdir(parents=True, exist_ok=True)
    for velho in nd.glob("*.png"):
        velho.unlink()
    cx, cy = (W / 2, H * 0.45)
    if dados.get("rosto"):
        x, y, w, h = dados["rosto"]
        cx, cy = x + w / 2, y + h * 0.45
    rs = [r for r in dados.get("rostos", []) if r.get("caixa")]
    if rs:                                                    # o rosto muda de uma tomada para outra (como o focoEm do video.js)
        fx_, fy_ = f"{cx:.1f}", f"{cy:.1f}"
        for r in reversed(rs):
            c_x, c_y = r["caixa"][0] + r["caixa"][2] / 2, r["caixa"][1] + r["caixa"][3] * 0.45
            fx_ = f"if(lt(t,{r['ate'] - 1e-3:.3f}),{c_x:.1f},{fx_})"
            fy_ = f"if(lt(t,{r['ate'] - 1e-3:.3f}),{c_y:.1f},{fy_})"
        cx, cy = fx_, fy_
    cx = f"{W / 2:.1f}"                                       # zoom central: na horizontal o centro é o meio do quadro; na vertical, o rosto
    z = expr_zoom(dados["camera"])
    fc = [f"[0:v]scale={W}:{H}:flags=lanczos,setsar=1,format=rgba[s0]"]   # 1080x1920 já aqui (bruto 720p desalinhava as camadas); base SEM zoom: texto atrás e pessoa entram aqui; a câmera vem depois, no conjunto
    ult, extras, ov = "s0", [], []
    clipes_pend = []

    n_ent = [1]                                               # próximo índice de entrada (0 = corte)

    def entrada(args):
        extras.extend(args)
        n_ent[0] += 1
        return n_ent[0] - 1

    cues_extra, n_cam, n_clipe = [], 0, 0
    pecas_fixas = []                                          # caixas das peças (gancho/destaque/cta) já postas, para a legenda desviar
    desenhos = []                                             # o que o nativo desenhou (para a auditoria geométrica)
    for c in dados["cenas"]:
        if c["tipo"] == "clipe":
            clipes_pend.append(c)
        elif c["tipo"] == "camada_atras":
            import camadas_nativas
            arq, alt = camadas_nativas.gera(c, nd / f"camada{n_cam}")
            i = entrada(["-f", "concat", "-safe", "0", "-i", str(arq)])
            q0 = int(round(c["de"] * 30)) / 30                 # camada e recorte começam no mesmo quadro inteiro
            fc.append(f"[{i}:v]fps=30,format=rgba,setpts=PTS-STARTPTS+{q0:.4f}/TB[cam{i}]")
            fc.append(f"[{ult}][cam{i}]overlay=0:0:eof_action=pass:enable='between(t,{c['de']:.3f},{c['ate']:.3f})'[vcam{i}]")
            ult = f"vcam{i}"
            n_cam += 1
            pessoa = proj / "recorte" / f"pessoa-{c['de']:.2f}-{c['ate']:.2f}.mov"
            if not pessoa.exists():
                sys.exit(f"✖ a camada atrás da pessoa precisa do recorte da janela: {pessoa.name} não existe. Rode o montar.py "
                         f"com --motor nativo (ele roda o recorte_janela.py) ou o recorte_janela.py à mão.")
            j = entrada(["-i", str(pessoa)])
            ha = int(c.get("altura", 1100)) // 2 * 2
            fc.append(f"[{j}:v]format=rgba,setpts=PTS-STARTPTS+{q0:.4f}/TB[pes{j}]")
            fc.append(f"[{ult}][pes{j}]overlay=0:0:eof_action=pass:enable='between(t,{c['de']:.3f},{c['ate']:.3f})'[vpes{j}]")
            ult = f"vpes{j}"
            cues_extra.append({"t": round(c["de"] + 0.05, 3), "type": "impacto", "nivel": "destaque", "peca": 90 + n_cam})   # o título bate na tela

    fc.append(f"[{ult}]scale=w='{W}*({z})':h='{H}*({z})':eval=frame:flags=bicubic,"
              f"crop={W}:{H}:x='clip(({cx})*(({z})-1),0,{W}*(({z})-1))':y='clip(({cy})*(({z})-1),0,{H}*(({z})-1))',setsar=1,format=yuv420p[v0]")   # o iw/ih do crop fica preso no 1º quadro (zoom 1): o limite é o tamanho do quadro com o zoom do instante
    ult = "v0"
    for c in clipes_pend:                                      # clipe pronto de efeito (ex.: vertigo do Studio) no lugar da imagem
        from pecas_trocadas import arquivo_atual
        arq = Path(arquivo_atual(c["arquivo"])).expanduser()
        arq = arq if arq.is_absolute() else proj / arq
        i = entrada(["-i", str(arq)])
        fc.append(f"[{i}:v]setpts=PTS-STARTPTS+{c['de']:.3f}/TB,scale={W}:{H}:flags=bicubic,setsar=1,format=yuv420p[clp{i}]")
        fc.append(f"[{ult}][clp{i}]overlay=0:0:eof_action=pass:enable='between(t,{c['de']:.3f},{c['ate'] - 0.001:.3f})'[vc{i}]")
        ult = f"vc{i}"
        n_clipe += 1
        cues_extra.extend(c.get("sons", []))

    esconder = dados.get("esconder", [])
    n_leg = 0
    tam_leg = int(dados["legenda"]["tamanho"] * 1.15)
    from PIL import Image
    FAIXA_Y, FAIXA_H = 230, 1330                              # faixa fixa onde a legenda mora (a zona segura inteira: y 230 a 1560)
    itens = []
    for k, g in enumerate(dados["legenda"]["grupos"]):
        meio = (g["ini"] + g["fim"]) / 2
        if any(x <= meio <= y for x, y in esconder):
            continue
        txt = " ".join(p["w"] for p in g["palavras"])
        png = nd / f"leg{k:03d}.png"
        pw, ph = texto_png(txt, tam_leg, png, marca=False)
        faixa = Image.new("RGBA", (W, FAIXA_H), (0, 0, 0, 0))
        im_t = Image.open(png)
        bb = im_t.getchannel("A").getbbox() or (0, 0, pw, ph)
        px0 = (W - pw) // 2
        for q, (fi, ff, ybox) in enumerate(fatias_y(dados, g["ini"], g["fim"], px0 + bb[0], px0 + bb[2], bb[3] - bb[1],
                                                    int(g["y"]) + bb[1] - 14)):
            py0 = max(0, min(FAIXA_H - ph, int(ybox) - bb[1] - FAIXA_Y))
            desenhos.append({"nome": f"legenda: {txt}", "ini": fi, "fim": ff, "legenda": True,
                             "caixa": [px0 + bb[0], FAIXA_Y + py0 + bb[1], px0 + bb[2], FAIXA_Y + py0 + bb[3]]})
            faixa = Image.new("RGBA", (W, FAIXA_H), (0, 0, 0, 0))
            faixa.paste(im_t, (px0, py0))
            pq = nd / f"leg{k:03d}-{q}.png"
            faixa.save(pq, compress_level=1)
            itens.append((pq, fi, ff))
    if itens:
        vazio = nd / "leg-vazio.png"
        Image.new("RGBA", (W, FAIXA_H), (0, 0, 0, 0)).save(vazio, compress_level=1)
        linhas, t = ["ffconcat version 1.0"], 0.0
        for png, ini, fim in sorted(itens, key=lambda x: x[1]):
            ini = max(ini, t)
            if ini > t + 1e-3:
                linhas += [f"file '{vazio.name}'", f"duration {ini - t:.4f}"]
            fim = max(fim, ini + 0.04)
            linhas += [f"file '{png.name}'", f"duration {fim - ini:.4f}"]
            t = fim
        linhas += [f"file '{vazio.name}'", "duration 0.5", f"file '{vazio.name}'"]
        (nd / "legenda.ffconcat").write_text("\n".join(linhas) + "\n", encoding="utf-8")
        li = entrada(["-f", "concat", "-safe", "0", "-i", str(nd / "legenda.ffconcat")])
        fc.append(f"[{li}:v]fps=30,format=rgba[leg]")
        fc.append(f"[{ult}][leg]overlay=x=0:y={FAIXA_Y}:eof_action=pass[vleg]")
        ult = "vleg"
        n_leg = len(itens)
    n_pec = 0
    cues = []
    for c in dados["cenas"]:
        if c["tipo"] not in ("gancho", "destaque", "cta") or c.get("ate") is None:
            continue
        png = nd / f"peca{n_pec:02d}-{c['tipo']}.png"
        entra = c.get("t", {}).get("entra", c["de"])
        if c["tipo"] == "cta":
            pw, ph = botao_png(c.get("texto") or "Clica aqui embaixo", png)
            y = int(c.get("y", 1380)) - 30
            cues.append({"t": round(entra, 3), "type": "click", "nivel": "medio", "peca": n_pec})
        else:
            tam = 96 if c["tipo"] == "gancho" else int(c.get("tamanho", 92))
            pw, ph = texto_png(c.get("texto") or "", tam, png)
            from PIL import Image as _I0
            bb0 = _I0.open(png).getchannel("A").getbbox() or (0, 0, pw, ph)
            px0 = (W - pw) // 2
            ybox, _av = busca_y(dados, c["de"], c["ate"], px0 + bb0[0], px0 + bb0[2], bb0[3] - bb0[1], int(c.get("y", 1180)) + bb0[1] - 14,
                                outros=pecas_fixas)
            y = int(ybox) - bb0[1]
            pecas_fixas.append([px0 + bb0[0], ybox, px0 + bb0[2], ybox + bb0[3] - bb0[1], c["de"], c["ate"]])
            cues.append({"t": round(max(0, entra - (0.08 if c["tipo"] == "gancho" else 0.05)), 3), "type": "whoosh",
                         "nivel": "destaque", "len": 0.2, "peca": n_pec})
        ov.append((png, c["de"], c["ate"], (W - pw) // 2, y, 0.12))
        from PIL import Image as _I
        bb = _I.open(png).getchannel("A").getbbox() or (0, 0, pw, ph)
        desenhos.append({"nome": f"{c['tipo']}: {c.get('texto', '')}", "ini": c["de"], "fim": c["ate"], "legenda": False,
                         "caixa": [(W - pw) // 2 + bb[0], y + bb[1], (W - pw) // 2 + bb[2], y + bb[3]]})
        n_pec += 1
    for i, (png, ini, fim, x, y, fade) in enumerate(ov):
        idx = entrada(["-loop", "1", "-framerate", "30", "-t", f"{fim - ini + 0.05:.3f}", "-i", str(png)])
        fc.append(f"[{idx}:v]format=rgba,fade=t=in:st=0:d={fade}:alpha=1,fade=t=out:st={max(0.0, fim - ini - 0.08):.3f}:d=0.08:alpha=1,"
                  f"setpts=PTS+{ini:.3f}/TB[o{i}]")
        fc.append(f"[{ult}][o{i}]overlay=x={x}:y={y}:eof_action=pass:enable='between(t,{ini:.3f},{fim:.3f})'[v{i + 1}]")
        ult = f"v{i + 1}"

    cor = plano.get("cor") or {}
    if cor.get("lut"):
        luts = {Path(i["arquivo"]).stem: i for i in catalogo("luts")}
        from pecas_trocadas import COMO_TRAZER, nome_atual
        lt = luts.get(nome_atual(cor["lut"], luts))
        if not lt:
            sys.exit(f"✖ LUT \"{cor['lut']}\" não está no catalogo/luts.json do banco de mídia. {COMO_TRAZER}")
        if lt.get("nao_usar_em_celular") and not cor.get("log"):
            sys.exit(f"✖ a LUT \"{cor['lut']}\" é conversão de log; em vídeo de celular estraga a cor (\"log\": true força)")
        import shutil
        shutil.copy(lt["caminho"], nd / "lut.cube")
        f = float(cor.get("forca", 1.0))
        if f >= 0.999:
            fc.append(f"[{ult}]lut3d=file=lut.cube:interp=tetrahedral[vlut]")
        else:
            fc.append(f"[{ult}]split[a][b];[b]lut3d=file=lut.cube:interp=tetrahedral[l];[a][l]blend=all_mode=normal:all_opacity={1 - f:.3f}[vlut]")   # a opacidade é a da 1ª entrada, o original
        ult = "vlut"
    if esc != 1:
        fc.append(f"[{ult}]scale={int(W * esc)}:{int(H * esc)}:flags=bicubic[vesc]")
        ult = "vesc"
    fc.append(f"[{ult}]setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv[vtag]")   # sem herdar HLG
    ult = "vtag"
    cues += cues_extra
    dados["_desenhos"] = desenhos
    return extras, fc, ult, cues, {"legendas": n_leg, "pecas": n_pec, "zoom": z != "1", "camadas": n_cam, "clipes": n_clipe}


def codec(rascunho):
    """VideoToolbox (hardware do M4) se existir; senão libx264 rápido. Modo intermediário/básico: sempre libx264 (modo.py)."""
    from modo import codec_h264
    return codec_h264("3M" if rascunho else "14M", 30 if rascunho else 18)



# ------------------------------------------------------------------ auditoria geométrica do que o nativo desenhou
def _seg(t, a, b):
    return min(1.0, max(0.0, (t - a) / max(1e-9, b - a)))


def _suave_n(t, t0, dur):
    u = _seg(t, t0, t0 + dur)
    return u * u * (3 - 2 * u)


def zoom_num(camera, t):
    """O mesmo z(t) de expr_zoom, em número (para a auditoria)."""
    z, ant = 1.0, 1.0
    for b in camera.get("blocos", []):
        zb = float(b["zoom"])
        if abs(zb - ant) > 1e-3:
            z += (zb - ant) * _suave_n(t, b["de"], 0.04)
            ant = zb
    if not camera.get("blocos"):
        alterna = float(camera.get("alterna", 1.0))
        for k, e in enumerate(camera.get("emendas", [])):
            zb = alterna if (k + 1) % 2 else 1.0
            z += (zb - ant) * _suave_n(t, e, 0.01)
            ant = zb
    for a in camera.get("aproxima", []):
        tt = a.get("t")
        if not isinstance(tt, (int, float)):
            continue
        d = float(a.get("nivel", 1.2)) - 1.0
        if a.get("absoluto"):
            d = float(a.get("nivel", 1.2)) - ant
        z += d * (_suave_n(t, tt, 0.18) - _suave_n(t, tt + float(a.get("dura", 1.0)), float(a.get("volta", 0.35))))
    return z


def _na_tela(caixa, z, fx, fy):
    """Caixa do vídeo (1080x1920) vista com a câmera: zoom central na horizontal e na altura do rosto (como o crop do filtro)."""
    x0 = min(max(fx * (z - 1), 0), W * (z - 1))
    y0 = min(max(fy * (z - 1), 0), H * (z - 1))
    return [caixa[0] * z - x0, caixa[1] * z - y0, caixa[2] * z - x0, caixa[3] * z - y0]


def _toca(a, b):
    return a[0] < b[2] and a[2] > b[0] and a[1] < b[3] and a[3] > b[1]


def auditoria(proj, dados, passo=0.2):
    """Escreve <projeto>/auditoria.json no formato do auditar.mjs, medido sobre o que o nativo DESENHOU (a auditoria do
    navegador mede a página do hyperframes, que o nativo não usa). Zona segura, legenda sobre a cabeça e olhos/boca cobertos."""
    from comum import ZONA_SEGURA
    rostos = [r for r in dados.get("rostos", []) if r.get("caixa")]
    fora, leg_rosto, ob, t = [], [], [], 0.0
    dur = dados["dur"]
    clipes = [(c["de"], c["ate"]) for c in dados["cenas"] if c["tipo"] == "clipe"]
    while t < dur:
        if any(a <= t < b for a, b in clipes):        # o clipe de efeito troca a imagem (outra geometria): fica para o olho
            t += passo
            continue
        r = next((r for r in rostos if r["de"] - 1e-3 <= t < r["ate"]), rostos[0] if rostos else None)
        z = zoom_num(dados["camera"], t)
        vis = [d for d in dados.get("_desenhos", []) if d["ini"] <= t < d["fim"]]
        for d in vis:
            cx = d["caixa"]
            if cx[0] < ZONA_SEGURA[0] or cx[2] > ZONA_SEGURA[2] or cx[1] < ZONA_SEGURA[1] or cx[3] > ZONA_SEGURA[3]:
                fora.append({"t": round(t, 2), "itens": [{"texto": d["nome"].split(": ", 1)[-1][:40]}]})
                break
        if r:
            fx, fy = W / 2, r["caixa"][1] + r["caixa"][3] * 0.45      # o mesmo centro do crop do monta()
            if r.get("olhos_boca"):
                zb = _na_tela(r["olhos_boca"], z, fx, fy)
                cob = [d["nome"] for d in vis if _toca(d["caixa"], zb)]
                if cob:
                    ob.append({"t": round(t, 2), "pecas": cob})
            if r.get("zona"):
                zz = _na_tela([r["zona"][0], r.get("topo_cabeca", r["zona"][1]), r["zona"][2], r["zona"][3]], z, fx, fy)
                if any(d["legenda"] and _toca(d["caixa"], zz) for d in vis):
                    leg_rosto.append(round(t, 2))
        t += passo
    grava_json(Path(proj) / "auditoria.json", {"motor": "nativo", "dur": dur, "passo": passo, "fora_da_zona": fora,
                                               "legenda_sobre_o_rosto": leg_rosto, "olhos_boca_cobertos": ob, "contraste": [],
                                               "texto_parcial": []})
    return len(fora), len(ob), len(leg_rosto)


def _rosto_em(rostos, t):
    return next((r for r in rostos if r["de"] - 1e-3 <= t < r["ate"]), rostos[0] if rostos else None)


def busca_y(dados, ini, fim, x0, x1, alt, y_pref, outros=(), margem=34, evita_cabeca=True, ymin=None):
    """Escolhe o y (topo da caixa) mais perto de y_pref em que a caixa [x0,x1] x [y,y+alt] fica na zona segura, SEM cobrir olhos e
    boca (com o zoom e o foco reais do trecho) e, se der, sem cobrir a cabeça nem outra peça que apareça junto. `outros` = caixas
    [x0,y,x1,y1,ini,fim] já postas. Devolve (y, avisos)."""
    from comum import ZONA_SEGURA
    rostos = [r for r in dados.get("rostos", []) if r.get("caixa")]
    ts = [ini + (fim - ini) * k / 8 for k in range(9)]
    ymin, ymax = (ZONA_SEGURA[1] if ymin is None else ymin), ZONA_SEGURA[3] - alt
    cands = sorted({min(ymax, max(ymin, y_pref + d)) for d in range(-900, 901, 20)}, key=lambda y: abs(y - y_pref))
    caixas = []
    for t in ts:
        r = _rosto_em(rostos, t)
        if not r:
            continue
        z = zoom_num(dados["camera"], t)
        fx, fy = W / 2, r["caixa"][1] + r["caixa"][3] * 0.45
        ob = _na_tela(r["olhos_boca"], z, fx, fy) if r.get("olhos_boca") else None
        cab = _na_tela([r["zona"][0], r.get("topo_cabeca", r["zona"][1]), r["zona"][2], r["zona"][3]], z, fx, fy) if r.get("zona") else None
        caixas.append((ob, cab))

    def livre(y, com_cabeca):
        b = [x0, y, x1, y + alt]
        for ob, cab in caixas:
            if ob and _toca(b, [ob[0] - margem, ob[1] - margem, ob[2] + margem, ob[3] + margem]):
                return False
            if com_cabeca and cab and _toca(b, cab):
                return False
        for o in outros:
            if o[4] < fim and o[5] > ini and _toca(b, o[:4]):
                return False
        return True
    for com_cabeca in ((True, False) if evita_cabeca else (False,)):
        y = next((y for y in cands if livre(y, com_cabeca)), None)
        if y is not None:
            return y, []
    return y_pref, ["sem y livre de olhos e boca"]


def fatias_y(dados, ini, fim, x0, x1, alt, y_pref, prof=0, **kw):
    """[(ini, fim, y)]: um y para a janela toda se houver; senão parte nas trocas de zoom (ou no meio) e acha um y por pedaço."""
    y, av = busca_y(dados, ini, fim, x0, x1, alt, y_pref, **kw)
    if not av or prof >= 3 or fim - ini < 0.12:
        return [(ini, fim, y)]
    cortes = [b["de"] for b in dados["camera"].get("blocos", []) if ini + 0.05 < b["de"] < fim - 0.05]
    meio = cortes[0] if cortes else (ini + fim) / 2
    return fatias_y(dados, ini, meio, x0, x1, alt, y_pref, prof + 1, **kw) + fatias_y(dados, meio, fim, x0, x1, alt, y_pref, prof + 1, **kw)


def garante_recortes(proj, dados):
    """Cena `camada_atras` precisa do recorte da pessoa na janela dela: roda o recorte_janela.py (RVM no CoreML, só a
    janela, ~0,3 s por quadro) se o arquivo ainda não existe. Usa o Python do editor (com onnxruntime; recorte_env.py)."""
    for c in dados["cenas"]:
        if c["tipo"] != "camada_atras":
            continue
        alvo = Path(proj) / "recorte" / f"pessoa-{c['de']:.2f}-{c['ate']:.2f}.mov"
        if alvo.exists():
            continue
        from recorte_env import python_do_recorte as python_do_studio
        alvo.parent.mkdir(exist_ok=True)
        cmd = [python_do_studio(), str(Path(__file__).parent / "recorte_janela.py"), str(proj), "--de", f"{c['de']:.3f}",
               "--ate", f"{c['ate']:.3f}", "--saida", str(alvo), "--altura", str(int(c.get("altura", 1100)))]
        from modo import perfil
        if perfil()["rvm_ratio"]:                              # modo intermediário: recorte leve (CPU, resolução menor)
            cmd += ["--ratio", str(perfil()["rvm_ratio"])]
        print(f"· recorte da pessoa na janela {c['de']:.2f}–{c['ate']:.2f} s (CoreML)...", flush=True)
        r = subprocess.run(cmd, capture_output=True, text=True)
        print("\n".join(l for l in r.stdout.splitlines() if "recorte" in l or "provider" in l))
        if r.returncode != 0 or not alvo.exists():
            sys.exit("✖ recorte falhou:\n" + r.stderr[-800:])


def render(proj, dados, plano, rascunho=False):
    """Renderiza saida/rascunho.mp4 ou saida/video.mp4. Devolve o caminho."""
    t0 = time.time()
    proj = Path(proj)
    motor, fora = motor_do_plano(plano)
    if motor != "nativo":
        sys.exit("✖ o render nativo não faz: " + ", ".join(fora) + ". Use --motor hyperframes (peça de vitrine) "
                 "ou tire essas cenas do plano.")
    rd = proj / "render"
    saida = proj / "saida" / ("rascunho.mp4" if rascunho else "video.mp4")
    saida.parent.mkdir(exist_ok=True)
    esc = 0.5 if rascunho else 1
    extras, fc, ult, cues, resumo = monta(proj, dados, plano, rd, esc)
    t_img = time.time() - t0
    n_fora, n_ob, n_leg_r = auditoria(proj, dados)
    print(f"· auditoria geométrica: {n_fora} fora da zona, {n_ob} com olhos/boca cobertos, {n_leg_r} legenda sobre a cabeça")

    # som: o mesmo mixar do hyperframes, com os cues das peças (o navegador não roda aqui)
    audio = arquivo_do_corte(proj)
    t1 = time.time()
    if plano.get("som"):
        grava_json(proj / "saida" / "cues.json", {"cues": cues})
        from som import mixar
        audio = mixar(proj, dados, plano["som"])
    t_som = time.time() - t1

    n_in = extras.count("-i")                            # entradas extras (camada da legenda + peças)

    def comando(cod):
        return ["ffmpeg", "-v", "error", "-y", "-i", str(arquivo_do_corte(proj)), *extras, "-i", str(audio),
                "-filter_complex", ";".join(fc), "-map", f"[{ult}]", "-map", f"{n_in + 1}:a",
                "-t", f"{dados['dur']:.3f}", "-r", "30", *cod,
                "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.79:level=false:attack=1:release=50", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(saida)]
    t2 = time.time()
    cod = codec(rascunho)
    r = subprocess.run(comando(cod), cwd=rd / "nativo", capture_output=True, text=True)
    if r.returncode != 0 and "videotoolbox" in cod[1]:
        r = subprocess.run(comando(["-c:v", "libx264", "-preset", "veryfast", "-crf", "30" if rascunho else "18"]),
                           cwd=rd / "nativo", capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("✖ render nativo falhou:\n" + r.stderr[-1500:])
    t_enc = time.time() - t2
    print(f"· motor=nativo texto_s={t_img:.1f} som_s={t_som:.1f} encode_s={t_enc:.1f} total_s={time.time() - t0:.1f}")
    print(f"✓ render nativo ({'rascunho' if rascunho else 'final'}): {resumo['legendas']} legendas, {resumo['pecas']} peças, {resumo['camadas']} camada(s) atrás da pessoa, {resumo['clipes']} clipe(s), "
          f"zoom {'sim' if resumo['zoom'] else 'não'} → {saida}")
    return saida
