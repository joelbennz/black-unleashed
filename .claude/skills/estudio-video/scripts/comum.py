"""Funções comuns do estudio-video: caminhos, ffmpeg, onda do áudio e leitura/escrita de JSON."""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

SKILL = Path(__file__).resolve().parent.parent
AMBIENTE = Path(os.environ.get("ESTUDIO_VIDEO_HOME", Path.home() / ".estudio-video"))
SR = 16000          # taxa da onda de análise
JANELA = 0.010      # 10 ms por janela de energia
W, H, FPS = 1080, 1920, 30
ZONA_SEGURA = (140, 230, 940, 1530)   # x0, y0, x1, y1 no quadro 1080x1920


def cofre():
    """Raiz do cofre: a skill mora em <cofre>/.claude/skills/estudio-video."""
    return SKILL.parent.parent.parent


def _real(v):
    """Caminho do config: "05-Midia/..." vai para a pasta da chave midia_dir (caminhos.py); relativo, ao cofre."""
    from caminhos import real
    return real(v, cofre())


def banco():
    """Pasta do Banco-Estudio (sons, trilhas, 3D, objetos e o catálogo).
    Ordem: ESTUDIO_BANCO no ambiente (teste) → linha "banco_midia: <caminho>" em <cofre>/_Sistema/config.md
    (caminho relativo ao cofre). Sem banco, para com uma mensagem clara."""
    import re
    if os.environ.get("ESTUDIO_BANCO"):
        b = Path(os.environ["ESTUDIO_BANCO"]).expanduser()
    else:
        cfg = cofre() / "_Sistema" / "config.md"
        if not cfg.exists():
            sys.exit(f"✖ não achei o banco de mídia: falta {cfg} com a linha \"banco_midia: 05-Midia/Banco-Estudio\" (o banco fica em Bancos/Banco-Estudio, na pasta de mídia).")
        m = re.search(r"^\s*-?\s*banco_midia\s*:\s*`?([^`\n]+?)`?\s*$", cfg.read_text(encoding="utf-8"), re.M)
        if not m:
            sys.exit(f"✖ {cfg} não tem a linha \"banco_midia: <pasta>\" (ex.: 05-Midia/Banco-Estudio).")
        b = _real(m.group(1).strip())
    if not (b / "catalogo" / "sons.json").exists():
        sys.exit(f"✖ o banco de mídia em {b} está vazio ou incompleto (falta catalogo/sons.json). "
                 f"Confira a linha banco_midia do _Sistema/config.md ou peça ao Claude: \"baixa o banco de mídia\".")
    return b


PREMIUM_PADRAO = "05-Midia/Banco-Premium"   # nome lógico; mora em Bancos/Banco-Premium, na pasta de mídia


def banco_premium():
    """Pasta do Banco-Premium (sons de sound design, transições, overlays, texturas, molduras, LUTs), ou None.
    Ordem: ESTUDIO_BANCO_PREMIUM no ambiente (teste) → linha "banco_premium: <caminho>" em <cofre>/_Sistema/config.md
    → o lugar padrão (Bancos/Banco-Premium, na pasta de mídia).
    É opcional: sem ele a skill usa só o Banco-Estudio."""
    import re
    if os.environ.get("ESTUDIO_SEM_PREMIUM") == "1":      # teste A/B: só o banco antigo
        return None
    if os.environ.get("ESTUDIO_BANCO_PREMIUM"):
        b = Path(os.environ["ESTUDIO_BANCO_PREMIUM"]).expanduser()
    else:
        cfg = cofre() / "_Sistema" / "config.md"
        m = re.search(r"^\s*-?\s*banco_premium\s*:\s*`?([^`\n]+?)`?\s*$", cfg.read_text(encoding="utf-8"), re.M) if cfg.exists() else None
        # sem a linha no config (instalação anterior), vale o lugar padrão: Bancos/Banco-Premium, na pasta de mídia
        b = _real(m.group(1).strip() if m else PREMIUM_PADRAO)
    return b if (b / "catalogo" / "sons.json").exists() else None


def catalogo(nome):
    """Itens de um catálogo (sons, trilhas, 3d, objetos, efeitos, luts), com o caminho absoluto em "caminho".
    O Banco-Premium (só em instalação antiga) vem primeiro, depois o Banco-Estudio; "banco" diz de qual."""
    itens = []
    for rotulo, b in (("premium", banco_premium()), ("estudio", banco())):
        arq = b / "catalogo" / f"{nome}.json" if b else None
        if not arq or not arq.exists():
            continue
        for i in json.loads(arq.read_text(encoding="utf-8"))["itens"]:
            i["caminho"], i["banco"] = str(b / i["arquivo"]), rotulo
            itens.append(i)
    return itens


def roda(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.exit(f"✖ falhou: {' '.join(map(str, cmd[:6]))}...\n{r.stderr[-1500:]}")
    return r


def tem_video(caminho):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=codec_type",
                        "-of", "csv=p=0", str(caminho)], capture_output=True, text=True)
    return "video" in r.stdout


def arquivo_do_corte(proj):
    """corte.mp4 (vídeo) ou corte.m4a (só áudio), conforme o corte.json."""
    proj = Path(proj)
    c = proj / "corte.json"
    if c.exists():
        return proj / json.loads(c.read_text(encoding="utf-8")).get("arquivo", "corte.mp4")
    return proj / "corte.mp4"


def info_video(caminho):
    r = roda(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(caminho)])
    d = json.loads(r.stdout)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    num, den = v["r_frame_rate"].split("/")
    # o iPhone grava vários blocos (DOVI, matriz de exibição com a rotação, ambiente de visualização sem ela):
    # vale o primeiro que traz a rotação; antes o último bloco zerava o valor e o vídeo em pé era lido deitado (#3103)
    rot = 0
    for sd in v.get("side_data_list", []) or []:
        if "rotation" in sd:
            rot = int(round(float(sd["rotation"] or 0)))
            break
    else:
        try:
            rot = int((v.get("tags") or {}).get("rotate", 0) or 0)
        except ValueError:
            rot = 0
    return {"dur": float(d["format"]["duration"]), "w": int(v["width"]), "h": int(v["height"]),
            "fps": float(num) / float(den), "rot": rot}


def tamanho_na_tela(caminho):
    """Largura e altura como o vídeo aparece (celular grava deitado e marca a rotação de 90°)."""
    v = info_video(caminho)
    if abs(v["rot"]) % 180 == 90:
        return v["h"], v["w"]
    return v["w"], v["h"]


def confere_vertical(caminho, tolerancia=0.02):
    """Para tudo se o vídeo não for 9:16: esticar para 1080x1920 deformaria a imagem."""
    w, h = tamanho_na_tela(caminho)
    if abs((w / h) / (W / H) - 1) <= tolerancia:
        return
    forma = "deitado" if w > h else "quadrado" if w == h else "em pé, mas não 9:16"
    sys.exit(f"✖ o vídeo está {forma} ({w}×{h}) e este formato precisa de 9:16 (como 1080×1920).\n"
             f"  Esticar deformaria a imagem, então parei sem gerar nada.\n"
             f"  Grave em pé ou recorte o vídeo para 9:16 antes.")


def le_onda(caminho, sr=SR):
    """Áudio mono em float32 na taxa de análise."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(caminho), "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                       capture_output=True)
    if r.returncode != 0:
        sys.exit(f"✖ não consegui ler o áudio de {caminho}")
    return np.frombuffer(r.stdout, dtype=np.float32)


def energia_db(onda, sr=SR, janela=JANELA):
    """Energia RMS em dBFS por janela de 10 ms."""
    n = int(sr * janela)
    k = len(onda) // n
    blocos = onda[: k * n].reshape(k, n)
    rms = np.sqrt(np.mean(blocos ** 2, axis=1) + 1e-12)
    return 20 * np.log10(rms + 1e-9)


def piso_de_ruido(db):
    """Estimativa do ruído de fundo (percentil baixo) e do nível da fala (percentil alto)."""
    return float(np.percentile(db, 10)), float(np.percentile(db, 90))


def le_json(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def grava_json(p, dados):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")


def norm(txt):
    import unicodedata
    t = unicodedata.normalize("NFD", str(txt).lower())
    return "".join(c for c in t if c.isalnum() and not unicodedata.combining(c))
