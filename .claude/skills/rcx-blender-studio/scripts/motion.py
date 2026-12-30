# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2027 FRACTAL EDITORA LTDA
# SPDX-License-Identifier: GPL-3.0-or-later
# Programa livre, sem garantia: use, mude e repasse nos termos da GNU GPL 3 ou posterior (LICENSE-GPL-3.0.txt, na pasta da skill).
"""Motion em 3D, por cima da studio.py: movimento de mola, letra por letra, cor de marca fiel, desenho animado e fundo transparente.
No topo da cena: import sys, os; sys.path.insert(0, os.environ['RCX_BLENDER_STUDIO']); from motion import *
Opcoes que toda cena daqui aceita com --set: formato=9x16|4x5|1x1|16x9  fonte=CAMINHO.ttf (titulo)  fonte2=CAMINHO.ttf (texto pequeno)  dur=SEGUNDOS"""
import re
from studio import *
OPT = args()
FR = lambda t: t * FPS + 1               # segundo -> quadro
F24 = lambda f: 1 + (f - 1) * FPS / 24   # quadro contado a 24 por segundo -> quadro desta cena
SIZES = {'9x16': (1080, 1920), '4x5': (1080, 1350), '1x1': (1080, 1080), '16x9': (1920, 1080)}

def size():
    f = OPT.get('formato', '9x16')
    if f not in SIZES: sys.exit('formato aceita: ' + ', '.join(SIZES))
    return SIZES[f]

def _font(kind, own):
    if own:
        if not os.path.isfile(own): sys.exit(f'Fonte nao encontrada: {own}')
        return os.path.abspath(own)
    W, M, L = 'C:/Windows/Fonts/', '/System/Library/Fonts/Supplemental/', '/usr/share/fonts/truetype/'
    c = {'black': (W + 'seguibl.ttf', W + 'ariblk.ttf', M + 'Arial Black.ttf', L + 'dejavu/DejaVuSans-Bold.ttf'), 'bold': (W + 'segoeuib.ttf', W + 'arialbd.ttf', M + 'Arial Bold.ttf', L + 'dejavu/DejaVuSans-Bold.ttf'), 'regular': (W + 'segoeui.ttf', W + 'arial.ttf', M + 'Arial.ttf', L + 'dejavu/DejaVuSans.ttf')}[kind]
    p = next((q for q in c if os.path.isfile(q)), None) or os.path.join(bpy.utils.system_resource('DATAFILES'), 'fonts', 'Inter.woff2')   # a que vem com o Blender: fina, mas sempre existe
    return p
BLACK = _font('black', OPT.get('fonte')); BOLD = _font('bold', OPT.get('fonte2') or OPT.get('fonte')); REGULAR = _font('regular', OPT.get('fonte2') or OPT.get('fonte'))

def opt(k, default):
    """Opcao da pessoa (--set k=valor) ou o padrao. Numero e lista saem no tipo do padrao."""
    v = OPT.get(k)
    if v is None: return default
    if isinstance(default, (int, float)):
        try: return type(default)(float(v.replace(',', '.')))
        except ValueError: sys.exit(f'--set {k} pede um numero.')
    if isinstance(default, (list, tuple)): return [q.strip() for q in v.split(';' if ';' in v else ',') if q.strip()]
    return v

def leftover(main, *rest):
    """Avisa quando a pessoa trocou um dos textos e outro ficou como no exemplo. Cada item: (opcao, valor de agora, valor do exemplo)."""
    old = [(k, v) for k, v, e in (main, *rest) if v and v == e]
    if old and any(v != e for _, v, e in (main, *rest)): print('ATENCAO: ficou texto do exemplo em ' + ' | '.join(f'{k}={v}' for k, v in old) + '. Troque, esvazie com ' + ' '.join(f"--set '{k}='" for k, _ in old) + ', ou confirme com a pessoa.')

def color(k, default):
    v = opt(k, default)
    if not re.fullmatch(r'#?[0-9a-fA-F]{6}', v): sys.exit(f'--set {k} pede uma cor como #FF7A59.')
    return hexc(v)

def colors(k, default):
    v = opt(k, default)
    if not v: sys.exit(f'--set {k} precisa de pelo menos uma cor.')
    if any(not re.fullmatch(r'#?[0-9a-fA-F]{6}', q) for q in v): sys.exit(f'--set {k} pede cores como #FF7A59,#2A1A5E.')
    return [hexc(q) for q in v]

def shade(c, k): return tuple(max(0., min(1., q * k)) for q in c[:3]) + (1.,)

def number(s):
    """'1.250' -> (1250, 0); '12,5' -> (12.5, 1); '3.4' -> (3.4, 1). Devolve (valor, casas)."""
    s = s.strip()
    try:
        if ',' in s: return float(s.replace('.', '').replace(',', '.')), len(s.split(',')[1])
        if re.fullmatch(r'[1-9]\d{0,2}(\.\d{3})+', s): return float(s.replace('.', '')), 0
        return float(s), len(s.split('.')[1]) if '.' in s else 0
    except ValueError: sys.exit(f'Numero que nao entendi: {s!r}. Com casas decimais, separe a lista por ponto e virgula: 12,5;14;20')

def br(v, places=0): return f'{v:,.{places}f}'.replace(',', '_').replace('.', ',').replace('_', '.')

# ---------- cor e fundo
def flat(S, top, bottom=None, strength=1.):
    """Cor de marca fiel: sem a curva de cinema, e um degrade de fundo que so a camera ve. top e bottom: '#RRGGBB' ou cor de hexc/color."""
    top, bottom = (hexc(q) if isinstance(q, str) else q for q in (top, bottom or top)); S.view_settings.view_transform = 'Standard'; S.view_settings.look = 'None'
    w = bpy.data.worlds.new('flat'); S.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
    lp = N(nt, 'ShaderNodeLightPath'); mx = N(nt, 'ShaderNodeMixShader'); o = N(nt, 'ShaderNodeOutputWorld'); a = N(nt, 'ShaderNodeBackground'); b = N(nt, 'ShaderNodeBackground')
    a.inputs[0].default_value = (1, 1, 1, 1); a.inputs[1].default_value = .55 * strength
    tc = N(nt, 'ShaderNodeTexCoord'); sp = N(nt, 'ShaderNodeSeparateXYZ'); r = N(nt, 'ShaderNodeMix', data_type='RGBA'); nt.links.new(tc.outputs['Window'], sp.inputs[0]); nt.links.new(sp.outputs[1], r.inputs[0])
    r.inputs[6].default_value = bottom; r.inputs[7].default_value = top; nt.links.new(r.outputs[2], b.inputs[0])
    nt.links.new(lp.outputs[0], mx.inputs[0]); nt.links.new(a.outputs[0], mx.inputs[1]); nt.links.new(b.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs[0]); return w

def transparent(S):
    """Fundo transparente: o final sai em .mov com transparencia, para pousar por cima de um video."""
    S.render.film_transparent = True; S.render.image_settings.color_mode = 'RGBA'

def wall(mat, y=1.6): return mesh('parede', [(-40, y, -40), (40, y, -40), (40, y, 40), (-40, y, 40)], [(0, 1, 2, 3)], mat, False)

def sweep(mat, y=3, r=4):
    """Chao e parede numa curva so: sem linha de horizonte."""
    p = [(-30, 0), (y, 0)] + [(y + r * math.sin(math.radians(q)), r - r * math.cos(math.radians(q))) for q in range(6, 91, 6)] + [(y + r, 40)]
    return mesh('fundo', [(x, a, z) for a, z in p for x in (-60, 60)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(p) - 1)], mat, True)

def matte(name, c): return principled(name, c, 0, 1, **{'Specular IOR Level': 0.})

# ---------- movimento
def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(e); e.location = loc; e.parent = parent; return e

def bounce(x, freq=2.2, damp=5.5):
    """0 a 1 passando do ponto e voltando: o movimento de mola que da vida ao motion."""
    return 0. if x <= 0 else 1 - math.exp(-damp * x) * (math.cos(2 * math.pi * freq * x) + damp / (2 * math.pi * freq) * math.sin(2 * math.pi * freq * x))

def spring(o, path, t0, a, b, dur=1.2, freq=2.2, damp=5.5):
    """Leva de a para b com mola, a partir do segundo t0. a e b: numero ou tupla. freq maior = mais nervoso; damp maior = para antes."""
    n = int(dur * FPS); f0 = round(FR(t0)); seq = isinstance(a, (tuple, list))
    for i in range(n + 1):
        k = bounce(i / FPS, freq, damp) if i < n else 1.; key(o, path, f0 + i, tuple(p + (q - p) * k for p, q in zip(a, b)) if seq else a + (b - a) * k)
    interp(o, 'LINEAR', None, path)

def pop(o, t0, dur=1., freq=2.3, damp=6): spring(o, 'scale', t0, (.001,) * 3, (1,) * 3, dur, freq, damp)

def show(o, spans):
    """Liga e desliga sem transicao: spans = [(quadro, aparece?)]."""
    for f, on in spans: o.hide_render = not on; o.keyframe_insert('hide_render', frame=f)

def on_twos(S, step=2):
    """Anime anda a 12 desenhos por segundo: cada pose dura dois quadros. Chame por ultimo."""
    for o in list(S.objects):
        for fc in curves(o): m = fc.modifiers.new('STEPPED'); m.frame_step = step; m.frame_offset = 1

# ---------- texto
def load(path): return bpy.data.fonts.load(path, check_existing=True)

def letters(body, size, mat, width=None, font=None, extrude=.10, bev=.012, gap=1.02, air=0.):
    """Uma peca por letra, na posicao certa da palavra, em pe e centrada. width = largura maxima: palavra comprida diminui sozinha.
    air = folga a mais entre as letras, que nao encolhe com a palavra: use quando houver outline().
    Devolve [(pivo, letra)]: anime o pivo."""
    if not body.strip(): return []
    if width: air = min(air, .35 * width / len(body))   # palavra muito longa: a folga nao pode comer a letra
    f = load(font or BLACK); t = text('mede', 'H', size, mat, f, 0, 0, 'LEFT'); up = bpy.context.view_layer
    def w(s): t.data.body = s + '|'; up.update(); a = t.dimensions.x; t.data.body = '|'; up.update(); return a - t.dimensions.x
    xs = [w(body[:i]) * gap for i in range(len(body) + 1)]; bpy.data.objects.remove(t); k = max(.05, min(1., (width - air * len(body)) / xs[-1])) if width and xs[-1] else 1.; xs = [x * k + i * air for i, x in enumerate(xs)]; out = []
    for i, c in enumerate(body):
        if c == ' ': continue
        p = empty('p_' + c, ((xs[i] + xs[i + 1]) / 2 - xs[-1] / 2, 0, 0)); l = text('l_' + c, c, size * k, mat, f, extrude * max(k, .5), bev * k); l['texto'] = body; l.rotation_euler = (math.radians(90), 0, 0); l.parent = p; out.append((p, l))
    return out

def label(body, size, mat, at, parent=None, align='CENTER', font=None, extrude=.002, width=None, bev=0):
    """Texto inteiro, em pe, de frente. width = largura maxima."""
    t = text('t_' + body[:8], body, size, mat, load(font or BOLD), extrude, bev, align); t.rotation_euler = (math.radians(90), 0, 0); t.location = at
    bpy.context.view_layer.update(); w = t.dimensions.x
    if width and w > width: t.data.size = size * width / w
    t.parent = parent; bpy.context.view_layer.update(); return t

def to_mesh(o):
    """Letra ou tubo vira malha: preciso antes de outline()."""
    for q in bpy.context.scene.objects: q.select_set(q == o)
    bpy.context.view_layer.objects.active = o; bpy.ops.object.convert(target='MESH'); return bpy.context.object

# ---------- pecas
def card(name, w, h, mat, r=.12, d=.04):
    """Cartao de tela com canto redondo, em pe, de frente, centrado."""
    r = min(r, w / 2 - .001, h / 2 - .001); P = []
    for cx, cz, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)): P += [(cx + r * math.cos(math.radians(a0 + 90 * i / 12)), cz + r * math.sin(math.radians(a0 + 90 * i / 12))) for i in range(13)]
    return slab(name, P, mat, d)

def slab(name, P, mat, d=.12, bv=None):
    """Contorno [(x, z)] vira placa de espessura d, em pe."""
    n = len(P); v = [(x, -d / 2, z) for x, z in P] + [(x, d / 2, z) for x, z in P]
    o = mesh(name, v, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], mat, False); bevel(o, bv or min(.012, d / 3), 3, 40); return o

def ball(name, r, mat): return lathe(name, [(r * math.sin(math.pi * a / 24), -r * math.cos(math.pi * a / 24)) for a in range(25)], mat, 48, 180)
def ring(name, r, mat, k=.36): return lathe(name, [(r + r * k * math.cos(2 * math.pi * a / 24), r * k * math.sin(2 * math.pi * a / 24)) for a in range(25)], mat, 64, 180)
def heart(name, s, mat): return slab(name, [(s * 16 * math.sin(a) ** 3 / 17, s * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 17) for a in [2 * math.pi * i / 48 for i in range(48)]], mat, .12, .035)
def star(name, s, mat): return slab(name, [(s * (1 if i % 2 else .5) * math.sin(math.pi * i / 5), -s * (1 if i % 2 else .5) * math.cos(math.pi * i / 5)) for i in range(10)], mat, .12, .03)

def picture(path, w, h, r=.12):
    """Imagem da pessoa (print de tela, foto) numa placa de w x h com canto redondo, sem mudar a cor. Cobre a placa inteira: o que sobra e cortado."""
    if not os.path.isfile(path): sys.exit(f'Imagem nao encontrada: {path}')
    try: im = bpy.data.images.load(os.path.abspath(path)); a, b = im.size
    except RuntimeError: a = b = 0
    if not a or not b: sys.exit(f'Imagem que o Blender nao conseguiu abrir: {path}. Salve de novo em PNG ou JPG.')
    m = bpy.data.materials.new('imagem'); nt = nodes(m); k = max(w / a, h / b)
    tc = N(nt, 'ShaderNodeTexCoord'); mp = N(nt, 'ShaderNodeCombineXYZ'); sx = N(nt, 'ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sx.inputs[0]); t = N(nt, 'ShaderNodeTexImage'); t.image = im; t.extension = 'EXTEND'
    nt.links.new(math_(nt, 'MULTIPLY_ADD', sx.outputs[0], 1 / (a * k), .5), mp.inputs[0]); nt.links.new(math_(nt, 'MULTIPLY_ADD', sx.outputs[2], 1 / (b * k), .5), mp.inputs[1]); nt.links.new(mp.outputs[0], t.inputs[0])
    e = N(nt, 'ShaderNodeEmission'); o = N(nt, 'ShaderNodeOutputMaterial'); nt.links.new(t.outputs[0], e.inputs[0]); nt.links.new(e.outputs[0], o.inputs[0]); return card('imagem', w, h, m, r, .02)

# ---------- desenho animado (so no Eevee)
def glow(name, c, strength=1.):
    m = bpy.data.materials.new(name); nt = nodes(m); e = N(nt, 'ShaderNodeEmission'); o = N(nt, 'ShaderNodeOutputMaterial'); e.inputs[0].default_value = c; e.inputs[1].default_value = strength; nt.links.new(e.outputs[0], o.inputs[0]); return m

def toon(name, light, dark, spec=None, cut=.5):
    """Duas cores com borda seca. spec = cor do brilho; cut = onde a sombra comeca."""
    m = bpy.data.materials.new(name); nt = nodes(m); d = N(nt, 'ShaderNodeBsdfDiffuse'); s = N(nt, 'ShaderNodeShaderToRGB'); r = N(nt, 'ShaderNodeValToRGB'); e = N(nt, 'ShaderNodeEmission'); o = N(nt, 'ShaderNodeOutputMaterial')
    d.inputs[0].default_value = (.8, .8, .8, 1); r.color_ramp.interpolation = 'CONSTANT'; q = r.color_ramp.elements; q[0].color = dark; q[1].position = cut; q[1].color = light
    nt.links.new(d.outputs[0], s.inputs[0]); nt.links.new(s.outputs[0], r.inputs[0]); c = r.outputs[0]
    if spec:
        g = N(nt, 'ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .18; g2 = N(nt, 'ShaderNodeShaderToRGB'); r2 = N(nt, 'ShaderNodeValToRGB'); r2.color_ramp.interpolation = 'CONSTANT'; k = r2.color_ramp.elements; k[0].color = (0, 0, 0, 1); k[1].position = .9; k[1].color = (1, 1, 1, 1)
        x = N(nt, 'ShaderNodeMix', data_type='RGBA'); nt.links.new(g.outputs[0], g2.inputs[0]); nt.links.new(g2.outputs[0], r2.inputs[0]); nt.links.new(r2.outputs[0], x.inputs[0]); nt.links.new(c, x.inputs[6]); x.inputs[7].default_value = spec; c = x.outputs[2]
    nt.links.new(c, e.inputs[0]); nt.links.new(e.outputs[0], o.inputs[0]); return m

def outline(o, width=.02, color=(.012, .010, .018, 1)):
    """Contorno de desenho: casca virada do avesso, que so aparece na borda. Letra e tubo: passe antes por to_mesh()."""
    m = bpy.data.materials.get('contorno') or glow('contorno', color); m.use_backface_culling = True
    try: m.use_backface_culling_shadow = True
    except Exception: pass
    o.data.materials.append(m); k = o.modifiers.new('contorno', 'SOLIDIFY'); k.thickness = width; k.offset = 1; k.use_flip_normals = True; k.material_offset = len(o.data.materials) - 1; k.use_rim = False; return o
