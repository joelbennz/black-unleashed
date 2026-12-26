"""Modo da máquina: completo, intermediário ou básico. Decide o que o editor pode pedir ao computador.

  completo       Mac Apple (M1+) com 16 GB ou mais: tudo como sempre (hyperframes quando o plano pede, recorte RVM na
                 GPU/Neural Engine, encoder de hardware). É o comportamento antigo: nada muda neste modo.
  intermediario  PC/Mac médio: motor nativo (ffmpeg) sempre, recorte leve só em trechos curtos (texto atrás da pessoa
                 até 2,5 s, RVM na CPU com resolução menor), encoder por software (libx264), até 2 vídeos ao mesmo tempo.
  basico         PC fraco: corte, legenda, zoom/punch-in, sons e textos; SEM recorte (nem fundo, nem texto atrás);
                 encoder por software; 1 vídeo de cada vez; transcrição no Groq se houver chave, senão Whisper "small"
                 no próprio computador (faster-whisper).

Quem manda, nesta ordem:
  1. --modo na linha de comando (lote_criativos.py, montar.py) ou ESTUDIO_MODO no ambiente (o lote passa aos filhos);
  2. ~/.estudio-video/modo.txt (gravado por `python modo.py --gravar <modo>`: o "trocar modo" de um comando);
  3. detectar_maquina.py do instalador, se achado: ESTUDIO_DETECTAR=<caminho>, ou ao lado deste arquivo, ou
     ~/.estudio-video/detectar_maquina.py. Contrato: `python detectar_maquina.py --json` imprime {"modo": "..."};
  4. a regra de reserva abaixo (`regra_local`), igual à do plano do Diretor de Tecnologia.

Uso:  python modo.py              mostra o modo, de onde veio e o perfil
      python modo.py --gravar basico|intermediario|completo|auto   (auto apaga a escolha gravada)
"""
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

MODOS = ("completo", "intermediario", "basico")
APELIDOS = {"intermediário": "intermediario", "básico": "basico", "medio": "intermediario", "médio": "intermediario",
            "fraco": "basico", "forte": "completo"}
AMBIENTE = Path(os.environ.get("ESTUDIO_VIDEO_HOME", Path.home() / ".estudio-video"))
ARQ_MODO = AMBIENTE / "modo.txt"

PERFIS = {
    "completo": {"motor": None, "recorte": "livre", "recorte_max_s": None, "rvm_ratio": None, "encoder": "hardware",
                 "x264_preset": "veryfast", "whisper_local": "small", "paralelo_max": 4, "texto_atras_obrigatorio": True},
    "intermediario": {"motor": "nativo", "recorte": "curto", "recorte_max_s": 2.5, "rvm_ratio": 0.25, "encoder": "software",
                      "x264_preset": "veryfast", "whisper_local": "small", "paralelo_max": 2, "texto_atras_obrigatorio": True},
    "basico": {"motor": "nativo", "recorte": "nao", "recorte_max_s": 0, "rvm_ratio": None, "encoder": "software",
               "x264_preset": "veryfast", "whisper_local": "small", "paralelo_max": 1, "texto_atras_obrigatorio": False},
}


def normaliza(m):
    m = (m or "").strip().lower()
    m = APELIDOS.get(m, m)
    if m not in MODOS:
        sys.exit(f"✖ modo \"{m}\" não existe (use completo, intermediario ou basico)")
    return m


def _ram_gb():
    try:
        if sys.platform == "darwin":
            return int(subprocess.run(["sysctl", "-n", "hw.memsize"], capture_output=True, text=True).stdout) / 2**30
        if sys.platform.startswith("linux"):
            return os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 2**30
        if sys.platform == "win32":
            import ctypes

            class M(ctypes.Structure):
                _fields_ = [("l", ctypes.c_ulong), ("c", ctypes.c_ulong), ("total", ctypes.c_ulonglong),
                            ("a", ctypes.c_ulonglong), ("b", ctypes.c_ulonglong), ("d", ctypes.c_ulonglong),
                            ("e", ctypes.c_ulonglong), ("f", ctypes.c_ulonglong), ("g", ctypes.c_ulonglong)]
            m = M(); m.l = ctypes.sizeof(M)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
            return m.total / 2**30
    except Exception:
        pass
    return 0.0


def regra_local():
    """Reserva quando o detectar_maquina.py não está: Apple Silicon com 16 GB+ = completo; 8+ núcleos e 12 GB+ =
    intermediário (o completo no Windows com NVIDIA é da v1.1); o resto = básico."""
    ram, nucleos = _ram_gb(), os.cpu_count() or 2
    apple = sys.platform == "darwin" and getattr(platform, "mac" + "hine")() == "arm64"
    if apple and ram >= 15.5:
        return "completo", f"Apple Silicon, {ram:.0f} GB"
    if nucleos >= 8 and ram >= 11.5:
        return "intermediario", f"{nucleos} núcleos, {ram:.0f} GB"
    return "basico", f"{nucleos} núcleos, {ram:.0f} GB"


def _detector():
    cands = [os.environ.get("ESTUDIO_DETECTAR"), Path(__file__).with_name("detectar_maquina.py"), AMBIENTE / "detectar_maquina.py"]
    for c in cands:
        if c and Path(c).exists():
            return Path(c)
    return None


def resolve(forcado=None):
    """(modo, origem)."""
    if forcado:
        return normaliza(forcado), "--modo"
    if os.environ.get("ESTUDIO_MODO"):
        return normaliza(os.environ["ESTUDIO_MODO"]), "ESTUDIO_MODO"
    if ARQ_MODO.exists() and ARQ_MODO.read_text(encoding="utf-8").strip():
        return normaliza(ARQ_MODO.read_text(encoding="utf-8")), str(ARQ_MODO)
    det = _detector()
    if det:
        try:
            r = subprocess.run([sys.executable, str(det), "--json"], capture_output=True, text=True, timeout=60)
            return normaliza(json.loads(r.stdout)["modo"]), det.name
        except Exception as e:  # detector quebrado não pode parar a edição: cai na regra local
            print(f"  ⚠ {det.name} falhou ({e}); uso a regra local", file=sys.stderr)
    m, porque = regra_local()
    return m, f"regra local ({porque})"


def modo_atual(forcado=None):
    return resolve(forcado)[0]


def perfil(forcado=None):
    m = modo_atual(forcado)
    return {"modo": m, **PERFIS[m]}


# ------------------------------------------------------------------ encoder de vídeo
_ENCODERS = None


def _tem_encoder(nome):
    global _ENCODERS
    if _ENCODERS is None:
        try:
            _ENCODERS = subprocess.run(["ffmpeg", "-hide_banner", "-encoders"], capture_output=True, text=True).stdout
        except OSError:
            _ENCODERS = ""
    return nome in _ENCODERS


def codec_h264(bitrate_hw="14M", crf=18, preset=None, perf=None):
    """Argumentos de vídeo do ffmpeg. Modo completo: VideoToolbox (Mac) se existir, senão libx264 — como era.
    Intermediário e básico: sempre libx264 (encoder por software: anda em qualquer PC e não depende de driver)."""
    p = perf or perfil()
    if p["encoder"] == "hardware" and os.environ.get("ESTUDIO_CORTE_X264") != "1" and _tem_encoder("h264_videotoolbox"):
        return ["-c:v", "h264_videotoolbox", "-b:v", bitrate_hw, "-allow_sw", "1", "-profile:v", "high"]
    return ["-c:v", "libx264", "-preset", preset or p["x264_preset"], "-crf", str(crf)]


# ------------------------------------------------------------------ o que o plano pode pedir neste modo
def filtra_plano(plano, perf=None):
    """Tira do plano o que o modo não aguenta. Devolve (plano, avisos). No completo devolve o plano intacto."""
    p = perf or perfil()
    if p["modo"] == "completo":
        return plano, []
    avisos, cenas = [], []
    for c in plano.get("cenas", []):
        t = c.get("tipo")
        if t == "fundo" or (t == "camada_atras" and p["recorte"] == "nao"):
            avisos.append(f"modo {p['modo']}: cena '{t}' tirada (sem recorte da pessoa neste modo)")
            continue
        if t == "camada_atras" and p["recorte_max_s"]:
            de, ate = c.get("de"), c.get("ate")
            if isinstance(de, (int, float)) and isinstance(ate, (int, float)) and ate - de > p["recorte_max_s"]:
                c = {**c, "ate": round(de + p["recorte_max_s"], 2)}
                avisos.append(f"modo {p['modo']}: texto atrás da pessoa encurtado para {p['recorte_max_s']} s (recorte leve)")
        cenas.append(c)
    return {**plano, "cenas": cenas}, avisos


def main():
    a = sys.argv[1:]
    if a[:1] == ["--gravar"] and len(a) == 2:
        AMBIENTE.mkdir(parents=True, exist_ok=True)
        if a[1] == "auto":
            ARQ_MODO.unlink(missing_ok=True)
            print("✓ escolha apagada: o modo volta a ser detectado pela máquina")
        else:
            ARQ_MODO.write_text(normaliza(a[1]) + "\n", encoding="utf-8")
            print(f"✓ modo gravado: {normaliza(a[1])} ({ARQ_MODO})")
        return
    m, origem = resolve()
    p = PERFIS[m]
    print(f"modo={m} · origem: {origem}")
    print(f"  motor: {p['motor'] or 'o que o plano pedir'} · recorte: {p['recorte']}"
          + (f" (até {p['recorte_max_s']} s)" if p["recorte"] == "curto" else "")
          + f" · encoder: {codec_h264(perf={'modo': m, **p})[1]} · até {p['paralelo_max']} vídeo(s) ao mesmo tempo")
    nuvem = bool(os.environ.get("GROQ_API_KEY"))
    try:
        import faster_whisper  # noqa: F401
        local = True
    except ImportError:
        local = False
    print(f"  transcrição: {'Groq (chave achada)' if nuvem else 'sem chave do Groq'} · Whisper local "
          f"'{p['whisper_local']}': {'instalado' if local else 'não instalado (preparar_ambiente.sh instala)'}")
    if not shutil.which("ffmpeg"):
        print("  ✖ ffmpeg não achado no PATH")


if __name__ == "__main__":
    main()
