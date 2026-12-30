#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Um comando para o Blender sem janela, no Windows, no Mac e no Linux.

  blend.py check [--backend default|opengl] [--exe CAMINHO]   acha o Blender, ve a versao e testa qual motor grafico funciona; --exe diz qual usar e fica guardado (--exe auto volta a procurar)
  blend.py places  interior,city                  as fotos de lugar em 8 giros cada, para escolher photo e turn (ou --turns 240,250,260); saem em places/, na pasta em que voce esta
  blend.py stills  cena.py --frames '1,40,90'       quadros soltos a 50 % (Cycles: 40 %) e uma prancha para olhar
  blend.py preview cena.py --range 0s-5s          todos os quadros a 30 % (Cycles: 20 %), em video, para ver o movimento
  blend.py ready    cena.py --range 0s-5s         a conferencia antes do final: mede o texto fora da area livre e renderiza a 50 % os quadros mais rapidos, ja com o borrao de movimento, numa prancha
  blend.py estimate cena.py --range 0s-5s         mede 3 quadros em qualidade final e estima o tempo total
  blend.py final   cena.py --range 0s-5s          render final; se parar, o mesmo comando continua de onde parou. No Cycles os quadros saem a 75 % e o video no tamanho inteiro
--range e --frames aceitam segundos (2.4s) ou numero de quadro (o quadro 1 e o tempo zero).
Opcoes: --fps N (padrao 24)  --out PASTA (padrao: render/ ao lado da cena; caminho relativo conta da pasta da cena)  --set chave=valor (repete; engine=cycles, pct, samples, mb, steps ou opcao da cena)
        --fresh (refaz o final do zero)  --columns N  --stall S (desiste se a placa ficar S segundos sem entregar quadro)
O final guarda a impressao digital da cena e das opcoes: se algo mudou, os quadros velhos vao para final-antes-N e ele recomeca sozinho.
"""
import argparse, glob, hashlib, json, os, re, shutil, struct, subprocess as sp, sys, tempfile, threading, time
HERE = os.path.dirname(os.path.abspath(__file__)); CFG = os.path.join(os.path.expanduser('~'), '.rcx', 'blender-studio.json')

def saved():
    """O que o check guardou neste computador, ou {}."""
    try: c = json.load(open(CFG, encoding='utf-8')); return dict(c, exe=os.path.normpath(c['exe'])) if os.path.isfile(c['exe']) else {}
    except (OSError, ValueError, KeyError, TypeError): return {}

def chosen():
    """A variavel BLENDER, quando a pessoa a definiu. No Mac vale tambem o caminho do Blender.app."""
    env = os.environ.get('BLENDER', '').strip('" ')
    if env.rstrip('/').endswith('.app'): env = os.path.join(env.rstrip('/'), 'Contents', 'MacOS', 'Blender')
    if env and not os.path.isfile(env): sys.exit(f'Nao existe programa neste caminho (veio de --exe ou da variavel BLENDER): {env}')
    if os.path.basename(env).lower() == 'blender-launcher.exe': env = os.path.join(os.path.dirname(env), 'blender.exe')   # o atalho do Windows aponta para o lancador, que nao responde na linha de comando
    if env and not os.path.isfile(env): sys.exit(f'Nao ha blender.exe ao lado do lancador: {env}')
    return os.path.abspath(env) if env else None

def shortcut(w):
    """Programa por tras de um atalho .cmd ou .bat do Windows."""
    raw = open(w, 'rb').read(20000)
    try: t = raw.decode('utf-8')
    except UnicodeDecodeError: t = raw.decode('mbcs', 'replace')
    t = os.path.expandvars(t.replace('%~dp0', os.path.dirname(w) + os.sep)); return [m[0] or m[1] for m in re.findall(r'"([^"\r\n]*blender\.exe)"|([^\s"@]*blender\.exe)', t, re.I)]

def candidates():
    if chosen(): return [chosen()]   # escolha da pessoa: vale sozinha
    if saved().get('fixed'): return [saved()['exe']]   # escolhida antes com --exe
    home = os.path.expanduser('~'); out = [saved().get('exe')]; w = shutil.which('blender')
    if w and w.lower().endswith(('.cmd', '.bat')):
        try: out += shortcut(w)
        except OSError: pass
    elif w: out.append(w)
    if sys.platform == 'win32':
        for d in ('', 'Tools', 'Apps', 'Programs', 'Downloads', 'Desktop', 'Documents'):   # versao portatil: so descompactada
            out += glob.glob(os.path.join(home, d, '[Bb]lender*', 'blender.exe')) + glob.glob(os.path.join(home, d, '[Bb]lender*', '[Bb]lender*', 'blender.exe'))
        for base in (os.environ.get('ProgramFiles', r'C:\Program Files'), os.path.expandvars(r'%LOCALAPPDATA%\Programs'), r'D:\Program Files'):
            out += glob.glob(os.path.join(base, 'Blender Foundation', '*', 'blender.exe')) + glob.glob(os.path.join(base, '[Bb]lender*', 'blender.exe'))
        out += glob.glob(os.path.join(os.environ.get('ProgramFiles(x86)', r'C:\Program Files (x86)'), 'Steam', 'steamapps', 'common', 'Blender', 'blender.exe'))
    elif sys.platform == 'darwin':
        for base in ('/Applications', os.path.join(home, 'Applications'), os.path.join(home, 'Downloads'), os.path.join(home, 'Desktop'), os.path.join(home, 'Library/Application Support/Steam/steamapps/common/Blender')):
            out += glob.glob(os.path.join(base, 'Blender*.app/Contents/MacOS/Blender')) + glob.glob(os.path.join(base, 'Blender*/Blender*.app/Contents/MacOS/Blender'))
    else:
        for base in (home, os.path.join(home, 'Downloads'), '/opt'): out += glob.glob(os.path.join(base, 'blender*', 'blender'))
    return list(dict.fromkeys(os.path.normpath(c) for c in out if c and os.path.isfile(c)))

def version(exe):
    try: t = sp.run([exe, '--version'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=60).stdout
    except (OSError, sp.TimeoutExpired): return (0, 0)
    m = re.search(r'Blender (\d+)\.(\d+)', t); return (int(m[1]), int(m[2])) if m else (0, 0)

def command(cfg, script, opts):
    c = [cfg['exe'], '-b', '--factory-startup', '--python-exit-code', '1']
    if cfg.get('backend'): c += ['--gpu-backend', cfg['backend']]
    # o Blender ignora PYTHONDONTWRITEBYTECODE; sem isto ele cria __pycache__ dentro da skill
    return c + ['--python-expr', 'import sys; sys.dont_write_bytecode = True', '-P', os.path.abspath(script), '--'] + [f'{k}={v}' for k, v in opts.items()]

def run(cfg, script, opts, timeout=None, quiet=False, stall=900):
    """Roda e devolve (codigo, linhas uteis, segundos por quadro)."""
    ext = os.path.join(tempfile.gettempdir(), 'rcx-blender-studio'); os.makedirs(ext, exist_ok=True)   # Blender instalado e nunca aberto nao tem pasta de usuario: sem isto ele grava .cache na pasta atual, que pode ser o cofre
    env = dict(os.environ, RCX_BLENDER_STUDIO=HERE, PYTHONUTF8='1', PYTHONDONTWRITEBYTECODE='1', BLENDER_USER_EXTENSIONS=ext); times, tail = [], []
    if timeout:
        try: r = sp.run(command(cfg, script, opts), capture_output=True, text=True, encoding='utf-8', errors='replace', env=env, timeout=timeout)
        except sp.TimeoutExpired: return 124, ['parou de responder'], []
        lines, code = (r.stdout + r.stderr).splitlines(), r.returncode
    else:
        p = sp.Popen(command(cfg, script, opts), stdout=sp.PIPE, stderr=sp.STDOUT, text=True, encoding='utf-8', errors='replace', env=env); lines = p.stdout; code = None; last, stuck = [time.time()], []
        def watch():
            while p.poll() is None:
                if time.time() - last[0] > stall: stuck.append(1); p.kill(); return
                time.sleep(2)
        threading.Thread(target=watch, daemon=True).start()
    for l in lines:
        m = re.match(r'FRAME (\d+) ([\d.]+)s', l)
        if m:
            times.append(float(m[2]))
            if not timeout: last[0] = time.time()
            if not quiet: print(l.rstrip(), flush=True)
        elif l.startswith('MEDINDO'):   # o ready mede antes de renderizar: esta vivo
            if not timeout: last[0] = time.time()
        else:
            tail = (tail + [l.rstrip()])[-25:]
            if not quiet and l.startswith(('ATENCAO', 'valores entendidos', 'renderize ate', 'area livre', 'quadros mais rapidos')): print(l.rstrip(), flush=True)   # recado da cena
    if code is None:
        code = p.wait()
        if stuck: tail = [f'{stall} s sem entregar quadro: a placa de video parece travada. Repita o comando; se travar de novo, troque o motor: blend.py check --backend ' + ('default' if cfg.get('backend') else 'opengl')]
    if code: print('\n'.join(tail), file=sys.stderr)
    return code, tail, times

def check(only=None, fixed=False):
    fixed = fixed or bool(saved().get('fixed') and not chosen())
    exes = sorted(((version(e), e) for e in candidates()), key=lambda q: -q[0][0] * 1000 - q[0][1]); exes = [q for q in exes if q[0] > (0, 0)]
    if not exes and chosen(): sys.exit(f'Este programa nao respondeu como Blender: {chosen()}\nConfira o caminho (no Windows termina em blender.exe) ou rode blend.py check --exe auto para procurar de novo.')
    if not exes: sys.exit('BLENDER NAO ENCONTRADO. O passo a passo para a pessoa instalar esta em references/install.md. Se ela disser que ja tem, peca o caminho do programa e rode: blend.py check --exe "CAMINHO"')
    old = saved(); print('testando a placa de video: pode levar ate 5 minutos na primeira vez', flush=True)
    for v, exe in exes:
        print(f'Blender {v[0]}.{v[1]}: {exe}', flush=True)
        if v < (5, 0): print('AVISO: esta biblioteca foi escrita e testada no Blender 5.3; em versao anterior pode falhar. Mostre a pessoa como instalar o Blender 5 (references/install.md) antes de seguir.')
        # a placa que trava com um motor pode funcionar com outro: testa com prazo, em vez de confiar
        order = [None, 'opengl'] if sys.platform != 'darwin' else [None]
        if only: order = [None if only == 'default' else only]
        elif old.get('exe') == exe: order.sort(key=lambda b: b != old.get('backend'))   # o que ja serviu vai primeiro
        for b in order:
            with tempfile.TemporaryDirectory() as t:
                t0 = time.time(); code, tail, tm = run({'exe': exe, 'backend': b}, os.path.join(HERE, '_probe.py'), {'out': t, 'frames': '1', 'pct': 25, 'samples': 8, 'mb': 0}, timeout=150, quiet=True)
                ok = code == 0 and os.path.exists(os.path.join(t, 'f_0001.png'))
            print(f'motor grafico {b or "padrao"}: {"ok, %.0f s" % (time.time() - t0) if ok else "falhou"}', flush=True)
            if ok:
                os.makedirs(os.path.dirname(CFG), exist_ok=True); cfg = {'exe': exe, 'backend': b, 'version': list(v), 'fixed': fixed}; json.dump(cfg, open(CFG, 'w', encoding='utf-8'), indent=1)
                print('ffmpeg: ' + (shutil.which('ffmpeg') or 'NAO encontrado (a prancha e o video precisam dele)')); return cfg
    sys.exit('Nenhum motor grafico renderizou o teste. Atualize o driver da placa de video e rode de novo.')

def config():
    c = saved(); e = chosen()
    if c and (not e or e == c['exe']): return c
    if e: print('A variavel BLENDER pede outro Blender: conferindo.')
    return check()

GREY = 'format=rgba,split[a][b];[a]lutrgb=r=128:g=128:b=128:a=255[g];[g][b]overlay=format=auto,format=rgb24,'   # fundo transparente visto sobre cinza

def sheet(folder, columns, names=None, clear=False):
    fs = frames_of(folder)
    if not shutil.which('ffmpeg'): print('Sem ffmpeg nao ha prancha. Abra os quadros um a um:', *fs, sep='\n'); return
    lst = os.path.join(folder, 'list.txt'); open(lst, 'w', encoding='utf-8').write(''.join("file '%s'\n" % os.path.basename(f) for f in fs))
    k = 1 + max([int(m[1]) for m in (re.search(r'sheet-(\d+)', f) for f in glob.glob(os.path.join(glob.escape(os.path.dirname(folder)), 'sheet-*.jpg'))) if m], default=0)
    out = os.path.join(os.path.dirname(folder), 'sheet-%02d.jpg' % k)  # numerada: da para comparar com a volta anterior
    sp.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', (GREY if clear else '') + f'scale=440:-1,tile={min(columns, len(fs))}x{-(-len(fs) // columns)}:padding=6', '-frames:v', '1', '-q:v', '3', out], check=True)
    print('prancha:', out, '\n' + ('giros' if names else 'quadros') + ', da esquerda para a direita:', ', '.join(names or [str(int(re.search(r'f_(\d+)', f)[1])) for f in fs]))

def vault(p):
    """Cofre do BLACK UNLEASHED guarda so texto: imagem e video vao para a pasta de midia."""
    d = p
    while os.path.dirname(d) != d:
        if os.path.isfile(os.path.join(d, '_Sistema', 'Mapa-Skills.md')): sys.exit(f'Isto gravaria imagem dentro do cofre: {p}\nUse a pasta de midia, em trabalho/ (veja references/black-unleashed.md): a cena la, ou --out com o caminho completo.')
        d = os.path.dirname(d)

def frames_of(folder): return sorted(glob.glob(os.path.join(glob.escape(folder), 'f_*.png')))

def aside(p):
    """Guarda o que ja estava pronto com outro nome, em vez de apagar: pode ter custado meia hora."""
    r, e = os.path.splitext(p); k = 1
    while os.path.exists(f'{r}-antes-{k}{e}'): k += 1
    os.rename(p, f'{r}-antes-{k}{e}'); return f'{r}-antes-{k}{e}'

def full_size(folder, pct):
    """Tamanho inteiro da cena a partir de um quadro reduzido: o Blender corta a fracao, entao mais de um tamanho serve; vale o mais redondo."""
    w = struct.unpack('>II', open(frames_of(folder)[0], 'rb').read(24)[16:24]); out = []
    for n in w:
        a = -(-n * 100 // pct); b = max(a, -(-(n + 1) * 100 // pct) - 1); c = range(a, b + 1); out.append(next((v for v in c if v % 10 == 0), next((v for v in c if v % 2 == 0), a // 2 * 2)))
    return out

def places(x):
    """Uma prancha por lugar; os quadros sao os giros (turn)."""
    try: turns = [f'{float(v):g}' for v in (x.turns or '0,45,90,135,180,225,270,315').split(',')]
    except ValueError: sys.exit('--turns pede angulos separados por virgula: --turns 240,250,260')
    if os.path.abspath(x.out or '.').startswith(os.path.dirname(HERE)): sys.exit('Rode da pasta do projeto, ou use --out: a prancha nao deve ficar dentro da skill.')
    vault(os.path.abspath(x.out or 'places'))
    cfg = config(); s = x.scene or 'interior'; seen = {}
    for ph in ([s] if os.path.isfile(s) else s.split(',')):
        ph = os.path.abspath(ph) if os.path.isfile(ph) else ph.strip(); nm = re.sub(r'\W+', '-', os.path.splitext(os.path.basename(ph))[0]); k = seen[nm] = seen.get(nm, 0) + 1; out = os.path.join(os.path.abspath(x.out or 'places'), nm + (f'-{k}' if k > 1 else ''), 'turns')
        for f in frames_of(out): os.remove(f)
        q = dict(pct=100, samples=16, mb=0, force=1); q.update(s.split('=', 1) for s in x.set); q.update(out=out, photo=ph, turns=','.join(turns))
        if run(cfg, os.path.join(HERE, '_places.py'), q, quiet=True, stall=x.stall)[0]: sys.exit('O render falhou; o erro esta acima.')
        print(f'\n{ph}: use place(S, {ph!r}, turn=ANGULO). Vale para camera que olha para +Y, como nos exemplos.'); sheet(out, x.columns, turns)

def print_of(x, q):
    """Impressao digital do que muda a cena; tamanho e raios nao contam."""
    h = hashlib.sha256(json.dumps({k: str(v) for k, v in q.items() if k not in ('out', 'range', 'frames', 'force', 'ready', 'pct', 'samples')}, sort_keys=True).encode())
    for f in (x.scene, os.path.join(HERE, 'studio.py'), os.path.join(HERE, 'motion.py')): h.update(open(f, 'rb').read())
    return h.hexdigest()

def unchecked(x, q, base, r0, r1):
    """Avisa quando o ready falta, e de outra versao da cena ou cobre outro intervalo."""
    try: s = json.load(open(os.path.join(base, 'ready', 'state.json'), encoding='utf-8'))
    except (OSError, ValueError): s = {}
    why = 'falta a conferencia desta cena' if not s else 'a cena ou as opcoes mudaram depois da conferencia' if s.get('print') != print_of(x, q) else f"a conferencia cobriu so os quadros {s['range'][0]} a {s['range'][1]}" if s['range'][0] > r0 or s['range'][1] < r1 else ''
    if why: print(f'ATENCAO: {why}. Rode blend.py ready antes do final, com os mesmos --range, --set, --fps e --out.', flush=True)

FAST = dict(pct=75, samples=16)   # final do Cycles; medido em references/fixes.md, secao Tempo

def hms(s): return f'{s:.0f} s' if s < 90 else f'{s / 60:.0f} min' if s < 5400 else f'{s / 3600:.1f} h'

def main():
    for s in (sys.stdout, sys.stderr): s.reconfigure(encoding='utf-8')
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument('mode', choices=['check', 'places', 'stills', 'preview', 'ready', 'estimate', 'final']); a.add_argument('scene', nargs='?')
    a.add_argument('--frames'); a.add_argument('--range'); a.add_argument('--turns'); a.add_argument('--backend', choices=['default', 'opengl']); a.add_argument('--out'); a.add_argument('--set', action='append', default=[]); a.add_argument('--fps', type=int, default=24); a.add_argument('--fresh', action='store_true'); a.add_argument('--columns', type=int, default=4); a.add_argument('--stall', type=int, default=900); a.add_argument('--exe'); x = a.parse_args()
    if x.exe and x.mode != 'check': sys.exit('--exe so vale no check; ele guarda a escolha para os outros comandos.')
    if x.exe == 'auto':
        c = saved(); c.pop('fixed', None); x.exe = None
        if c: json.dump(c, open(CFG, 'w', encoding='utf-8'), indent=1)
    if x.exe: os.environ['BLENDER'] = x.exe
    if x.mode == 'check': check(x.backend, bool(x.exe)); return
    if any('=' not in s for s in x.set): sys.exit('--set pede chave=valor.')
    if x.mode == 'places': places(x); return
    if not x.scene or not os.path.isfile(x.scene): sys.exit('Diga qual e o arquivo da cena (.py).')
    need = '--frames' if x.mode == 'stills' else '--range'
    if not (x.frames if x.mode == 'stills' else x.range): sys.exit(f'Falta {need}.')
    here = os.path.dirname(os.path.abspath(x.scene)); base = os.path.normpath(os.path.join(here, x.out or os.path.join('render', os.path.splitext(os.path.basename(x.scene))[0]))); out = os.path.join(base, x.mode); vault(base)
    try: compile(open(x.scene, encoding='utf-8-sig').read(), x.scene, 'exec')
    except SyntaxError as e: sys.exit(f'Erro de escrita na cena, linha {e.lineno}: {e.msg}. Nada foi renderizado nem mexido.')
    cfg = config()
    q = {'stills': dict(pct=50, samples=32, mb=0), 'preview': dict(pct=30, samples=12, mb=0), 'ready': dict(pct=50, samples=32, mb=1), 'estimate': dict(pct=100, samples=48, mb=1), 'final': dict(pct=100, samples=48, mb=1)}[x.mode]
    own = dict(s.split('=', 1) for s in x.set)
    if 'engine' in own:
        own['engine'] = own['engine'].lower()
        if own['engine'] not in ('cycles', 'eevee'): sys.exit('--set engine aceita cycles ou eevee.')
    if own.get('engine') == 'cycles': q.update({'stills': dict(pct=40, samples=16), 'preview': dict(pct=20, samples=8), 'ready': dict(pct=40, samples=16), 'estimate': FAST, 'final': FAST}[x.mode])   # motor lento: menos pontos e menos raios, ampliado no fim
    q.update(own); q['out'] = out
    for k in ('pct', 'samples', 'mb', 'steps'):
        if k in q and not re.fullmatch(r'\d+', str(q[k])): sys.exit(f'--set {k} pede um numero inteiro.')
    if not 1 <= int(q['pct']) <= 100: sys.exit('--set pct vai de 1 a 100.')
    q['fps'] = x.fps; num = lambda v, end=False: max(1, round(float(v[:-1]) * x.fps) + (0 if end else 1)) if v.endswith('s') else int(v)
    try:
        if x.range: r0, r1 = x.range.split('-'); r0, r1 = num(r0), num(r1, True); x.range = f'{r0}-{r1}'; assert r1 >= r0
        if x.frames: x.frames = ','.join(str(num(v.strip())) for v in x.frames.split(','))
    except (ValueError, AssertionError): sys.exit('Intervalo que nao entendi. Exemplos: --range 0s-5s, --range 1-120, --frames 0s,1.5s,3s')
    if x.mode == 'stills': q['frames'] = x.frames
    elif x.mode == 'estimate': n = r1 - r0; q['frames'] = ','.join(str(r0 + n * k // 4) for k in (1, 2, 3))
    else: q['range'] = x.range
    # prova e previa sempre refazem os quadros. O final so reaproveita quadro da mesma cena com as mesmas opcoes.
    if x.mode == 'final':
        h = hashlib.sha256(json.dumps({k: str(v) for k, v in q.items() if k not in ('out', 'range')}, sort_keys=True).encode())
        for f in (x.scene, os.path.join(HERE, 'studio.py'), os.path.join(HERE, 'motion.py')): h.update(open(f, 'rb').read())
        mark = os.path.join(out, 'state.txt'); same = os.path.isfile(mark) and open(mark).read() == h.hexdigest(); old = frames_of(out)
        if old and (x.fresh or not same):
            print(('recomecando do zero' if x.fresh else 'a cena ou as opcoes mudaram: recomecando') + f'; os {len(old)} quadros de antes ficaram em', aside(out))
        elif old: print(f'{len(old)} quadros ja prontos: continuando')
        os.makedirs(out, exist_ok=True); open(mark, 'w').write(h.hexdigest())
    else: q['force'] = 1
    if x.mode == 'stills':
        # prova e trocada a cada volta; imagem em tamanho cheio pode ser a que a pessoa aprovou
        if os.path.isfile(os.path.join(out, 'full.txt')): print('a imagem em tamanho cheio de antes ficou em', aside(out))
        for f in frames_of(out): os.remove(f)
        if int(q['pct']) == 100: os.makedirs(out, exist_ok=True); open(os.path.join(out, 'full.txt'), 'w').write('imagem em tamanho cheio: o proximo stills guarda esta pasta')
    if x.mode == 'ready':
        q['ready'] = 1; done = os.path.join(out, 'state.json')
        for f in frames_of(out) + [done] * os.path.isfile(done): os.remove(f)
    if x.mode == 'final': unchecked(x, q, base, r0, r1)
    code, tail, tm = run(cfg, x.scene, q, stall=x.stall); clear = 'TRANSPARENTE' in tail
    if code: sys.exit('O render falhou; o erro esta acima.')
    if x.mode == 'stills': sheet(out, x.columns, clear=clear)
    elif x.mode == 'ready': json.dump({'print': print_of(x, q), 'range': [r0, r1]}, open(done, 'w', encoding='utf-8')); sheet(out, x.columns, clear=clear); print('Abra a prancha e olhe: borrao em fatias, letra encostada em outra peca, peca atravessando outra. So depois o final.')
    elif x.mode == 'estimate':
        per = sum(tm[1:]) / len(tm[1:]); total = per * (r1 - r0 + 1); print(f'{per:.1f} s por quadro x {r1 - r0 + 1} quadros = perto de {hms(total)}')
        if str(q.get('engine')) == 'cycles' and total > 1800: print('Para encurtar: menos segundos de cena, --set pct=67, ou o Eevee (sem engine=cycles).')
        unchecked(x, q, base, r0, r1)
    elif shutil.which('ffmpeg'):
        # o final sai no tamanho inteiro mesmo quando os quadros foram feitos menores; a previa fica pequena
        full = 'scale=%d:%d:flags=lanczos' % tuple(full_size(out, int(q['pct']))) if x.mode == 'final' and int(q['pct']) < 100 else 'scale=trunc(iw/2)*2:trunc(ih/2)*2'
        see = clear and x.mode == 'final'; v = os.path.join(base, f'{x.mode}.' + ('mov' if see else 'mp4'))
        code = [*(['-c:v', 'prores_ks', '-profile:v', '4444', '-pix_fmt', 'yuva444p10le', '-vendor', 'apl0'] if see else ['-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p']), '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']; full += ':out_color_matrix=bt709:out_range=tv'   # sem isso a cor da marca muda no video
        if x.mode == 'final' and os.path.exists(v): aside(v)
        sp.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(x.fps), '-start_number', str(r0), '-i', 'f_%04d.png', '-frames:v', str(r1 - r0 + 1), '-vf', (GREY if clear and not see else '') + full, *code, v], check=True, cwd=out); print('video sem som, com fundo transparente (para por em cima de outro: film.py over):' if see else 'video sem som:', v)
    else: print('Quadros prontos em', out, '\nSem ffmpeg nao da para montar o video: instale o ffmpeg e repita o comando.')
if __name__ == '__main__': main()
