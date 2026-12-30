#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Junta as cenas renderizadas num video pronto: passagens, acabamento, palavras na tela, voz, trilha e efeitos. Tudo gratuito e no computador da pessoa.

  film.py check  filme.json                 confere antes de montar: quadro que falta, salto entre quadros vizinhos, palavra fora da area segura
  film.py score  filme.json                 so a trilha e os efeitos, com uma previa em MP3 para a pessoa ouvir
  film.py stills filme.json --at '0,ouro,3.5' quadros ja montados, numa prancha
  film.py render filme.json [--half]        o video inteiro (--half: metade do tamanho, para ver o ritmo)
  film.py review filme.json                 o video ja montado, um quadro a cada meio segundo, em pranchas para olhar em sequencia
  film.py over   video.mp4 --clip peca.mov --at '2,9.5' --out novo.mp4   poe uma peca por cima de um video pronto, nos segundos indicados; o som do video continua
Opcoes: --out PASTA (padrao: film/ ao lado do json)  --from T  --to T (so um trecho, em film-part.mp4)
O formato do filme.json esta em references/film.md. Precisa de numpy, Pillow e ffmpeg.
"""
import os, sys
def need():
    try: import numpy, PIL; return
    except ImportError: pass
    home = os.path.expanduser('~'); py = [p for p in (os.environ.get('RCX_PYTHON'), os.path.join(home, '.estudio-video', 'venv', 'Scripts', 'python.exe'), os.path.join(home, '.estudio-video', 'venv', 'bin', 'python')) if p and os.path.isfile(p)]
    if py and not os.environ.get('RCX_FILM_CHILD'):   # usa o ambiente de video que ja existir, em vez de instalar
        import subprocess; sys.exit(subprocess.call([py[0], os.path.abspath(__file__), *sys.argv[1:]], env=dict(os.environ, RCX_FILM_CHILD='1', PYTHONUTF8='1', PYTHONDONTWRITEBYTECODE='1')))
    sys.exit('Faltam numpy e Pillow neste Python. Crie um ambiente (python -m venv) e instale os dois com o sim da pessoa, ou aponte RCX_PYTHON para um Python que ja tenha.')
need(); sys.dont_write_bytecode = True
import argparse, collections, glob, json, re, shutil, subprocess as sp, tempfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score as SC
from blend import aside, vault
SAFE = (140, 230, 940, 1530)   # area livre dos botoes da rede, em 1080 x 1920

class Film:
    def __init__(s, path, half=False):
        s.dir = os.path.dirname(os.path.abspath(path)); s.j = j = json.load(open(path, encoding='utf-8')); s.mk = j.get('marks', {}); s.t = lambda x: SC.when(x, s.mk)
        w, h = j.get('size', [1080, 1920]); s.k = .5 if half else 1.; s.w, s.h = int(w * s.k) // 2 * 2, int(h * s.k) // 2 * 2; s.fps = float(j.get('fps', 24)); s.end = s.t(j['end']); s.n = round(s.end * s.fps); s.gaps = collections.defaultdict(set)
        s.shots = []
        for q in j['shots']:
            d = dict(q, at=s.t(q['at']), fade=float(q.get('fade', 0)), name=q.get('name') or q.get('frames') or 'parado')
            if 'frames' in q:
                f = s.file(q['frames']); d['map'] = {int(m[1]): p for p in glob.glob(os.path.join(glob.escape(f), '*.png')) if not os.path.basename(p).startswith('part_') and (m := re.search(r'(\d+)\.png$', p))}   # part_ e quadro que ainda nao terminou
                if not d['map']: sys.exit(f'Nenhum quadro em {f}. Renderize a cena antes (blend.py final).')
            elif 'stills' in q:
                if len(q['stills']) > 1 and 'change' not in q: sys.exit('Plano com duas imagens precisa de "change": o segundo em que a outra entra.')
                d['imgs'] = [s.load(s.file(p)) for p in q['stills']]; d['change'] = s.t(q['change']) if len(d['imgs']) > 1 else None
            else: sys.exit('Cada plano precisa de "frames" (pasta) ou "stills" (imagens).')
            s.shots.append(d)
        s.shots.sort(key=lambda d: d['at'])
        if not s.shots or s.shots[0]['at'] > 0: sys.exit('O primeiro plano tem de comecar em 0.')
        for a, b in zip(s.shots, s.shots[1:] + [None]): a['until'] = b['at'] + b['fade'] if b else s.end
        y, x = np.mgrid[0:s.h, 0:s.w].astype(np.float32); r = np.hypot(x - s.w / 2, y - s.h / 2) / np.hypot(s.w / 2, s.h / 2); g = j.get('look', {}); s.vig = (1 - float(g.get('vignette', .35)) * (1 - np.cos(r * np.pi / 7) ** 4))[..., None]; s.glow = float(g.get('glow', .18)); s.grain = float(g.get('grain', 1.7))
        R = np.random.default_rng(5); s.noise = [R.normal(0, s.grain, (s.h, s.w, 1)).astype(np.float32) for _ in range(5)] if s.grain else None
        s.words = [s.word(q) for q in j.get('text', [])]
    def file(s, p): p = os.path.expanduser(p); return p if os.path.isabs(p) else os.path.join(s.dir, p)
    def load(s, p):
        if not os.path.isfile(p): sys.exit(f'Arquivo que nao existe: {p}')
        im = Image.open(p).convert('RGB'); return np.asarray(im if im.size == (s.w, s.h) else ImageOps.fit(im, (s.w, s.h), Image.LANCZOS), np.float32)   # outra proporcao: corta as sobras, nunca estica
    def number(s, d, t):   # quadro da cena que cabe no segundo t do filme
        q = (t - d['at']) * s.fps * float(d.get('speed', 1)); r = d.get('reverse'); a = int(d.get('first', max(d['map']) if r else min(d['map']))); q = int(np.floor(q + .5 + 1e-6)); return a - q if r else a + q
    def shot(s, i, t):
        d = s.shots[i]
        if 'map' in d:
            q = s.number(d, t)
            if q not in d['map']: s.gaps[d['name']].add(q); q = min(d['map'], key=lambda k: abs(k - q))
            return s.load(d['map'][q])
        im = d['imgs'][0]
        if d['change'] is not None: k = np.clip((t - d['change']) / float(d.get('mix', .45)) , 0, 1); k = k * k * (3 - 2 * k); im = im * (1 - k) + d['imgs'][1] * k
        z0, z1 = d.get('zoom', [1, 1]); u = np.clip((t - d['at']) / max(.01, d['until'] - d['at']), 0, 1); z = max(1., z0 + (z1 - z0) * u)
        if z == 1: return im
        a, b = s.w / z, s.h / z; box = ((s.w - a) / 2, (s.h - b) / 2, (s.w + a) / 2, (s.h + b) / 2); return np.asarray(Image.fromarray(im.clip(0, 255).astype(np.uint8)).resize((s.w, s.h), Image.BICUBIC, box=box), np.float32)
    def font(s, size, weight, p=None):
        p = p or s.j.get('font'); c = [s.file(p)] if p else [q for q in (r'C:\Windows\Fonts\segoeuib.ttf', '/System/Library/Fonts/Supplemental/Arial Bold.ttf', '/System/Library/Fonts/Helvetica.ttc', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') if os.path.isfile(q)]
        if not c or not os.path.isfile(c[0]): sys.exit('Fonte nao encontrada. Indique o arquivo .ttf em "font".')
        f = ImageFont.truetype(c[0], round(size * s.k))
        try: f.set_variation_by_axes([weight if a.get('name') in (b'Weight', 'Weight') else a['default'] for a in f.get_variation_axes()])
        except (OSError, NotImplementedError): pass   # fonte de peso unico
        return f
    def word(s, q):
        K = s.k; size = q.get('size', 96); f = s.font(size, q.get('weight', 600), q.get('font')); sk = min(1., max(0., float(q.get('shadow', 1)))); al = q.get('align', 'center'); btn = q.get('style') == 'button'; tx = q['say']; pad = round(60 * K); P = ImageDraw.Draw(Image.new('L', (8, 8))); kw = dict(font=f, spacing=round(size * .16 * K), align=al)
        x0, y0, x1, y1 = P.multiline_textbbox((0, 0), tx, **kw); w, h = x1 - x0, y1 - y0; bx, by = (round(54 * K), round(38 * K)) if btn else (0, 0); W, H = round(w + 2 * (pad + bx)), round(h + 2 * (pad + by)); im = Image.new('RGBA', (W, H)); org = (pad + bx - x0, pad + by - y0)
        sh = Image.new('RGBA', (W, H)); D = ImageDraw.Draw(sh); box = (pad, pad, W - pad, H - pad)
        if btn: D.rounded_rectangle([box[0], box[1] + 10 * K, box[2], box[3] + 10 * K], (H - 2 * pad) / 2, fill=(2, 6, 16, round(110 * sk)))
        else: D.multiline_text(org, tx, fill=(2, 6, 16, round(235 * sk)), **kw)
        sh = sh.filter(ImageFilter.GaussianBlur(14 * K)); im = Image.alpha_composite(im, sh); im = im if btn else Image.alpha_composite(im, sh); D = ImageDraw.Draw(im)
        if btn: D.rounded_rectangle(box, (H - 2 * pad) / 2, fill=q.get('fill', s.j.get('color', '#2A6CC0')))
        D.multiline_text(org, tx, fill=q.get('color', '#FFFFFF'), **kw); a = np.asarray(im, np.float32); X = round(q.get('x', 164) * K) if al == 'left' else round((s.w - w) / 2 - bx); Y = round(q.get('y', 1335) * K)
        return dict(say=tx, a=s.t(q['in']), b=s.t(q['out']), rgb=a[..., :3], al=a[..., 3:] / 255, x=X - pad, y=Y - pad, box=[v / K for v in (X, Y, X + w + 2 * bx, Y + h + 2 * by)])
    def frame(s, n):
        t = n / s.fps; i = max(k for k, d in enumerate(s.shots) if d['at'] <= t + 1e-6); im = s.shot(i, t); d = s.shots[i]
        if i and d['fade'] and t - d['at'] < d['fade']: k = (t - d['at'] + .5 / s.fps) / d['fade']; im = s.shot(i - 1, t) * (1 - min(k, 1)) + im * min(k, 1)
        if s.glow:
            c = Image.fromarray((np.clip((im / 255 - .62) / .38, 0, 1) * 255).astype(np.uint8)).resize((s.w // 4, s.h // 4), Image.BOX).filter(ImageFilter.GaussianBlur(5.5 * s.k)).resize((s.w, s.h), Image.BILINEAR); im = im + s.glow * (255 - im) * (np.asarray(c, np.float32) / 255)
        im = im * s.vig
        if s.noise: im = im + s.noise[n % len(s.noise)]
        for q in s.words:
            if q['a'] <= t < q['b']:
                e, z = q['a'] <= 0, q['b'] >= s.end - .01   # no primeiro e no ultimo quadro a palavra esta inteira
                o = min(1, 1 if e else (t - q['a']) / .16 + .15, 1 if z else (q['b'] - t) / .14); y = q['y'] + (0 if e else round(26 * s.k * (1 - min((t - q['a']) / .3, 1)) ** 3)); H, W = q['al'].shape[:2]; ya, xa = max(0, y), max(0, q['x']); yb, xb = min(s.h, y + H), min(s.w, q['x'] + W)
                if yb > ya and xb > xa: c = np.s_[ya - y:yb - y, xa - q['x']:xb - q['x']]; al = q['al'][c] * o; im[ya:yb, xa:xb] = im[ya:yb, xa:xb] * (1 - al) + q['rgb'][c] * al
        return im.clip(0, 255).astype(np.uint8)

def check(f):
    bad = []; R = f.w * 16 == f.h * 9
    for q in f.words:
        x0, y0, x1, y1 = q['box']; W, H = f.w / f.k, f.h / f.k; a = [v * W / 1080 for v in SAFE] if R else (W * .05, H * .05, W * .95, H * .95)
        if x0 < a[0] or y0 < a[1] or x1 > a[2] or y1 > a[3]: bad.append(f'palavra fora da area segura: {q["say"]!r} ocupa x {x0:.0f}-{x1:.0f}, y {y0:.0f}-{y1:.0f}')
        if q['b'] - q['a'] < .5: bad.append(f'palavra rapida demais para ler: {q["say"]!r} fica {q["b"] - q["a"]:.2f} s')
        if q['b'] > f.end + .01: bad.append(f'palavra que passa do fim: {q["say"]!r}')
    v = f.j.get('voice')
    if v:
        p = f.file(v['file']); at = f.t(v.get('at', 0))
        if not os.path.isfile(p): bad.append(f'voz nao encontrada: {p}')
        elif (fim := at + seconds(p) / float(v.get('speed', 1))) > f.end + .05: bad.append(f'a voz vai ate {fim:.2f} s e o video acaba em {f.end:.2f} s: o fim da fala seria cortado')
    small = lambda p: np.asarray(Image.open(p).convert('L').resize((54, 96), Image.BOX), np.float32)
    for d in f.shots:
        if 'map' not in d: continue
        w, h = Image.open(next(iter(d['map'].values()))).size
        if abs(w / h - f.w / f.h) > .01: bad.append(f'{d["name"]}: quadros em {w}x{h}, outra proporcao; as bordas serao cortadas')
        elif w < f.w * .65: bad.append(f'{d["name"]}: quadros em {w}x{h}, menores que o video; vao sair moles. Renderize com pct=75 (67 e o minimo)')
        elif w < f.w * .99: print(f'(nao e defeito) {d["name"]}: quadros em {w}x{h}, ampliados na montagem, como o Cycles faz. Confira o rotulo em tamanho real.')
        ns = [f.number(d, n / f.fps) for n in range(int(np.ceil(d['at'] * f.fps - 1e-6)), min(f.n, int(np.ceil(d['until'] * f.fps - 1e-6))))]; miss = sorted(set(ns) - set(d['map'])); ok = [n for n in ns if n in d['map']]
        if miss: bad.append(f'{d["name"]}: faltam {len(miss)} quadros ({miss[0]} a {miss[-1]}); no lugar entraria o vizinho')
        ok = [n for i, n in enumerate(ok) if not i or n != ok[i - 1]]   # camera lenta repete quadro: nao e salto
        if len(ok) < 6: continue
        with ThreadPoolExecutor(8) as ex: a = list(ex.map(lambda n: small(d['map'][n]), ok))
        v = np.array([np.abs(p - q).mean() for p, q in zip(a, a[1:])])
        for i in range(len(v)):
            viz = np.r_[v[max(0, i - 4):i], v[i + 1:i + 5]]
            if v[i] > 1.2 and v[i] > 3.5 * (np.median(viz) + .15): bad.append(f'{d["name"]}: salto entre os quadros {ok[i]} e {ok[i + 1]} ({v[i]:.1f} contra {np.median(viz):.1f} em volta). Olhe os dois: defeito ou troca de proposito?')
    print('\n'.join('- ' + b for b in bad) if bad else 'Nada a corrigir.'); return bad

def keep(p):
    if os.path.exists(p): print('o de antes ficou em', aside(p))

def run(c, out=False, cwd=None):
    r = sp.run(c, cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode: sys.exit('ffmpeg falhou:\n' + r.stderr[-1500:])
    return r.stdout if out else r.stderr

def seconds(p): return float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], out=True))

def sound(f, out):
    """Voz na frente, trilha que baixa quando ha voz, efeitos por cima; volume final de rede social (-14 LUFS)."""
    au = os.path.join(out, 'sound')
    if f.j.get('score') is not None: print('\n'.join(SC.build(f.j['score'], f.mk, f.end, au)))
    else: os.makedirs(au, exist_ok=True); [SC.save(os.path.join(au, n), np.zeros((2, int(f.end * SC.SR)))) for n in ('music.wav', 'fx.wav')]
    mu = f.file(f.j['music']) if f.j.get('music') else os.path.join(au, 'music.wav'); v = f.j.get('voice'); m = f.j.get('mix', {}); E = f'apad,atrim=0:{f.end}'; cmd = ['ffmpeg', '-hide_banner', '-y', '-i', mu, '-i', os.path.join(au, 'fx.wav')]; mdb = m.get('music', -5 if v else 0); fdb = m.get('fx', 4 if v else 0)
    fo = SC.fade_out((f.j.get('score') or {}).get('end_fade'), f.end); own = f',afade=t=out:st={f.end - fo}:d={fo}' if f.j.get('music') else ''   # musica da pessoa tambem termina suave
    g = [f'[0:a]aresample=48000,aformat=channel_layouts=stereo,volume={mdb}dB,{E}{own}[mu]', f'[1:a]aresample=48000,volume={fdb}dB,{E}[fx]']
    if v:
        p = f.file(v['file'])
        if not os.path.isfile(p): sys.exit(f'Voz nao encontrada: {p}')
        fim = f.t(v.get('at', 0)) + seconds(p) / float(v.get('speed', 1))
        if fim > f.end + .05: print(f'ATENCAO: a voz vai ate {fim:.2f} s e o video acaba em {f.end:.2f} s; o fim da fala foi cortado. Aumente "end".')
        cmd += ['-i', p]; ms = round(f.t(v.get('at', 0)) * 1000); g += [f"[2:a]atempo={v.get('speed', 1)},aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2,aresample=48000,adelay={ms}|{ms},{E},asplit[vz][key]", '[mu][key]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=320[md]', f'[vz][md][fx]amix=3:normalize=0,atrim=0:{f.end}[o]']
    else: g.append(f'[mu][fx]amix=2:normalize=0,atrim=0:{f.end}[o]')
    raw, end = os.path.join(au, 'mix-raw.wav'), os.path.join(au, 'mix.wav'); run(cmd + ['-filter_complex', ';'.join(g), '-map', '[o]', '-c:a', 'pcm_f32le', raw]); L = 'loudnorm=I=-14:TP=-2.5:LRA=11'
    r = run(['ffmpeg', '-hide_banner', '-i', raw, '-af', L + ':print_format=json', '-f', 'null', '-']); q = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    if '-inf' in (q['input_i'], q['input_tp']): shutil.copy(raw, end); print('som: silencio'); return end
    run(['ffmpeg', '-y', '-i', raw, '-af', f"{L}:measured_I={q['input_i']}:measured_TP={q['input_tp']}:measured_LRA={q['input_lra']}:measured_thresh={q['input_thresh']}:offset={q['target_offset']},alimiter=limit=0.74:level=false,aresample=48000", end]); print(f"som: entrou com {q['input_i']} LUFS, sai perto de -14"); return end

BT601 = ('smpte170m', 'bt470bg')
def over(x):
    """Peca com fundo transparente pousa por cima; peca de tela cheia cobre a imagem. O video original nunca e trocado."""
    if not x.clip or not os.path.isfile(x.clip): sys.exit('Falta --clip: o .mov ou .mp4 que o blend.py final entregou.')
    if not x.out or not x.out.lower().endswith('.mp4'): sys.exit('Falta --out com o caminho do video novo, terminado em .mp4.')
    out = os.path.abspath(x.out); vault(os.path.dirname(out))
    if os.path.exists(out) and any(os.path.samefile(out, q) for q in (x.film, x.clip)): sys.exit('--out precisa ser outro arquivo: o original fica guardado.')
    def info(p, k='v'): q = json.loads(run(['ffprobe', '-v', 'error', '-select_streams', k + ':0', '-show_streams', '-of', 'json', p], out=True)).get('streams') or [None]; return q[0]
    v, c, va, ca = info(x.film), info(x.clip), info(x.film, 'a'), info(x.clip, 'a')
    if not v or not c: sys.exit('Um dos dois arquivos nao tem imagem de video.')
    w, h = v['width'], v['height']; turn = next((abs(int(float(d['rotation']))) for d in v.get('side_data_list', []) if 'rotation' in d), 0)
    if turn % 180 == 90: w, h = h, w   # celular grava deitado e marca o giro
    if v.get('color_transfer') in ('smpte2084', 'arib-std-b67'): sys.exit('Este video e HDR: as cores mudariam. Converta para SDR antes, no editor que a pessoa usa.')
    w, h = w // 2 * 2, h // 2 * 2; webm = str((c.get('tags') or {}).get('alpha_mode', (c.get('tags') or {}).get('ALPHA_MODE', ''))) == '1' and c['codec_name'] in ('vp8', 'vp9')   # webm guarda a transparencia fora do pix_fmt
    clear = webm or c['pix_fmt'].startswith(('yuva', 'rgba', 'argb', 'bgra', 'abgr', 'gbrap', 'ya')); print('peca com fundo transparente: o video continua aparecendo em volta' if clear else 'peca SEM fundo transparente: ela cobre a imagem inteira enquanto dura'); dur, long = seconds(x.film), seconds(x.clip)
    try: ats = [float(q) for q in (x.at or '0').split(',')]
    except ValueError: sys.exit('--at pede segundos separados por virgula, com ponto nos decimais, entre aspas: --at "2,9.5"')
    if min(ats) < 0 or max(ats) >= dur: sys.exit(f'--at vai de 0 a {dur:.1f} s, que e quanto o video dura.')
    print('a peca entra em:', ' e '.join(f'{q:g} s' for q in ats), '(decimal e com ponto: 2.9)')
    if abs(w / h / (c['width'] / c['height']) - 1) > .03: print(f"ATENCAO: o video tem {w}x{h} e a peca {c['width']}x{c['height']}, outro formato: " + ('ela vai aparecer pequena, no meio.' if clear else 'as bordas dela vao ser cortadas.') + ' Refaca a peca com o mesmo formato do video (--set formato=).')
    for q in ats:
        if q + long > dur + .05: print(f'ATENCAO: a peca em {q:g} s dura {long:.1f} s e o video acaba em {dur:.1f} s: o fim dela sera cortado.')
    m = 'bt601' if v.get('color_space') in BT601 else 'bt709'; m2 = 'bt601' if c.get('color_space') in BT601 else 'bt709'   # a peca vai para a mesma conta de cor do video: sem isso o vermelho e o laranja mudam
    fit = f'scale={w}:{h}:in_color_matrix={m2}:out_color_matrix={m}:force_original_aspect_ratio=' + ('decrease:flags=lanczos,format=yuva444p' if clear else f'increase:flags=lanczos,crop={w}:{h}'); g = [f'[0:v]scale={w}:{h},setsar=1[b0]', f'[1:v]{fit},setsar=1,split={len(ats)}' + ''.join(f'[s{i}]' for i in range(len(ats)))]
    for i, q in enumerate(ats): g += [f'[s{i}]setpts=PTS-STARTPTS+{q}/TB[p{i}]', f'[b{i}][p{i}]overlay=(W-w)/2:(H-h)/2:eof_action=pass:format=auto[b{i + 1}]']
    if va and ca:
        alto = lambda p: float((re.findall(r'max_volume: (-?[\d.]+|-inf)', run(['ffmpeg', '-hide_banner', '-i', p, '-map', '0:a:0', '-af', 'volumedetect', '-f', 'null', '-'])) or ['-inf'])[-1])   # faixa muda (film.py render sem trilha) nao conta como som
        if alto(x.film) < -60: va = None
        elif alto(x.clip) >= -60: print('ATENCAO: a peca tambem tem som, e ele ficou de fora: vale o som do video.')
    if va: som = ['-map', '0:a:0', *(['-c:a', 'copy'] if va['codec_name'] in ('aac', 'mp3', 'ac3', 'eac3', 'alac') else ['-c:a', 'aac', '-b:a', '256k'])]
    elif ca and len(ats) == 1: g.append(f'[1:a]adelay={round(ats[0] * 1000)}:all=1[som]'); som = ['-map', '[som]', '-c:a', 'aac', '-b:a', '256k', '-t', str(dur)]; print('o video de baixo nao tem som: ficou o som da peca')
    else: som = []
    cor = ['-colorspace', v.get('color_space') if v.get('color_space') in BT601 else 'bt709', *(['-color_primaries', 'bt709', '-color_trc', 'bt709'] if m == 'bt709' else [])]
    os.makedirs(os.path.dirname(out), exist_ok=True); part = f'{out[:-4]}.parte-{os.getpid()}.mp4'
    try: run(['ffmpeg', '-y', '-i', x.film, *(['-c:v', 'libvpx-vp9' if c['codec_name'] == 'vp9' else 'libvpx'] if webm else []), '-i', x.clip, '-filter_complex', ';'.join(g), '-map', f'[b{len(ats)}]', *som, '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', *cor, '-movflags', '+faststart', part]); keep(out); os.replace(part, out)
    finally:
        if os.path.exists(part): os.remove(part)   # montagem que falhou nao deixa arquivo pela metade
    print('video:', out)

def main():
    for q in (sys.stdout, sys.stderr): q.reconfigure(encoding='utf-8')
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument('mode', choices=['check', 'score', 'stills', 'render', 'review', 'over']); a.add_argument('film'); a.add_argument('--out'); a.add_argument('--at'); a.add_argument('--clip'); a.add_argument('--half', action='store_true'); a.add_argument('--from', dest='a'); a.add_argument('--to', dest='b'); x = a.parse_args()
    if not os.path.isfile(x.film): sys.exit(f'Nao achei {x.film}')
    if not shutil.which('ffmpeg'): sys.exit('Falta o ffmpeg.')
    if x.mode == 'over': over(x); return
    out = os.path.abspath(x.out) if x.out else os.path.join(os.path.dirname(os.path.abspath(x.film)), 'film'); vault(out); os.makedirs(out, exist_ok=True)
    if x.mode == 'score':
        class J: pass
        f = J(); f.j = json.load(open(x.film, encoding='utf-8')); f.mk = f.j.get('marks', {}); f.t = lambda v: SC.when(v, f.mk); f.end = f.t(f.j['end']); d = os.path.dirname(os.path.abspath(x.film)); f.file = lambda p: os.path.join(d, os.path.expanduser(p))
        m = sound(f, out); p = os.path.join(out, 'score.mp3'); keep(p); run(['ffmpeg', '-y', '-i', m, '-b:a', '192k', p]); print('para ouvir:', p); return
    if x.mode == 'review':
        vs = [p for n in ('film-half.mp4', 'film.mp4') if os.path.isfile(p := os.path.join(out, n))]
        if not vs: sys.exit('Monte antes: film.py render filme.json --half')
        v = max(vs, key=os.path.getmtime)   # o que foi montado por ultimo
        for p in glob.glob(os.path.join(glob.escape(out), 'review-*.jpg')): os.remove(p)   # prancha de um video mais longo sobraria e se misturaria
        run(['ffmpeg', '-y', '-i', v, '-vf', 'fps=2,scale=360:-1,tile=6x2:padding=6', '-q:v', '3', 'review-%02d.jpg'], cwd=out); print('video revisado:', v, '\npranchas:', *sorted(glob.glob(os.path.join(glob.escape(out), 'review-*.jpg'))), '(6 por linha, meio segundo entre um quadro e o outro)'); return
    f = Film(x.film, x.half)
    if x.mode == 'check': sys.exit(1 if check(f) else 0)
    if x.mode == 'stills':
        if not x.at: sys.exit('Falta --at (segundos ou marcas, separados por virgula).')
        ps = []
        for v in x.at.split(','): t = f.t(v); p = os.path.join(out, f'still-{t:05.2f}.png'); Image.fromarray(f.frame(min(f.n - 1, round(t * f.fps)))).save(p); ps.append(p)
        w = 440; h = round(w * f.h / f.w); c = min(4, len(ps)); S = Image.new('RGB', (c * (w + 6), -(-len(ps) // c) * (h + 6)), '#222'); [S.paste(Image.open(p).resize((w, h), Image.LANCZOS), (i % c * (w + 6), i // c * (h + 6))) for i, p in enumerate(ps)]; p = os.path.join(out, 'film-sheet.jpg'); S.save(p, quality=90); print('prancha:', p); return
    n0, n1 = round(f.t(x.a or 0) * f.fps), min(f.n, round((f.t(x.b) if x.b else f.end) * f.fps)); mix = sound(f, out); tmp = tempfile.mkdtemp(); vid = os.path.join(tmp, 'v.mp4'); C = ['-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']
    p = sp.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{f.w}x{f.h}', '-r', f'{f.fps:g}', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-crf', '20' if x.half else '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', *C, vid], stdin=sp.PIPE)
    with ThreadPoolExecutor(min(6, os.cpu_count() or 2)) as ex:
        fila = collections.deque()
        for n in range(n0, n1):
            fila.append(ex.submit(f.frame, n))
            if len(fila) > 8: p.stdin.write(fila.popleft().result().tobytes())
        for q in fila: p.stdin.write(q.result().tobytes())
    p.stdin.close()
    if p.wait(): sys.exit('A montagem do video falhou.')
    fim = os.path.join(out, ('film-part' if x.a or x.b else 'film') + ('-half' if x.half else '') + '.mp4')
    if not x.half: keep(fim)   # a previa e trocada; o video inteiro pode ser o aprovado
    run(['ffmpeg', '-y', '-i', vid, '-ss', str(n0 / f.fps), '-i', mix, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-t', str((n1 - n0) / f.fps), '-movflags', '+faststart', fim]); shutil.rmtree(tmp, ignore_errors=True)
    if f.gaps: print('ATENCAO, quadros que faltaram e foram repetidos:', {k: len(v) for k, v in f.gaps.items()})
    print('video:', fim)
if __name__ == '__main__': main()
