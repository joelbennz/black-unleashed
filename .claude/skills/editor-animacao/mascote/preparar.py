#!/usr/bin/env python3
"""Prepara a pasta de um vídeo do formato "animado com mascote".

Uso: python3 preparar.py <pasta-do-video> --mascote <pasta-das-poses> --audio <narração> --palavras <palavras.json>
(--palavras aceita o transcricao.json do transcritor do editor: estudio-video/scripts/transcrever.py)

Lê <pasta>/plano.json (cenas, títulos, objetos, cores e fontes), junta as palavras com o tempo de cada uma,
corta e nivela o áudio, copia o motor e grava plano.js. Depois: node motor/render.mjs <pasta> <saida.mp4>.
Confere antes de gravar: pose que não existe, objeto desconhecido, cena fora de ordem, título comprido demais.
"""
import argparse, json, pathlib, re, shutil, subprocess, sys
AQUI = pathlib.Path(__file__).resolve().parent
a = argparse.ArgumentParser(); a.add_argument("pasta"); a.add_argument("--mascote", required=True); a.add_argument("--audio", required=True); a.add_argument("--palavras", required=True)
a = a.parse_args(); P = pathlib.Path(a.pasta).resolve(); M = pathlib.Path(a.mascote).resolve()
plano = json.loads((P / "plano.json").read_text(encoding="utf-8")); dur = float(plano["dur"]); erros, avisos = [], []

# palavras: aceita {"palavras":[{w,ini,fim}]} ou {"words":[{word,start,end}]} ou a lista direta
bruto = json.loads(pathlib.Path(a.palavras).read_text(encoding="utf-8"))
bruto = bruto.get("palavras") or bruto.get("words") or bruto if isinstance(bruto, dict) else bruto
W = []
for w in bruto:
    x = {"w": w.get("w") or w.get("word") or w.get("palavra"), "ini": float(w.get("ini", w.get("start", 0))), "fim": float(w.get("fim", w.get("end", 0)))}
    if x["ini"] >= dur - 0.1: break
    partes = [p for p in re.split(r"(?<=[,.!?])(?=\S)", x["w"]) if p]          # "freelancer,prestador" vira duas
    passo = (x["fim"] - x["ini"]) / len(partes)
    for i, p in enumerate(partes): W.append({"w": p, "ini": round(x["ini"] + i * passo, 3), "fim": round(x["ini"] + (i + 1) * passo, 3)})
for de, para in (plano.get("trocas") or {}).items():
    for w in W:
        if re.sub(r"[.,!?]$", "", w["w"]).lower() == de.lower(): w["w"] = para + (w["w"][-1] if w["w"][-1] in ".,!?" else "")
plano["palavras"] = W

# conferência
tipos = set(re.findall(r"^  (\w+)\(t,T,o\)", (AQUI / "motor" / "objetos.js").read_text(encoding="utf-8"), flags=re.M))
ant = 0.0
for i, c in enumerate(plano["cenas"], 1):
    if abs(c["ini"] - ant) > 0.011: erros.append(f"cena {i}: começa em {c['ini']} mas a anterior acaba em {ant}")
    ant = c["fim"]
    if c["tema"] not in (plano.get("temas") or {"escuro": 1, "claro": 1, "vivo": 1, "papel": 1, "fogo": 1}): erros.append(f"cena {i}: tema '{c['tema']}' não existe")
    for p in c["poses"]:
        if not (M / (p["pose"] + ".png")).exists(): erros.append(f"cena {i}: falta a pose '{p['pose']}' em {M}")
    for o in c.get("objetos", []):
        if o["tipo"] not in tipos: erros.append(f"cena {i}: objeto '{o['tipo']}' não existe (há: {', '.join(sorted(tipos))})")
        if not (c["ini"] - 0.01 <= o["t"] <= c["fim"]): avisos.append(f"cena {i}: objeto '{o['tipo']}' entra em {o['t']}, fora da cena")
    for l in c.get("titulo", []):
        if len(l["texto"]) * l["tam"] * 0.56 > 900: avisos.append(f"cena {i}: título \"{l['texto']}\" pode passar da largura (diminua o tam ou quebre em duas linhas)")
    if c["fim"] - c["ini"] > 9: avisos.append(f"cena {i}: {c['fim']-c['ini']:.1f} s na mesma cor; o formato pede troca a cada 4 a 6 s")
if abs(ant - dur) > 0.011: erros.append(f"a última cena acaba em {ant}, mas dur = {dur}")
for m in avisos: print("aviso:", m)
if erros: sys.exit("✗ plano com erro:\n  " + "\n  ".join(erros))

# motor, fontes, mascote, áudio
shutil.copytree(AQUI / "motor", P / "motor", dirs_exist_ok=True)
# fontes: o arquivo que o plano der em "arquivos_de_fonte" (a fonte da Identidade do negócio); para a família sem arquivo,
# a que vem na skill do editor (estudio-video/fontes/<família>/). O motor usa o nome do título, o do corpo, e nos objetos sempre "Manrope" e "JBMono".
FONTES_DA_SKILL = AQUI.parent.parent / "estudio-video" / "fontes"
APELIDOS = {"bricolage": "bricolage-grotesque", "jbmono": "jetbrains-mono", "jetbrainsmono": "jetbrains-mono", "playfair": "playfair-display",
            "barlow": "barlow-condensed", "instrument": "instrument-serif"}


def fonte_da_skill(fam):
    chave = re.sub(r"[^a-z0-9]+", "-", fam.lower()).strip("-")
    pasta = FONTES_DA_SKILL / APELIDOS.get(chave.replace("-", ""), chave)
    ttfs = sorted(p for p in pasta.glob("*.ttf") if "Italic" not in p.stem) if pasta.is_dir() else []
    return next((p for p in ttfs if "[" in p.name), ttfs[0] if ttfs else None)      # a variável primeiro (cobre todos os pesos)


fam_titulo = (plano.get("fontes") or {}).get("titulo") or "Bricolage"
fam_corpo = (plano.get("fontes") or {}).get("corpo") or "Manrope"
dados_fonte = {k: v for k, v in (plano.get("arquivos_de_fonte") or {}).items() if v and "<" not in str(v)}
css = ""
for n, fam in enumerate(dict.fromkeys([fam_titulo, fam_corpo, "Manrope", "JBMono"])):   # os objetos (objetos.js) usam sempre Manrope e JBMono
    arq = pathlib.Path(dados_fonte[fam]).expanduser() if fam in dados_fonte else fonte_da_skill(fam)
    if not arq or not pathlib.Path(arq).is_file():
        avisos_fonte = f"aviso: não achei a fonte \"{fam}\" (nem em arquivos_de_fonte do plano, nem em {FONTES_DA_SKILL}); o vídeo sai com a fonte do sistema nesse papel"
        print(avisos_fonte); continue
    (P / "fontes").mkdir(exist_ok=True); alvo = P / "fontes" / f"fonte-{n}{pathlib.Path(arq).suffix.lower()}"; shutil.copy2(arq, alvo)
    css += f'@font-face{{font-family:"{fam}";src:url("fontes/{alvo.name}");font-weight:100 900}}\n'
(P / "cena.html").write_text((AQUI / "motor" / "cena.html").read_text(encoding="utf-8").replace("/*FONTES*/", css), encoding="utf-8")
(P / "mascote").mkdir(exist_ok=True)
for nome in {p["pose"] for c in plano["cenas"] for p in c["poses"]}: shutil.copy2(M / (nome + ".png"), P / "mascote" / (nome + ".png"))
(P / "plano.js").write_text("const PLANO = " + json.dumps(plano, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.audio, "-vn", "-ac", "1", "-ar", "48000", "-t", str(dur),
                "-af", f"afade=t=out:st={dur-0.25}:d=0.25,loudnorm=I=-14:TP=-1.5", str(P / "narracao.wav")], check=True)
print(f"✓ pronto: {len(W)} palavras, {len(plano['cenas'])} cenas, {dur} s · agora: node motor/render.mjs {P} <saida.mp4>")
