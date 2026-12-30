# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2027 FRACTAL EDITORA LTDA
# SPDX-License-Identifier: GPL-3.0-or-later
# Programa livre, sem garantia: use, mude e repasse nos termos da GNU GPL 3 ou posterior (LICENSE-GPL-3.0.txt, na pasta da skill).
"""Doce no pote transparente, numa mesa, girando uma volta: camadas de massa e creme, cobertura, creme de bico e granulado. O fim emenda no comeco.
Prove no Eevee, que e rapido; para o video sair com cara de foto: --set engine=cycles
Trocar sem mexer no arquivo: --set nome="Minha|Marca" --set luz=tarde --set turn=225. Fonte da marca: --set fonte=CAMINHO.ttf
Outro doce: mude FAIXAS, as cores e o que vai em cima. Pote de outra forma: jar(nome, raio embaixo, raio em cima, altura).
Escala: o doce tem perto de 1 unidade de altura. Mantenha assim (as FAIXAS vao de 0 a 1) e, para outro tamanho, mude a camera."""
import sys, os; sys.path.insert(0, os.environ['RCX_BLENDER_STUDIO'])
from studio import *
A = args(); S = begin(A); R = random.Random(11); DUR = 5.0
NOME = A.get('nome', 'Sua|Marca').split('|')
FAIXAS = [(.20, .31), (.51, .62)]                     # onde fica o creme, de baixo para cima
MASSA, MASSA2, FURO, CREME = '#3B1C0F', '#5E3520', '#1E0C06', '#FFF1E2'
R0, R1, H, TOPO = .47, .5415, 1.10, .86               # pote e altura do doce

# ---------- lugar e luz: janela de um lado, rebatedor fraco do outro
place(S, A.get('photo', 'interior'), strength=float(A.get('light', .62)), turn=float(A.get('turn', 225)))
area('janela', (-2.7, .9, 2.3), (0, 0, .55), 1.3, 190, (1, .93, .84) if A.get('luz', 'dia') == 'dia' else (1, .74, .48), 2.0)
area('rebatedor', (2.8, -3.2, 1.8), (0, 0, .6), 2.0, 38, (1, .96, .92)); planks('mesa')

# ---------- materiais
def ruido(q, vec, escala, detalhe=4):
    n = N(q, 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value = escala; n.inputs['Detail'].default_value = detalhe; q.links.new(vec, n.inputs['Vector']); return n.outputs[0]
def mistura(q, f, a, b):
    x = N(q, 'ShaderNodeMix', data_type='RGBA'); q.links.new(f, x.inputs[0])
    for i, v in ((6, a), (7, b)): (setattr(x.inputs[i], 'default_value', v) if isinstance(v, tuple) else q.links.new(v, x.inputs[i]))
    return x.outputs[2]
def rampa(q, v, a, b):
    n = N(q, 'ShaderNodeMapRange'); q.links.new(v, n.inputs[0]); n.inputs[1].default_value = a; n.inputs[2].default_value = b; return n.outputs[0]
def camadas():
    """Massa porosa e creme liso, com a divisa irregular: divisa reta parece desenho."""
    m = principled('camadas', (.5, .5, .5, 1), 0, .6); q = m.node_tree; p = q.nodes[m['p']]; tc = N(q, 'ShaderNodeTexCoord').outputs['Object']; sp = N(q, 'ShaderNodeSeparateXYZ'); q.links.new(tc, sp.inputs[0]); z = sp.outputs[2]
    for esc, amp in ((3.2, .11), (11, .05), (45, .016)): z = math_(q, 'ADD', z, math_(q, 'MULTIPLY', math_(q, 'SUBTRACT', ruido(q, tc, esc), .5), amp))
    r = N(q, 'ShaderNodeValToRGB'); q.links.new(z, r.inputs[0]); e = r.color_ramp.elements; e.remove(e[-1]); e[0].position = 0; e[0].color = (0, 0, 0, 1)
    for a, b in FAIXAS:
        for pos, v in ((a - .006, 0), (a + .006, 1), (b - .006, 1), (b + .006, 0)): e.new(pos).color = (v, v, v, 1)
    creme = r.outputs[0]; poro = N(q, 'ShaderNodeTexVoronoi'); poro.inputs['Scale'].default_value = 24; torto = N(q, 'ShaderNodeVectorMath', operation='MULTIPLY_ADD'); nn = N(q, 'ShaderNodeTexNoise'); nn.inputs['Scale'].default_value = 20
    q.links.new(tc, nn.inputs['Vector']); q.links.new(nn.outputs[1], torto.inputs[0]); torto.inputs[1].default_value = (.05,) * 3; q.links.new(tc, torto.inputs[2]); q.links.new(torto.outputs[0], poro.inputs['Vector'])
    furo = math_(q, 'MULTIPLY', rampa(q, poro.outputs['Distance'], .30, .10), rampa(q, ruido(q, tc, 9), .45, .60)); grao = ruido(q, tc, 55, 8)     # poros so em alguns lugares
    mancha = rampa(q, math_(q, 'ADD', math_(q, 'MULTIPLY', grao, .6), math_(q, 'MULTIPLY', ruido(q, tc, 8), .4)), .38, .62)
    q.links.new(mistura(q, creme, mistura(q, furo, mistura(q, mancha, hexc(MASSA), hexc(MASSA2)), hexc(FURO)), hexc(CREME)), p.inputs['Base Color'])
    b = N(q, 'ShaderNodeBump'); b.inputs['Distance'].default_value = .014; b.inputs['Strength'].default_value = .8; q.links.new(math_(q, 'MULTIPLY', math_(q, 'SUBTRACT', 1, creme), math_(q, 'SUBTRACT', math_(q, 'MULTIPLY', grao, .8), furo)), b.inputs['Height']); q.links.new(b.outputs[0], p.inputs['Normal'])
    ro = N(q, 'ShaderNodeMapRange'); q.links.new(creme, ro.inputs[0]); ro.inputs[3].default_value = .8; ro.inputs[4].default_value = .38; q.links.new(ro.outputs[0], p.inputs['Roughness']); return m
cobre = principled('cobertura', hexc('#3A1A0E'), 0, .27, **{'Coat Weight': .35, 'Coat Roughness': .15}); relief(cobre, (1, 1, 1), 16, .006)
grao_m = principled('granulado', hexc('#2B120A'), 0, .32); farelo = principled('farelo', hexc('#4A2817'), 0, .85)
bico = principled('creme', hexc('#FBF1E0'), 0, .42, **{'Subsurface Weight': .35, 'Subsurface Radius': (1, .75, .5), 'Subsurface Scale': .05}); relief(bico, (1, 1, 1), 26, .003)   # a luz entra um pouco no creme: sem isso ele parece gesso
papel = principled('papel', hexc('#FFF6EA'), 0, .62); relief(papel, (1, 1, 1), 90, .0008); tinta = principled('tinta', hexc('#3B2018'), 0, .5)

# ---------- pote e doce
rp = lambda z: jar_radius(R0, R1, H, z); pote = jar('pote', R0, R1, H)
bolo = lathe('bolo', [(0, .02), (.43, .02), (.452, .035)] + [(rp(z) - .011, z) for z in [.05 + (TOPO - .05) * i / 20 for i in range(21)]], camadas(), 160, 80)
def alto(x, y):   # cobertura com a marca da colher em espiral
    r = math.hypot(x, y); q = min(1, r / (rp(TOPO) - .012)); return TOPO + .012 + .075 * (1 - q ** 2.6) + .010 * math.sin(r * 46 - math.atan2(y, x)) * (1 - q ** 6) + .016 * noise.noise(Vector((x * 5, y * 5, 3)))
nr, na = 70, 200; v = [(0, 0, alto(0, 0))]; f = [(0, 1 + i, 1 + (i + 1) % na) for i in range(na)]
for k in range(1, nr + 1):
    for i in range(na): r = (rp(TOPO) - .011) * k / nr; a = 2 * math.pi * i / na; v.append((r * math.cos(a), r * math.sin(a), alto(r * math.cos(a), r * math.sin(a))))
for i in range(na): a = 2 * math.pi * i / na; z = TOPO - .055 - .035 * noise.noise(Vector((math.cos(a) * 3, math.sin(a) * 3, 9))); v.append(((rp(z) - .009) * math.cos(a), (rp(z) - .009) * math.sin(a), z))   # ela encosta na parede e desce um pouco
f += [(1 + k * na + i, 1 + (k + 1) * na + i, 1 + (k + 1) * na + (i + 1) % na, 1 + k * na + (i + 1) % na) for k in range(nr) for i in range(na)]; cobertura = mesh('cobertura', v, f, cobre)
def rosa(n=420, m=84):   # creme de bico em espiral, com as estrias do bico
    eixo = lambda t: Vector((.185 * (1 - t) ** .75 * math.cos(t * 17), .185 * (1 - t) ** .75 * math.sin(t * 17), .035 + .27 * t ** 1.05)); v = []
    for i in range(n + 1):
        t = i / n; c = eixo(t); d = (eixo(min(1, t + .004)) - eixo(max(0, t - .004))).normalized(); lado = d.cross(Vector((0, 0, 1))).normalized(); cima = lado.cross(d).normalized(); g = (.098 * (1 - t) ** .55 + .004) * min(1, .25 + t * 14)
        for k in range(m): p = 2 * math.pi * k / m; rr = g * (1 + .30 * (1 - 2 * abs(math.sin(3.5 * p + t * 9)) ** .8)); v.append(tuple(c + lado * rr * math.cos(p) + cima * rr * math.sin(p)))
    return mesh('creme', v, [(i * m + k, i * m + (k + 1) % m, (i + 1) * m + (k + 1) % m, (i + 1) * m + k) for i in range(n) for k in range(m)] + [tuple(range(m)), tuple(range(n * m, (n + 1) * m))], bico)
creme = rosa(); creme.location = (0, 0, alto(0, 0) - .03)
bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=1); molde = bpy.context.object; gomo = molde.data; gomo.materials.append(grao_m); graos = []
for p in gomo.vertices: p.co = (p.co.x * .0085, p.co.y * .0085, p.co.z * .016 + (.012 if p.co.z > 0 else -.012))
gomo.polygons.foreach_set('use_smooth', [True] * len(gomo.polygons)); bpy.data.objects.remove(molde)
def poe(x, y, z, inc=0): g = bpy.data.objects.new('grao', gomo); bpy.context.collection.objects.link(g); g.location = (x, y, z); g.rotation_euler = (math.radians(90 + inc), 0, R.uniform(0, 6.28)); return g
for i in range(420): r = (rp(TOPO) - .05) * math.sqrt(R.uniform(.16, 1)); a = R.uniform(0, 6.28); x, y = r * math.cos(a), r * math.sin(a); graos.append(poe(x, y, alto(x, y) + .006, R.uniform(-18, 18)))
for i in range(26):   # um pouco caido na mesa, parado: e o que tira a cara de maquete
    a = R.uniform(-2.9, .5); r = R.uniform(.58, 1.05); x, y = r * math.cos(a), r * math.sin(a)
    if i % 3 == 0: poe(x, y, .010); continue
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=R.uniform(.006, .020), location=(x, y, .006)); g = bpy.context.object; g.data.materials.append(farelo); k = R.uniform(0, 50)
    for p in g.data.vertices: p.co *= 1 + .7 * noise.noise(p.co.normalized() * 1.8 + Vector((k, 0, 0)))

# ---------- rotulo dobrado na parede do pote, com a borda em ondas
def dobra(x, z, folga): r = rp(z) + folga; a = x / rp(.5); return (r * math.sin(a), -r * math.cos(a), z)
L, Z0, Z1, ondas, lin = .86, .20, .74, 14, 14; seg = ondas * 14
v = [dobra(-L / 2 + L * i / seg, (Z0 - o) + (Z1 - Z0 + 2 * o) * k / lin, .004) for i in range(seg + 1) for o in [.020 * abs(math.sin(math.pi * ondas * i / seg)) ** .7] for k in range(lin + 1)]
pecas = [mesh('rotulo', v, [(i * (lin + 1) + k, (i + 1) * (lin + 1) + k, (i + 1) * (lin + 1) + k + 1, i * (lin + 1) + k + 1) for i in range(seg) for k in range(lin)], papel)]
fonte = bpy.data.fonts.load(os.path.abspath(A['fonte'])) if A.get('fonte') else None
for i, linha in enumerate(NOME):
    t = text('nome', linha, .20, tinta, fonte, 0, 0, weight=.008); t.data.resolution_u = 12; bpy.context.view_layer.update(); larg = max(.01, t.dimensions.x); k = min(1, .72 / larg)   # nome comprido encolhe para caber no rotulo
    me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); z = (.505, .315)[i] if len(NOME) == 2 else .42
    for p in me.vertices: p.co = dobra(p.co.x * k, z + p.co.y * k, .0068)
    o = bpy.data.objects.new('nome%d' % i, me); o['texto'] = linha; bpy.context.collection.objects.link(o); bpy.data.objects.remove(t); pecas.append(o)

# ---------- uma volta, velocidade constante; camera quase parada, com um balanco de mao que tambem fecha a volta
giro = bpy.data.objects.new('giro', None); bpy.context.collection.objects.link(giro)
for o in [pote, bolo, cobertura, creme] + pecas + graos: o.parent = giro
key(giro, 'rotation_euler', 1, (0, 0, 0)); key(giro, 'rotation_euler', DUR * FPS + 1, (0, 0, 2 * math.pi)); interp(giro, 'LINEAR')
rig = camera(S, 85, 1.0); W = [2 * math.pi * i / 20 for i in range(21)]
camera_path(rig, [(DUR * i / 20, (.10 * math.sin(w) + .008 * math.sin(3 * w + 1), -6.7 + .10 * math.cos(w), 2.15 + .008 * math.sin(2 * w + .5)), (.004 * math.sin(2 * w), 0, .57 + .004 * math.sin(3 * w)), (0, -.50, .55)) for i, w in enumerate(W)])
if __name__ == '__main__': run(S, A)
