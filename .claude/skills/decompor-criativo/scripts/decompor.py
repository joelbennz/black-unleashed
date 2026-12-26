"""Decompõe um criativo de vídeo em evidência para o agente ler.

Uso: python3 decompor.py <video> --player <slug> --criativo <slug> [--link URL] [--ticket SQU-N]
                         [--transcricao <json>] [--every <s>] [--idioma pt] [--dica "marca, termo"] [--corrige "Cloud=Claude"] [--motor auto|hypit|nativo]
                         [--saida <pasta do ANALISE/TIMELINE>]

O que faz, sem render e sem custo:
  1. Fala com tempo por palavra: usa o transcrever.py do estudio-video (Groq grátis, senão Whisper local), ou o
     --transcricao que já existe (formato do estudio-video {"palavras": [{w, ini, fim}]} ou hypit.transcript@1).
  2. Motor hypit (padrão quando achar): `hypit media probe`, `boundaries` e `tiles` com a palavra falada embaixo de
     cada quadro. Só as ferramentas `media`: nada de projeto, WhisperX, provedor ou rede.
     Motor nativo (sem editor extra, ou --motor nativo): ffprobe + troca de cena do ffmpeg + grade do ffmpeg, sem a palavra
     no quadro (ela fica na TIMELINE).
  3. Grava a evidência (grades, json) em <gemea_dir>/coletas/decomposicao/<player>/<criativo>/ (a pasta da linha gemea_dir) e, no cofre,
     04-Mercado/Concorrentes/<player>/Bruto/decomposicao/<criativo>/ANALISE.md e TIMELINE.md com as métricas e as trocas
     já medidas. O que é leitura (sistemas, por que prende) fica marcado para o agente preencher olhando as grades.

Onde está o editor extra: HYPIT_BIN (caminho do bin/hypit.mjs ou do executável) → ~/hypit-teste/hypit (ambiente de teste)
→ `hypit` no PATH. Nunca instala nada. Nunca grava por cima: se a pasta do criativo já existe, para.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
COFRE = AQUI.parents[3]
ESTUDIO = COFRE / ".claude" / "skills" / "estudio-video" / "scripts"
VERSAO_FIXA = "0.3.1"          # tag v0.3.1, commit 8efbac03ed10929b0f4a3c79fe2b3f77b6479daf
AGRUPA = 0.5                   # candidatos de troca a menos disto viram uma troca só (s)
LIMIAR = 0.04                  # troca mínima de pixel: 0,1 (padrão do editor extra) perdeu 5 trocas de cena no editiapro-var3
LONGE = 0.5                    # troca a mais disto de qualquer palavra: "(sem fala)"
PARADO = 4.0                   # trecho sem troca acima disto: o mesmo limite do ritmo na nota.py
PAUSA_FRASE = 0.45             # silêncio entre palavras que fecha uma frase (s)


def acha_hypit():
    """Comando para chamar o editor extra, ou None. Avisa se a versão não é a fixada."""
    candidatos = []
    if os.environ.get("HYPIT_BIN"):
        candidatos.append(Path(os.environ["HYPIT_BIN"]).expanduser())
    candidatos.append(Path.home() / "hypit-teste" / "hypit" / "bin" / "hypit.mjs")
    for c in candidatos:
        if c.exists():
            cmd = ["node", str(c)] if c.suffix in (".mjs", ".js") else [str(c)]
            pacote = c.parent.parent / "package.json"
            if pacote.exists():
                v = json.loads(pacote.read_text()).get("version")
                if v != VERSAO_FIXA:
                    print(f"⚠ editor extra {v} (a versão testada é {VERSAO_FIXA}); sigo, mas confira a saída.")
            return cmd
    no_path = shutil.which("hypit")
    return [no_path] if no_path else None


def roda(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        raise RuntimeError(f"{' '.join(map(str, cmd[:4]))}…: {(r.stderr or r.stdout).strip()[:400]}")
    return r.stdout


def pasta_midia():
    try:
        return Path(roda([sys.executable, str(ESTUDIO / "caminhos.py"), "midia"]).strip()).expanduser()
    except Exception:
        return COFRE / "05-Midia"


def pasta_coletas():
    """Onde ficam as coletas pesadas: <gemea_dir>/coletas (a linha gemea_dir do config); sem ela, <mídia>/_Sistema/coletas."""
    try:
        g = roda([sys.executable, str(ESTUDIO / "caminhos.py"), "gemea"]).strip()
    except Exception:
        g = ""
    return (Path(g).expanduser() if g else pasta_midia() / "_Sistema") / "coletas"


def duracao(video):
    return float(roda(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)]).strip())


# ---------- fala ----------

def le_palavras(caminho):
    d = json.loads(Path(caminho).read_text(encoding="utf-8"))
    if d.get("format") == "hypit.transcript@1":
        return [{"w": w["text"], "ini": w.get("start_seconds"), "fim": w.get("end_seconds")}
                for p in d["passages"] for w in p["words"] if w.get("start_seconds") is not None]
    return d["palavras"]


def transcreve(video, idioma, dica, evid):
    sys.path.insert(0, str(ESTUDIO))
    from transcrever import transcreve as tr   # Groq grátis → Whisper local (sem a trava de 9:16 do estudio-video)
    d = tr(video, idioma, dica or "")
    (evid / "transcricao.json").write_text(json.dumps({**d, "idioma": idioma}, ensure_ascii=False, indent=1), encoding="utf-8")
    return d["palavras"]


def para_hypit(palavras, video, idioma, dur):
    return {"format": "hypit.transcript@1", "source": str(video), "language": idioma, "audio_seconds": round(dur, 3),
            "passages": [{"text": " ".join(p["w"] for p in palavras),
                          "words": [{"text": p["w"], "start_seconds": p["ini"], "end_seconds": p["fim"]} for p in palavras]}]}


def frases(palavras):
    out, atual = [], []
    for i, p in enumerate(palavras):
        atual.append(p)
        prox = palavras[i + 1] if i + 1 < len(palavras) else None
        if prox is None or prox["ini"] - p["fim"] > PAUSA_FRASE or re.search(r"[.!?]$", p["w"]):
            out.append((atual[0]["ini"], atual[-1]["fim"], " ".join(x["w"] for x in atual)))
            atual = []
    return out


def palavra_em(palavras, t):
    if not palavras:
        return "", ""
    i = min(range(len(palavras)), key=lambda k: 0 if palavras[k]["ini"] <= t < palavras[k]["fim"]
            else min(abs(palavras[k]["ini"] - t), abs(palavras[k]["fim"] - t)))
    p = palavras[i]
    if not (p["ini"] <= t < p["fim"]) and min(abs(p["ini"] - t), abs(p["fim"] - t)) > LONGE:
        return "(sem fala)", ""
    ctx = " ".join(x["w"] for x in palavras[max(0, i - 3):i + 4])
    return p["w"], ctx


# ---------- motores ----------

def hypit_media(cmd, video, every, transcript, evid):
    sonda = json.loads(roda(cmd + ["media", "probe", str(video), "--json"]))
    bordas = json.loads(roda(cmd + ["media", "boundaries", str(video), "--threshold", str(LIMIAR), "--json"]))
    (evid / "boundaries.json").write_text(json.dumps(bordas, indent=1), encoding="utf-8")
    args = cmd + ["media", "tiles", str(video), "--every", str(every), "--to", str(evid / "grades"), "--json"]
    if transcript:
        args += ["--transcript", str(transcript)]
    grades = json.loads(roda(args))
    (evid / "grades.json").write_text(json.dumps(grades, indent=1), encoding="utf-8")
    paginas = [(g["samples"][0], g["samples"][-1], Path(g["path"]).name) for g in grades["grids"]]
    return sonda["duration"], [(c["at"], c["score"]) for c in bordas["candidates"]], paginas


def nativo(video, every, evid):
    dur = duracao(video)
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", str(video), "-vf", "select='gt(scene,0.06)',showinfo", "-an", "-f", "null", "-"],
                       capture_output=True, text=True)
    cands = [(float(m.group(1)), 0.1) for m in re.finditer(r"pts_time:([\d.]+)", r.stderr)]
    (evid / "grades").mkdir()
    roda(["ffmpeg", "-v", "error", "-i", str(video), "-vf", f"fps=1/{every},scale=360:-2,tile=3x3", "-q:v", "4",
          str(evid / "grades" / "p%03d.jpg")])
    por_pagina = 9 * every
    paginas = [(i * por_pagina, min(dur, (i + 1) * por_pagina - every), p.name)
               for i, p in enumerate(sorted((evid / "grades").glob("p*.jpg")))]
    return dur, cands, paginas


def agrupa(cands):
    trocas = []
    for at, score in sorted(cands):
        if trocas and at - trocas[-1]["fim"] <= AGRUPA:
            trocas[-1]["fim"] = at
            trocas[-1]["forca"] = max(trocas[-1]["forca"], score)
        else:
            trocas.append({"at": at, "fim": at, "forca": score})
    return trocas


def pagina_de(paginas, t):
    for ini, fim, nome in paginas:
        if t <= fim + 1e-6:
            return nome
    return paginas[-1][2] if paginas else ""


# ---------- escrita ----------

def cabecalho(tipo, a, motor, video, evid):
    linhas = ["---", f"tipo: {tipo}", "departamento: espiao", "status: em-revisao"]
    if a.ticket:
        linhas.append(f"ticket: {a.ticket}")
    linhas += [f"player: {a.player}", f"criativo: {a.criativo}", f"link: {a.link or '[sem link]'}",
               f"motor: {motor}", f"video: {video}", f"evidencia: {evid}", f"criado: {date.today().isoformat()}", "---", ""]
    return "\n".join(linhas)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--player", required=True)
    ap.add_argument("--criativo", required=True)
    ap.add_argument("--link")
    ap.add_argument("--ticket")
    ap.add_argument("--transcricao")
    ap.add_argument("--every", type=float)
    ap.add_argument("--idioma", default="pt")
    ap.add_argument("--dica")
    ap.add_argument("--corrige", help='troca palavra errada da transcrição, ex.: "Cloud=Claude,Capicut=CapCut"')
    ap.add_argument("--motor", choices=["auto", "hypit", "nativo"], default="auto")
    ap.add_argument("--saida", help="pasta do ANALISE/TIMELINE no lugar de 04-Mercado/Concorrentes/<player>/Bruto/decomposicao/<criativo>"
                                    " (ex.: 02-Projetos/<Negocio>/<projeto>/2-Inteligencia/Concorrentes/<player>/Bruto/decomposicao/<criativo>)")
    a = ap.parse_args()

    video = Path(a.video).expanduser().resolve()
    if not video.exists():
        sys.exit(f"✖ vídeo não encontrado: {video}")
    md_dir = (COFRE / a.saida if a.saida and not Path(a.saida).is_absolute() else Path(a.saida)) if a.saida \
        else COFRE / "04-Mercado" / "Concorrentes" / a.player / "Bruto" / "decomposicao" / a.criativo
    evid = pasta_coletas() / "decomposicao" / a.player / a.criativo
    for p in (md_dir, evid):
        if p.exists():
            sys.exit(f"✖ já existe {p}. Nada foi gravado por cima: use outro --criativo (ex.: {a.criativo}-v2).")
    evid.mkdir(parents=True)

    dur = duracao(video)
    every = a.every or (0.5 if dur <= 60 else 1.0)

    palavras = le_palavras(a.transcricao) if a.transcricao else transcreve(video, a.idioma, a.dica, evid)
    for par in filter(None, (a.corrige or "").split(",")):
        errado, certo = (x.strip() for x in par.split("=", 1))
        for p in palavras:
            p["w"] = re.sub(rf"^{re.escape(errado)}(?=\W*$)", certo, p["w"], flags=re.I)
    transcript = None
    if palavras:
        transcript = evid / "transcricao.hypit.json"
        transcript.write_text(json.dumps(para_hypit(palavras, video, a.idioma, dur), ensure_ascii=False, indent=1), encoding="utf-8")

    cmd = None if a.motor == "nativo" else acha_hypit()
    if a.motor == "hypit" and not cmd:
        sys.exit("✖ editor extra não encontrado (HYPIT_BIN, ~/hypit-teste/hypit ou PATH). Rode com --motor nativo.")
    motor = f"hypit {VERSAO_FIXA} (media)" if cmd else "nativo (ffmpeg)"
    try:
        dur, cands, paginas = hypit_media(cmd, video, every, transcript, evid) if cmd else nativo(video, every, evid)
    except Exception as e:
        if a.motor == "hypit":
            raise
        print(f"⚠ editor extra falhou ({e}); sigo no motor nativo.")
        motor = "nativo (ffmpeg, editor extra falhou)"
        shutil.rmtree(evid / "grades", ignore_errors=True)   # só a grade parcial que este comando acabou de criar
        dur, cands, paginas = nativo(video, every, evid)

    trocas = agrupa(cands)
    marcos = [0.0] + [t["at"] for t in trocas] + [dur]
    trechos = [(marcos[i], marcos[i + 1]) for i in range(len(marcos) - 1)]
    parados = [(x, y) for x, y in trechos if y - x > PARADO]
    maior = max(trechos, key=lambda s: s[1] - s[0]) if trechos else (0, dur)
    fala_s = sum(p["fim"] - p["ini"] for p in palavras)

    md_dir.mkdir(parents=True)
    tl = [cabecalho("decomposicao-timeline", a, motor, video, evid), f"# {a.criativo} · timeline", "",
          "> Medido pelo script (`decompor-criativo`). As colunas **O que muda** e a seção 4 o agente preenche olhando as grades. "
          "As métricas contam só a troca de pixel: são o **mínimo**; o ritmo real vem da leitura (seção 4).", "",
          "## 1. Métricas", "", "| | |", "|---|---|",
          f"| Duração | {dur:.1f} s |",
          f"| Trocas de tela (candidatos agrupados a {AGRUPA} s) | {len(trocas)} |",
          f"| Uma troca a cada | {dur / max(1, len(trocas)):.2f} s |",
          f"| Maior trecho sem troca | {maior[1] - maior[0]:.1f} s ({maior[0]:.1f}–{maior[1]:.1f} s) |",
          f"| Trechos parados > {PARADO:.0f} s | {len(parados)}" + (": " + ", ".join(f"{x:.1f}–{y:.1f}" for x, y in parados) if parados else "") + " |",
          f"| Palavras · por segundo de fala | {len(palavras)} · {len(palavras) / fala_s:.1f}/s |" if fala_s else "| Fala | sem palavras transcritas |",
          f"| Grade | um quadro a cada {every:g} s, {len(paginas)} páginas em `{evid / 'grades'}` |", "",
          "## 2. Trocas de tela", "",
          "| # | Tempo | Força | Palavra na fala | Contexto | Página | O que muda |", "|--:|--:|--:|---|---|---|---|"]
    for i, t in enumerate(trocas, 1):
        w, ctx = palavra_em(palavras, t["at"])
        tl.append(f"| {i} | {t['at']:.2f} s | {t['forca']:.3f} | {w} | {ctx} | {pagina_de(paginas, t['at'])} | <!-- preencher --> |")
    tl += ["", "> A força é a troca de pixel entre quadros vizinhos (0 a 1). Não é rótulo de corte: texto que entra, zoom ou "
           "cartão também troca pixel. Trocas que só a leitura acha (palavra-gigante pequena, chip) vão na seção 4.", "",
           "**Trocas que a medição não pegou** (tempo · o que muda):", "", "- <!-- preencher ou escrever: nenhuma -->", "",
           "## 3. Fala por frase", "", "| Início | Fim | Frase |", "|--:|--:|---|"]
    tl += [f"| {x:.2f} | {y:.2f} | {f} |" for x, y, f in frases(palavras)]
    tl += ["", "## 4. Eventos por sistema", "", "| Tempo | Sistema | O que entra na tela | Palavra que dispara |", "|--:|---|---|---|",
           "| <!-- preencher --> | | | |", ""]
    (md_dir / "TIMELINE.md").write_text("\n".join(tl), encoding="utf-8")

    an = [cabecalho("decomposicao-analise", a, motor, video, evid), f"# {a.criativo} · análise", "",
          "> Esqueleto do script. Cada marca de preencher abaixo é leitura do agente sobre as grades e a fala. "
          "Modelo e regras em `.claude/skills/decompor-criativo/references/modelo.md`.", "",
          "## Resumo", "", "<!-- preencher: 3 linhas: formato, promessa, por que este criativo vale estudar -->", "",
          "## Por que prende (0 a 3 s)", "", "<!-- preencher: o que se vê e o que se ouve no primeiro segundo, e a palavra do gancho -->", "",
          "## Os sistemas", "", "| # | Sistema | Como é | Quantas vezes | Primeira vez |", "|--:|---|---|--:|--:|",
          "| 1 | <!-- preencher --> | | | |", "",
          "## Estrutura do argumento", "", "| Bloco | De | Até | O que diz |", "|---|--:|--:|---|",
          "| Gancho | | | |", "| Problema | | | |", "| Virada / mecanismo | | | |", "| Prova | | | |", "| CTA | | | |", "",
          "## Ritmo", "", "<!-- preencher: o ritmo real da leitura (a cada quantos segundos entra algo novo) -->", "",
          f"- Medido (mínimo, só troca de pixel): {len(trocas)} trocas em {dur:.1f} s: uma a cada {dur / max(1, len(trocas)):.2f} s.",
          f"- Maior trecho sem troca: {maior[1] - maior[0]:.1f} s ({maior[0]:.1f}–{maior[1]:.1f} s).",
          f"- Trechos parados > {PARADO:.0f} s: {len(parados)}.", "",
          "## Para o molde (estudio-video, etapa clonar estrutura)", "", "<!-- preencher: o que vira componente reutilizável e em que palavra cada sistema entra -->", "",
          "## O que não copiar", "", "<!-- preencher: marca, rosto, frases próprias do player. A fala é swipe: usar com a origem anotada -->", "",
          "## Evidência", "", f"- Grades: `{evid / 'grades'}`", f"- Trocas: `{evid / 'boundaries.json'}`" if cmd else "- Trocas: troca de cena do ffmpeg (motor nativo)",
          f"- Fala: `{transcript}`" if transcript else "- Fala: sem transcrição", f"- Timeline: [TIMELINE.md](TIMELINE.md)", ""]
    (md_dir / "ANALISE.md").write_text("\n".join(an), encoding="utf-8")

    print(json.dumps({"motor": motor, "hypit": " ".join(cmd) if cmd else None, "duracao": round(dur, 2), "trocas": len(trocas), "paginas": [p[2] for p in paginas],
                      "grades": str(evid / "grades"), "analise": str(md_dir / "ANALISE.md"), "timeline": str(md_dir / "TIMELINE.md")},
                     ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
