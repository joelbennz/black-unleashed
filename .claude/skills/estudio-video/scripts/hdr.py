"""HDR do iPhone (HLG ou PQ, BT.2020, 10 bits) -> SDR BT.709, sem zscale (o ffmpeg do Mac não tem).

Por quê: o iPhone grava em HDR por padrão. Sem conversão o vídeo sai marcado como HLG/BT.2020, o player (e o Chrome do
hyperframes) mostram lavado/estourado. Isto vale para TODO cliente que gravar no iPhone.

Como: uma LUT 3D (cubo 65³) gerada aqui com numpy faz, por pixel, curva inversa HLG (ou PQ) -> luz de cena -> OOTF do
HLG (gama 1,2 a 1000 nits) -> relativo ao branco de referência de 203 nits -> joelho suave nos realces (tanh, preserva
matiz) -> gamut BT.2020 -> BT.709 -> OETF BT.709. O ffmpeg só aplica a LUT (`lut3d`, tetraédrico, 16 bits).

Uso na linha de comando:
  python hdr.py detecta <video>            imprime "hlg", "pq" ou "sdr"
  python hdr.py filtro <video>             imprime o trecho de -vf (vazio se já for SDR)
  python hdr.py converte <entrada> <saida> converte para um mp4 SDR BT.709 (h264 de hardware)
Como módulo: `from hdr import tipo_hdr, filtro_sdr, tags_bt709`.
"""
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

AMBIENTE = Path(os.environ.get("ESTUDIO_VIDEO_HOME", Path.home() / ".estudio-video"))
N = 65
BRANCO_REF = 235.0       # nits do branco difuso (BT.2408)
LW = 1000.0              # pico de referência do HLG
JOELHO = 0.5
TETO = 0.97             # o realce mais forte chega a 97% (não estoura o céu)
TAGS_BT709 = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]


def tags_bt709():
    return list(TAGS_BT709)


def marca_bt709(arquivo):
    """Marca o mp4 como BT.709 sem recodificar (bitstream h264 + contêiner). Para exports do hyperframes, que saem com
    color_primaries=unknown. Devolve True se marcou."""
    import tempfile
    arquivo = Path(arquivo)
    tmp = arquivo.with_name(arquivo.stem + ".tag709.mp4")
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(arquivo), "-c", "copy",
                        "-bsf:v", "h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0",
                        *TAGS_BT709, "-movflags", "+faststart", str(tmp)], capture_output=True, text=True)
    if r.returncode != 0 or not tmp.exists():
        return False
    tmp.replace(arquivo)
    return True


def _sonda(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=color_transfer,color_primaries,color_space,pix_fmt", "-of", "default=nw=1", str(video)],
                       capture_output=True, text=True)
    return dict(l.split("=", 1) for l in r.stdout.splitlines() if "=" in l)


def tipo_hdr(video):
    """'hlg', 'pq' ou 'sdr' (pela marca de transferência do primeiro fluxo de vídeo)."""
    t = _sonda(video).get("color_transfer", "")
    return {"arib-std-b67": "hlg", "smpte2084": "pq"}.get(t, "sdr")


def eh_hdr_ou_fora_do_padrao(video):
    """Para o portão: o export tem que estar marcado BT.709 nas três marcas (matriz, primárias, transferência). HDR, 'unknown'
    ou qualquer outra coisa reprova."""
    s = _sonda(video)
    motivos = []
    for k in ("color_space", "color_primaries", "color_transfer"):
        v = s.get(k, "")
        if v != "bt709":
            motivos.append(f"{k}={v or 'ausente'}" + (" (HDR)" if v in ("arib-std-b67", "smpte2084") else ""))
    return motivos


def _hlg_inv(e):
    a = 0.17883277
    b = 1 - 4 * a
    c = 0.5 - a * np.log(4 * a)
    return np.where(e <= 0.5, e * e / 3.0, (np.exp((e - c) / a) + b) / 12.0)


def _pq_para_nits(e):
    m1, m2 = 2610 / 16384, 2523 / 4096 * 128
    c1, c2, c3 = 3424 / 4096, 2413 / 4096 * 32, 2392 / 4096 * 32
    p = np.power(np.clip(e, 0, 1), 1 / m2)
    return 10000.0 * np.power(np.maximum(p - c1, 0) / (c2 - c3 * p), 1 / m1)


M_2020_709 = np.array([[1.6605, -0.5876, -0.0728], [-0.1246, 1.1329, -0.0083], [-0.0182, -0.1006, 1.1187]])


# parâmetros do tonemap (calibrados contra o tonemap da própria Apple: o mesmo iPhone tem que dar a mesma cara)
PARAMS = {"ref": BRANCO_REF, "joelho": JOELHO, "teto": TETO, "sat": 0.93, "gama": 1.0, "pret": 0.0, "ootf": 0.2}


def transforma(rgb, tipo, P=None):
    """rgb (N,3) em [0,1], HLG/PQ BT.2020 codificado -> SDR BT.709 codificado (N,3)."""
    P = {**PARAMS, **(P or {})}
    if tipo == "pq":
        rel = _pq_para_nits(rgb) / P["ref"]
    else:
        esc = _hlg_inv(rgb)
        ys = esc @ np.array([0.2627, 0.6780, 0.0593])
        rel = (LW * np.power(np.maximum(ys, 1e-9), P["ootf"]))[:, None] * esc / P["ref"]
    lum = rel @ np.array([0.2627, 0.6780, 0.0593])
    rel = lum[:, None] + (rel - lum[:, None]) * P["sat"]
    j, t = P["joelho"], P["teto"]
    comp = np.where(lum <= j, lum, j + (t - j) * np.tanh((lum - j) / max(1e-6, t - j)))
    rel = rel * (comp / np.maximum(lum, 1e-9))[:, None]
    lin = np.clip(rel @ M_2020_709.T, 0.0, 1.0)
    v = np.where(lin < 0.018, 4.5 * lin, 1.099 * np.power(lin, 0.45) - 0.099)
    v = np.clip(v, 0, 1) ** P["gama"]                         # gama > 1 escurece os meios-tons
    if P["pret"] > 0:
        v = np.clip((v - P["pret"]) / (1 - P["pret"]), 0, 1)
    return np.clip(v, 0, 1)


# Curva de luma ajustada contra o tonemap da APPLE (AVAssetImageGenerator num HLG do iPhone, 6 quadros, 240 mil pixels, erro
# médio 0,03): luma de cena (BT.709, linear) -> luma codificada. Quase a OETF do 709 sem realce; é o que o iPhone mostra.
CURVA_X = [0.0, 0.00046, 0.00157, 0.00379, 0.00768, 0.01304, 0.02215, 0.0317, 0.05376, 0.07706, 0.10948, 0.15652,
           0.22119, 0.31578, 0.45143, 0.53706, 0.63443, 0.77413, 0.86109, 1.0]
CURVA_Y = [0.0, 0.0303, 0.0582, 0.0869, 0.1188, 0.1505, 0.1905, 0.2227, 0.2804, 0.3288, 0.3808, 0.4401,
           0.5131, 0.6046, 0.7071, 0.7654, 0.8242, 0.9034, 0.9464, 1.0]
SAT_APPLE = 0.937


def transforma_apple(rgb, tipo, sat=SAT_APPLE, curva=None):
    """HLG/PQ BT.2020 codificado -> SDR BT.709 codificado, no estilo do tonemap da Apple (o mesmo iPhone, a mesma cara)."""
    cx, cy = curva or (CURVA_X, CURVA_Y)
    if tipo == "pq":
        esc = _pq_para_nits(rgb) / 1000.0
    else:
        esc = _hlg_inv(rgb)
    l709 = np.clip(esc @ M_2020_709.T, 0, None)
    w709 = np.array([0.2126, 0.7152, 0.0722])
    l = l709 @ w709
    alvo = np.interp(np.clip(l, 0, 1), cx, cy)
    mix = l[:, None] + (l709 - l[:, None]) * sat
    ratio = np.clip(mix, 0, None) / np.maximum(l, 1e-6)[:, None]
    return np.clip(np.clip(ratio, 0, 16) ** 0.45 * alvo[:, None], 0, 1)


def _cubo(tipo, P=None):
    g = np.linspace(0.0, 1.0, N)
    b, gr, r = np.meshgrid(g, g, g, indexing="ij")        # cubo .cube: R varia mais rápido
    rgb = np.stack([r, gr, b], axis=-1).reshape(-1, 3)
    return transforma(rgb, tipo, P) if P is not None else transforma_apple(rgb, tipo)


def arquivo_lut(tipo):
    AMBIENTE.mkdir(parents=True, exist_ok=True)
    p = AMBIENTE / f"{tipo}-para-sdr-709-apple-v4.cube"
    if not p.exists():
        v = _cubo(tipo)
        with open(p.with_suffix(".tmp"), "w") as f:
            f.write(f"TITLE \"{tipo} para SDR BT.709\"\nLUT_3D_SIZE {N}\n")
            np.savetxt(f, v, fmt="%.6f")
        p.with_suffix(".tmp").replace(p)
    return p


def caminho_filtro(p):
    """Caminho seguro como valor de opção de filtro do ffmpeg (lut3d=file=), também no Windows: o ':' de 'C:'
    partia a opção (#3103). Mesma regra do escape_filter_path da ffmpeg-skill: barra normal, ':' e aspa com
    dois níveis de escape (o grafo e o filtro leem o valor), ',;[]' com um."""
    s = str(p).replace("\\", "/").replace(":", "\\\\:").replace("'", "\\\\\\'")
    for ch in ",;[]":
        s = s.replace(ch, "\\" + ch)
    return s


def filtro_sdr(video):
    """Trecho de -vf que leva o vídeo HDR a SDR BT.709 (yuv420p, tv). '' se o vídeo já é SDR.
    O arquivo da LUT fica em ~/.estudio-video (caminho sem espaço)."""
    t = tipo_hdr(video)
    if t == "sdr":
        return ""
    lut = arquivo_lut(t)
    return (f"scale=in_color_matrix=bt2020:in_range=tv:flags=accurate_rnd+full_chroma_int,format=gbrp16le,"
            f"lut3d=file={caminho_filtro(lut)}:interp=tetrahedral,"
            f"scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p,"
            f"setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv")


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    cmd, v = sys.argv[1], sys.argv[2]
    if cmd == "detecta":
        print(tipo_hdr(v))
    elif cmd == "filtro":
        print(filtro_sdr(v))
    elif cmd == "converte":
        f = filtro_sdr(v) or "format=yuv420p"
        sys.path.insert(0, str(Path(__file__).parent))
        from modo import codec_h264
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-vf", f, *codec_h264("20M", 16),
                            *TAGS_BT709, "-c:a", "copy", sys.argv[3]])
        sys.exit(r.returncode)


if __name__ == "__main__":
    main()
