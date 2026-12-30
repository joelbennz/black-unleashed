#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LEITURA DE VÍDEO · fala com tempos por palavra + folha de quadros + OCR opcional (tesseract).
Uso: ler_video.py --entrada video.mp4 --saida pasta [--idioma pt] [--quadros 12] [--sem-transcricao]
Saídas: leitura.md, leitura.json, transcricao/palavras.json, transcricao/legenda.srt, fotogramas/*.jpg, ocr.txt (se houver tesseract).
"""
from __future__ import annotations
import argparse, json, re, shutil, subprocess, sys, time
from pathlib import Path

AQUI = Path(__file__).resolve()
BV_DIR = AQUI.parents[2] / "video-unleashed" / "scripts"
if not BV_DIR.exists():
    BV_DIR = Path(__file__).resolve().parent.parent.parent / "video-unleashed" / "scripts"
sys.path.insert(0, str(BV_DIR))
try:
    import bv
except Exception as e:
    print(json.dumps({"ok": False, "erro": "Não encontrei o motor video-unleashed/scripts/bv.py: %s" % e}, ensure_ascii=False))
    sys.exit(1)


def quadros(entrada, pasta, n, info):
    pasta.mkdir(parents=True, exist_ok=True)
    dur = max(0.1, info["duracao"])
    n = max(1, min(n, 24))
    feitos = []
    for i in range(n):
        t = min(dur - 0.05, max(0.0, (i + 0.5) * dur / n))
        out = pasta / ("q-%02d.jpg" % (i + 1))
        p = subprocess.run([bv.ffmpeg_bin(), "-y", "-hide_banner", "-loglevel", "error", "-ss", "%.3f" % t,
                            "-i", str(entrada), "-frames:v", "1", "-vf", "scale=360:-2", str(out)],
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if p.returncode == 0 and out.exists():
            feitos.append({"t": round(t, 2), "ficheiro": str(out)})
    # folha de quadros (contact sheet) 4 colunas
    cols = 4 if n >= 4 else n
    linhas = (n + cols - 1) // cols
    folha = pasta / "folha-de-quadros.jpg"
    p = subprocess.run([bv.ffmpeg_bin(), "-y", "-hide_banner", "-loglevel", "error", "-i", str(entrada),
                        "-vf", "fps=%d/%s,scale=320:-2,tile=%dx%d" % (max(1, n), max(0.5, dur), cols, linhas),
                        "-frames:v", "1", str(folha)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return feitos, (str(folha) if folha.exists() else None)


def ocr(feitos):
    tess = shutil.which("tesseract")
    if not tess:
        return None
    textos = []
    for f in feitos:
        p = subprocess.run([tess, f["ficheiro"], "stdout", "-l", "por+eng"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                           encoding="utf-8", errors="replace")
        t = re.sub(r"\n{2,}", "\n", p.stdout).strip()
        if t:
            textos.append("## t=%.2fs\n%s" % (f["t"], t))
    return "\n\n".join(textos)


def main():
    ap = argparse.ArgumentParser(description="Lê fala, quadros e texto na tela de um vídeo.")
    ap.add_argument("--entrada", required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--idioma", default="pt")
    ap.add_argument("--quadros", type=int, default=12)
    ap.add_argument("--modelo")
    ap.add_argument("--sem-transcricao", action="store_true")
    a = ap.parse_args()
    entrada, saida = Path(a.entrada), Path(a.saida)
    saida.mkdir(parents=True, exist_ok=True)
    info = bv.media_info(entrada)
    feitos, folha = quadros(entrada, saida / "fotogramas", a.quadros, info)
    texto_ocr = ocr(feitos)
    if texto_ocr:
        (saida / "ocr.txt").write_text(texto_ocr, encoding="utf-8")
    palavras, texto, idioma = [], "", a.idioma
    if not a.sem_transcricao:
        try:
            res, _ = bv.transcrever(entrada, saida / "transcricao", a.idioma, modelo=a.modelo)
            palavras, texto, idioma = res["palavras"], res["texto"], res["idioma"]
        except Exception as e:
            texto = "[transcrição indisponível: %s]" % e
    md = ["# Leitura de vídeo · %s" % entrada.name, "",
          "- Duração: **%.2f s**" % info["duracao"],
          "- Formato: **%dx%d** · %.1f fps" % (info.get("largura", 0), info.get("altura", 0), info.get("fps", 0)),
          "- Áudio: %s" % ("sim" if info.get("tem_audio") else "não"),
          "- Idioma da transcrição: %s" % idioma, ""]
    md += ["## 1. Fala (transcrita, com palavras no tempo)", "", texto or "(sem fala detectada)", ""]
    if palavras:
        md += ["| Início | Fim | Palavra |", "|---|---|---|"]
        md += ["| %.2f | %.2f | %s |" % (p["ini"], p["fim"], p["w"]) for p in palavras[:400]]
        md += [""]
    md += ["## 2. O que aparece na tela", "",
           "Folha de quadros: `%s`" % (folha or "não gerada"),
           "", "Texto visível (OCR):", "", (texto_ocr or ("(tesseract não instalado; olhar a folha de quadros e pedir leitura visual ao modelo)" if not texto_ocr else "nada")), "",
           "## 3. Leitura visual (preencher vendo a folha)", "",
           "- Pessoas e objetos: ", "- Ações e ordem: ", "- Cenários e enquadramento: ", "- Incertezas: ", ""]
    (saida / "leitura.md").write_text("\n".join(md), encoding="utf-8")
    resumo = {"ok": True, "entrada": str(entrada), "duracao": info["duracao"], "largura": info.get("largura"), "altura": info.get("altura"),
              "palavras": len(palavras), "texto": texto, "ocr": bool(texto_ocr), "folha": folha, "quadros": feitos,
              "quando": time.strftime("%Y-%m-%dT%H:%M:%S")}
    (saida / "leitura.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(resumo, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
