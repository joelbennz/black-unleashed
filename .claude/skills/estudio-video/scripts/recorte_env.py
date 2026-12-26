"""Ambiente do recorte da pessoa (texto atrás da pessoa) no cofre do aluno: o Python, a pasta do modelo e o download.

Substitui, no pacote, o que o recorte_janela.py, o direcao.py e o render_nativo.py pegavam do módulo de terceiro do cofre
interno: aqui o recorte roda no Python do próprio editor (~/.estudio-video/venv, com onnxruntime) e o modelo
RobustVideoMatting (resnet50, ~105 MB) é baixado UMA vez do GitHub oficial do autor na primeira vez que um vídeo pede
texto atrás da pessoa. O modelo não vai no pacote (licença GPL-3.0 do autor: só é baixado e usado, nunca redistribuído).

O download NÃO é automático (o dono ainda decide). Quem baixa é a pessoa, de propósito, com
    ~/.estudio-video/venv/bin/python .claude/skills/estudio-video/scripts/recorte_env.py --baixar
Sem o modelo (ou sem onnxruntime), tem_recorte() é falso: o direcao_auto.py ignora --com-atras e o portão (nota.py e o plano
do protocolo.py) não cobra texto atrás da pessoa, como no modo básico. As outras travas valem iguais.
"""
import os
import sys
import urllib.request
from pathlib import Path

AMBIENTE = Path(os.environ.get("ESTUDIO_VIDEO_HOME", Path.home() / ".estudio-video"))
RVM_MODELO = "rvm_resnet50_fp32.onnx"
RVM_URL = "https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/" + RVM_MODELO
RVM_MIN_BYTES = 90_000_000   # o arquivo oficial tem ~107 MB; menor que isso é download quebrado
# O arquivo oficial da versão v1.0.0, medido em 18/11/2027. O download só é aceito se bater com os dois.
RVM_BYTES = 107_479_165
RVM_SHA256 = "25db300fcb6ee27f941a1b52c97856e8d1f13c7f35817f81a612f89af0e8a85c"


def utf8_stdio():
    """O terminal do Windows usa cp1252: imprimir aspas curvas ou acento quebraria."""
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def models_dir():
    d = AMBIENTE / "modelos"
    d.mkdir(parents=True, exist_ok=True)
    return str(d)


def _modelo_ok():
    alvo = AMBIENTE / "modelos" / RVM_MODELO
    return alvo.exists() and alvo.stat().st_size >= RVM_MIN_BYTES


def tem_recorte():
    """Recorte da pessoa pronto nesta máquina: modelo baixado e onnxruntime no ambiente do editor."""
    if not _modelo_ok():
        return False
    import importlib.util
    if importlib.util.find_spec("onnxruntime"):
        return True
    import subprocess
    py = AMBIENTE / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    return py.exists() and subprocess.run([str(py), "-c", "import onnxruntime"], capture_output=True).returncode == 0


def _baixar(url, destino):
    """Baixa para destino. O Python do python.org no Mac vem sem certificados e a conexão segura falha:
    nesse caso usa os certificados do próprio sistema (a mesma saída do instalar.py)."""
    import shutil
    import ssl
    import urllib.error
    req = urllib.request.Request(url, headers={"User-Agent": "black-unleashed-editor"})
    try:
        resp = urllib.request.urlopen(req, timeout=120)
    except urllib.error.URLError as e:
        if not isinstance(getattr(e, "reason", None), ssl.SSLCertVerificationError):
            raise
        ca = next((c for c in ("/etc/ssl/cert.pem", "/etc/ssl/certs/ca-certificates.crt") if os.path.isfile(c)), None)
        if not ca:
            raise
        resp = urllib.request.urlopen(req, timeout=120, context=ssl.create_default_context(cafile=ca))
    with resp, open(destino, "wb") as f:
        shutil.copyfileobj(resp, f)


def modelo_rvm(baixar=False):
    """Caminho do modelo. Só baixa com baixar=True (o --baixar abaixo); senão para com a instrução."""
    alvo = Path(models_dir()) / RVM_MODELO
    if alvo.exists() and alvo.stat().st_size >= RVM_MIN_BYTES:
        return str(alvo)
    if not baixar:
        sys.exit("✖ texto atrás da pessoa: o modelo do recorte não está nesta máquina. Para usar, rode uma vez\n"
                 f"  {Path(sys.executable).name} {Path(__file__).resolve()} --baixar\n"
                 "  (baixa ~105 MB do GitHub oficial do autor, licença GPL-3.0). Sem ele, faça o vídeo sem texto atrás.")
    print(f"· baixando o modelo do recorte da pessoa (~105 MB, uma vez só): {RVM_URL}", flush=True)
    tmp = alvo.with_suffix(".parcial")
    try:
        _baixar(RVM_URL, tmp)
    except Exception as e:  # noqa: BLE001
        sys.exit(f"✖ não consegui baixar o modelo do recorte ({e}). Confira a internet e rode de novo; "
                 "sem ele, faça o vídeo sem texto atrás da pessoa.")
    if tmp.stat().st_size < RVM_MIN_BYTES:
        tmp.unlink(missing_ok=True)
        sys.exit("✖ o download do modelo do recorte veio incompleto. Rode de novo.")
    import hashlib
    h = hashlib.sha256()
    with open(tmp, "rb") as arq:
        for bloco in iter(lambda: arq.read(1 << 20), b""):
            h.update(bloco)
    if tmp.stat().st_size != RVM_BYTES or h.hexdigest() != RVM_SHA256:
        tmp.unlink(missing_ok=True)
        sys.exit("✖ o arquivo baixado não é o modelo oficial do recorte (tamanho ou sha256 diferente). Não instalei. "
                 "Rode de novo; se repetir, fale com o suporte e faça o vídeo sem texto atrás da pessoa.")
    tmp.replace(alvo)
    return str(alvo)


def python_do_recorte():
    """O Python do editor, se tiver onnxruntime e scipy (o preparar_ambiente instala; Mac Intel e alguns Windows não têm)."""
    py = AMBIENTE / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not py.exists():
        sys.exit("✖ falta o ambiente do editor (~/.estudio-video/venv). Veja reference/ambiente.md.")
    import subprocess
    r = subprocess.run([str(py), "-c", "import onnxruntime, scipy"], capture_output=True)
    if r.returncode != 0:
        sys.exit("✖ o recorte da pessoa precisa do onnxruntime no ambiente do editor, e ele não está instalado nesta máquina.\n"
                 f"  Tente: uv pip install --python \"{py}\" onnxruntime scipy\n"
                 "  Se não houver versão para esta máquina, faça o vídeo sem texto atrás da pessoa (o resto do editor funciona).")
    return str(py)


if __name__ == "__main__":
    utf8_stdio()
    if "--baixar" in sys.argv:
        print(f"ok  modelo do recorte em {modelo_rvm(baixar=True)}")
    else:
        print(f"recorte da pessoa {'pronto' if tem_recorte() else 'não instalado'} · para instalar: recorte_env.py --baixar")
