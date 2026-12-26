# BLACK UNLEASHED · carrossel-unleashed · código original
"""Do reel para o carrossel: transcrição + quadros do próprio vídeo para as fotos.

Uso (com o Python do motor de vídeo, que tem OpenCV):
  $PY do_video.py <video> <pasta-do-carrossel> [--fotos 7] [--sem-transcricao] [--idioma pt] [--dica "Prumo"]

O que faz:
  1. Transcreve com o motor que já existe (estudio-video/scripts/transcrever.py: Groq grátis ou Whisper local)
     e grava <pasta>/transcricao.txt. Os 5 a 9 pontos do carrossel quem tira é a skill (texto primeiro, aprovação).
  2. Olha um quadro a cada 0,5 s e dá nota a cada um: tem rosto (YuNet do motor, MIT), rosto nítido
     (variância do Laplaciano dentro do rosto), olhos abertos (contraste na faixa dos olhos, comparado ao rosto)
     e rosto de bom tamanho. Escolhe os melhores, espalhados no tempo (pelo menos 2 s entre eles),
     e grava em <pasta>/fotos/quadro-01.jpg... no tamanho original, com <pasta>/fotos/quadros.json
     (tempo, notas e a caixa do rosto, para o look pôr o título acima da cabeça: campo "desce").
Nada sai da máquina além da transcrição pelo Groq (se a chave existir); sem chave, Whisper local.
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ESTUDIO = Path(os.environ.get("ESTUDIO_VIDEO", AQUI.parent.parent / "estudio-video"))
PASSO = 0.5
LADO = 540
DIST_MIN = 2.0


def roda(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"✗ falhou: {' '.join(map(str, cmd[:3]))}...\n{r.stderr[-1200:]}")
    return r.stdout


def duracao(video):
    return float(roda(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nk=1:nw=1", str(video)]).strip())


def transcreve(video, pasta, idioma, dica):
    script = ESTUDIO / "scripts" / "transcrever.py"
    if not script.exists():
        print(f"⚠ não achei {script}: pulei a transcrição (cole o texto do vídeo em {pasta}/transcricao.txt)")
        return
    tmp = pasta / "_video"
    tmp.mkdir(exist_ok=True)
    cmd = [sys.executable, str(script), str(video), str(tmp), "--idioma", idioma]
    if dica:
        cmd += ["--dica", dica]
    print("• transcrevendo (motor do estudio-video)")
    r = subprocess.run(cmd, text=True, capture_output=True)
    tj = tmp / "transcricao.json"
    if r.returncode or not tj.exists():
        print("⚠ a transcrição não saiu:\n" + (r.stderr or r.stdout)[-800:])
        return
    texto = json.loads(tj.read_text(encoding="utf-8")).get("texto", "").strip()
    (pasta / "transcricao.txt").write_text(texto + "\n", encoding="utf-8")
    print(f"✓ transcrição: {pasta / 'transcricao.txt'} ({len(texto.split())} palavras)")


def quadros(video, pasta, n_fotos):
    import cv2
    import numpy as np
    sys.path.insert(0, str(ESTUDIO / "shorts"))
    from rostos import MODELO, detecta_com_marcos
    if not MODELO.exists():
        sys.exit(f"✗ falta o modelo de rosto {MODELO}")
    dur = duracao(video)
    with tempfile.TemporaryDirectory() as tmp:
        roda(["ffmpeg", "-v", "error", "-i", str(video), "-vf", f"fps={1 / PASSO},scale={LADO}:-2", "-q:v", "3",
              str(Path(tmp) / "q%05d.jpg")])
        arqs = sorted(Path(tmp).glob("q*.jpg"))
        notas = []
        for i, a in enumerate(arqs):
            img = cv2.imread(str(a))
            if img is None:
                continue
            h0, w0 = img.shape[:2]
            rs = [r for r in detecta_com_marcos(img, 0.75) if r["caixa"][3] / h0 >= 0.14]
            if not rs:
                continue
            r = max(rs, key=lambda r: r["caixa"][2] * r["caixa"][3])
            x, y, w, h = [int(round(v)) for v in r["caixa"]]
            x, y = max(0, x), max(0, y)
            cinza = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            rosto = cinza[y:y + h, x:x + w]
            if rosto.size < 400:
                continue
            nitidez = float(cv2.Laplacian(rosto, cv2.CV_64F).var())
            # olhos abertos: na faixa dos olhos, olho aberto tem branco + íris (contraste alto); fechado é só pele
            (ex1, ey1), (ex2, ey2) = r["olhos"]
            raio = max(4, int(0.11 * w))
            faixas = []
            for ex, ey in ((ex1, ey1), (ex2, ey2)):
                ex, ey = int(ex), int(ey)
                p = cinza[max(0, ey - raio // 2):ey + raio // 2, max(0, ex - raio):ex + raio]
                if p.size:
                    faixas.append(float(p.std()))
            olhos = (min(faixas) / (float(rosto.std()) + 1e-6)) if len(faixas) == 2 else 0.0
            tamanho = h / h0
            # centro do rosto perto do meio na horizontal
            centro = 1 - abs((x + w / 2) / w0 - 0.5) * 2
            notas.append({"t": round(i * PASSO, 2), "nitidez": round(nitidez, 1), "olhos": round(olhos, 3),
                          "tamanho": round(tamanho, 3), "centro": round(centro, 3), "conf": round(r["conf"], 3),
                          "caixa_rel": [round(x / w0, 4), round(y / h0, 4), round(w / w0, 4), round(h / h0, 4)]})
    if not notas:
        sys.exit("✗ não achei rosto no vídeo: use fotos do cliente (pasta fotos/)")
    nit = np.array([q["nitidez"] for q in notas])
    olh = np.array([q["olhos"] for q in notas])
    lim_olhos = max(0.45, float(np.percentile(olh, 35)))   # tira os piores (olho fechado, piscada)
    lim_nit = float(np.percentile(nit, 30))                 # tira os borrados (movimento)
    bons = [q for q in notas if q["olhos"] >= lim_olhos and q["nitidez"] >= lim_nit] or notas
    nmax, omax = max(q["nitidez"] for q in bons), max(q["olhos"] for q in bons)
    for q in bons:
        q["nota"] = round(0.45 * q["nitidez"] / nmax + 0.30 * q["olhos"] / omax + 0.15 * min(1, q["tamanho"] / 0.3)
                          + 0.10 * q["centro"], 4)
    escolhidos = []
    for q in sorted(bons, key=lambda q: -q["nota"]):
        if all(abs(q["t"] - e["t"]) >= DIST_MIN for e in escolhidos):
            escolhidos.append(q)
        if len(escolhidos) == n_fotos:
            break
    escolhidos.sort(key=lambda q: q["t"])
    fotos = pasta / "fotos"
    fotos.mkdir(exist_ok=True)
    for k, q in enumerate(escolhidos, 1):
        destino = fotos / f"quadro-{k:02d}.jpg"
        roda(["ffmpeg", "-v", "error", "-y", "-ss", str(min(q["t"], dur - 0.05)), "-i", str(video), "-frames:v", "1",
              "-q:v", "2", str(destino)])
        q["arquivo"] = f"fotos/{destino.name}"
        # sugestão para o look K1: quanto descer a foto para o título caber acima da cabeça (topo da cabeça ~ 45%)
        topo_cabeca = q["caixa_rel"][1] - 0.35 * q["caixa_rel"][3]
        q["desce_sugerido"] = int(max(0, min(40, round((0.45 - topo_cabeca) * 100))))
        q["foco"] = f"50% {int(round((q['caixa_rel'][1] + q['caixa_rel'][3] / 2) * 100))}%"
    (fotos / "quadros.json").write_text(json.dumps({"video": str(video), "quadros": escolhidos,
                                                    "analisados": len(notas)}, ensure_ascii=False, indent=1),
                                        encoding="utf-8")
    print(f"✓ {len(escolhidos)} quadros com rosto nítido e olhos abertos em {fotos} (de {len(notas)} com rosto)")
    for q in escolhidos:
        print(f"  {q['arquivo']}  t={q['t']:>6.1f}s  nota {q['nota']:.2f}  desce {q['desce_sugerido']}%")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("pasta")
    ap.add_argument("--fotos", type=int, default=7)
    ap.add_argument("--sem-transcricao", action="store_true")
    ap.add_argument("--idioma", default="pt")
    ap.add_argument("--dica", default="")
    a = ap.parse_args()
    video = Path(a.video).resolve()
    if not video.exists():
        sys.exit(f"✗ não achei {video}")
    pasta = Path(a.pasta).resolve()
    pasta.mkdir(parents=True, exist_ok=True)
    if not a.sem_transcricao:
        transcreve(video, pasta, a.idioma, a.dica)
    quadros(video, pasta, a.fotos)


if __name__ == "__main__":
    main()
