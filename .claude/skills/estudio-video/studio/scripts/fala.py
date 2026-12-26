#!/usr/bin/env python3
"""A fala em português (ou em qualquer idioma que não seja inglês) para o Studio.

Os modelos 'small.en' / 'medium.en' do Studio só entendem inglês: com fala em português eles "traduzem" a fala em
frases sem sentido. Aqui a transcrição sai pelo motor do estudio-video (scripts/transcrever.py: Groq
whisper-large-v3-turbo, grátis, com os nomes de marca da dica) e, sem chave ou sem internet, pelo Whisper
multilíngue local (faster-whisper 'medium', ~1,5 GB baixados na primeira vez).

Idioma: variável STUDIO_LANG (padrão pt). STUDIO_LANG=en volta ao comportamento original do Studio.
Modelo local: STUDIO_WHISPER (padrão medium).
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace

AQUI = os.path.dirname(os.path.abspath(__file__))
NOSSO = os.path.normpath(os.path.join(AQUI, '..', '..', 'scripts', 'transcrever.py'))


def idioma():
    return (os.environ.get('STUDIO_LANG') or 'pt').strip().lower()


def _nosso_python():
    for p in ('~/.estudio-video/venv/bin/python', '~/.estudio-video/venv/Scripts/python.exe'):
        p = os.path.expanduser(p)
        if os.path.isfile(p):
            return p
    return None


def _pelo_motor(audio, proj, dica, lang):
    py = _nosso_python()
    if not (py and os.path.isfile(NOSSO) and (os.environ.get('GROQ_API_KEY') or os.environ.get('OPENAI_API_KEY'))):
        return None, 'sem o Python do estudio-video ou sem GROQ_API_KEY/OPENAI_API_KEY'
    with tempfile.TemporaryDirectory() as tmp:
        if not dica and proj and os.path.isfile(os.path.join(proj, 'dica.txt')):
            shutil.copy(os.path.join(proj, 'dica.txt'), os.path.join(tmp, 'dica.txt'))
        cmd = [py, NOSSO, audio, tmp, '--idioma', lang] + (['--dica', dica] if dica else [])
        r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
        arq = os.path.join(tmp, 'transcricao.json')
        if r.returncode != 0 or not os.path.isfile(arq):
            return None, (r.stderr or r.stdout).strip()[-300:]
        with open(arq, encoding='utf-8') as fh:
            d = json.load(fh)
    print(f'fala ({lang}): {d.get("provedor")}' + (f' · dica: {d.get("dica")}' if d.get('dica') else ''), file=sys.stderr)
    return [{'text': p['w'], 'start': round(p['ini'], 3), 'end': round(p['fim'], 3)} for p in d['palavras']], ''


def _local(audio, dica, lang):
    from faster_whisper import WhisperModel
    modelo = os.environ.get('STUDIO_WHISPER', 'medium')
    print(f'fala ({lang}): Whisper local multilíngue {modelo}', file=sys.stderr)
    m = WhisperModel(modelo, device='cpu', compute_type='int8')   # cpu, not 'auto': see ingest.py
    segs, _ = m.transcribe(audio, language=lang, word_timestamps=True, vad_filter=False, initial_prompt=dica or None)
    return [{'text': w.word.strip(), 'start': round(w.start, 3), 'end': round(w.end, 3)}
            for s in segs for w in s.words if w.word.strip()]


def palavras(audio, proj=None, dica=''):
    """[{'text', 'start', 'end'}] da fala do arquivo (wav, mp3 ou vídeo), no idioma de STUDIO_LANG."""
    lang = idioma()
    ws, erro = _pelo_motor(audio, proj, dica, lang)
    if ws:
        return ws
    print(f'fala: transcrição do estudio-video indisponível ({erro}); uso o Whisper local', file=sys.stderr)
    return _local(audio, dica, lang)


def segmentos(ws, pausa=0.6):
    """As palavras em frases (para o transcript.txt do ingest): quebra em pausa ou em ponto final.
    Devolve objetos com .start .end .text .words (cada palavra com .word .start .end), como o faster-whisper."""
    out, cur = [], []
    for i, w in enumerate(ws):
        cur.append(w)
        prox = ws[i + 1] if i + 1 < len(ws) else None
        if prox is None or prox['start'] - w['end'] >= pausa or w['text'][-1:] in '.?!':
            out.append(SimpleNamespace(start=cur[0]['start'], end=cur[-1]['end'], text=' '.join(x['text'] for x in cur),
                                       words=[SimpleNamespace(word=' ' + x['text'], start=x['start'], end=x['end']) for x in cur]))
            cur = []
    return out
