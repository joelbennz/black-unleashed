#!/usr/bin/env python3
"""
video_to_text.py: pipeline universal vídeo → markdown estruturado.

FLUXO
  fonte (arquivo local | URL)
    ├─ [se URL] yt-dlp: tenta LEGENDAS primeiro (grátis, instantâneo) → descarrega o vídeo
    ├─ ÁUDIO   ffmpeg → opus 24 kbps mono → Groq whisper-large-v3-turbo
    ├─ VISUAL  vídeo → Gemini File API → lê slides/telas/quadro nativamente
    └─ FUSÃO   transcrição + visual → um markdown, no perfil pedido

PORQUÊ curl E NÃO urllib
  Em várias máquinas (medido neste Mac) o Python não tem trust store própria e
  qualquer HTTPS quebra com SSL: CERTIFICATE_VERIFY_FAILED. O curl usa a do
  sistema e existe em macOS, Linux e Windows 10+. É a escolha portátil.

PORQUÊ NÃO HÁ SELEÇÃO DE FRAMES
  Foram medidas 4 heurísticas para escolher "os slides" de um vídeo real:
    intervalo fixo 15s → 6 quadros (perde slides)
    detecção de cena    → 47 (apanha TRANSIÇÕES, não estados)
    recorte + cena     → 45 (o layout não é fixo)
    1fps + mpdecimate  → 247 de 254 (a pessoa se move: todo o quadro difere)
  Só OCR+dedup-por-texto deu um número útil (37), mas depende de OCR nativo do
  macOS: não é portátil. Enviar o vídeo inteiro ao Gemini custa o mesmo que
  enviar 1 fps de frames e elimina o problema. Por isso: sem seleção.

Uso:
    python3 video_to_text.py <fonte> [--perfil estudo|trabalho|bruto]
                                     [--idioma es] [--no-visual] [--out DIR]
                                     [--cookies-from-browser chrome]
"""
import argparse
import base64
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

GROQ_URL = "https://api.groq.com/openai/v1/audio/transcriptions"
GROQ_MODEL = "whisper-large-v3-turbo"
GEMINI_BASE = "https://generativelanguage.googleapis.com"
# ⚠️ Alias "latest", não versão fixa: o gemini-2.5-flash-lite APARECE em /models mas
# devolve 404 "no longer available to new users" no generateContent (medido 08/08/2027).
# Listado ≠ utilizável. O alias resolve sempre para um modelo que a conta PODE usar.
GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-flash-lite-latest")
GROQ_MAX_MB = 24  # limite real 25 (free) / 100 (dev); margem de segurança

# ── OpenRouter: fallback dos DOIS provedores (Groq e Gemini) ────────────────
# Porquê existe: o free tier do Groq e do Gemini devolve 429 ao fim de ~14 vídeos
# por hora (medido em uso real, lote de 22 vídeos): e um lote a meio fica sem saída.
# ⚠️ O OpenRouter NÃO tem endpoint de transcrição: o áudio vai num chat multimodal
# (`input_audio`). Só os modelos de OPENROUTER_TS_MODELS (Voxtral) tentam timestamps,
# e o guard os aceita ou descarta por execução; nos demais a resposta é texto corrido.
# Verificado no catálogo em 10/08/2027: 36 modelos aceitam áudio; 236 aceitam imagem.
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
# AUDITORIA MEDIDA (10/08/2027, 14 modelos, áudio de 29 s com termos
# técnicos em espanhol e WER com números normalizados: ver references/PROVEDORES.md):
#   openai/gpt-audio           WER 0.0%  ·  2.3 s  ·  493 tokens  ·  $2.50/M  ← vencedor (hoje alternativa)
#   google/gemini-3-flash-prev WER 0.0%  ·  2.9 s  ·  929 tokens  ·  $0.50/M  (é *preview*)
#   google/gemini-2.5-flash    WER 10.8% ·  2.2 s  ·  950 tokens  (empatava com o Groq)
#   nvidia/nemotron…:free      WER 100% : devolveu SEM-FALA a um áudio COM fala
# Critério: 0% de erro + modelo ESTÁVEL (não-preview; a skill já foi mordida por um
# modelo que desapareceu) + menos tokens = menos risco de teto. O preço é irrelevante
# num caminho que só corre quando o primário já falhou.
# DEFAULT ATUAL (edição-aluno): Voxtral, não o gpt-audio da tabela acima:
# em PT (o público desta edição) saiu impecável
# nos testes, devolve timestamps reais QUANDO o guard aprova, e custa ~25× menos que
# o gpt-audio. Para conteúdo técnico em ES/matemática, gpt-audio é a alternativa
# (mais fiel no conteúdo; nunca em timestamps: ele os fabrica).
OPENROUTER_ASR_MODEL = os.environ.get("OPENROUTER_ASR_MODEL", "mistralai/voxtral-small-24b-2507")
# Auditado no mesmo lote, com um frame nas CONDIÇÕES REAIS do pipeline (JPEG q4,
# 1024 px) e 7 verificações objetivas (fórmula, intervalo semiaberto, código Python,
# subíndices, coordenadas): flash-lite 7/7 em 3.5 s por $0.10/M: igualou modelos 5×
# mais caros e ganhou-lhes em latência. Mantido: a auditoria confirmou a escolha.
OPENROUTER_VISION_MODEL = os.environ.get("OPENROUTER_VISION_MODEL", "google/gemini-2.5-flash-lite")
# frames amostrados para a camada visual (o vídeo inteiro não se envia: nem todos
# os modelos o aceitam, e em base64 é banda desperdiçada)
OPENROUTER_FRAMES = int(os.environ.get("OPENROUTER_FRAMES", "16"))

# ── OpenAI: 2º elo da cadeia de ÁUDIO (decisão 12/08/2027) ──────────────────
# Papel: primário PAGO quando o free do Groq esgota (429) ou falta, o Groq não
# tem upgrade pago, e quem tem volume precisa de um teto que cresça. O endpoint
# é o MESMO formato do Groq (multipart + verbose_json) ⇒ timestamps REAIS.
# whisper-1 é o ÚNICO modelo OpenAI com verbose_json (medido 12/08: a família
# 4o-transcribe devolve só texto; gpt-transcribe deu 42% de erro; o 4o-mini
# mistura idiomas: "In esta classe… quando x tende"). $0.006/min = $0.36/h.
OPENAI_ASR_URL = "https://api.openai.com/v1/audio/transcriptions"
OPENAI_ASR_MODEL = os.environ.get("OPENAI_ASR_MODEL", "whisper-1")

# Modelos OR cujos timestamps podem ser REAIS (alinhador, não estimativa).
# gpt-audio NUNCA entra aqui: 3/3 execuções fabricaram a linha do tempo
# (monótona e falsa: terminava em 16s num áudio de 22,65s). O guard decide
# POR EXECUÇÃO: o próprio voxtral comprimiu a timeline 2,6× numa de duas
# corridas a 6 min (verdade-terreno pelo alinhador do Groq).
OPENROUTER_TS_MODELS = set(filter(None, os.environ.get(
    "OPENROUTER_TS_MODELS", "mistralai/voxtral-small-24b-2507").split(",")))


# ─────────────────────────────────────────────────────────── utilitários ────
def log(msg):
    print(f"  {msg}", file=sys.stderr, flush=True)


def die(msg, code=1):
    print(f"\n❌ {msg}\n", file=sys.stderr)
    sys.exit(code)


def run(cmd, **kw):
    """Executa e devolve stdout. Levanta com stderr legível.
    ⚠️ A mensagem de erro de uma API vem no STDOUT e o stderr traz só o código: juntar
    os dois, senão o motivo real perde-se (medido: um 401 do OpenRouter chegava como
    'curl falhou (22)', sem dizer que a chave era inválida)."""
    # curl e yt-dlp devolvem UTF-8. Sem dizer isso, o Python do Windows lia em cp1252 e a transcrição saía com os
    # acentos trocados ("aí" virava "aÃ"); o que não for UTF-8 (yt-dlp.exe em cp1252) é trocado, não derruba.
    kw.setdefault("encoding", "utf-8")
    kw.setdefault("errors", "replace")
    p = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if p.returncode != 0:
        detalhe = (p.stderr.strip() or "")[:300]
        corpo = (p.stdout.strip() or "")[:400]
        raise RuntimeError(f"{cmd[0]} falhou ({p.returncode}): {detalhe}"
                           + (f" | corpo: {corpo}" if corpo else ""))
    return p.stdout


def need(tool, install_hint):
    if not shutil.which(tool):
        die(f"'{tool}' não encontrado.\n   Instalar: {install_hint}")


def curl_json(args):
    """curl → JSON. Erros de API vêm no corpo, não no exit code: verificar sempre.
    O código HTTP é pedido com `-w` e conferido aqui, em vez de `--fail-with-body`:
    essa opção só existe do curl 7.76 em diante, e o Windows 10 traz o 7.55 no
    System32 (pedido #1916: 'option --fail-with-body: is unknown'). O `-w` existe
    em qualquer curl. O erro mantém o formato antigo ('curl falhou (22)… | corpo:')."""
    # o "\n" vai como barra e n: quem o troca por quebra de linha é o próprio curl
    try:
        out = run(["curl", "-sS", "-w", "\\n%{http_code}", *args])
    except RuntimeError as e:
        # sem conexão, o curl escreve o código 000: não é corpo de resposta
        raise RuntimeError(str(e).replace(" | corpo: 000", "")) from None
    out, _, codigo = out.rpartition("\n")
    if codigo.strip().isdigit() and int(codigo) >= 400:
        raise RuntimeError(f"curl falhou (22): a API respondeu com o erro {codigo.strip()}"
                           + (f" | corpo: {out.strip()[:400]}" if out.strip() else ""))
    try:
        return json.loads(out)
    except json.JSONDecodeError:
        raise RuntimeError(f"resposta não-JSON: {out[:400]}")


def duracao_s(media):
    """Duração em segundos via ffprobe. 0.0 se não se conseguir ler."""
    try:
        return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", str(media)]).strip())
    except Exception:
        return 0.0


def openrouter_chat(corpo, workdir, etapa):
    """POST ao OpenRouter. Devolve (texto, usage). Erros vêm no corpo, não no exit code."""
    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        raise RuntimeError("OPENROUTER_API_KEY não definida: não há fallback configurado")
    f = workdir / f"or_{etapa}.json"
    f.write_text(json.dumps(corpo), encoding="utf-8")
    try:
        r = curl_json(["-X", "POST", OPENROUTER_URL,
                       "-H", f"Authorization: Bearer {key}",
                       "-H", "Content-Type: application/json",
                       "-H", "X-Title: video-to-text",
                       "--data-binary", f"@{f}"])
    except RuntimeError as e:
        # 4xx/5xx: o corpo já vem no texto da exceção (ver run): extrair a mensagem
        m = re.search(r'"message"\s*:\s*"([^"]+)"', str(e))
        raise RuntimeError(f"OpenRouter: {m.group(1) if m else str(e)[:300]}")
    if "error" in r:
        e = r["error"]
        raise RuntimeError(f"OpenRouter: {e.get('message', e) if isinstance(e, dict) else e}")
    try:
        return r["choices"][0]["message"]["content"], r.get("usage", {})
    except (KeyError, IndexError):
        raise RuntimeError(f"resposta inesperada do OpenRouter: {json.dumps(r)[:400]}")


def is_url(s):
    return s.startswith(("http://", "https://"))


# ────────────────────────────────────────────────── camada 0 · aquisição ────
def fetch_source(fonte, workdir, cookies_browser=None, quer_visual=True, idioma=None):
    """Devolve (caminho_video_ou_None, legendas_ou_None, metadados)."""
    if not is_url(fonte):
        p = Path(fonte).expanduser()
        if not p.exists():
            die(f"arquivo não encontrado: {p}")
        return p, None, {"titulo": p.stem, "origem": str(p)}

    need("yt-dlp", "brew install yt-dlp  ·  pipx install yt-dlp  ·  winget install yt-dlp")
    base = ["yt-dlp", "--no-update", "--no-playlist"]
    if cookies_browser:
        base += ["--cookies-from-browser", cookies_browser]

    meta = {}
    try:
        info = json.loads(run([*base, "--dump-single-json", "--skip-download", fonte]))
        meta = {
            "titulo": info.get("title", "video"),
            "origem": fonte,
            "canal": info.get("uploader") or info.get("channel"),
            "duracao_s": info.get("duration"),
            "data": info.get("upload_date"),
        }
        info_lang = info.get("language")
    except RuntimeError as e:
        log(f"⚠️  metadados indisponíveis ({str(e)[:120]})")
        meta = {"titulo": "video", "origem": fonte}
        info_lang = None

    # LEGENDAS PRIMEIRO: grátis, instantâneas e melhores que ASR quando humanas.
    #
    # ⚠️ A ORDEM DE PREFERÊNCIA DE IDIOMA NÃO É OPCIONAL. Um vídeo pode ter
    # legendas em 40 línguas; `--sub-langs all` + ordem alfabética escolhe
    # ÁRABE (ar) para um vídeo em inglês: e o pipeline "tem sucesso" com o
    # conteúdo errado, que é a pior falha possível: silenciosa e plausível.
    preferidos = [x for x in (idioma, (info_lang or "").split("-")[0], "en") if x]
    legendas = None
    subdir = workdir / "subs"
    subdir.mkdir(exist_ok=True)
    for flag, tipo in (("--write-subs", "humanas"), ("--write-auto-subs", "automáticas")):
        try:
            run([*base, flag, "--sub-langs", ",".join(preferidos) or "en",
                 "--sub-format", "vtt", "--skip-download",
                 "-o", str(subdir / "s.%(ext)s"), fonte])
        except RuntimeError:
            continue
        vtts = list(subdir.glob("*.vtt"))
        if not vtts:
            continue
        escolhida = None
        for pref in preferidos:                      # respeitar a ordem pedida
            for v in vtts:
                if re.search(rf"\.{re.escape(pref)}(-[\w-]+)?\.vtt$", v.name):
                    escolhida = v
                    break
            if escolhida:
                break
        if not escolhida:
            log(f"⚠️  nenhuma legenda em {preferidos}: ignorando e usando ASR")
            for v in vtts:
                v.unlink()
            continue
        legendas = {"texto": vtt_para_texto(escolhida.read_text(encoding="utf-8", errors="replace")),
                    "tipo": tipo, "arquivo": escolhida.name}
        log(f"✓ legendas {tipo} ({escolhida.name}): ASR desnecessário")
        break

    video = None
    # Descarregar se: (a) precisamos da imagem, ou (b) vamos precisar de ASR.
    # Só legendas HUMANAS dispensam o áudio: as automáticas são piores que o
    # whisper-large-v3-turbo, e a skill prefere transcrever. Sem esta condição,
    # `--no-visual` + legendas automáticas deixava o pipeline sem arquivo de áudio.
    precisa_asr = (legendas is None) or (legendas["tipo"] != "humanas")
    if quer_visual or precisa_asr:
        fmt = "bv*+ba/b" if quer_visual else "ba/b"  # só-áudio poupa banda e tempo
        log("↓ a descarregar…")
        run([*base, "-f", fmt, "-o", str(workdir / "src.%(ext)s"), fonte])
        cand = [p for p in workdir.glob("src.*") if p.suffix != ".part"]
        if not cand:
            die("yt-dlp não produziu arquivo. Conteúdo privado? Tentar --cookies-from-browser")
        video = cand[0]
    return video, legendas, meta


def vtt_para_texto(vtt):
    """VTT → texto corrido. Remove timestamps, tags <c>, karaoke e duplicados.

    ⚠️ Desescapar HTML ANTES de filtrar: o YouTube serve `--&gt;` em vez de `-->`,
    e sem isto linhas de timestamp entram no texto final como se fossem fala."""
    vtt = html.unescape(vtt)
    linhas, anterior = [], None
    for ln in vtt.splitlines():
        if not ln.strip() or "-->" in ln:
            continue
        if ln.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")):
            continue
        ln = re.sub(r"<[^>]+>", "", ln).strip()
        if ln and ln != anterior:
            linhas.append(ln)
            anterior = ln
    return " ".join(linhas)


# ──────────────────────────────────────────────────── camada 1 · o áudio ────
def extrair_audio(video, workdir):
    """opus 24 kbps mono: 1 h ≈ 10,5 MB: cabe no limite de 25 MB sem chunking.
    (medido: wav 16k = 115 MB/h · flac = 60 MB/h · opus 24k = 10,5 MB/h)"""
    need("ffmpeg", "brew install ffmpeg  ·  apt install ffmpeg  ·  winget install ffmpeg")
    saida = workdir / "audio.opus"
    run(["ffmpeg", "-v", "error", "-i", str(video), "-vn", "-ac", "1",
         "-c:a", "libopus", "-b:a", "24k", str(saida), "-y"])
    return saida


def dividir_audio(audio, workdir, max_mb=GROQ_MAX_MB):
    """Só necessário acima de ~2 h. Segmenta por tempo, com margem."""
    mb = audio.stat().st_size / 1e6
    if mb <= max_mb:
        return [audio]
    dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                     "-of", "csv=p=0", str(audio)]).strip())
    seg = int(dur * (max_mb * 0.9) / mb)
    log(f"⚠️  {mb:.0f} MB > {max_mb} MB: dividindo em blocos de {seg//60} min")
    d = workdir / "chunks"
    d.mkdir(exist_ok=True)
    run(["ffmpeg", "-v", "error", "-i", str(audio), "-f", "segment",
         "-segment_time", str(seg), "-c", "copy", str(d / "c%03d.opus"), "-y"])
    return sorted(d.glob("c*.opus"))


def transcrever_local(audio, idioma=None):
    """Fallback offline: SÓ Apple Silicon (mlx-whisper). Mesmo modelo que a Groq serve.
    Medido num M5 Pro: 36,6 s para 253,9 s de áudio (~7x tempo real).
    Numa máquina sem GPU Apple isto é ordens de grandeza mais lento: não é o caminho
    principal, é a saída para quem não tem chave ou não quer que o áudio saia daqui."""
    try:
        import mlx_whisper
    except ImportError:
        die("modo --local pede o mlx-whisper (só Apple Silicon).\n"
            "   pip install mlx-whisper\n"
            "   Noutra máquina: usar GROQ_API_KEY.")
    log("transcrição LOCAL (mlx-whisper large-v3-turbo): nada sai desta máquina")
    r = mlx_whisper.transcribe(str(audio),
                               path_or_hf_repo="mlx-community/whisper-large-v3-turbo",
                               language=idioma)
    segs = r.get("segments", [])
    return {"segments": [{"start": x.get("start"), "text": x.get("text", "")} for x in segs],
            "text": r.get("text", ""),
            "duration": (segs[-1].get("end", 0) if segs else 0)}


PROMPT_ASR_OR = (
    "Transcreve integralmente este áudio, palavra por palavra, no idioma original.\n"
    "Devolve APENAS a transcrição: sem preâmbulo, sem resumo, sem comentários teus,\n"
    "sem marcas de tempo e sem identificar quem fala.\n"
    "Mantém a pontuação natural e os termos técnicos exatamente como são ditos.\n"
    "Se o áudio NÃO contiver fala humana (silêncio, música, ruído, tom puro), responde\n"
    "com uma única linha: SEM-FALA: e nada mais. NUNCA inventes frases de cortesia.")


TS_VOX = re.compile(r"\[\s*(?:(\d+)m)?(\d+)s(?:(\d+)ms)?\s*-\s*(?:(\d+)m)?(\d+)s(?:(\d+)ms)?\s*\]")

def parsear_timestamps(txt, duracao):
    """Converte a resposta com marcas em `segments`. Devolve [] se as marcas não
    merecerem confiança: e aí o chamador mantém o comportamento honesto atual
    (texto corrido + aviso). O guard é DUPLO, e julga pelo FIM do último trecho:
      (a) monotonia dos inícios;
      (b) encaixe do último FIM na duração real (±15% ou ±5s): porque as duas
          timelines fabricadas medidas (gpt-audio 3/3; voxtral a 6 min, 1/2)
          eram PERFEITAMENTE monótonas. Monotonia sozinha aceita mentira."""
    spans = []
    pos = 0
    for m in TS_VOX.finditer(txt):
        ini = int(m.group(1) or 0)*60 + int(m.group(2)) + int(m.group(3) or 0)/1000
        fim = int(m.group(4) or 0)*60 + int(m.group(5)) + int(m.group(6) or 0)/1000
        spans.append([ini, fim, m.start(), m.end()])
    if not spans:
        return []
    inicios = [x[0] for x in spans]
    if any(b < a for a, b in zip(inicios, inicios[1:])):
        log("  ↳ marcas fora de ordem: descartadas (estimativa, não alinhamento)")
        return []
    ultimo_fim = spans[-1][1]
    if duracao and abs(ultimo_fim - duracao) > max(0.15 * duracao, 5):
        log(f"  ↳ timeline não encaixa ({ultimo_fim:.0f}s vs {duracao:.0f}s reais), "
            "marcas descartadas (linha do tempo fabricada/comprimida)")
        return []
    segs = []
    for i, (ini, fim, _, fim_m) in enumerate(spans):
        fim_txt = spans[i+1][2] if i+1 < len(spans) else len(txt)
        trecho = txt[fim_m:fim_txt].strip()
        if trecho:
            segs.append({"start": ini, "end": fim, "text": trecho})
    return segs


def cortar_repeticao(texto, n=6):
    """Degeneração por repetição (medida nas DUAS camadas): a partir de n linhas
    idênticas consecutivas, nada é conconfiável: cortar e declarar."""
    linhas = texto.splitlines()
    seguidas, corte = 1, None
    for i in range(1, len(linhas)):
        if linhas[i].strip() and linhas[i] == linhas[i-1]:
            seguidas += 1
            if seguidas >= n:
                corte = i - n + 1
                break
        else:
            seguidas = 1
    if corte is None:
        return texto, False
    return "\n".join(linhas[:corte + 1]) + (
        "\n\n> ⚠️ **Saída cortada aqui:** o modelo entrou em repetição "
        "(linhas idênticas consecutivas). A partir deste ponto nada era "
        "conconfiável: nem contagens, nem valores."), True


def transcrever_openai(audio, idioma=None):
    """2º elo do áudio: mesmo formato do Groq (multipart + verbose_json) ⇒
    timestamps reais. whisper-1: em PT saiu perfeito nos testes; em ES-matemática
    tropeça em coeficiente ("dos coseno"→"de coseno", 2/2): por isso o Groq
    (large-v3-turbo) continua 1º elo enquanto o free entregar."""
    key = os.environ.get("OPENAI_API_KEY")
    # o Groq aceita opus; a OpenAI NÃO (400 "Invalid file format": medido 12/08).
    # Formatos aceites: mp3/wav/ogg/m4a/flac/webm ⇒ transcodificar o opus.
    audio = Path(audio)
    if audio.suffix.lower() not in (".mp3", ".wav", ".m4a", ".flac", ".ogg", ".webm"):
        mp3 = audio.with_suffix(".oa.mp3")
        run(["ffmpeg", "-v", "error", "-i", str(audio), "-ac", "1", "-b:a", "32k",
             str(mp3), "-y"])
        audio = mp3
    args = ["-H", f"Authorization: Bearer {key}",
            "-F", f"file=@{audio}", "-F", f"model={OPENAI_ASR_MODEL}",
            "-F", "response_format=verbose_json"]
    if idioma:
        args += ["-F", f"language={idioma}"]
    r = curl_json([*args, OPENAI_ASR_URL])
    if "error" in r:
        e = r["error"]
        raise RuntimeError(f"OpenAI: {e.get('message', e) if isinstance(e, dict) else e}")
    return r


def transcrever_openrouter(audio, workdir, idioma=None):
    """Emergência do áudio. O OpenRouter não tem endpoint de transcrição: o áudio vai
    num chat multimodal. Se o modelo está em OPENROUTER_TS_MODELS (o Voxtral default),
    pede marcas de tempo e o guard as valida; reprovadas ou modelo fora da lista, volta
    texto corrido. O documento declara essa perda (mesma disciplina da camada visual:
    nunca apresentar incompleto como completo)."""
    need("ffmpeg", "brew install ffmpeg  ·  apt install ffmpeg")
    # opus não consta dos formatos aceites (`wav`/`mp3`/`flac`): transcodificar
    mp3 = workdir / (Path(audio).stem + ".or.mp3")
    run(["ffmpeg", "-v", "error", "-i", str(audio), "-ac", "1", "-b:a", "32k",
         str(mp3), "-y"])
    b64 = base64.b64encode(mp3.read_bytes()).decode()
    quer_ts = OPENROUTER_ASR_MODEL in OPENROUTER_TS_MODELS
    if quer_ts:
        instr = ("Transcreva integralmente este áudio, palavra por palavra, NO IDIOMA "
                 "ORIGINAL: não traduza." +
                 (f" O idioma do áudio é '{idioma}'." if idioma else "") +
                 "\nPrefixe CADA FRASE (não cada palavra) com a marca de tempo real "
                 "de início e fim, no formato [ XmYsZms - XmYsZms ].\n"
                 "Devolva APENAS a transcrição com as marcas: sem preâmbulo, sem resumo.\n"
                 "Se o áudio NÃO contiver fala humana, responda com uma única linha: "
                 "SEM-FALA: e nada mais.")
    else:
        instr = PROMPT_ASR_OR + (f"\nO idioma do áudio é '{idioma}'." if idioma else "")
    # top_p:1 obrigatório: sem ele, modelos com greedy sampling estrito (Voxtral)
    # devolvem 400 "top_p must be 1": foi o que escondeu o melhor candidato na
    # 1ª auditoria. Inócuo para os demais (medido: WER idêntico no gpt-audio).
    corpo = {"model": OPENROUTER_ASR_MODEL, "temperature": 0, "top_p": 1,
             "messages": [{"role": "user", "content": [
                 {"type": "text", "text": instr},
                 {"type": "input_audio", "input_audio": {"data": b64, "format": "mp3"}}]}]}
    log(f"  ↳ OpenRouter ASR ({OPENROUTER_ASR_MODEL}, {mp3.stat().st_size/1e6:.1f} MB)")
    txt, uso = openrouter_chat(corpo, workdir, "asr")
    if uso:
        log(f"  ↳ {uso.get('total_tokens', '?')} tokens")
    limpo = (txt or "").strip()
    # ⚠️ Um LLM a transcrever pode ALUCINAR onde o Whisper devolveria vazio: um teste com
    # tom senoidal puro devolveu "Obrigado por ter vindo." (10/08/2027, flash-lite).
    # ⚠️ MAS é ESTOCÁSTICO, não é propriedade do modelo: repetido 3× com outro áudio mudo,
    # os 4 modelos testados (incl. o mesmo flash-lite) devolveram SEM-FALA. O marcador
    # reduz o risco; não o elimina. Mesma disciplina do SEM-CONTEUDO-VISUAL.
    if "SEM-FALA" in limpo and len(limpo) < 40:
        log("  ↳ o modelo não encontrou fala neste áudio")
        limpo = ""
    limpo, cortado = cortar_repeticao(limpo)
    if cortado:
        log("  ↳ ⚠️ repetição degenerada detectada: saída cortada com aviso")
    dur = duracao_s(audio)
    if quer_ts and limpo:
        segs = parsear_timestamps(limpo, dur)
        if segs:
            log(f"  ↳ ✓ timestamps reais aceitos pelo guard ({len(segs)} trechos)")
            texto_puro = " ".join(sg["text"] for sg in segs)
            return {"segments": segs, "text": texto_puro, "duration": dur}
        limpo = "\n".join(l for l in limpo.splitlines() if not TS_VOX.search(l)) or \
                TS_VOX.sub("", limpo).strip()
    return {"segments": [], "text": limpo, "duration": dur}


def transcrever(audio, workdir, idioma=None, local=False):
    """Cadeia de ÁUDIO (arquitetura por papéis, 12/08/2027):
      1º Groq      : free até o teto; melhor conteúdo medido (large-v3-turbo)
      2º OpenAI    : primário PAGO (whisper-1, timestamps reais); assume quando
                       o free esgota ou falta: o Groq não tem plano pago
      3º OpenRouter: emergência (raramente usada; guard decide os timestamps)
    Devolve (resultado, provedor). O provedor vai para o cabeçalho do documento."""
    if local:
        return transcrever_local(audio, idioma), "mlx-whisper local"

    tem_groq = bool(os.environ.get("GROQ_API_KEY"))
    tem_oa = bool(os.environ.get("OPENAI_API_KEY"))
    tem_or = bool(os.environ.get("OPENROUTER_API_KEY"))
    if not (tem_groq or tem_oa or tem_or):
        die("Nenhuma rota de áudio configurada: a skill precisa de PELO MENOS UMA destas chaves:\n"
            "   • GROQ_API_KEY        (free generoso: https://console.groq.com/keys)\n"
            "   • OPENAI_API_KEY      (pago, timestamps reais: https://platform.openai.com/api-keys)\n"
            "   • OPENROUTER_API_KEY  (emergência/rota única: https://openrouter.ai/keys)\n"
            "   Alternativa sem chave (só Apple Silicon): --local\n"
            "   Guia: CONFIGURACAO.md · diagnóstico: scripts/check_setup.py")

    if tem_groq:
        args = ["-H", f"Authorization: Bearer {os.environ['GROQ_API_KEY']}",
                "-F", f"file=@{audio}", "-F", f"model={GROQ_MODEL}",
                "-F", "response_format=verbose_json"]
        if idioma:
            args += ["-F", f"language={idioma}"]
        try:
            r = curl_json([*args, GROQ_URL])
            if "error" in r:
                raise RuntimeError(f"Groq: {r['error'].get('message', r['error'])}")
            return r, "Groq"
        except RuntimeError as e:
            if not (tem_oa or tem_or):
                raise
            log(f"⚠️  Groq falhou ({str(e)[:110]})")

    if tem_oa:
        try:
            if not tem_groq:
                log("ℹ️  sem GROQ_API_KEY: áudio pelo primário pago (OpenAI)")
            else:
                log("   assumindo o elo pago: OpenAI…")
            r = transcrever_openai(audio, idioma)
            return r, f"OpenAI {OPENAI_ASR_MODEL}"
        except RuntimeError as e:
            if not tem_or:
                raise
            log(f"⚠️  OpenAI falhou ({str(e)[:110]})")

    log("   emergência: OpenRouter…")
    r = transcrever_openrouter(audio, workdir, idioma)
    rotulo = "OpenRouter" if r.get("segments") else "OpenRouter (sem timestamps)"
    return r, rotulo

# ─────────────────────────────────────────────────── camada 2 · o visual ────
PROMPT_VISUAL = """Analisa este vídeo e extrai TUDO o que aparece no TELA, não o que é dito.

Devolve markdown com uma seção por estado visual distinto:

### [mm:ss] <título do que está na tela, NO IDIOMA DO VÍDEO>
<conteúdo exato: fórmulas em LaTeX ($...$), código em bloco com a linguagem,
 texto de slides verbatim, dados de tabelas, descrição de gráficos e diagramas>

REGRAS
- Fórmulas SEMPRE em LaTeX. Nunca as descrever por palavras.
- LaTeX APENAS para expressões matemáticas. Valores monetários, números de negócio e texto de interface: texto simples.
- Código verbatim, com indentação preservada.
- Ignorar quem fala, cenário, logotipos e transições. Só conteúdo.
- Se a tela revelar conteúdo por etapas, registrar o ESTADO FINAL completo de cada etapa.
- Trechos sem conteúdo na tela (só pessoas a falar): OMITIR a seção. Não criar seções vazias.
- APENAS se o vídeo INTEIRO não tiver nenhum conteúdo na tela, responder com uma única
  linha: SEM-CONTEUDO-VISUAL: e nada mais. Nunca usar esse marcador dentro de uma seção.
"""


def preparar_para_upload(video, workdir):
    """Vídeo local pesado → re-encode 720p/CRF30 antes do upload.
    Medido em teste real: 380 MB de 1080p50 para 4m32s de vídeo; o Gemini amostra ~1 fps
    em resolução baixa, portanto o original é banda pura desperdiçada, o upload
    dominava o tempo total (2m43 de corrida, quase tudo upload). Abaixo de 80 MB
    não vale o custo do re-encode."""
    mb = video.stat().st_size / 1e6
    if mb < 80:
        return video
    comp = workdir / "upload.mp4"
    log(f"⚙️  {mb:.0f} MB → a comprimir para upload (720p, sem áudio)…")
    try:
        run(["ffmpeg", "-v", "error", "-i", str(video), "-an",
             "-vf", "scale=-2:720,fps=8", "-c:v", "libx264",
             "-preset", "veryfast", "-crf", "30", str(comp), "-y"])
    except RuntimeError as e:
        log(f"⚠️  compressão falhou ({str(e)[:80]}): envio o original")
        return video
    log(f"✓ {comp.stat().st_size/1e6:.0f} MB para upload")
    return comp


def gemini_upload(video, key):
    """File API resumable. Devolve o URI do arquivo."""
    tamanho = video.stat().st_size
    mime = {"mp4": "video/mp4", "mov": "video/quicktime", "webm": "video/webm",
            "mkv": "video/x-matroska", "avi": "video/x-msvideo"}.get(
        video.suffix.lstrip(".").lower(), "video/mp4")

    # 25/08: o corpo da resposta era descartado com -o /dev/null e o erro só mostrava
    # cabeçalhos, um "HTTP 400" mudo. A causa vinha escrita no corpo ("User location is
    # not supported for the API use", restrição geográfica da File API). O corpo fica agora.
    cab = run(["curl", "-sS", "-D", "-", "-X", "POST",
               f"{GEMINI_BASE}/upload/v1beta/files?key={key}",
               "-H", "X-Goog-Upload-Protocol: resumable",
               "-H", "X-Goog-Upload-Command: start",
               "-H", f"X-Goog-Upload-Header-Content-Length: {tamanho}",
               "-H", f"X-Goog-Upload-Header-Content-Type: {mime}",
               "-H", "Content-Type: application/json",
               "-d", json.dumps({"file": {"display_name": video.stem}})])
    m = re.search(r"[Xx]-[Gg]oog-[Uu]pload-[Uu][Rr][Ll]:\s*(\S+)", cab)
    if not m:
        det = ""
        if "location is not supported" in cab:
            det = ("\n>>> CAUSA CONHECIDA: restrição geográfica da File API do Gemini."
                   "\n>>> Desligar o túnel/VPN e repetir. (O generateContent de TEXTO responde"
                   "\n>>> 200 mesmo assim: testá-lo NÃO serve para excluir esta hipótese.)")
        raise RuntimeError(f"sem upload URL. Resposta completa:\n{cab[:900]}{det}")

    log(f"↑ enviando {tamanho/1e6:.0f} MB ao Gemini…")
    r = curl_json(["-X", "POST", m.group(1),
                   "-H", f"Content-Length: {tamanho}",
                   "-H", "X-Goog-Upload-Offset: 0",
                   "-H", "X-Goog-Upload-Command: upload, finalize",
                   "--data-binary", f"@{video}"])
    f = r.get("file", r)
    nome, uri = f.get("name"), f.get("uri")

    # O arquivo fica PROCESSING até o Gemini o indexar: usá-lo antes disso falha.
    for _ in range(60):
        st = curl_json([f"{GEMINI_BASE}/v1beta/{nome}?key={key}"])
        estado = st.get("state", "")
        if estado == "ACTIVE":
            return uri
        if estado == "FAILED":
            raise RuntimeError(f"Gemini rejeitou o vídeo: {st}")
        time.sleep(3)
    raise RuntimeError("o vídeo ficou em PROCESSING mais de 3 min")


def extrair_frames(video, workdir, n=None):
    """Amostra n frames uniformemente e devolve [(segundo, arquivo)].
    Uniforme e não por mudança de cena, de propósito: com amostragem uniforme o
    INSTANTE de cada frame é conhecido e pode ir no prompt: com detecção de cena
    o modelo receberia imagens sem saber quando ocorrem, e os títulos [mm:ss] sairiam
    inventados. Custo: um slide que dure menos que o intervalo pode escapar (ver §fallback
    no SKILL.md; subir com OPENROUTER_FRAMES)."""
    n = n or OPENROUTER_FRAMES
    dur = duracao_s(video)
    if dur <= 0:
        return []
    d = workdir / "frames"
    d.mkdir(exist_ok=True)
    passo = dur / n
    saida = []
    for i in range(n):
        t = i * passo + passo / 2          # meio do intervalo: evita cortes/transições
        f = d / f"f{i:03d}.jpg"
        try:
            run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(video),
                 "-frames:v", "1", "-vf", "scale=1024:-2", "-q:v", "4", str(f), "-y"])
        except Exception:
            continue
        if f.exists() and f.stat().st_size > 0:
            saida.append((t, f))
    return saida


def ler_visual_openrouter(video, workdir):
    """Fallback do Gemini. Envia FRAMES, não o vídeo: nem todos os modelos aceitam
    vídeo e em base64 seria banda desperdiçada. Devolve (texto|None, motivo)."""
    frames = extrair_frames(video, workdir)
    if not frames:
        raise RuntimeError("não foi possível extrair frames do vídeo")
    conteudo = [{"type": "text", "text": PROMPT_VISUAL + (
        f"\n\nIMPORTANTE: recebes {len(frames)} FRAMES amostrados do vídeo em ordem "
        "cronológica: não o vídeo inteiro. Antes de cada imagem vem o seu instante real. "
        "Usa EXACTAMENTE esses instantes nos títulos [mm:ss]; nunca inventes outros. "
        "Se dois frames seguidos mostrarem a mesma tela, faz UMA só seção.")}]
    for t, f in frames:
        conteudo.append({"type": "text", "text": f"[{hhmmss(t)}]"})
        conteudo.append({"type": "image_url", "image_url": {
            "url": "data:image/jpeg;base64," + base64.b64encode(f.read_bytes()).decode()}})
    corpo = {"model": OPENROUTER_VISION_MODEL, "temperature": 0,
             "messages": [{"role": "user", "content": conteudo}]}
    mb = sum(f.stat().st_size for _, f in frames) / 1e6
    log(f"  ↳ OpenRouter visual ({OPENROUTER_VISION_MODEL}, {len(frames)} frames, {mb:.1f} MB)")
    txt, uso = openrouter_chat(corpo, workdir, "visual")
    if uso:
        log(f"  ↳ {uso.get('total_tokens', '?')} tokens")
    limpo = (txt or "").strip()
    if "SEM-CONTEUDO-VISUAL" in limpo and len(limpo) < 60:
        return None, "sem-conteudo"
    limpo = "\n".join(l for l in limpo.splitlines() if "SEM-CONTEUDO-VISUAL" not in l)
    limpo, cortado = cortar_repeticao(limpo)
    if cortado:
        log("  ↳ ⚠️ repetição degenerada na leitura visual: cortada com aviso")
    return limpo, "ok"


def ler_visual(video, workdir):
    """Devolve (texto|None, motivo, fonte). O MOTIVO é obrigatório: "não olhei" e "não há nada"
    produzem ambos None e significam coisas opostas. Dizer 'sem conteúdo na tela' quando
    a camada nem correu é exatamente a falha silenciosa que esta skill existe para evitar.
    A FONTE diz-se pela mesma razão: o fallback lê uma amostra de frames, não o vídeo."""
    tem_or = bool(os.environ.get("OPENROUTER_API_KEY"))
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        if tem_or:
            log("⚠️  GEMINI_API_KEY ausente: camada visual pelo OpenRouter (frames)")
            t, m = ler_visual_openrouter(video, workdir)
            return t, m, "openrouter-frames"
        log("⚠️  GEMINI_API_KEY ausente: camada visual NÃO CORREU")
        return None, "sem-chave", None
    try:
        t, m = _ler_visual_gemini(video, workdir, key)
        return t, m, "gemini"
    except RuntimeError as e:
        if not tem_or:
            raise
        log(f"⚠️  Gemini falhou ({str(e)[:120]})")
        log("   tentando OpenRouter (frames) como fallback…")
        t, m = ler_visual_openrouter(video, workdir)
        return t, m, "openrouter-frames"


def _ler_visual_gemini(video, workdir, key):
    """Caminho primário: o vídeo INTEIRO vai para o Gemini (amostragem ~1 fps do lado dele)."""
    uri = gemini_upload(preparar_para_upload(video, workdir), key)
    corpo = {
        "contents": [{"parts": [{"text": PROMPT_VISUAL},
                                {"file_data": {"file_uri": uri}}]}],
        # low = 100 tokens/s em vez de 300: 3× mais barato e chega para slides
        "generationConfig": {"temperature": 0, "mediaResolution": "MEDIA_RESOLUTION_LOW"},
    }
    p = workdir / "gem.json"
    p.write_text(json.dumps(corpo), encoding="utf-8")
    r = curl_json(["-X", "POST",
                   f"{GEMINI_BASE}/v1beta/models/{GEMINI_MODEL}:generateContent?key={key}",
                   "-H", "Content-Type: application/json", "--data-binary", f"@{p}"])
    if "error" in r:
        raise RuntimeError(f"Gemini: {r['error'].get('message', r['error'])}")
    try:
        txt = r["candidates"][0]["content"]["parts"][0]["text"]
    except (KeyError, IndexError):
        raise RuntimeError(f"resposta inesperada do Gemini: {json.dumps(r)[:400]}")
    uso = r.get("usageMetadata", {})
    log(f"✓ visual lido ({uso.get('promptTokenCount', '?')} tokens de entrada)")
    limpo = txt.strip()
    # marcador válido SÓ como resposta-inteira (curta). Um `in` simples deitou fora
    # 3300 chars de fórmulas porque a intro do vídeo levou o marcador numa seção.
    if "SEM-CONTEUDO-VISUAL" in limpo and len(limpo) < 60:
        return None, "sem-conteudo"
    # o modelo pode, mesmo instruído, deixar o marcador numa seção: removê-lo
    limpo = "\n".join(l for l in limpo.splitlines() if "SEM-CONTEUDO-VISUAL" not in l)
    limpo, cortado = cortar_repeticao(limpo)
    if cortado:
        log("  ↳ ⚠️ repetição degenerada na leitura visual: cortada com aviso")
    return limpo, "ok"


# ──────────────────────────────────────────────────── camada 3 · a fusão ────
def hhmmss(s):
    s = int(s or 0)
    return f"{s//3600:02d}:{s%3600//60:02d}:{s%60:02d}" if s >= 3600 else f"{s//60:02d}:{s%60:02d}"


AVISO_VISUAL = {
    "sem-chave": "> ⚠️ **A camada visual NÃO correu** (sem `GEMINI_API_KEY`). Este documento tem "
                 "apenas o que foi **dito**. Fórmulas, código e slides que existam na tela "
                 "**não estão aqui**: e não se pode concluir que não existam.",
    "erro": "> ⚠️ **A camada visual falhou** com erro. O documento está incompleto: o que aparece "
            "na tela não foi lido.",
    "sem-conteudo": "> ℹ️ O modelo analisou a imagem e **não encontrou conteúdo na tela**, só "
                    "pessoas a falar. Aqui a ausência da seção é um fato verificado, não uma lacuna.",
}


NOTA_VISUAL_FRAMES = (
    "> ℹ️ **Fallback:** esta seção foi lida de uma **amostra de frames** (OpenRouter), "
    "não do vídeo inteiro. O que aparecer na tela por menos tempo que o intervalo de amostragem "
    "pode não estar aqui: subir `OPENROUTER_FRAMES` para reduzir o risco.")

AVISO_SEM_TIMESTAMPS = (
    "> ℹ️ **Transcrição sem marcas de tempo.** Veio do fallback (OpenRouter), que não tem "
    "endpoint de transcrição: o áudio é processado num chat e volta texto corrido. "
    "O conteúdo está completo; o que falta é a posição no tempo.")


def montar_markdown(meta, transcricao, visual, perfil, custo, motivo_visual="ok",
                    visual_fonte=None):
    t = meta.get("titulo", "video")
    L = [f"# {t}", ""]
    L.append("| | |")
    L.append("|---|---|")
    L.append(f"| Origem | `{meta.get('origem','')}` |")
    if meta.get("canal"):
        L.append(f"| Canal | {meta['canal']} |")
    if meta.get("duracao_s"):
        L.append(f"| Duração | {hhmmss(meta['duracao_s'])} |")
    L.append(f"| Perfil | `{perfil}` |")
    L.append(f"| Processado | {time.strftime('%Y-%m-%d %H:%M')} |")
    if custo:
        L.append(f"| Custo estimado | {custo} |")
    L += ["", "---", ""]

    if not visual and motivo_visual in AVISO_VISUAL:
        L += [AVISO_VISUAL[motivo_visual], "", "---", ""]

    if visual:
        L += ["## 🖼️ Conteúdo da tela", "",
              "> Lido da IMAGEM do vídeo. **É aqui que vivem fórmulas, código e dados**, "
              "a narração refere-se a eles sem os enunciar.", ""]
        if visual_fonte == "openrouter-frames":
            L += [NOTA_VISUAL_FRAMES, ""]
        L += [visual, "", "---", ""]

    L += ["## 🎙️ Transcrição", ""]
    if isinstance(transcricao, dict) and transcricao.get("segments"):
        for seg in transcricao["segments"]:
            L.append(f"**[{hhmmss(seg.get('start'))}]** {seg.get('text','').strip()}")
            L.append("")
    else:
        # sem segmentos: texto corrido. Acontece com legendas humanas (str) e com o
        # fallback do OpenRouter (dict sem `segments`): nunca imprimir o dict cru.
        corpo = transcricao.get("text", "") if isinstance(transcricao, dict) else str(transcricao)
        if isinstance(transcricao, dict) and not transcricao.get("segments"):
            L += [AVISO_SEM_TIMESTAMPS, ""]
        L += [corpo, ""]

    if perfil != "bruto":
        L += ["", "---", "", "## 📌 Para preencher pelo agente", "",
              PERFIS.get(perfil, ""), ""]
    return "\n".join(L)


PERFIS = {
    "estudo": (
        "Preencher a partir das duas seções acima:\n\n"
        "- **Conceitos**: um por linha, com a definição tal como foi dada\n"
        "- **Fórmulas**: em LaTeX, copiadas da seção da tela (nunca da transcrição:\n"
        "  o ASR distorce notação falada: mede-se «6x + ky − 3» a sair como «S6x más ki menos 3»)\n"
        "- **Procedimento**: se houver um exercício resolvido, os passos por ordem\n"
        "- **Dúvidas em aberto**: o que o vídeo assume como sabido\n"
    ),
    "trabalho": (
        "Preencher a partir das duas seções acima:\n\n"
        "- **Decisões**: o que ficou decidido, e por quem, se identificável\n"
        "- **Ações**: responsável · o quê · prazo (só o que foi explicitado)\n"
        "- **Números e dados**: da tela, não de ouvido\n"
        "- **Em aberto**: o que ficou por decidir\n"
        "- ⚠️ Não atribuir fala a pessoas se o vídeo não as identificar\n"
    ),
}


# ────────────────────────────────────────────────────────────────── main ────
def main():
    for s in (sys.stdout, sys.stderr):  # Windows: a saída capturada usa cp1252 e o ✅ derrubava o script (10.13.0)
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Vídeo → markdown estruturado")
    ap.add_argument("fonte", help="arquivo local ou URL (YouTube, Instagram, Vimeo…)")
    ap.add_argument("--perfil", default="estudo", choices=["estudo", "trabalho", "bruto"])
    ap.add_argument("--idioma", default=None, help="ISO-639-1 (es, pt, en), melhora o ASR")
    ap.add_argument("--no-visual", action="store_true", help="só áudio (mais barato)")
    ap.add_argument("--local", action="store_true",
                    help="transcrever offline com mlx-whisper (só Apple Silicon; sem chave)")
    ap.add_argument("--force-asr", action="store_true", help="ignorar legendas existentes")
    ap.add_argument("--cookies-from-browser", default=None, help="chrome, firefox, safari…")
    ap.add_argument("--out", default=".", help="pasta de saída")
    a = ap.parse_args()

    quer_visual = not a.no_visual
    tmp = Path(tempfile.mkdtemp(prefix="v2t-"))
    try:
        log("① fonte")
        video, legendas, meta = fetch_source(a.fonte, tmp, a.cookies_from_browser,
                                            quer_visual, a.idioma)
        if a.force_asr:
            legendas = None

        log("② áudio")
        custo_h = 0.0
        if legendas and legendas["tipo"] == "humanas":
            transcricao = legendas["texto"]
            log("✓ legendas humanas: ASR saltado ($0)")
        else:
            audio = extrair_audio(video, tmp)
            partes = dividir_audio(audio, tmp)
            segs, texto = [], []
            desloc = 0.0
            provedor_asr = None
            for i, parte in enumerate(partes, 1):
                if len(partes) > 1:
                    log(f"  bloco {i}/{len(partes)}")
                try:
                    r, provedor_asr = transcrever(parte, tmp, a.idioma, a.local)
                except RuntimeError as e:
                    die(f"transcrição falhou (primário e fallback): {e}\n"
                        "   Verificar GROQ_API_KEY / OPENROUTER_API_KEY, ou usar --local.")
                for s in r.get("segments", []):
                    s["start"] = (s.get("start") or 0) + desloc
                    segs.append(s)
                texto.append(r.get("text", ""))
                desloc += r.get("duration", 0) or 0
            transcricao = {"segments": segs, "text": " ".join(texto)}
            if not a.local:
                taxa = {"Groq": 0.04}.get(provedor_asr, 0.36 if "OpenAI" in (provedor_asr or "") else 0.06)
                custo_h += (desloc / 3600) * taxa
            log(f"✓ transcrito ({len(segs)} segmentos)")

        visual, motivo_visual, visual_fonte = None, "nao-pedido", None
        if quer_visual and video:
            log("③ visual")
            try:
                visual, motivo_visual, visual_fonte = ler_visual(video, tmp)
                if motivo_visual == "sem-conteudo":
                    log("· o vídeo não tem conteúdo na tela (só pessoas a falar)")
                elif motivo_visual == "ok":
                    custo_h += ((meta.get("duracao_s") or 0) / 3600) * 0.10
            except RuntimeError as e:
                motivo_visual = "erro"
                log(f"⚠️  camada visual falhou (primário e fallback): {e}")
                log("   a transcrição segue: o documento sai SEM a seção da tela")

        log("④ documento")
        fonte_txt = ("legendas humanas" if isinstance(transcricao, str)
                     else provedor_asr or "ASR")
        fonte_txt = fonte_txt.replace(" (sem timestamps)", "")
        custo = f"~${custo_h:.2f} ({fonte_txt})" if custo_h else f"$0 ({fonte_txt})"
        md = montar_markdown(meta, transcricao, visual, a.perfil, custo, motivo_visual,
                             visual_fonte)
        nome = re.sub(r"[^\w\s-]", "", meta.get("titulo", "video")).strip()[:80] or "video"
        destino = Path(a.out).expanduser() / f"{nome}.md"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(md, encoding="utf-8")
        print(f"\n✅ {destino}\n   {custo} · {len(md.splitlines())} linhas"
              f"{' · com seção visual' if visual else ''}\n")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
