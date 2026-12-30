#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DESMONTE · mede o ritmo, os planos e o texto de um criativo de referência.
Uso: desmontar.py --entrada referencia.mp4 --saida pasta [--idioma pt] [--limiar 0.30] [--sem-transcricao]
Saídas: ANALISE.md, timeline.json, fotogramas/folha-de-quadros.jpg, transcricao/palavras.json.
"""
from __future__ import annotations
import argparse, json, re, subprocess, sys, time
from pathlib import Path

AQUI = Path(__file__).resolve()
for cand in (AQUI.parents[2] / "video-unleashed" / "scripts", AQUI.parent.parent.parent / "video-unleashed" / "scripts"):
    if cand.exists():
        sys.path.insert(0, str(cand))
        break
import bv


def cortes_cena(entrada, limiar):
    p = subprocess.run([bv.ffmpeg_bin(), "-hide_banner", "-nostats", "-i", str(entrada), "-vf",
                        "select='gt(scene,%s)',showinfo" % limiar, "-an", "-f", "null", "-"],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")
    tempos = []
    for m in re.finditer(r"pts_time:([0-9.]+)", p.stderr):
        t = float(m.group(1))
        if not tempos or t - tempos[-1] > 0.12:
            tempos.append(t)
    return tempos


def volume(entrada):
    p = subprocess.run([bv.ffmpeg_bin(), "-hide_banner", "-nostats", "-i", str(entrada), "-af", "volumedetect", "-vn", "-f", "null", "-"],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")
    mean = re.search(r"mean_volume:\s*([-0-9.]+) dB", p.stderr)
    mx = re.search(r"max_volume:\s*([-0-9.]+) dB", p.stderr)
    return {"media_db": float(mean.group(1)) if mean else None, "pico_db": float(mx.group(1)) if mx else None}


def folha_quadros(entrada, dur, pasta, n=12):
    pasta.mkdir(parents=True, exist_ok=True)
    cols = 4
    linhas = (n + cols - 1) // cols
    out = pasta / "folha-de-quadros.jpg"
    subprocess.run([bv.ffmpeg_bin(), "-y", "-hide_banner", "-loglevel", "error", "-i", str(entrada), "-vf",
                    "fps=%d/%s,scale=320:-2,tile=%dx%d" % (n, max(0.5, dur), cols, linhas), "-frames:v", "1", str(out)],
                   stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return str(out) if out.exists() else None


def main():
    ap = argparse.ArgumentParser(description="Desmonta a edição de um criativo de referência.")
    ap.add_argument("--entrada", required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--idioma", default="pt")
    ap.add_argument("--limiar", type=float, default=0.30)
    ap.add_argument("--sem-transcricao", action="store_true")
    ap.add_argument("--modelo")
    a = ap.parse_args()
    entrada, saida = Path(a.entrada), Path(a.saida)
    saida.mkdir(parents=True, exist_ok=True)
    info = bv.media_info(entrada)
    dur = info["duracao"]
    cortes = cortes_cena(entrada, a.limiar)
    marcos = [0.0] + [c for c in cortes if 0.12 < c < dur - 0.12] + [dur]
    planos = []
    for i in range(len(marcos) - 1):
        ini, fim = marcos[i], marcos[i + 1]
        planos.append({"n": i + 1, "ini": round(ini, 2), "fim": round(fim, 2), "dur": round(fim - ini, 2), "palavras": []})
    vol = volume(entrada)
    palavras, texto = [], ""
    if not a.sem_transcricao:
        try:
            res, _ = bv.transcrever(entrada, saida / "transcricao", a.idioma, modelo=a.modelo)
            palavras, texto = res["palavras"], res["texto"]
        except Exception as e:
            texto = "[transcrição indisponível: %s]" % e
    for p in palavras:
        for pl in planos:
            if pl["ini"] <= p["ini"] < pl["fim"]:
                pl["palavras"].append(p["w"])
                break
    cortes_3s = len([c for c in cortes if c <= 3.0])
    metricas = {"duracao": round(dur, 2), "planos": len(planos), "plano_medio": round(sum(p["dur"] for p in planos) / max(1, len(planos)), 2),
                "plano_mais_longo": round(max((p["dur"] for p in planos), default=0), 2),
                "cortes_por_10s": round(len(planos) / max(0.1, dur) * 10, 1), "cortes_nos_primeiros_3s": cortes_3s,
                "volume_medio_db": vol["media_db"], "volume_pico_db": vol["pico_db"], "palavras": len(palavras),
                "palavras_por_segundo": round(len(palavras) / max(0.1, dur), 2),
                "formato": "%dx%d" % (info.get("largura", 0), info.get("altura", 0)), "fps": info.get("fps")}
    folha = folha_quadros(entrada, dur, saida / "fotogramas")
    timeline = {"entrada": str(entrada), "quando": time.strftime("%Y-%m-%dT%H:%M:%S"), "metricas": metricas,
                "planos": planos, "texto": texto, "palavras": palavras, "folha_quadros": folha}
    (saida / "timeline.json").write_text(json.dumps(timeline, ensure_ascii=False, indent=2), encoding="utf-8")
    md = ["# Desmonte do criativo · %s" % entrada.name, "", "## Números medidos", "",
          "| Métrica | Valor |", "|---|---|",
          "| Duração | %.2f s |" % dur,
          "| Planos detectados | %d |" % len(planos),
          "| Plano médio | %.2f s |" % metricas["plano_medio"],
          "| Plano mais longo | %.2f s |" % metricas["plano_mais_longo"],
          "| Cortes por 10 s | %.1f |" % metricas["cortes_por_10s"],
          "| Cortes nos primeiros 3 s | %d |" % cortes_3s,
          "| Volume médio / pico | %s / %s dB |" % (vol["media_db"], vol["pico_db"]),
          "| Palavras / ritmo de fala | %d / %.2f palavras/s |" % (len(palavras), metricas["palavras_por_segundo"]),
          "", "Folha de quadros: `%s`" % (folha or "não gerada"), "",
          "## Fala", "", texto or "(sem fala detectada)", "",
          "## Plano a plano (o que se diz em cada plano)", "",
          "| # | Início | Fim | Duração | Palavras ditas | Sistema visual (ver na folha) |", "|---|---|---|---|---|---|"]
    for p in planos:
        md.append("| %d | %.2f s | %.2f s | %.2f s | %s |  |" % (p["n"], p["ini"], p["fim"], p["dur"], " ".join(p["palavras"]) or "—"))
    md += ["", "## Leitura de direção (preencher vendo a folha de quadros)", "",
           "- **Gancho (0–3 s):** o que se vê, o que se diz, quantos cortes.",
           "- **Promessa:** a frase exata que segura o espectador.",
           "- **Sistema visual:** paleta (3 cores + 1 de alerta), fontes, posição de legendas e títulos.",
           "- **Peças recorrentes:** o que se repete e o que aparece uma vez só.",
           "- **Ritmo:** relação entre cortes, fala e som (onde acelera, onde respira).",
           "- **CTA:** como fecha e o que pede.",
           "- **Esqueleto para o meu criativo:** 1 linha por plano, do meu produto, com a mesma função.",
           "- **O que não copiar:** fala, marca, imagem e prova do concorrente.", ""]
    (saida / "ANALISE.md").write_text("\n".join(md), encoding="utf-8")
    print(json.dumps({"ok": True, "metricas": metricas, "analise": str(saida / "ANALISE.md"), "timeline": str(saida / "timeline.json")}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
