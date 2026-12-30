# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2027 FRACTAL EDITORA LTDA
# SPDX-License-Identifier: GPL-3.0-or-later
# Programa livre, sem garantia: use, mude e repasse nos termos da GNU GPL 3 ou posterior (LICENSE-GPL-3.0.txt, na pasta da skill).
"""Biblioteca de estudio para cenas em Blender 5.x (Eevee), sem abrir a janela.
No topo da cena: import sys, os; sys.path.insert(0, os.environ['RCX_BLENDER_STUDIO']); from studio import *"""
import bpy, math, random, sys, os
from mathutils import Vector, Matrix, noise
FPS = int(next((a[4:] for a in sys.argv if a.startswith('fps=')), 24))   # 24 por segundo: cara de cinema e 20 % menos quadros que 30

def hexc(h, a=1.0):
    h = h.lstrip('#'); v = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v) + (a,)

def reset(w=1080, h=1920, samples=48, pct=100):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'BLENDER_EEVEE'
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, pct
    s.render.fps = FPS
    e = s.eevee
    e.taa_render_samples = samples
    e.use_raytracing = True
    for k, v in (('ray_tracing_method', 'SCREEN'), ('use_shadows', True), ('shadow_ray_count', 2), ('shadow_step_count', 8)):
        try: setattr(e, k, v)
        except Exception as x: print('eevee', k, x)
    try:
        o = e.ray_tracing_options; o.resolution_scale = '1'; o.use_denoise = True; o.trace_max_roughness = .5; o.screen_trace_quality = 1.0; o.screen_trace_thickness = .35
    except Exception as x: print('rt', x)
    s.view_settings.view_transform = 'AgX'
    try: s.view_settings.look = 'AgX - Medium High Contrast'
    except Exception as x: print('look', x)
    s.render.image_settings.file_format = 'PNG'
    return s

def nodes(mat):
    mat.use_nodes = True; nt = mat.node_tree; nt.nodes.clear(); return nt

def N(nt, typ, **kw):
    n = nt.nodes.new(typ)
    for k, v in kw.items():
        if k.startswith('i_'):
            n.inputs[k[2:].replace('_', ' ')].default_value = v
        else: setattr(n, k, v)
    return n

def math_(nt, op, a, b=None, c=None, clamp=False):
    n = nt.nodes.new('ShaderNodeMath'); n.operation = op; n.use_clamp = clamp
    for i, x in enumerate((a, b, c)):
        if x is None: continue
        if isinstance(x, (int, float)): n.inputs[i].default_value = x
        else: nt.links.new(x, n.inputs[i])
    return n.outputs[0]

def principled(name, color, metal=0., rough=.4, **kw):
    """Material padrao. O nome do no fica em m['p']: m.node_tree.nodes[m['p']] da acesso para animar ou ligar textura."""
    m = bpy.data.materials.new(name); nt = nodes(m)
    p = N(nt, 'ShaderNodeBsdfPrincipled'); o = N(nt, 'ShaderNodeOutputMaterial')
    p.inputs['Base Color'].default_value = color; p.inputs['Metallic'].default_value = metal; p.inputs['Roughness'].default_value = rough
    for k, v in kw.items(): p.inputs[k].default_value = v
    nt.links.new(p.outputs[0], o.inputs[0]); m['p'] = p.name
    return m

def studio_world(scene, boxes, base=(.0012, .0016, .004), strength=1.0, cam_color=None):
    """Estudio na luz do mundo: cada caixa = (direcao, meia-largura, meia-altura, cor, forca). A camera ve preto;
    o metal e o vidro veem as caixas de luz em qualquer angulo, sem depender do que esta na tela."""
    w = bpy.data.worlds.new('studio'); scene.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
    tc = N(nt, 'ShaderNodeTexCoord'); out = N(nt, 'ShaderNodeOutputWorld')
    total = None
    for d, hw, hh, col, st in boxes:
        d = Vector(d).normalized(); up = Vector((0, 0, 1)) if abs(d.z) < .95 else Vector((0, 1, 0))
        r = d.cross(up).normalized(); u = r.cross(d).normalized()
        def dot(v):
            n = N(nt, 'ShaderNodeVectorMath', operation='DOT_PRODUCT'); nt.links.new(tc.outputs['Generated'], n.inputs[0]); n.inputs[1].default_value = v; return n.outputs['Value']
        dz = math_(nt, 'MAXIMUM', dot(d), .001)
        fx = math_(nt, 'ABSOLUTE', math_(nt, 'DIVIDE', dot(r), dz)); fy = math_(nt, 'ABSOLUTE', math_(nt, 'DIVIDE', dot(u), dz))
        def edge(f, h):
            n = N(nt, 'ShaderNodeMapRange', interpolation_type='SMOOTHSTEP'); nt.links.new(f, n.inputs['Value'])
            n.inputs['From Min'].default_value = h * 1.12; n.inputs['From Max'].default_value = h * .82; return n.outputs[0]
        m = math_(nt, 'MULTIPLY', edge(fx, hw), edge(fy, hh))
        m = math_(nt, 'MULTIPLY', m, math_(nt, 'GREATER_THAN', dot(d), .05))
        e = N(nt, 'ShaderNodeBackground'); e.inputs['Color'].default_value = col; nt.links.new(math_(nt, 'MULTIPLY', m, st), e.inputs['Strength'])
        if total is None: total = e.outputs[0]
        else:
            a = N(nt, 'ShaderNodeAddShader'); nt.links.new(total, a.inputs[0]); nt.links.new(e.outputs[0], a.inputs[1]); total = a.outputs[0]
    b = N(nt, 'ShaderNodeBackground'); b.inputs['Color'].default_value = (*base, 1); b.inputs['Strength'].default_value = strength
    a = N(nt, 'ShaderNodeAddShader'); nt.links.new(total, a.inputs[0]); nt.links.new(b.outputs[0], a.inputs[1])
    lp = N(nt, 'ShaderNodeLightPath'); mx = N(nt, 'ShaderNodeMixShader'); cb = N(nt, 'ShaderNodeBackground')
    cb.inputs['Color'].default_value = cam_color or (.0012, .0016, .004, 1)
    nt.links.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); nt.links.new(a.outputs[0], mx.inputs[1]); nt.links.new(cb.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs[0])
    try: w.probe_resolution = '2048'
    except Exception as x: print('probe', x)
    return w

def area(name, loc, target, size, energy, color=(1, 1, 1), size_y=None):
    l = bpy.data.lights.new(name, 'AREA'); l.energy = energy; l.color = color[:3]; l.size = size
    if size_y: l.shape = 'RECTANGLE'; l.size_y = size_y
    o = bpy.data.objects.new(name, l); bpy.context.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o

def mesh(name, verts, faces, mat=None, smooth=True, col=None):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    if mat: me.materials.append(mat)
    if smooth: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    o = bpy.data.objects.new(name, me); (col or bpy.context.collection).objects.link(o); return o

def lathe(name, prof, mat=None, seg=128, smooth_angle=35):
    """Gira um perfil [(raio, z)] em volta do eixo Z. Suba o perfil por fora; para parede oca, suba por fora, passe a borda e desca por dentro."""
    v, f = [], []; n = len(prof)
    for i in range(seg):
        a = 2 * math.pi * i / seg
        v += [(r * math.cos(a), r * math.sin(a), z) for r, z in prof]
    for i in range(seg):
        j = (i + 1) % seg
        f += [(i * n + k, j * n + k, j * n + k + 1, i * n + k + 1) for k in range(n - 1)]
    o = mesh(name, v, f, mat); sharp(o, smooth_angle); return o

def sharp(o, deg=35):
    try: o.data.set_sharp_from_angle(angle=math.radians(deg))
    except Exception as x: print('sharp', x)

def bevel(o, w, seg=3, deg=35):
    m = o.modifiers.new('bevel', 'BEVEL'); m.width = w; m.segments = seg; m.limit_method = 'ANGLE'; m.angle_limit = math.radians(deg)
    m.harden_normals = True; return m

def key(o, path, frame, value):
    """Grava um quadro-chave; o caminho pode ser 'location' ou 'inputs[0].default_value' num no."""
    if '.' in path:
        a, b = path.rsplit('.', 1); t = o.path_resolve(a)
    else: t, b = o, path
    setattr(t, b, value); t.keyframe_insert(b, frame=frame)

def curves(idb):
    ad = idb.animation_data
    if not ad or not ad.action: return []
    a = ad.action
    if hasattr(a, 'fcurves') and len(getattr(a, 'fcurves')): return list(a.fcurves)
    out = []
    for l in getattr(a, 'layers', []):
        for s in l.strips:
            for cb in s.channelbags: out += list(cb.fcurves)
    return out

def interp(idb, kind='BEZIER', ease=None, path=None):
    for fc in curves(idb):
        if path and path not in fc.data_path: continue
        for k in fc.keyframe_points:
            k.interpolation = kind
            if ease: k.easing = ease

def fit_distance(height, lens=50, margin=1.25):
    """Distancia da camera para um objeto desta altura caber no quadro. Altura visivel = distancia x 36 / lente.
    Em video vertical a largura visivel e 9/16 da altura: para objeto largo, passe largura x 16 / 9."""
    return height * margin * lens / 36

def camera(scene, lens=50, fstop=2.8):
    """Devolve (camera, alvo, foco): a camera olha para o alvo e foca no foco. Anime com camera_path."""
    c = bpy.data.cameras.new('cam'); c.lens = lens; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36
    c.dof.use_dof = True; c.dof.aperture_fstop = fstop
    o = bpy.data.objects.new('cam', c); bpy.context.collection.objects.link(o); scene.camera = o
    t = bpy.data.objects.new('aim', None); bpy.context.collection.objects.link(t)
    k = o.constraints.new('TRACK_TO'); k.target = t; k.track_axis = 'TRACK_NEGATIVE_Z'; k.up_axis = 'UP_Y'
    f = bpy.data.objects.new('focus', None); bpy.context.collection.objects.link(f); c.dof.focus_object = f
    return o, t, f

def text(name, body, size, mat, font=None, extrude=.05, bev=.008, align='CENTER', weight=0.):
    """Texto plano, deitado no chao: rotation_euler = (radians(90), 0, 0) o deixa de frente. font = bpy.data.fonts.load('caminho.ttf').
    weight=.018 engrossa fonte variavel, que o Blender abre so no peso padrao."""
    c = bpy.data.curves.new(name, 'FONT'); c.body = body; c.size = size; c.extrude = extrude; c.bevel_depth = bev; c.bevel_resolution = 3
    c.align_x = align
    if font: c.font = font
    c.offset = size * weight; o = bpy.data.objects.new(name, c); o['texto'] = body; bpy.context.collection.objects.link(o); c.materials.append(mat); return o

def args():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    return dict(x.split('=', 1) for x in a)

def measure(scene, frames):
    """Antes do final: mede, sem renderizar, o texto parado (ou andando devagar) fora da area livre, o texto que nunca entra no quadro e os quadros em que algo anda mais rapido.
    Texto e o que nasceu de text(), label(), letters() ou text_on_cylinder(). Devolve os quadros que vale olhar com borrao."""
    import re, time
    if scene.camera is None: sys.exit('A cena nao tem camera: crie uma com camera() e rode de novo.')
    W, H = scene.render.resolution_x, scene.render.resolution_y; X, Y = W / 1080, H / 1920; fps = scene.render.fps / scene.render.fps_base
    x0, x1, y0, y1 = (140 * X, 940 * X, 230 * Y, 1530 * Y) if W / H < .7 else (W * .04, W * .96, H * .04, H * .96)
    slow, need = W * .25 * 3 / fps, min(max(3, round(fps / 4)), len(frames))   # devagar = menos de 1/4 da largura por segundo; so conta se durar 1/4 de segundo
    last, speed, out, inside, big, t0 = {}, {}, {}, {}, {}, time.time(); span = lambda q: (min(p[0] for p in q), max(p[0] for p in q), min(p[1] for p in q), max(p[1] for p in q))
    px = lambda v: ((v.x / v.w + 1) * W / 2, (1 - v.y / v.w) * H / 2)
    for f in range(frames[0] - 3, frames[-1] + 1):   # tres quadros antes: o primeiro ja nasce medido
        if time.time() - t0 > 20: print('MEDINDO', f, flush=True); t0 = time.time()
        scene.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); cam = scene.camera.evaluated_get(dg); P = cam.calc_matrix_camera(dg, x=W, y=H) @ cam.matrix_world.inverted(); top = {}
        for o in scene.objects:
            if o.type not in ('MESH', 'FONT', 'CURVE') or o.hide_render: continue
            word = o.get('texto') or (o.data.body if o.type == 'FONT' else None); e = o.evaluated_get(dg); M = P @ e.matrix_world; q = [M @ Vector((*c, 1)) for c in e.bound_box]
            if word and f >= frames[0]: big[o.name] = word; inside.setdefault(o.name, False)
            if any(v.w <= 0 for v in q): continue   # atras da camera
            q = [px(v) for v in q]; a, b, c, d = span(q); off = b < 0 or a > W or d < 0 or c > H
            if max(b - a, d - c) < W * .012: continue   # ainda sumido
            if word and f >= frames[0] and not off: inside[o.name] = True
            if off or (not word and b - a > W * 1.5): continue   # esperando a vez, ou cenario
            go = lambda r: max(math.dist(p, s) for p, s in zip(q, r)); hist = last.setdefault(o.name, {}); kind = word or re.sub(r'[._ -]?\d+$', '', re.sub(r'\.\d+$', '', o.name))
            if f - 1 in hist: top[kind] = max(top.get(kind, 0), go(hist[f - 1]))
            if word and f >= frames[0] and f - 3 in hist and go(hist[f - 3]) < slow and (a < x0 or b > x1 or c < y0 or d > y1):
                try: me = e.to_mesh(); v = [M @ Vector((*p.co, 1)) for p in me.vertices]; e.to_mesh_clear()   # a caixa passou: confere pelo contorno de verdade
                except RuntimeError: v = []
                v = [px(p) for p in v if p.w > 0]
                if v: a, b, c, d = span(v)
                for side, v in (('a esquerda', x0 - a), ('a direita', b - x1), ('em cima', y0 - c), ('embaixo', d - y1)):
                    if v > W * .008: r = out.setdefault((o.name, word, side), [f, f, 0, 0]); r[1] = f; r[2] = max(r[2], v); r[3] += 1
            hist[f] = q; hist.pop(f - 4, None)
        if f >= frames[0]: speed[f] = top
    bad = {}; names = lambda ws: ', '.join('"%s"' % w for w in dict.fromkeys(ws))
    for (n, w, side), (a, b, v, k) in out.items():
        if k >= need: bad.setdefault(side, []).append((w, a, b, v))
    for side, r in bad.items(): print('ATENCAO: texto fora da area livre, %s: %s (ate %d px, quadros %d a %d)' % (side, names(q[0] for q in r), max(q[3] for q in r), min(q[1] for q in r), max(q[2] for q in r)), flush=True)
    whole = {w for n, w in big.items() if inside[n]}; lost = [w for n, w in big.items() if not inside[n]]; cut, never = [w for w in lost if w in whole], [w for w in lost if w not in whole]
    if cut: print('ATENCAO: parte deste texto nunca aparece no quadro neste intervalo: ' + names(cut), flush=True)
    if never: print('ATENCAO: este texto nunca aparece no quadro neste intervalo: ' + names(never), flush=True)
    if not bad and not lost: print('area livre: ' + ('nenhum texto parado fora dela' if big else 'a cena nao tem texto que eu saiba medir; confira a olho'), flush=True)
    pick, used = {}, {}
    fast = sorted(((v, f, k) for f, r in speed.items() for k, v in r.items() if v > W * .02), key=lambda c: (-c[0], c[1]))
    for most in (2, 5):   # primeiro, dois por tipo: o confete nao toma todas as vagas; depois completa com o que sobrar
        for v, f, kind in fast:
            if len(pick) < 5 and used.get(kind, 0) < most and all(abs(f - p) > max(3, len(frames) // 16) for p in pick): pick[f] = v; used[kind] = used.get(kind, 0) + 1
    print('quadros mais rapidos: ' + (', '.join('%d (%d px)' % (f, pick[f]) for f in sorted(pick)) or 'nenhum, a cena anda devagar'), flush=True)
    return sorted({*pick, frames[len(frames) * 2 // 3], frames[-1]})

def run(scene, A):
    """frames=1,40,80 renderiza quadros soltos; range=1-300 a sequencia; pula o que ja existe (retoma se parar)."""
    import time
    bake_cloth(scene); out = A['out']; os.makedirs(out, exist_ok=True)
    fr = [int(x) for x in A['frames'].split(',')] if 'frames' in A else list(range(*[int(x) + i for i, x in enumerate(A['range'].split('-'))], int(A.get('step', 1))))
    if A.get('ready') == '1': fr = measure(scene, fr)
    for f in fr:
        p = os.path.join(out, 'f_%04d.png' % f)
        if os.path.exists(p) and A.get('force') != '1': continue
        t = time.time(); scene.frame_set(f); part = os.path.join(out, 'part_%04d.png' % f); scene.render.filepath = part  # grava inteiro ou nada: quadro cortado por queda nao passa por pronto
        bpy.ops.render.render(write_still=True); os.replace(part, p)
        print('FRAME %d %.1fs' % (f, time.time() - t), flush=True)
    if scene.render.film_transparent: print('TRANSPARENTE', flush=True)   # o blend.py escolhe um video com transparencia


# ---------- receitas que resolvem defeitos conhecidos do Eevee
def out_of_trace(mat):
    """Tira o material do tracado de tela: o texto gravado deixa de aparecer dobrado no vidro. Some tambem do reflexo no chao e na agua."""
    mat.surface_render_method = 'BLENDED'; return mat

def clear_cover(name='cover', shine=.30):
    """Tampa transparente (cristal de relogio, vitrine) sem refracao: transparente + brilho, so faces da frente."""
    m = bpy.data.materials.new(name); q = nodes(m); lw = N(q, 'ShaderNodeLayerWeight'); lw.inputs[0].default_value = .22
    t = N(q, 'ShaderNodeBsdfTransparent'); g = N(q, 'ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .03
    x = N(q, 'ShaderNodeMixShader'); q.links.new(math_(q, 'MINIMUM', lw.outputs[0], shine), x.inputs[0]); q.links.new(t.outputs[0], x.inputs[1]); q.links.new(g.outputs[0], x.inputs[2])
    o = N(q, 'ShaderNodeOutputMaterial'); q.links.new(x.outputs[0], o.inputs[0]); m.surface_render_method = 'BLENDED'; m.use_backface_culling = True; return m

def glass(name, color=(.93, .97, 1, 1), ior=1.25, wall=None):
    """Vidro que refrata. Precisa de algo claro atras (backdrop), senao fica preto. IOR baixo evita buraco preto.
    Pote ou copo com alguma coisa dentro: use wall=.03 (espessura da parede) e, no objeto, visible_shadow = False;
    sem isso o Eevee trata o pote como macico e o conteudo sai preto."""
    m = principled(name, color, 0, 0, **{'Transmission Weight': 1., 'IOR': ior}); m.use_raytrace_refraction = True
    if wall:
        m.thickness_mode = 'SLAB'; q = m.node_tree; v = N(q, 'ShaderNodeValue'); v.outputs[0].default_value = wall
        q.links.new(v.outputs[0], next(n for n in q.nodes if n.type == 'OUTPUT_MATERIAL').inputs['Thickness'])
    return m

def jar(name, r0, r1, h, wall=.009, lip=.034, seg=160):
    """Pote, copo ou vidro transparente e aberto, com coisa solida dentro (doce, creme, granola, vela): r0 = raio embaixo, r1 = raio em cima, h = altura, na escala dos exemplos (h perto de 1).
    No Cycles sai com parede de verdade, e e ai que fica com cara de foto; no Eevee, uma casca que so brilha, boa para provar rapido.
    O que vai dentro cabe em jar_radius(r0, r1, h, z) menos a parede e uma folga de .002. Peca para o motor certo antes: begin(A) ja resolve."""
    R = lambda z: jar_radius(r0, r1, h, z); zs = [.03 + (h - .03) * i / 14 for i in range(15)]; foot = [(0, .004), (R(0) - .03, .004), (R(0) - .008, .012)]
    if bpy.context.scene.render.engine == 'CYCLES':
        m = principled(name, (1, 1, 1, 1), 0, .015, **{'Transmission Weight': 1., 'IOR': 1.46}); t = R(h)
        rim = [(t + lip, h + .002), (t + lip + .004, h + .012), (t + lip - .004, h + .022), (t - .002, h + .022), (t - .010, h + .012)] if lip else [(t - wall * .5, h + .006)]
        o = lathe(name, foot + [(R(z), z) for z in zs] + rim + [(R(z) - wall, z) for z in zs[::-1]] + [(R(0) - .03, .016), (0, .016)], m, seg, 50)
    else:
        o = lathe(name, foot + [(R(z), z) for z in zs], clear_cover(name, .45), seg)
        if lip: t = R(h); b = lathe(name + '_borda', [(t - .012, h - .012), (t + .010, h - .014), (t + .028, h - .004), (t + .030, h + .010), (t + .018, h + .020), (t - .006, h + .018), (t - .014, h + .004), (t - .012, h - .012)], principled(name + '_borda', (.9, .92, .93, 1), 0, .12, Alpha=.38), seg, 80); b.visible_shadow = False; b.parent = o
    o.visible_shadow = False; return o

def jar_radius(r0, r1, h, z): return r0 + (r1 - r0) * z / h

def rounded_box(name, w, d, h, mat, z0=0, power=4.2, bv=.03):
    """Caixa de faces levemente curvas (superelipse): o reflexo corre no metal em vez de ficar chapado."""
    P = []
    for i in range(180):
        a = 2 * math.pi * i / 180; c, s = math.cos(a), math.sin(a); e = 2 / power
        P.append((w / 2 * math.copysign(abs(c) ** e, c), d / 2 * math.copysign(abs(s) ** e, s)))
    n = len(P); v = [(x, y, z0) for x, y in P] + [(x, y, z0 + h) for x, y in P]
    f = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))]
    o = mesh(name, v, f, mat); bevel(o, bv, 4, 40); return o

def cycles(scene, samples=32):
    """Motor lento e exato, no processador, com reducao de ruido: comida, liquido, vidro ou pote com alguma coisa dentro. Da cena inteira: --set engine=cycles (o blend.py ja escolhe tamanho e amostras)."""
    scene.render.engine = 'CYCLES'; c = scene.cycles; c.device = 'CPU'; c.samples = samples; c.use_adaptive_sampling = True; c.adaptive_threshold = .06
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 8; c.transmission_bounces = 8; c.caustics_reflective = c.caustics_refractive = False; return scene

def cloth(name, side, z, mat, end, slow=.3, wind=5.5, tilt=(7, -9, 33), n=130):
    """Pano quadrado que cai a partir de z. end = segundos da cena; slow = camera lenta (1 = tempo normal). O que ele toca precisa de solid(objeto). O calculo roda sozinho antes do render."""
    v = [((i / n - .5) * side, (j / n - .5) * side, .04 * side * math.sin(5.7 * i / n + .6) * math.cos(4.7 * j / n)) for j in range(n + 1) for i in range(n + 1)]
    o = mesh(name, v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], mat)
    o.location = (0, 0, z); o.rotation_euler = [math.radians(a) for a in tilt]; m = o.modifiers.new('pano', 'CLOTH'); s = m.settings; s.quality = 10; s.mass = .10; s.air_damping = 1.6; s.tension_stiffness = s.compression_stiffness = 8; s.shear_stiffness = 3
    s.bending_stiffness = .012; s.tension_damping = s.compression_damping = 2; s.bending_damping = .2; s.time_scale = slow; c = m.collision_settings; c.distance_min = .008; c.collision_quality = 4; c.use_self_collision = True; c.self_distance_min = .006; c.friction = 4
    b = o.modifiers.new('sub', 'SUBSURF'); b.levels = 0; b.render_levels = 1; e = o.modifiers.new('esp', 'SOLIDIFY'); e.thickness = .0025; m.point_cache.frame_start = 1; m.point_cache.frame_end = int(end * FPS) + 2
    if wind: bpy.ops.object.effector_add(type='TURBULENCE', location=(0, 0, 1)); f = bpy.context.object.field; f.strength = wind; f.size = .7; f.noise = 1.5; f.flow = .4
    return o

def solid(o, thickness=.01):
    """O pano para em cima deste objeto."""
    for q in ([o] if o.type == 'MESH' else [c for c in o.children_recursive if c.type == 'MESH']):   # um grupo, como planks(), vale por todas as pecas
        q.modifiers.new('solido', 'COLLISION'); q.collision.thickness_outer = thickness; q.collision.cloth_friction = 6
    return o

def bake_cloth(scene):
    """Calcula os panos em sequencia antes de renderizar; sem isto, um quadro solto mostra o pano parado no ar."""
    for o in scene.objects:
        for m in o.modifiers:
            if m.type == 'CLOTH' and not m.point_cache.is_baked:
                print('MEDINDO pano', o.name, flush=True)   # sinal de vida para o blend.py
                with bpy.context.temp_override(scene=scene, active_object=o, point_cache=m.point_cache): bpy.ops.ptcache.bake(bake=True)

def round_rect(name, w, d, h, mat, r=.04, z0=0, bv=.006, at=(0, 0)):
    """Caixa de canto com raio fixo (tecla, tampa, caderno, caixa de produto). A rounded_box arredonda em proporcao ao tamanho: peca pequena vira pastilha."""
    r = min(r, w * .49, d * .49)
    P = [(at[0] + sx * (w / 2 - r) + r * math.cos(a + k * math.pi / 14), at[1] + sy * (d / 2 - r) + r * math.sin(a + k * math.pi / 14)) for sx, sy, a in ((1, 1, 0), (-1, 1, math.pi / 2), (-1, -1, math.pi), (1, -1, 1.5 * math.pi)) for k in range(8)]
    n = len(P); f = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))]
    o = mesh(name, [(x, y, z0) for x, y in P] + [(x, y, z0 + h) for x, y in P], f, mat); bevel(o, bv, 3, 40); return o

def place(scene, photo='interior', strength=.35, turn=0., show=True, sun=False):
    """Lugar de verdade: uma foto de 360 graus (HDRI) ilumina a cena e aparece no fundo, desfocada pela camera.
    photo = arquivo .exr/.hdr da pessoa, ou um dos que ja vem no Blender: city courtyard forest interior night studio sunrise sunset (pouca resolucao: so com fundo bem desfocado).
    turn gira o lugar em graus: procure a janela atras ou ao lado do objeto. show=False usa so a luz.
    sun=True deixa o Eevee tirar da foto um sol de sombra dura: so para lugar aberto com sol. Dentro de casa ele faz um disco escuro embaixo do objeto."""
    photo = os.path.abspath(photo) if os.path.isfile(photo) else photo
    if not os.path.isfile(photo):
        q = os.path.join(bpy.utils.system_resource('DATAFILES'), 'studiolights', 'world', photo + '.exr')
        if not os.path.isfile(q): raise FileNotFoundError('foto do lugar nao encontrada: ' + photo)
        photo = q
    w = bpy.data.worlds.new('lugar'); scene.world = w
    try: w.sun_threshold = w.sun_threshold if sun else 0
    except Exception as x: print('sol', x)
    w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
    tc = N(nt, 'ShaderNodeTexCoord'); mp = N(nt, 'ShaderNodeMapping'); mp.inputs['Rotation'].default_value[2] = math.radians(turn)
    en = N(nt, 'ShaderNodeTexEnvironment'); en.interpolation = 'Cubic'; en.image = bpy.data.images.load(photo); bg = N(nt, 'ShaderNodeBackground'); bg.inputs[1].default_value = strength; o = N(nt, 'ShaderNodeOutputWorld')
    nt.links.new(tc.outputs['Generated'], mp.inputs[0]); nt.links.new(mp.outputs[0], en.inputs[0]); nt.links.new(en.outputs[0], bg.inputs[0])
    if show: nt.links.new(bg.outputs[0], o.inputs[0])
    else:
        lp = N(nt, 'ShaderNodeLightPath'); mx = N(nt, 'ShaderNodeMixShader'); pr = N(nt, 'ShaderNodeBackground'); pr.inputs[0].default_value = (0, 0, 0, 1)
        nt.links.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); nt.links.new(bg.outputs[0], mx.inputs[1]); nt.links.new(pr.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs[0])
    return bg

def photo_material(name, color, rough=None, height=None, size=1., tint=(1, 1, 1, 1), depth=.01):
    """Material fotografado (madeira, pedra, tecido): color, rough e height (no Poly Haven: diff, rough, disp) sao imagens do mesmo conjunto; caminho completo.
    size = lado da foto em unidades da cena; depth = altura do relevo, na mesma unidade."""
    m = principled(name, (.5, .5, .5, 1), 0, .5); nt = m.node_tree; p = nt.nodes[m['p']]; tc = N(nt, 'ShaderNodeTexCoord'); mp = N(nt, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / size,) * 3; nt.links.new(tc.outputs['Object'], mp.inputs[0])
    def img(path, cor):
        i = N(nt, 'ShaderNodeTexImage', projection='BOX', projection_blend=.25); i.image = bpy.data.images.load(os.path.abspath(path)); i.image.colorspace_settings.name = 'sRGB' if cor else 'Non-Color'; nt.links.new(mp.outputs[0], i.inputs[0]); return i.outputs[0]
    x = N(nt, 'ShaderNodeMixRGB', blend_type='MULTIPLY'); x.inputs[0].default_value = 1; x.inputs[2].default_value = tint; nt.links.new(img(color, True), x.inputs[1]); nt.links.new(x.outputs[0], p.inputs['Base Color'])
    if rough: nt.links.new(img(rough, False), p.inputs['Roughness'])
    if height: n = N(nt, 'ShaderNodeBump'); n.inputs['Distance'].default_value = depth; nt.links.new(img(height, False), n.inputs['Height']); nt.links.new(n.outputs[0], p.inputs['Normal'])
    return m

def backdrop(name, inner, outer, radius, loc, strength=1., fade=1.):
    """Disco de luz em degrade atras do objeto, de frente para a camera (olhando de -Y para +Y).
    Aparece a borda do disco? Use fade=.6 (o degrade termina antes da borda) e outer preto."""
    m = bpy.data.materials.new(name); q = nodes(m); tc = N(q, 'ShaderNodeTexCoord'); l = N(q, 'ShaderNodeVectorMath', operation='LENGTH'); q.links.new(tc.outputs['Object'], l.inputs[0])
    r = N(q, 'ShaderNodeValToRGB'); r.color_ramp.interpolation = 'EASE'; q.links.new(l.outputs['Value'], r.inputs[0]); r.color_ramp.elements[0].color = inner; r.color_ramp.elements[1].color = outer; r.color_ramp.elements[1].position = fade
    e = N(q, 'ShaderNodeEmission'); e.inputs[1].default_value = strength; q.links.new(r.outputs[0], e.inputs[0]); o = N(q, 'ShaderNodeOutputMaterial'); q.links.new(e.outputs[0], o.inputs[0])
    d = mesh(name, [(0, 0, 0)] + [(math.cos(2 * math.pi * i / 160), math.sin(2 * math.pi * i / 160), 0) for i in range(160)], [(0, i + 1, (i + 1) % 160 + 1) for i in range(160)], m, False)
    d.rotation_euler = (math.radians(90), 0, 0); d.scale = (radius,) * 3; d.location = loc; d.visible_shadow = False; return d

def explode(parts, t_open, t_close, t_done):
    """Vista explodida. parts = [(objeto, deslocamento (x, y, z), ordem 0..1)]; tempos em segundos.
    Ordem 0 sai primeiro e volta por ultimo; ordem 1 sai por ultimo e volta primeiro (peca de dentro = ordem maior).
    Cada peca sai em t_open + 0,4 x ordem, chega em 1,1 s, segue derivando mais 7 % ate t_close e chega em casa ate t_done.
    A saida e rapida: a camera precisa ja estar recuada em t_open + 0,3, senao a peca de cima sai do quadro (use fit_distance)."""
    if t_close < t_open + 1.6 or t_done < t_close + .5: raise ValueError('explode: deixe 1,6 s entre abrir e fechar, e 0,5 s para fechar')
    F = lambda t: t * FPS + 1
    for o, off, order in parts:
        b = o.location.copy(); far = b + Vector(off); drift = b + Vector(off) * 1.07; t0 = t_open + .4 * order; t1 = t_close + .15 * (1 - order); t2 = t_done - .2 * order
        for t, v in ((0, b), (t0, b), (t0 + 1.1, far), (t1, drift), (t2, b)): key(o, 'location', F(t), v)
        for fc in curves(o):
            if fc.data_path != 'location': continue
            for k in fc.keyframe_points:
                if abs(k.co.x - F(t0)) < .01: k.interpolation, k.easing = 'QUINT', 'EASE_OUT'
                elif abs(k.co.x - F(t1)) < .01: k.interpolation, k.easing = 'QUART', 'EASE_IN'
                else: k.interpolation = 'LINEAR'

def camera_path(rig, keys, through=False):
    """rig = camera(...); keys = [(segundos, posicao, alvo, foco)]. Parte e chega devagar, e fica parada depois da ultima chave.
    through=True: a camera ja entra andando e sai andando, para plano cortado seco com outro. Ponha a ultima chave no fim do que sera renderizado, nao no segundo do corte."""
    for t, *vals in keys:
        for o, v in zip(rig, vals): key(o, 'location', t * FPS + 1, v)
    for o in rig:
        for fc in curves(o):
            for k in fc.keyframe_points: k.interpolation = 'BEZIER'; k.handle_left_type = k.handle_right_type = 'AUTO_CLAMPED'
            if through and len(fc.keyframe_points) > 1: fc.keyframe_points[0].handle_right_type = fc.keyframe_points[-1].handle_left_type = 'VECTOR'; fc.update()

def begin(A, w=1080, h=1920):
    """Cena limpa com as opcoes da linha de comando: pct, samples, mb (borrao de movimento)."""
    s = reset(w, h, int(A.get('samples', 48)), int(A.get('pct', 100)))
    if A.get('engine') == 'cycles': cycles(s, int(A.get('samples', 32)))
    noise.seed_set(4); random.seed(4)   # sem semente, rocha e terreno por ruido saem diferentes a cada abertura do Blender
    s.render.use_motion_blur = A.get('mb', '1') == '1'
    s.render.motion_blur_shutter = .5; s.eevee.motion_blur_steps = int(A.get('steps', 4)); return s

def tube(name, points, radius, mat):
    """Tubo por pontos (x, y, z): alca, cabo, mola, aro."""
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = radius; c.bevel_resolution = 6; c.resolution_u = 16
    sp = c.splines.new('NURBS'); sp.points.add(len(points) - 1); sp.use_endpoint_u = True; sp.order_u = min(4, len(points))
    for p, q in zip(sp.points, points): p.co = (*q, 1)
    c.materials.append(mat); o = bpy.data.objects.new(name, c); bpy.context.collection.objects.link(o); return o

def relief(mat, scale=(1, 1, 60), size=6, depth=.004):
    """Relevo fino num material de principled(). scale estica o grao: (1, 1, 60) da aco escovado em volta; (1, 1, 1) da pintura a po."""
    q = mat.node_tree; tc = N(q, 'ShaderNodeTexCoord'); mp = N(q, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = scale; q.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    n = N(q, 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value = size; n.inputs['Detail'].default_value = 5; q.links.new(mp.outputs[0], n.inputs['Vector'])
    b = N(q, 'ShaderNodeBump'); b.inputs['Distance'].default_value = depth; b.inputs['Strength'].default_value = 1; q.links.new(n.outputs[0], b.inputs['Height']); q.links.new(b.outputs[0], q.nodes[mat['p']].inputs['Normal']); return mat

def _wrap(x, z, r): return (r * math.sin(x / r), -r * math.cos(x / r), z)

def label_on_cylinder(name, radius, width, z0, z1, mat, seg=64):
    """Rotulo de papel dobrado num cilindro, de frente para -Y. Objeto redondo so mostra que gira pelo rotulo: termine o giro com ele de frente."""
    r = radius + .003; v = [_wrap(-width / 2 + width * i / seg, z, r) for i in range(seg + 1) for z in (z0, z1)]
    return mesh(name, v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(seg)], mat)

def text_on_cylinder(name, body, size, radius, z, mat, font=None, spacing=1.):
    """Texto dobrado no mesmo cilindro, por cima do rotulo."""
    o = text(name, body, size, mat, font, 0, 0); o.data.space_character = spacing; o.data.resolution_u = 12; bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); r = radius + .006
    for v in me.vertices: v.co = _wrap(v.co.x, z + v.co.y, r)
    n = bpy.data.objects.new(name, me); n['texto'] = body; bpy.context.collection.objects.link(n); bpy.data.objects.remove(o); return n

def wood(name, dark=(.20, .095, .038, 1), light=(.40, .21, .09, 1), rings=7., rough=.45):
    """Madeira macica: aneis em volta de um eixo deitado (X), entao o veio corre no tampo e nas laterais."""
    m = principled(name, light, 0, rough); q = m.node_tree; p = q.nodes[m['p']]; tc = N(q, 'ShaderNodeTexCoord'); mp = N(q, 'ShaderNodeMapping')
    mp.inputs['Location'].default_value = (0, .35, .9); mp.inputs['Scale'].default_value = (.12, 1, 1); q.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    w = N(q, 'ShaderNodeTexWave', wave_type='RINGS', rings_direction='X'); w.inputs['Scale'].default_value = rings; w.inputs['Distortion'].default_value = 3.5; w.inputs['Detail'].default_value = 3; w.inputs['Detail Scale'].default_value = 1.4; q.links.new(mp.outputs[0], w.inputs['Vector'])
    c = N(q, 'ShaderNodeValToRGB'); c.color_ramp.elements[0].color = dark; c.color_ramp.elements[1].color = light; q.links.new(w.outputs['Fac'], c.inputs[0]); q.links.new(c.outputs[0], p.inputs['Base Color'])
    b = N(q, 'ShaderNodeBump'); b.inputs['Strength'].default_value = .25; b.inputs['Distance'].default_value = .006; q.links.new(w.outputs['Fac'], b.inputs['Height']); q.links.new(b.outputs[0], p.inputs['Normal']); return m

def wear(mat, low, high, size=6):
    """Marca leve de uso num material de principled(): a rugosidade varia entre low e high. Em metal, diferenca de .06 a .08 parece usado e .20 parece sujo; madeira e papel aceitam mais."""
    q = mat.node_tree; tc = N(q, 'ShaderNodeTexCoord'); n = N(q, 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value = size; n.inputs['Detail'].default_value = 6; q.links.new(tc.outputs['Object'], n.inputs['Vector']); r = N(q, 'ShaderNodeMapRange')
    for k, v in (('From Min', .3), ('From Max', .7), ('To Min', low), ('To Max', high)): r.inputs[k].default_value = v
    q.links.new(n.outputs[0], r.inputs['Value']); q.links.new(r.outputs[0], q.nodes[mat['p']].inputs['Roughness']); return mat

def uneven(mat):
    """Quebra o veio regular de wood(): manchas longas e fibras finas ao longo de X. Serve tambem em cor lisa."""
    q = mat.node_tree; p = q.nodes[mat['p']]; i = p.inputs['Base Color']; tc = N(q, 'ShaderNodeTexCoord')
    c = i.links[0].from_socket if i.links else None
    for scale, a, b in (((.35, 5, 5), .55, 1.25), ((1.5, 34, 34), .72, 1.12)):
        mp = N(q, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = scale; n = N(q, 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1; n.inputs['Detail'].default_value = 6; r = N(q, 'ShaderNodeMapRange'); r.clamp = True
        for k, v in (('From Min', .32), ('From Max', .68), ('To Min', a), ('To Max', b)): r.inputs[k].default_value = v
        q.links.new(tc.outputs['Object'], mp.inputs[0]); q.links.new(mp.outputs[0], n.inputs['Vector']); q.links.new(n.outputs[0], r.inputs['Value'])
        x = N(q, 'ShaderNodeMixRGB', blend_type='MULTIPLY'); x.inputs[0].default_value = 1; (q.links.new(c, x.inputs[1]) if c else setattr(x.inputs[1], 'default_value', i.default_value)); q.links.new(r.outputs[0], x.inputs[2]); c = x.outputs[0]
    q.links.new(c, p.inputs['Base Color']); return mat

def grain(name, dark=(.045, .022, .012, 1), light=(.200, .110, .055, 1), rough=.44):
    """Madeira de fibra longa e irregular, com o veio em X: boa em tampo grande e de perto. wood() mostra aneis e serve para peca pequena."""
    m = principled(name, light, 0, rough); q = m.node_tree; p = q.nodes[m['p']]; tc = N(q, 'ShaderNodeTexCoord'); f = []
    for scale, bend, det in (((.6, 6, 6), 1., 6), ((1.6, 42, 42), .4, 8), ((7, 230, 230), .1, 4)):
        mp = N(q, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = scale; q.links.new(tc.outputs['Object'], mp.inputs[0])
        n = N(q, 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1; n.inputs['Detail'].default_value = det; n.inputs['Distortion'].default_value = bend; q.links.new(mp.outputs[0], n.inputs['Vector']); f.append(n.outputs[0])
    s = math_(q, 'ADD', math_(q, 'ADD', math_(q, 'MULTIPLY', f[0], .34), math_(q, 'MULTIPLY', f[1], .36)), math_(q, 'MULTIPLY', f[2], .30))
    r = N(q, 'ShaderNodeValToRGB'); q.links.new(s, r.inputs[0]); e = r.color_ramp.elements; e[0].position = .38; e[0].color = dark; e[1].position = .64; e[1].color = light
    e.new(.50).color = tuple(a + (b - a) * .43 for a, b in zip(dark[:3], light[:3])) + (1,); q.links.new(r.outputs[0], p.inputs['Base Color'])
    b = N(q, 'ShaderNodeBump'); b.inputs['Strength'].default_value = .35; b.inputs['Distance'].default_value = .006; q.links.new(s, b.inputs['Height']); q.links.new(b.outputs[0], p.inputs['Normal'])
    k = N(q, 'ShaderNodeMapRange'); q.links.new(f[1], k.inputs[0])
    for i, v in ((1, .3), (2, .7), (3, rough + .08), (4, rough - .08)): k.inputs[i].default_value = v
    q.links.new(k.outputs[0], p.inputs['Roughness']); return m

def planks(name, x=(-4.5, 4.5), y=(-6.5, 2.4), width=.85, dark=(.045, .022, .012, 1), light=(.200, .110, .055, 1), rough=.44, turn=0.):
    """Mesa de tabuas, com o topo em z = 0: cada tabua com veio e tom proprios e uma fresta entre elas. Troca com vantagem o tampo de wood() num plano so, que fica listrado.
    turn = giro da mesa em graus. dark = o fundo do veio, light = a fibra clara; para outra madeira, troque os dois."""
    R = random.Random(7); top = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(top); n = max(1, round((x[1] - x[0]) / width)); w = (x[1] - x[0]) / n; L = (y[1] - y[0]) / 2; h = w / 2 - .005
    for i in range(n):
        k = R.uniform(.8, 1.15); m = grain('%s%d' % (name, i), tuple(c * k for c in dark[:3]) + (1,), tuple(c * k for c in light[:3]) + (1,), rough); ox, oy, oz = R.uniform(-9, 9), R.uniform(-1.2, 1.2), R.uniform(-.5, .5)
        v = [(a + ox, b + oy, c + oz) for c in (-.12, 0) for a, b in ((-L, -h), (L, -h), (L, h), (-L, h))]; o = mesh('tabua%d' % i, v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m, False); bevel(o, .012, 3)
        e = bpy.data.objects.new('eixo%d' % i, None); bpy.context.collection.objects.link(e); e.parent = top; o.parent = e; o.location = (-ox, -oy, -oz); e.rotation_euler[2] = math.radians(90); e.location = (x[0] + w * (i + .5), (y[0] + y[1]) / 2, R.uniform(-.004, 0))
    f = mesh(name + '_vao', [(x[0], y[0], -.11), (x[1], y[0], -.11), (x[1], y[1], -.11), (x[0], y[1], -.11)], [(0, 1, 2, 3)], principled(name + '_vao', (.01, .006, .004, 1), 0, .9), False); f.parent = top; top.rotation_euler[2] = math.radians(turn); return top

GLASS = dict(color=(.93, .97, 1, 1), metal=0, rough=0, transmission=1, ior=1.25)
GOLD = dict(color=(1, .62, .22, 1), metal=1, rough=.16)
SILVER = dict(color=(.80, .82, .86, 1), metal=1, rough=.18)
MARBLE = dict(color=(.80, .81, .83, 1), vein=(.045, .065, .12, 1), metal=0, rough=.12)

def swap(name, looks, times, z0, z1, dur=.45, glow=(1, .86, .62, 1)):
    """Troca de material com uma frente que sobe pelo objeto e uma linha de luz na borda.
    looks = [GLASS, GOLD, MARBLE] (ou dicionarios seus); times = segundos de cada troca (um a menos que looks);
    z0 e z1 = base e topo do objeto nas coordenadas dele."""
    m = bpy.data.materials.new(name); q = nodes(m); tc = N(q, 'ShaderNodeTexCoord'); sp = N(q, 'ShaderNodeSeparateXYZ'); q.links.new(tc.outputs['Object'], sp.inputs[0])
    def look(d):
        b = N(q, 'ShaderNodeBsdfPrincipled'); b.inputs['Base Color'].default_value = d['color']; b.inputs['Metallic'].default_value = d['metal']; b.inputs['Roughness'].default_value = d['rough']
        if d.get('transmission'): b.inputs['Transmission Weight'].default_value = 1; b.inputs['IOR'].default_value = d.get('ior', 1.25); m.use_raytrace_refraction = True
        if d.get('vein'):
            n = N(q, 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.7; n.inputs['Detail'].default_value = 9; n.inputs['Distortion'].default_value = 1.3; q.links.new(tc.outputs['Object'], n.inputs['Vector'])
            v = math_(q, 'POWER', math_(q, 'SUBTRACT', 1, math_(q, 'MULTIPLY', math_(q, 'ABSOLUTE', math_(q, 'SUBTRACT', n.outputs[0], .5)), 7), clamp=True), 5, clamp=True)
            x = N(q, 'ShaderNodeMix', data_type='RGBA'); x.inputs[6].default_value = d['color']; x.inputs[7].default_value = d['vein']; q.links.new(v, x.inputs[0]); q.links.new(x.outputs[2], b.inputs['Base Color'])
        return b.outputs[0]
    h = z1 - z0; ns = N(q, 'ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 5; q.links.new(tc.outputs['Object'], ns.inputs['Vector'])
    zz = math_(q, 'ADD', sp.outputs[2], math_(q, 'MULTIPLY', math_(q, 'SUBTRACT', ns.outputs[0], .5), h * .18))
    em = N(q, 'ShaderNodeEmission'); em.inputs[0].default_value = glow; em.inputs[1].default_value = 9; cur = look(looks[0])
    for d, t in zip(looks[1:], times):
        v = N(q, 'ShaderNodeValue'); x = N(q, 'ShaderNodeMixShader'); q.links.new(math_(q, 'LESS_THAN', zz, v.outputs[0]), x.inputs[0]); q.links.new(cur, x.inputs[1]); q.links.new(look(d), x.inputs[2])
        y = N(q, 'ShaderNodeMixShader'); q.links.new(math_(q, 'LESS_THAN', math_(q, 'ABSOLUTE', math_(q, 'SUBTRACT', zz, v.outputs[0])), h * .011), y.inputs[0]); q.links.new(x.outputs[0], y.inputs[1]); q.links.new(em.outputs[0], y.inputs[2]); cur = y.outputs[0]
        for tt, val in ((t, z0 - h * .25), (t + dur, z1 + h * .25)): v.outputs[0].default_value = val; v.outputs[0].keyframe_insert('default_value', frame=tt * FPS + 1)
    interp(q, 'SINE', 'EASE_IN_OUT'); o = N(q, 'ShaderNodeOutputMaterial'); q.links.new(cur, o.inputs[0]); return m

def logo_svg(path, width, mat, depth=.02):
    """Logotipo de arquivo SVG, em relevo, centrado e em pe, de frente para -Y. Devolve um vazio: mova e prenda por ele."""
    old = set(bpy.data.objects); bpy.ops.import_curve.svg(filepath=os.path.abspath(path)); obs = [o for o in bpy.data.objects if o not in old and o.type == 'CURVE']
    if not obs: raise ValueError('SVG sem contornos: converta texto e tracos em curvas antes de exportar')
    bpy.context.view_layer.update(); P = [o.matrix_world @ Vector(c) for o in obs for c in o.bound_box]; x0, x1 = min(p.x for p in P), max(p.x for p in P); y0, y1 = min(p.y for p in P), max(p.y for p in P)
    e = bpy.data.objects.new('logo', None); bpy.context.collection.objects.link(e); k = width / (x1 - x0)
    for o in obs: o.data.materials.clear(); o.data.materials.append(mat); o.data.extrude = depth / k / 2; o.location.x -= (x0 + x1) / 2; o.location.y -= (y0 + y1) / 2; o.parent = e
    e.scale = (k,) * 3; e.rotation_euler = (math.radians(90), 0, 0); return e

def logo_png(path, width, strength=1.):
    """Logotipo de PNG com fundo transparente, plano e em pe, de frente para -Y, na cor do arquivo."""
    im = bpy.data.images.load(os.path.abspath(path)); w, h = width / 2, width / 2 * im.size[1] / im.size[0]; m = bpy.data.materials.new('logo'); q = nodes(m)
    t = N(q, 'ShaderNodeTexImage', image=im); e = N(q, 'ShaderNodeEmission'); e.inputs[1].default_value = strength; tr = N(q, 'ShaderNodeBsdfTransparent'); x = N(q, 'ShaderNodeMixShader'); o = N(q, 'ShaderNodeOutputMaterial')
    q.links.new(t.outputs[0], e.inputs[0]); q.links.new(t.outputs[1], x.inputs[0]); q.links.new(tr.outputs[0], x.inputs[1]); q.links.new(e.outputs[0], x.inputs[2]); q.links.new(x.outputs[0], o.inputs[0])
    b = mesh('logo', [(-w, 0, -h), (w, 0, -h), (w, 0, h), (-w, 0, h)], [(0, 1, 2, 3)], m, False); uv = b.data.uv_layers.new()
    for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = c
    return b
