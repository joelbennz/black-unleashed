# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Folha de quadros e conferência das bordas de um projeto de peças (montado com _base/montar.py).

Uso (com o Python do motor, que tem PIL e numpy):  $PY folha.py <projeto> [--saida <arquivo.jpg>] [--bruto <corte.mp4>]

Para cada cena de <projeto>/cenas.json:
  1. tira os quadros dos momentos do "Conferir na folha" do ESPEC (início, cada palavra de T, os meios de
     movimento de cada efeito, último quadro) com `npx hyperframes snapshot --at` (Chrome local, nada de rede);
  2. cena com alfa: põe cada quadro sobre o bruto daquele instante (P.midia.bruto da cena ou --bruto),
     para ver a peça no lugar; marca a zona segura e a caixa do rosto em fio fino;
  3. confere as bordas: com alfa, o primeiro e o último quadro têm de ser 100% transparentes; sem alfa, iguais
     ao bruto (diferença média < 3 em 255). Imprime PASSOU / FALHOU por cena;
  4. grava a folha (uma linha por cena, id e tempo em cada quadro) em <projeto>/folha/folha-vNNN.jpg
     (versão nova a cada rodada, nunca por cima).
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, LADO = 1080, 1920, 270          # quadro na folha: 270 x 480
ZONA = (140, 230, 940, 1530)
FONTE = Path(__file__).resolve().parents[2] / "fontes" / "jetbrains-mono" / "JetBrainsMono[wght].ttf"
# Momentos a mais por efeito (chave de T + deslocamento em s), além de cada palavra + 0,3 s.
EXTRA = {
    "pull-back-reveal": [("recuo", 0.25), ("volta", 0.25)],
    "freeze-and-label": [("congela", -0.034), ("congela", 0.35), ("volta", 0.034)],
    "pointer-callout": [],
    "timeline-burn": [("monta", 0.7), ("fogo", -0.25), ("fogo", 0.3), ("fogo", 0.9)],
    "before-after": [("preparo", 0.15), ("virada", 0.22), ("virada", 0.6)],
    "zoom-through": [("corte", -0.15), ("corte", 0.0), ("corte", 0.15), ("corte", 0.6)],
    "ui-world": [("tela", 0.6)],
    "phone-mockup": [("entra", 0.3), ("entra", 0.8)],
    # Unleashed v3 lote 3
    "painel-de-numeros": [("encolhe", 0.7), ("n1", 0.6), ("n3", 1.2), ("volta", 0.7)],
    "foco-no-titulo": [("foco", 0.9), ("volta", 0.9)],
    # Unleashed v3 lote 4
    "paineis-de-vidro": [("p3", 0.7), ("sai", 0.15)],
    "orbita-de-reels": [("entra", 0.9), ("entra", 1.9), ("entra", 2.9)],
    "clone": [("entra", 0.9), ("entra", 1.9), ("sai", 0.3)],
    "neon-na-parede": [("acende", 0.12), ("acende", 0.4), ("acende", 1.2), ("apaga", 0.1)],
    "recorte-de-papel": [("rasga", 0.15), ("rasga", 0.3), ("frase", 1.2), ("volta", 0.15)],
    "corpo-janela": [("entra", 0.25), ("entra", 0.9), ("inverte", 0.05), ("inverte", 0.8), ("volta", 0.05)],
    # Unleashed v2 lote 1: sobreposição com alfa, sem recorte
    "comenta-palavra": [("palavra", 0.15), ("resposta", -0.25), ("resposta", 0.2), ("sai", 0.1)],
    "numero-gigante": [("entra", 0.35), ("para", -0.25), ("para", 0.2), ("sai", 0.08)],
    "gancho-espalhado": [("sai", 0.06)],
    "contador-de-itens": [("lista", 0.2), ("sai", 0.1)],
    "metodo-no-cartao": [("entra", 0.12), ("s2", -0.18), ("s3", -0.18), ("sai", 0.15)],
    # Unleashed v2 lote 2: camada atrás da pessoa com o recorte MediaPipe
    "texto-atras": [("p2", 0.034), ("sai", 0.034), ("imprime", 0.45), ("g1", 0.1), ("g2", 0.1)],
    "apagao": [("apaga", 0.05), ("apaga", 0.8), ("apaga", 1.5), ("volta", -0.2), ("volta", 0.08), ("volta", 0.4)],
    "tela-atras": [("entra", 0.2), ("entra", 0.9), ("destaca", 0.6), ("sai", 0.3)],
    "riscados-na-parede": [("b2", 0.12), ("r2", 0.15), ("r2", 0.6), ("recibos", 1.2)],
    "grafico-sobe": [("inicio", 1.0), ("dispara", 0.15), ("dispara", 0.9)],
    "capa-de-revista": [("entra", 0.25), ("entra", 1.4), ("sai", 0.15)],
    "manchetes-na-parede": [("m2", 0.15), ("aproxima", 0.8), ("sai", 0.2)],
    # Unleashed v2 opcionais
    "adesivo-congelado": [("congela", -0.034), ("congela", 0.15), ("congela", 0.6), ("n3", 0.7), ("volta", 0.034)],
    "quadro-quebrado": [("entra", 0.2), ("entra", 0.55), ("entra", 1.0), ("volta", 0.3), ("volta", 0.6)],
    # Unleashed v3 lote 4, parte 2
    "parede-de-reels": [("entra", 0.5), ("entra", 1.0), ("sai", 0.1)],
    # Unleashed v3 lote 5, rastreio e física
    "etiqueta-que-segue": [("entra", 0.12), ("entra", 1.5), ("entra", 3.0), ("sai", 0.1)],
    "pilha-de-palavras": [("p1", 0.45), ("p2", 0.9), ("p4", 1.0), ("sopro", 0.12), ("sopro", 0.45)],
    # Unleashed v3 lote 5
    "quadro-estilhaca": [("racha", 0.1), ("racha", 0.6), ("soco", 0.1), ("soco", 0.35), ("soco", 0.8)],
    # Unleashed v3 lote 5, pré-render Python
    "codigo-na-tela": [("entra", 0.45), ("entra", 1.4), ("l2", 1.0), ("sai", 0.45)],
    "vertigem": [("estica", 0.1), ("estica", 1.2), ("volta", -0.1), ("volta", 0.034)],
}


def momentos(chave, T, dur):
    ts = [0.0]
    for k, v in T.items():
        if isinstance(v, list):                       # legenda: a 1ª palavra de cada frase e a palavra-chave
            ts += [v[0][1] + 0.3, v[-1][1] + 0.2]
        else:
            ts.append(v + 0.3)
    for k, d in EXTRA.get(chave, []):
        if k in T:
            ts.append(T[k] + d)
    ts.append(dur - 1 / 30)
    ts = sorted(t for t in ts if 0 <= t < dur)
    out = []
    for t in ts:
        if not out or t - out[-1] >= 0.12 or t == ts[-1]:
            out.append(round(t, 3))
    return out


def dados_da_cena(proj, cid):
    html = (proj / "compositions" / cid / "index.html").read_text(encoding="utf-8")
    pega = lambda nome: json.loads(re.search(rf"const {nome} = (.*?);\n", html).group(1))
    return pega("T"), pega("P")


def snapshot(proj, tempos, pasta):
    pasta.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["npx", "hyperframes", "snapshot", "--at", ",".join(f"{t:.3f}" for t in tempos), "--no-end",
                        "--output", str(pasta), "--json"], cwd=proj, capture_output=True, text=True)
    try:
        d = json.loads(r.stdout[r.stdout.index("{"):])
        frames = sorted(d["frames"], key=lambda f: f["time"])
        return [Path(f["path"]) for f in frames]
    except (ValueError, KeyError):
        pngs = sorted(pasta.glob("*.png"))
        if len(pngs) == len(tempos):
            return pngs
        sys.exit("✗ snapshot falhou:\n" + r.stdout[-1500:] + r.stderr[-1500:])


def quadro_bruto(src, t):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", str(src), "-frames:v", "1",
                        "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920", "-f", "image2pipe",
                        "-vcodec", "png", "-"], capture_output=True)
    if r.returncode or not r.stdout:
        return None
    from io import BytesIO
    return Image.open(BytesIO(r.stdout)).convert("RGBA")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("projeto")
    ap.add_argument("--saida")
    ap.add_argument("--bruto", help="bruto para pôr por baixo das cenas com alfa (padrão: o da própria cena)")
    a = ap.parse_args()
    proj = Path(a.projeto).resolve()
    cenas = json.loads((proj / "cenas.json").read_text())
    fonte = ImageFont.truetype(str(FONTE), 18) if FONTE.exists() else ImageFont.load_default()
    linhas, falhas = [], []
    for c in cenas:
        cid, chave, dur, alfa = c["id"], c["chave"], c["duracao"], c.get("alfa", True)
        T, P = dados_da_cena(proj, cid)
        rel = momentos(chave.split("/")[-1] if not chave.startswith("legendas") else chave, T, dur)
        caminhos = snapshot(proj, [c["inicio"] + t for t in rel], proj / ".hyperframes" / "folha" / cid)
        bruto = Path(a.bruto) if a.bruto else (proj / P["midia"]["bruto"] if "bruto" in (P.get("midia") or {}) else None)
        de_bruto = 0.0 if a.bruto is None else float(P.get("_de_no_bruto", 0))
        rosto = (P.get("rosto") or {}).get("caixa")
        imgs = []
        for t, cam in zip(rel, caminhos):
            q0 = Image.open(cam)
            tem_alfa = q0.mode in ("RGBA", "LA") or "transparency" in q0.info
            q = q0.convert("RGBA").resize((W, H))
            arr = np.asarray(q)
            borda = t in (rel[0], rel[-1])
            if borda and alfa and not tem_alfa:
                print(f"  ⚠ {cid}: o snapshot saiu sem alfa; confira as bordas no render .webm/.mov")
            elif borda and alfa:
                if arr[..., 3].max() > 0:
                    falhas.append(f"{cid} t={t}: quadro da borda não é transparente (alfa máx {arr[..., 3].max()})")
            fundo = quadro_bruto(bruto, de_bruto + t) if bruto and bruto.exists() else None
            if borda and not alfa and fundo is not None:
                # compara em 1/8 da resolução. Num bruto com movimento (médio, mão e cabelo se mexendo) o decoder do
                # HyperFrames e o do ffmpeg diferem em até 1 quadro e o contorno sozinho passa de 3 por pixel; resíduo de
                # efeito (escurecimento, texto, faixa) é área e continua estourando o limite.
                a8 = np.asarray(Image.fromarray(np.asarray(fundo)[..., :3]).resize((W // 8, H // 8), Image.BOX)).astype(int)
                b8 = np.asarray(Image.fromarray(arr[..., :3]).resize((W // 8, H // 8), Image.BOX)).astype(int)
                dif = np.abs(a8 - b8).mean()
                if dif >= 3:
                    # o último quadro do clipe: um decoder mostra o quadro N e o outro o N-1. Vale o melhor dos dois vizinhos.
                    for dt in (1 / 30, 2 / 30):
                        viz = quadro_bruto(bruto, de_bruto + t - dt)
                        if viz is not None:
                            v8 = np.asarray(Image.fromarray(np.asarray(viz)[..., :3]).resize((W // 8, H // 8), Image.BOX)).astype(int)
                            dif = min(dif, np.abs(v8 - b8).mean())
                if dif >= 3:
                    falhas.append(f"{cid} t={t}: quadro da borda difere do bruto (diferença média {dif:.1f})")
            base = fundo if (alfa and fundo is not None) else Image.new("RGBA", (W, H), (40, 40, 40, 255))
            img = Image.alpha_composite(base, q) if alfa else q
            d = ImageDraw.Draw(img)
            d.rectangle(ZONA, outline=(255, 255, 255, 90), width=3)
            if rosto:
                x, y, w, h = rosto
                d.rectangle((x, y, x + w, y + h), outline=(255, 80, 80, 140), width=3)
            img = img.convert("RGB").resize((LADO, LADO * H // W))
            d = ImageDraw.Draw(img)
            d.rectangle((0, 0, LADO, 26), fill=(0, 0, 0))
            d.text((6, 4), f"{cid} · {t:.2f}s", fill=(255, 255, 255), font=fonte)
            imgs.append(img)
        linhas.append(imgs)
        print(f"  {cid} ({chave}): {len(imgs)} quadros")
    # vão de VAO px entre os quadros (colados, o texto de um emendava no do vizinho e virava outra palavra)
    VAO = 10
    larg = max(len(l) for l in linhas) * (LADO + VAO)
    alt_q = LADO * H // W
    folha = Image.new("RGB", (larg, (alt_q + VAO) * len(linhas)), (18, 18, 18))
    for i, l in enumerate(linhas):
        for j, img in enumerate(l):
            folha.paste(img, (j * (LADO + VAO), i * (alt_q + VAO)))
    if a.saida:
        saida = Path(a.saida)
    else:
        (proj / "folha").mkdir(exist_ok=True)
        n = len(list((proj / "folha").glob("folha-v*.jpg"))) + 1
        saida = proj / "folha" / f"folha-v{n:03d}.jpg"
    folha.save(saida, quality=88)
    print(f"✓ folha: {saida}")
    if falhas:
        print("✗ BORDAS FALHOU:\n  " + "\n  ".join(falhas))
        sys.exit(1)
    print("✓ BORDAS PASSOU: primeiro e último quadro de cada cena limpos")


if __name__ == "__main__":
    main()
