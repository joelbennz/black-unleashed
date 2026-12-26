# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Pré-render dos efeitos Via B com Python (Unleashed v3 lote 5).

Uso (com o Python do motor, $PY = ~/.estudio-video/venv/bin/python; precisa de cv2, numpy e Pillow, todos BSD/MIT/HPND):

  # §34 codigo-na-tela: o trecho vira uma grade de caracteres (mp4, 1080 x 1920, 30 q/s, na marca)
  $PY prerender.py codigo-na-tela --bruto corte.mp4 [--recorte pessoa.webm] --de 0 --dur 5 --marca $P/marca.json --saida codigo.mp4

  # §38 vertigem: a imagem da sala SEM a pessoa (png), a partir dos quadros vizinhos + OpenCV inpaint
  $PY prerender.py vertigem --bruto corte.mp4 --recorte pessoa.webm --de 0 --dur 5 --saida fundo.png

--de / --de-recorte: segundo do início da cena no bruto e no recorte (o recorte do `recorte_cena.py` já começa na cena: 0).
Determinístico: sem acaso fora de semente fixa; duas rodadas dão os mesmos quadros (o teste confere por hash).
Sem --recorte no codigo-na-tela, a imagem inteira vira código e a pessoa some (só para locução, ESPEC §34).
"""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

AQUI = Path(__file__).resolve().parent
FONTES = AQUI.parent.parent / "fontes"
W, H, FPS = 1080, 1920, 30
CW, CH = 15, 24                       # célula da grade: 72 colunas x 80 linhas
COLS, LINHAS = W // CW, H // CH


def erro(msg):
    sys.exit(f"✗ {msg}")


def hex_rgb(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32)


# ------------------------------------------------------------------ leitura de quadros (ffmpeg -> numpy)
def _filtro(extra=""):
    return f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}{extra}"


def quadros(src, de, dur, alfa=False, passo=1):
    """Gera os quadros do trecho como arrays: rgb (H,W,3) uint8, ou, com alfa=True, o canal alfa (H,W) uint8 (VP9 com alfa)."""
    src = str(src)
    dec = ["-c:v", "libvpx-vp9"] if (alfa and src.endswith(".webm")) else []
    vf = _filtro(",format=rgba,alphaextract,format=gray" if alfa else ",format=rgb24")
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", str(de), "-t", str(dur), *dec, "-i", src, "-an", "-vf", vf,
           "-f", "rawvideo", "-pix_fmt", "gray" if alfa else "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = W * H * (1 if alfa else 3)
    i = 0
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        if i % passo == 0:
            a = np.frombuffer(b, np.uint8)
            yield a.reshape(H, W) if alfa else a.reshape(H, W, 3)
        i += 1
    p.stdout.close()
    p.wait()


# ------------------------------------------------------------------ §34 codigo-na-tela
FICHAS = ("const let var function return if else for while await async import from export class new this null true false "
          "0 1 0 1 {} [] () => == != && || ++ -- ;; :: // /* */ <> </> ## $$ %% @@ ** ?? !! ~~ ^^ __ ").split()


def atlas(mono):
    """Glifos de uma fonte mono em tiles de CW x CH (alfa 0..1), ordenados por densidade. Devolve (tiles, bandas).
    bandas[k] = índices dos glifos da faixa de densidade k (0 = vazio ... 7 = o mais denso)."""
    from PIL import Image, ImageDraw, ImageFont
    fonte = ImageFont.truetype(str(mono), 25)
    chars = [c for c in "0123456789{}[]()<>/\\;:=+-*&|#$%@!?_~^.,'\"abcdefghijklmnopqrstuvwxyzXYZ"]
    tiles = [np.zeros((CH, CW), np.float32)]                      # índice 0: espaço
    for c in chars:
        im = Image.new("L", (CW, CH), 0)
        ImageDraw.Draw(im).text((0, 1), c, font=fonte, fill=255)
        tiles.append(np.asarray(im, np.float32) / 255)
    tiles = np.stack(tiles)
    dens = tiles.mean(axis=(1, 2))
    ordem = np.argsort(dens[1:], kind="stable") + 1               # estável: determinístico
    cortes = np.array_split(ordem, 7)
    bandas = [np.array([0])] + [np.asarray(c) for c in cortes]
    return tiles, bandas


def codigo_quadro(rgb, mascara, tiles, bandas, hashes, cor):
    """Um quadro em caracteres. rgb (H,W,3) uint8; mascara (H,W) uint8 ou None. Devolve (H,W,3) uint8."""
    g = cv2.resize(cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY), (COLS, LINHAS), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    b = np.clip((g - 0.04) / 0.8, 0, 1) ** 0.85
    if mascara is not None:
        m = cv2.resize(mascara, (COLS, LINHAS), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
        pessoa = m > 0.5
    else:
        pessoa = np.zeros((LINHAS, COLS), bool)
    nivel = np.minimum(np.rint(b * 7).astype(np.int32) + pessoa.astype(np.int32) * 2, 7)    # a pessoa pede glifos mais densos
    idx = np.zeros((LINHAS, COLS), np.int32)
    for k in range(1, 8):
        faixa = bandas[k]
        sel = nivel == k
        idx[sel] = faixa[hashes[sel] % len(faixa)]
    glifos = tiles[idx]                                           # (L, C, CH, CW)
    cob = glifos.transpose(0, 2, 1, 3).reshape(H, W)              # cobertura por pixel
    bg, dest, ink = cor["bg"], cor["destaque"], cor["ink"]
    # cor da célula: destaque escalado pelo brilho; a pessoa em ink, sobre um fundo de célula um pouco mais claro
    luz = (0.35 + 0.65 * b)[..., None]
    c_cod = bg + (dest - bg) * luz
    c_pes = bg + (ink - bg) * (0.65 + 0.35 * b)[..., None]
    cor_cel = np.where(pessoa[..., None], c_pes, c_cod)
    fundo_cel = np.where(pessoa[..., None], bg + (ink - bg) * 0.16, bg)
    cor_px = np.repeat(np.repeat(cor_cel, CH, axis=0), CW, axis=1)
    fundo_px = np.repeat(np.repeat(fundo_cel, CH, axis=0), CW, axis=1)
    out = fundo_px + (cor_px - fundo_px) * cob[..., None]
    return np.clip(out + 0.5, 0, 255).astype(np.uint8)


def codigo_na_tela(bruto, recorte, de, de_rec, dur, marca, saida):
    m = json.loads(Path(marca).read_text(encoding="utf-8"))
    cor = {k: hex_rgb(m["cores"][k]) for k in ("bg", "destaque", "ink")}
    tiles, bandas = atlas(FONTES / "jetbrains-mono" / "JetBrainsMono[wght].ttf")
    rs = np.random.RandomState(34)                               # semente fixa: a mesma "tela de código" sempre
    hashes = rs.randint(0, 1 << 30, size=(LINHAS, COLS)).astype(np.int64)
    Path(saida).parent.mkdir(parents=True, exist_ok=True)
    enc = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-threads", "1",
                            "-g", str(FPS), "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(saida)], stdin=subprocess.PIPE)
    masc = quadros(recorte, de_rec, dur, alfa=True) if recorte else None
    n = 0
    for rgb in quadros(bruto, de, dur):
        mk = next(masc, None) if masc else None
        enc.stdin.write(codigo_quadro(rgb, mk, tiles, bandas, hashes, cor).tobytes())
        n += 1
    enc.stdin.close()
    if enc.wait():
        erro("ffmpeg não gravou o código")
    print(f"✓ codigo-na-tela: {n} quadros -> {saida}" + ("" if recorte else " (sem recorte: a pessoa também vira código)"))
    return n


# ------------------------------------------------------------------ §38 vertigem
def sala_limpa(bruto, recorte, de, de_rec, dur, saida, amostras=24, limite=12.0, forcar=False):
    """Mediana, por pixel, dos quadros em que a pessoa NÃO cobre o pixel; o que nenhum quadro mostra vai por cv2.inpaint.
    Devolve {"buraco_pct": parte da imagem que nenhum quadro mostrou (inpaint), "cobertura_media": ...}."""
    total = int(dur * FPS)
    passo = max(1, total // amostras)
    vis, msk = [], []
    k = dilat = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))
    mq = quadros(recorte, de_rec, dur, alfa=True, passo=passo)
    for rgb in quadros(bruto, de, dur, passo=passo):
        a = next(mq, None)
        if a is None:
            break
        vis.append(rgb)
        msk.append(cv2.dilate((a > 24).astype(np.uint8), dilat) > 0)       # a pessoa + uma franja de segurança
    if len(vis) < 4:
        erro("poucos quadros para montar a sala (mínimo 4)")
    vis = np.stack(vis)                                                    # (N,H,W,3)
    msk = np.stack(msk)                                                    # (N,H,W) True = coberto pela pessoa
    livre = ~msk
    cont = livre.sum(axis=0)
    plano = np.zeros((H, W, 3), np.uint8)
    faixa = 160
    for y in range(0, H, faixa):
        v = vis[:, y:y + faixa].astype(np.float32)
        v[msk[:, y:y + faixa]] = np.nan
        with np.errstate(all="ignore"):
            med = np.nanmedian(v, axis=0)
        plano[y:y + faixa] = np.nan_to_num(med, nan=0).astype(np.uint8)
    buraco = cont == 0
    pct = float(buraco.mean() * 100)
    if buraco.any():
        # OpenCV inpaint em baixa resolução (1/6: o buraco vira um preenchimento liso, sem os raios do TELEA em tela cheia),
        # ampliado e colado só dentro do buraco, com a borda suavizada; um TELEA curto fecha a franja.
        grande = cv2.dilate(buraco.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
        mini = cv2.resize(plano, (W // 6, H // 6), interpolation=cv2.INTER_AREA)
        mm = (cv2.resize(grande, (W // 6, H // 6), interpolation=cv2.INTER_AREA) > 0).astype(np.uint8) * 255
        mini = cv2.inpaint(mini, cv2.dilate(mm, np.ones((3, 3), np.uint8)), 6, cv2.INPAINT_NS)
        cheio = cv2.resize(mini, (W, H), interpolation=cv2.INTER_CUBIC)
        suave = cv2.GaussianBlur(grande.astype(np.float32) / 255, (0, 0), 6)[..., None]
        plano = (plano * (1 - suave) + cheio * suave + 0.5).astype(np.uint8)
    Path(saida).parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(saida), cv2.cvtColor(plano, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_PNG_COMPRESSION, 6])
    # caixa do buraco (onde a pessoa nunca saiu), para a escala não passar dela sem aviso
    ys, xs = np.nonzero(buraco)
    caixa = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if buraco.any() else None
    info = {"buraco_pct": round(pct, 2), "caixa_buraco": caixa, "quadros": int(len(vis))}
    Path(saida).with_suffix(".json").write_text(json.dumps(info), encoding="utf-8")
    print(f"✓ vertigem: sala limpa de {len(vis)} quadros -> {saida} · buraco por inpaint {pct:.1f}% da imagem (limite {limite:g}%)")
    if pct > limite and not forcar:
        print(f"✗ vertigem NÃO ENTRA neste bruto: a pessoa cobre {pct:.0f}% da sala em todos os quadros (o preenchimento viraria mancha). "
              "Use --forcar só para ver a folha.", file=sys.stderr)
        info["fora"] = True
    return info


def hash_arquivo(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("efeito", choices=["codigo-na-tela", "vertigem"])
    ap.add_argument("--bruto", required=True)
    ap.add_argument("--recorte")
    ap.add_argument("--de", type=float, default=0.0)
    ap.add_argument("--de-recorte", type=float, default=None)
    ap.add_argument("--dur", type=float, required=True)
    ap.add_argument("--marca")
    ap.add_argument("--saida", required=True)
    ap.add_argument("--limite", type=float, default=12.0, help="vertigem: % máximo de sala que a pessoa esconde em todos os quadros")
    ap.add_argument("--forcar", action="store_true")
    a = ap.parse_args()
    dr = a.de if a.de_recorte is None else a.de_recorte
    if a.efeito == "codigo-na-tela":
        if not a.marca:
            erro("codigo-na-tela pede --marca (o código sai nas cores da marca)")
        codigo_na_tela(a.bruto, a.recorte, a.de, dr, a.dur, a.marca, a.saida)
    else:
        if not a.recorte:
            erro("vertigem pede --recorte")
        info = sala_limpa(a.bruto, a.recorte, a.de, dr, a.dur, a.saida, limite=a.limite, forcar=a.forcar)
        if info.get("fora"):
            sys.exit(2)


if __name__ == "__main__":
    main()
