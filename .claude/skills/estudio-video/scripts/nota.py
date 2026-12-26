"""Portão final: a entrega só sai com PASSOU. Qualquer reprovação barra, por mais alta que seja a nota.

Uso: python nota.py <projeto> [--video saida/video.mp4]
Grava <projeto>/nota.json ("passou", "reprovacoes", a nota e os itens). Sai com código 1 se reprovar.

Reprova (cada um sozinho barra a entrega):
  · corte reprovado pelo juiz (inclui negação engolida);
  · silêncio de 0,25 s ou mais entre falas (o fim parado depois da última palavra não conta);
  · volume fora de -14 ± 1 LUFS ou pico real acima de -1 dBTP;
  · imagem e som de tamanhos diferentes (mais de 1 quadro);
  · preto de 0,08 s ou mais (pixel até 0,06; a abertura é perdoada);
  · texto fora da zona segura (x 140–940, y 230–1530, e portanto a mais de 24 px da borda);
  · peça ou legenda cobrindo OLHOS ou BOCA, a não ser numa cena com "sobre_o_rosto": true (efeito declarado);
  · texto parcial fora da animação; no corte de vídeo longo, duração fora de 15–90 s ou fala depois de 0,6 s;
  · qualquer item que não pôde ser checado.

A nota de 0 a 100 continua, só como informação (onde melhorar). Critérios (pontos):
  corte    20  juiz do corte aprovou (conferencia_corte.json)
  silencio 10  nenhum silêncio de 0,25 s ou mais entre falas no arquivo final
  volume   10  -14 LUFS (±1) e pico real até -1 dBTP
  duracao  10  imagem e som do mesmo tamanho, em quadro inteiro
  preto    10  nenhum quadro preto
  zona     15  todo texto dentro da zona segura (auditoria medida na página)
  legenda  10  até 3 palavras e 14 caracteres por grupo (os do estilo-padrao.json); legenda nunca sobre o rosto
  ritmo    10  algum movimento (cena, aproximação ou troca de zoom) a cada 4 s no máximo
  rosto     5  nunca mais de 10 s sem o rosto
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import hdr  # noqa: E402
from comum import AMBIENTE, JANELA, SKILL, energia_db, grava_json, le_json, le_onda, roda  # noqa: E402


def mede_volume(video):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    txt = r.stderr[r.stderr.rfind("Summary:"):]
    lufs = float(re.search(r"I:\s+(-?[\d.]+) LUFS", txt).group(1))
    pico = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", txt).group(1))
    return lufs, pico


def _quadro_cinza(video, t, w=216, h=384):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0.0, t):.3f}", "-i", str(video), "-frames:v", "1", "-vf",
                        f"scale={w}:{h},format=gray", "-f", "rawvideo", "-"], capture_output=True)
    if len(r.stdout) < w * h:
        return None
    return np.frombuffer(r.stdout[: w * h], np.uint8).reshape(h, w).astype(np.float32)


def pecas_no_quadro(video, plano):
    """Cada cena com texto/peça do plano tem que mudar a imagem na região dela: compara o quadro 0,6 s depois da entrada com o
    quadro 0,15 s antes (a câmera quase não anda nesse intervalo). Devolve (as que faltam, quantas viu)."""
    from montar import blocos_da_cena
    faltam, vistas = [], 0
    dur = plano.get("dur", 0)
    for k, c in enumerate(plano.get("cenas", [])):
        if c.get("ate") is None or c["tipo"] in ("fundo", "quadro", "efeito"):
            continue
        caixas = blocos_da_cena(c)
        if not caixas:
            continue
        t1 = min(c["de"] + min(0.7, (c["ate"] - c["de"]) * 0.6), max(c["de"], dur - 0.1))
        t0 = c["de"] - 0.2
        if t0 < 0:
            continue
        a, b = _quadro_cinza(video, t0), _quadro_cinza(video, t1)
        if a is None or b is None:
            continue
        melhor = 0.0
        for _, x0, x1, alt, y, _aj in caixas:
            yy = c.get("y", y)
            ys, ye = int(max(0, yy) / 5), int(min(1920, yy + alt) / 5)
            xs, xe = int(x0 / 5), int(x1 / 5)
            if ye - ys < 2 or xe - xs < 2:
                continue
            melhor = max(melhor, float(np.abs(b[ys:ye, xs:xe] - a[ys:ye, xs:xe]).mean()))
        if melhor < 5.0:
            faltam.append(f"cena {k + 1} ({c['tipo']} em {c['de']:.1f} s: mudança {melhor:.1f} < 5)")
        else:
            vistas += 1
    return faltam, vistas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("projeto")
    ap.add_argument("--video", default="saida/video.mp4")
    ap.add_argument("--piso", type=int, default=85, help="só informativo (a nota não decide mais a entrega)")
    a = ap.parse_args()
    proj = Path(a.projeto).resolve()
    video = proj / a.video
    plano = le_json(proj / "plano_resolvido.json")
    itens, notas = {}, {}
    # vídeo feito pela direção (direcao.py grava saida/direcao.json com a assinatura do vídeo que ela montou): os punch-ins e
    # as peças são os dela; as cenas do plano.json (plano_padrao.py) não são desenhadas nesse caminho
    da_direcao = {}
    try:
        _dj = proj / "saida" / "direcao.json"
        if _dj.exists() and video.resolve() == (proj / "saida" / "video.mp4").resolve():
            from protocolo import assinatura_video
            _d = le_json(_dj)
            da_direcao = _d if _d.get("video") and _d.get("video") == assinatura_video(proj) else {}
    except Exception:
        da_direcao = {}

    def item(nome, pontos, ok_frac, detalhe):
        notas[nome] = round(pontos * max(0.0, min(1.0, ok_frac)), 1)
        itens[nome] = {"pontos": notas[nome], "de": pontos, "detalhe": detalhe}

    # corte
    cc = le_json(proj / "conferencia_corte.json") if (proj / "conferencia_corte.json").exists() else None
    item("corte", 20, 1.0 if cc and cc["passou"] else 0.0, "juiz aprovou" if cc and cc["passou"] else
         ("não checado" if not cc else "; ".join(cc["problemas"])))

    if not video.exists():
        sys.exit(f"✖ não achei {video}")

    # silêncio no arquivo final (até o fim da fala; o logo final fica fora)
    voz = proj / "saida" / "voz.wav"          # com trilha, o silêncio é medido só na voz
    db = energia_db(le_onda(voz if voz.exists() and voz.stat().st_mtime >= video.stat().st_mtime - 600 else video))
    fala = float(np.percentile(db, 90))
    animado = plano.get("formato") == "animado"
    pal = plano["legenda"].get("palavras") or [p for g in plano["legenda"]["grupos"] for p in g["palavras"]]
    fim_fala = pal[-1]["fim"]
    intenc = le_json(proj / "corte.json").get("pausas_intencionais", []) if (proj / "corte.json").exists() else []
    intenc = [(a0, a1) for a0, a1 in intenc if a0 is not None and a1 is not None]   # pausa marcada como intencional não conta
    quieto = db[: int(fim_fala / JANELA)] < fala - 26
    longos, ini = [], None
    for i, q in enumerate(quieto):
        if q and ini is None:
            ini = i
        elif not q and ini is not None:
            if ini > 5 and (i - ini) * JANELA >= 0.25 and not any(a0 - 0.35 <= ini * JANELA <= a1 + 0.05 for a0, a1 in intenc):
                longos.append(round(ini * JANELA, 2))
            ini = None
    item("silencio", 10, 1.0 - 0.34 * len(longos), f"{len(longos)} silêncio(s) longos" + (f" em {longos[:6]}" if longos else ""))

    # volume
    lufs, pico = mede_volume(video)
    ok = (abs(lufs + 14) <= 1) + (pico <= -1.0)
    item("volume", 10, ok / 2, f"{lufs} LUFS, pico {pico} dBFS")

    # duração
    r = roda(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "json", str(video)])
    d = {s["codec_type"]: float(s["duration"]) for s in json.loads(r.stdout)["streams"]}
    dif = abs(d.get("video", 0) - d.get("audio", 0))
    rq = roda(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", str(video)])
    quadros = int(rq.stdout.strip().split(",")[0] or 0)          # conta quadros: a duração do contêiner vem arredondada
    inteiro = quadros > 0 and abs(quadros / 30 - d.get("audio", 0)) <= 1 / 30
    item("duracao", 10, (dif <= 1 / 30) * 0.7 + inteiro * 0.3, f"imagem {d['video']:.3f} s, som {d.get('audio', 0):.3f} s")
    duracao_ok = dif <= 1 / 30 and inteiro

    # quadro preto
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-vf", "scale=108:192:flags=fast_bilinear,blackdetect=d=0.08:pix_th=0.06", "-an", "-f", "null", "-"],
                       capture_output=True, text=True)
    pretos = [x for x in re.findall(r"black_start:([\d.]+)", r.stderr) if float(x) > 0.05]   # abertura perdoada
    item("preto", 10, 0.0 if pretos else 1.0, f"{len(pretos)} trecho(s) preto(s)" + (f" em {pretos[:5]}" if pretos else ""))

    # zona segura e legenda sobre o rosto (auditoria na página)
    aud = proj / "auditoria.json"
    nat = aud.exists() and le_json(aud).get("motor") == "nativo" and aud.stat().st_mtime >= video.stat().st_mtime - 600
    if nat:        # render nativo: a auditoria já foi feita sobre o que ele desenhou (a do navegador mediria a página do hyperframes)
        r = subprocess.CompletedProcess([], 0, "", "")
    else:
        r = subprocess.run(["node", str(SKILL / "motor" / "auditar.mjs"), str(proj / "render" / "video.html"), str(aud)],
                           cwd=AMBIENTE, capture_output=True, text=True)
    if r.returncode != 0 or not aud.exists():
        item("zona", 15, 0.0, "não checado: " + r.stderr[-300:])
        au = {"legenda_sobre_o_rosto": [None]}
    else:
        au = le_json(aud)
        n = len(au["fora_da_zona"])
        ex = au["fora_da_zona"][0]["itens"][0]["texto"] if n else ""
        item("zona", 15, 1.0 - 0.1 * n, f"{n} instante(s) com texto fora" + (f" (ex.: '{ex}' em {au['fora_da_zona'][0]['t']} s)" if n else ""))

    # legenda (no formato animado: o texto de cada tela faz o papel dela, com 1 a 3 palavras)
    if animado:
        import re as _re
        longos = [c["titulo"] for c in plano["cenas"] if c["tipo"] == "quadro" and len(_re.sub(r"[\[\]]", "", c.get("titulo", "")).split()) > 3]
        item("legenda", 10, 1.0 - 0.2 * len(longos), f"sem legenda; {len(longos)} tela(s) com mais de 3 palavras" + (f": {longos[:3]}" if longos else ""))
    gr = [] if animado else plano["legenda"]["grupos"]
    lim = le_json(SKILL / "cenas" / "estilo-padrao.json")["legenda"]         # o mesmo limite que o montar usa
    ruins = [g for g in gr if len(g["palavras"]) > lim["max_palavras"] or
             (len(g["palavras"]) > 1 and len(" ".join(p["w"] for p in g["palavras"])) > lim["max_caracteres"])]
    sobre = au.get("legenda_sobre_o_rosto", [])
    if not animado:
      item("legenda", 10, 1.0 - 0.1 * len(ruins) - 0.1 * len(sobre),
         f"{len(gr)} grupos, {len(ruins)} fora da regra, {len(sobre)} instante(s) sobre o rosto")

    # ritmo: eventos visuais (animado: troca de tela a cada 2,6 s no máximo)
    dentro = {v for c in plano["cenas"] for v in c.get("t", {}).values()} if animado else set()   # algo novo dentro da tela
    ev = sorted({0.0} | dentro | {c["de"] for c in plano["cenas"]} | {c["ate"] for c in plano["cenas"]} |
                {a["t"] for a in (da_direcao["camera"] if da_direcao else plano["camera"]["aproxima"]) if isinstance(a.get("t"), (int, float))}
                | set(plano["camera"]["emendas"]) | {plano["dur"]})
    maior = max(b - a for a, b in zip(ev, ev[1:]))
    # quadros parados no arquivo final (mudança média de imagem quase zero, medida a 10 quadros por segundo)
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vf", "fps=10,scale=108:192,format=gray", "-f", "rawvideo", "-"],
                       capture_output=True)
    g = np.frombuffer(r.stdout, np.uint8).reshape(-1, 192, 108).astype(np.float32)
    dif = np.abs(np.diff(g, axis=0)).mean(axis=(1, 2))
    corrida = maior_parado = 0
    for x in dif < 0.35:
        corrida = corrida + 1 if x else 0
        maior_parado = max(maior_parado, corrida)
    maior_parado /= 10
    pct_parado = 100 * float((dif < 0.35).mean())
    if animado:
        # regra do formato animado: nunca mais de 0,7 s sem algo novo (cada entrada registra um cue)
        cues_arq = proj / "saida" / "cues.json"
        cs = sorted(c["t"] for c in le_json(cues_arq)["cues"]) if cues_arq.exists() else []
        vaos = [b - a for a, b in zip([0.0] + cs, cs + [plano["dur"]])] if cs else [plano["dur"]]
        vao = max(vaos)
        ok = (1.0 if vao <= 0.75 else max(0.0, 1 - (vao - 0.75) / 0.75)) * 0.7 + (1.0 if maior_parado <= 0.7 else 0.0) * 0.3
        item("ritmo", 10, ok if cs else 0.0, (f"{len(cs)} entradas ({len(cs) / plano['dur']:.1f}/s), maior vão sem nada novo {vao:.2f} s (limite 0,7 s); "
                                          f"quadros parados {pct_parado:.0f}%, maior trecho parado {maior_parado:.1f} s") if cs else "não checado: sem cues.json")
    else:
        lim = 4                                     # algo muda a cada 2–4 s (Onda 6 · T20)
        item("ritmo", 10, 1.0 if maior <= lim else max(0.0, 1 - (maior - lim) / lim),
             f"maior trecho sem troca: {maior:.1f} s (limite {lim} s); quadros parados {pct_parado:.0f}%")

    # rosto
    cheias = sorted((c["de"], c["ate"]) for c in plano["cenas"] if c["modo"] == "cheia")
    mx = max((b - a for a, b in cheias), default=0)
    if animado:
        item("rosto", 5, 1.0, "não se aplica (formato animado)")
    else:
        item("rosto", 5, 1.0 if mx <= 10 else 0.0, f"maior trecho sem rosto: {mx:.1f} s")

    # rubrica de direção (reescrita da rubrica do kit Motion Studio, MIT): segunda nota, informativa, não bloqueia
    import re as _re2
    dir_itens = {}
    ct = au.get("contraste", [])
    baixos = [c for c in ct if c["razao"] < c["minimo"]]
    dir_itens["contraste"] = (40 * (1 - len(baixos) / max(1, len(ct))), f"{len(ct)} textos medidos, {len(baixos)} abaixo do mínimo" +
                              (f" (ex.: '{baixos[0]['texto']}' {baixos[0]['razao']}:1)" if baixos else ""))
    curtos, n_tit = [], 0
    for c in plano["cenas"]:
        txt = c.get("titulo") or c.get("texto") or c.get("virada")
        if not txt:
            continue
        n = len(_re2.sub(r"[\[\]]", "", txt).split())
        ini = c["t"].get("titulo", c["t"].get("entra", c["t"].get("virada", c["de"])))
        precisa = max(1.0, 0.3 + 0.25 * n)
        n_tit += 1
        if c["ate"] - ini < precisa - 0.05:
            _t = _re2.sub(r'[\[\]]', '', txt)[:20]   # fora do f-string: o Python 3.9 do Mac não aceita barra dentro dele
            curtos.append(f"{_t} ({c['ate'] - ini:.1f} de {precisa:.1f} s)")
    dir_itens["leitura"] = (40 * (1 - len(curtos) / max(1, n_tit)), f"{n_tit} títulos, {len(curtos)} com pouco tempo de leitura" + (f": {curtos[:3]}" if curtos else ""))
    dir_itens["crossfade"] = (20, "nenhum: tela cheia entra por íris; formato animado usa corte seco")
    direcao = round(sum(v[0] for v in dir_itens.values()))

    # travas: não somam pontos, mas reprovam
    travas = {}
    if not animado:     # peça ou legenda sobre olhos ou boca (efeito declarado "sobre_o_rosto" fica de fora)
        ob = au.get("olhos_boca_cobertos")
        tem_rosto = any(r.get("olhos_boca") for r in plano.get("rostos", []))
        if ob is None or not tem_rosto:
            travas["olhos_boca"] = {"ok": False, "detalhe": "não checado (" + ("rode o rosto.py de novo: rosto.json sem olhos e boca por trecho"
                                                                               if not tem_rosto else "auditoria sem a medida") + ")"}
        else:
            quem = sorted({p.split(":")[0] for x in ob for p in x["pecas"]})
            travas["olhos_boca"] = {"ok": not ob, "detalhe": "olhos e boca livres" if not ob else
                                    f"{len(ob)} instante(s) ({len(ob) * au.get('passo', 0.2):.1f} s) com olhos ou boca cobertos por: {', '.join(quem)}"
                                    f" (de {ob[0]['t']} a {ob[-1]['t']} s; ex.: {ob[0]['pecas'][0]}). Use janela, peça menor, "
                                    f"mude o y, ou declare \"sobre_o_rosto\": true se for efeito no rosto"}
    if not animado:     # pedaço de título aparecendo fora da animação (antes de entrar ou depois de sair)
        tp = au.get("texto_parcial")
        if tp is None:
            travas["texto_parcial"] = {"ok": False, "detalhe": "não checado (auditoria sem a medida)"}
        else:
            tr = sorted({(x["de"], x["ate"]) for x in tp})
            travas["texto_parcial"] = {"ok": not tp, "detalhe": "nenhum texto parcial fora da animação" if not tp else
                                       f"{len(tp)} texto(s) parcial(is) por mais de 0,4 s em " + ", ".join(f"{a}–{b} s" for a, b in tr[:6])
                                       + f" (ex.: '{tp[0]['texto']}' com {tp[0]['frac']:.0%})"}

    # cor: nada de HDR nem de cores fora do padrão no export (iPhone grava HLG/BT.2020; sem conversão o vídeo sai lavado)
    mot = hdr.eh_hdr_ou_fora_do_padrao(video)
    travas["cor_sdr_bt709"] = {"ok": not mot, "detalhe": "SDR BT.709" if not mot else
                               "export não está em SDR BT.709: " + "; ".join(mot) + " (converta na ingestão: scripts/hdr.py)"}
    # densidade (padrão de criativo): algo novo a cada <= 3 s, 6+ tipos de peça e texto atrás da pessoa em pelo menos 1 momento
    ev_arq = proj / "saida" / "eventos.json"
    if ev_arq.exists():
        evs = le_json(ev_arq)
        ons = sorted({0.0, *[e["de"] for e in evs["eventos"]], *[a["t"] for a in (da_direcao["camera"] if da_direcao else plano.get("camera", {}).get("aproxima", [])) if isinstance(a.get("t"), (int, float))],
                      float(evs.get("dur", plano["dur"]))})
        vao = max(b - a for a, b in zip(ons, ons[1:]))
        tipos = sorted({e["tipo"] for e in evs["eventos"] if e["tipo"] not in ("mira",)})
        atras = any(e["tipo"] == "texto_atras_da_pessoa" for e in evs["eventos"])
        sem_recorte = evs.get("modo") == "basico" or not __import__("recorte_env").tem_recorte()      # modo básico (PC fraco, modo.py): sem recorte, o texto atrás não é exigido
        try:   # régua do DNA do projeto (cenas/preset-densidade-<dna>.json; sem DNA, preset-densidade.json): a mesma do plano
            from protocolo import regua_densidade
            _rg = regua_densidade(proj)
        except Exception:
            _rg = {"vao_max": 3.2, "tipos_min": 6, "atras_min": 1, "dna": None}
        vao_max, tipos_min, sem_atras_na_regua = _rg["vao_max"], _rg["tipos_min"], _rg["atras_min"] < 1
        ok = vao <= vao_max and len(tipos) >= tipos_min and (atras or sem_recorte or sem_atras_na_regua)
        travas["densidade"] = {"ok": ok, "detalhe": (f"régua do DNA {_rg['dna']} · " if _rg.get("dna") else "")
                               + f"maior vão sem nada novo {vao:.1f} s (limite {vao_max:g}) · {len(tipos)} tipos de peça (mínimo {tipos_min})"
                               + (" · texto atrás da pessoa ✓" if atras else " · texto atrás não exigido nesta régua" if sem_atras_na_regua
                                  else " · modo básico: sem texto atrás (sem recorte)" if sem_recorte else " · FALTA texto atrás da pessoa")}
    elif plano.get("formato_lote"):
        travas["densidade"] = {"ok": False, "detalhe": "sem direção de arte (saida/eventos.json): criativo exige o padrão de densidade (direcao.py / direcao_auto.py)"}
    # peças no quadro: cada peça do plano tem que aparecer na tela (um render velho ou uma camada perdida some sem aviso)
    if not animado and da_direcao:
        travas["pecas_no_quadro"] = {"ok": True, "detalhe": f"vídeo da direção ({da_direcao.get('direcao', '?')}): {da_direcao.get('pecas', 0)} peça(s), "
                                     "conferidas pela auditoria da direção; as cenas do plano.json não são desenhadas neste caminho"}
    elif not animado:
        faltam, vistas = pecas_no_quadro(video, plano)
        travas["pecas_no_quadro"] = {"ok": not faltam, "detalhe": f"{vistas} peça(s) do plano vistas no quadro" if not faltam else
                                     "peça(s) do plano que NÃO aparecem no quadro: " + "; ".join(faltam[:6]) +
                                     " (render velho ou camada perdida: renderize de novo com o montar.py; se o vídeo veio de uma direção, "
                                     "rode a direção de novo e, se o vídeo leva selo, o selo.py depois dela: a direção grava saida/direcao.json e o portão passa a conferir as peças dela)"}
    if (proj / "corte_origem.json").exists():    # corte de vídeo longo (Formato 3): duração de Reels e fala logo no começo
        dv = d.get("video", 0)
        travas["duracao"] = {"ok": 15 <= dv <= 90, "detalhe": f"{dv:.1f} s (de 15 a 90 s)"}
        travas["comeco"] = {"ok": pal[0]["ini"] <= 0.6, "detalhe": f"primeira palavra em {pal[0]['ini']:.2f} s (até 0,6 s)"}

    total = round(sum(notas.values()))
    # portão: cada item abaixo reprova sozinho
    reprova = []
    if not (cc and cc["passou"]):
        reprova.append("corte: " + itens["corte"]["detalhe"])
    if longos:
        reprova.append("silêncio: " + itens["silencio"]["detalhe"])
    if abs(lufs + 14) > 1 or pico > -1.0:
        reprova.append(f"volume: {lufs} LUFS (alvo -14 ± 1), pico {pico} dBTP (máximo -1)")
    if not duracao_ok:
        reprova.append("duração: " + itens["duracao"]["detalhe"])
    if pretos:
        reprova.append("preto: " + itens["preto"]["detalhe"])
    if "não checado" in itens["zona"]["detalhe"] or au.get("fora_da_zona"):
        reprova.append("zona: " + itens["zona"]["detalhe"])
    reprova += [f"{k}: {v['detalhe']}" for k, v in travas.items() if not v["ok"]]
    reprova += [f"{k}: {v['detalhe']}" for k, v in itens.items()
                if "não checado" in str(v["detalhe"]) and not any(r.startswith(k + ":") for r in reprova)]
    passou = not reprova
    grava_json(proj / "nota.json", {"nota": total, "piso": a.piso, "passou": passou, "reprovacoes": reprova,
                                     "itens": itens, "video": str(video), "travas": travas,
                                     "direcao": {"nota": direcao, "itens": {k: {"pontos": round(v[0], 1), "detalhe": v[1]} for k, v in dir_itens.items()}}})
    print(f"{'✓ PASSOU' if passou else f'✖ REPROVOU ({len(reprova)})'} · NOTA {total}/100 (informativa)")
    for r in reprova:
        print(f"  ✖ {r}")
    for k, v in itens.items():
        marca = "✓" if v["pontos"] == v["de"] else "·"
        print(f"  {marca} {k:<9} {v['pontos']:>4}/{v['de']:<3} {v['detalhe']}")
    for k, v in travas.items():
        print(f"  {'✓' if v['ok'] else '✖'} {k:<13} (trava) {v['detalhe']}")
    print(f"  DIREÇÃO {direcao}/100 (rubrica do kit Motion Studio; informativa, não bloqueia o export)")
    for k, v in dir_itens.items():
        print(f"    · {k:<9} {v[0]:>4.0f}  {v[1]}")
    sys.exit(0 if passou else 1)


if __name__ == "__main__":
    main()
