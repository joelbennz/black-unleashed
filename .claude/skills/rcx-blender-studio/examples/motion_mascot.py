# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2027 FRACTAL EDITORA LTDA
# SPDX-License-Identifier: GPL-3.0-or-later
# Programa livre, sem garantia: use, mude e repasse nos termos da GNU GPL 3 ou posterior (LICENSE-GPL-3.0.txt, na pasta da skill).
"""Motion: mascote em desenho animado, com contorno, salto, pouso e palavra de impacto. So no Eevee. Pronto para copiar.
O exemplo e uma xicara; alca=0 vira copo ou pote. Outro personagem: troque o perfil do corpo (CORPO) e mantenha o salto.
  --set 'texto=BORA!'  'cor=#FF4D4D'  'recheio=#6B3A1E'  'fundo=#FF9F1C'  'sol=#FFC21F'  alca=1   dur=3.4   (cada opcao com o seu --set, entre aspas simples)"""
import sys, os; sys.path.insert(0, os.environ['RCX_BLENDER_STUDIO']); sys.dont_write_bytecode = True
from motion import *
A = args()
if A.get('engine') == 'cycles': sys.exit('O mascote em desenho so funciona no motor rapido: tire engine=cycles.')
S = begin(A, *size()); D = opt('dur', 3.4); S.render.use_motion_blur = False; TXT = opt('texto', 'BORA!')
F, C, SOL, REC = color('fundo', '#FF9F1C'), color('cor', '#FF4D4D'), color('sol', '#FFC21F'), color('recheio', '#6B3A1E'); flat(S, SOL, F, .15); mix = lambda a, b, k: tuple(p + (q - p) * k for p, q in zip(a, b))
red = toon('corpo', C, mix(shade(C, .42), (.10, .0, .12, 1), .15), mix(C, (1, 1, 1, 1), .72), .42); whi = toon('branco', hexc('#FFFFFF'), hexc('#C9CFF2'), None, .4); caf = toon('recheio', REC, shade(REC, .32), None, .4); ink = glow('preto', (.012, .010, .018, 1)); pk = glow('rosa', hexc('#FF8FA3')); wh = glow('luz', (1, 1, 1, 1))
X = empty('mascote'); P = empty('peso', (0, 0, 0), X)
CORPO = [(0, 0), (.62, 0), (.74, .06), (.98, 1.5), (1.02, 1.56), (.98, 1.6), (.92, 1.56), (.86, 1.38), (0, 1.38)]   # perfil (raio, altura); o rosto acompanha a parede entre (.74, .06) e (.98, 1.5)
cup = lathe('corpo', CORPO, red, 96, 40); cup.parent = P; outline(cup, .035); lathe('recheio', [(.9, 1.42), (0, 1.42)], caf, 64).parent = P
if opt('alca', 1): han = to_mesh(tube('alca', [(.90 - .18 * i / 14 + .42 * math.sin(math.pi * i / 14), 0, 1.25 - .85 * i / 14) for i in range(15)], .10, red)); han.parent = P; outline(han, .035)
def disc(n, r, at, m, sx=1, sz=1, plano=False):   # rosto colado na curva do corpo: nada descola quando ele gira
    rg = 8; lift = (abs(at[1]) - .98) * .35 + .012; G = [(0., 0.)] + [(r * sx * k / rg * math.cos(2 * math.pi * i / 40), r * sz * k / rg * math.sin(2 * math.pi * i / 40)) for k in range(1, rg + 1) for i in range(40)]
    def y(x, z): q = .74 + (z + at[2] - .06) / 1.44 * .24 + lift; return 0 if plano else -math.sqrt(max(0, q * q - (x + at[0]) ** 2))
    f = [(0, 1 + i, 1 + (i + 1) % 40) for i in range(40)] + [(1 + (k - 1) * 40 + i, 1 + k * 40 + i, 1 + k * 40 + (i + 1) % 40, 1 + (k - 1) * 40 + (i + 1) % 40) for k in range(1, rg) for i in range(40)]
    o = mesh(n, [(x, y(x, z), z) for x, z in G], f, m, False); o.location = (at[0], 0, at[2]); o.parent = None if plano else P; o.visible_shadow = False; return o
eyes = [disc(f'olho{s}', .15, (s * .34, -1.02, .93), ink, .82, 1.25) for s in (-1, 1)]
for s in (-1, 1): eyes += [disc(f'brilho{s}', .055, (s * .34 - .04, -1.04, 1.02), wh)]; disc(f'bochecha{s}', .12, (s * .60, -.98, .66), pk, 1.2, .6)
disc('boca', .19, (0, -1.03, .62), ink, 1, .8); disc('lingua', .11, (0, -1.045, .56), pk, 1.1, .6)
for f, z in ((1, 1), (21, 1), (22, .1), (25, .1), (26, 1), (62, 1), (63, .1), (66, .1), (67, 1)):   # pisca
    for e in eyes: key(e, 'scale', F24(f), (1, 1, z))
# salto: antecipa, estica, voa, cai, achata, assenta. (quadro a 24 por segundo, altura, esticado)
for f, z, sq in ((1, 0, 1), (6, 0, .72), (9, .3, 1.28), (14, 2.3, 1.08), (17, 2.55, 1), (20, 2.2, 1.06), (24, .15, 1.26), (26, 0, .60), (29, 0, 1.16), (32, 0, .94), (35, 0, 1.02), (38, 0, 1), (46, 0, .96), (52, 0, 1.03), (58, 0, 1), (62, 0, .9), (66, 0, 1.05), (70, 0, 1), (84, 0, 1)): key(X, 'location', F24(f), (0, 0, z)); key(P, 'scale', F24(f), (sq ** -.5, sq ** -.5, sq))
for f, r in ((1, 0), (9, 0), (24, 2 * math.pi)): key(P, 'rotation_euler', F24(f), (0, 0, r))
interp(P, 'LINEAR', None, 'rotation')
def ray(i, n, r0, r1, w, m, y, dono): a = 2 * math.pi * i / n; c, s = math.cos(a), math.sin(a); mesh(f'raio{i:.2f}', [(c * r0, y, s * r0), (c * r1 - s * w, y, s * r1 + c * w), (c * r1 + s * w, y, s * r1 - c * w)], [(0, 1, 2)], m, False).parent = dono
B = empty('sol', (0, 5, 1.2)); raio = glow('sol', mix(SOL, F, .35))
for i in range(18): ray(i, 18, .0, 16, 1.3, raio, 0, B)
key(B, 'rotation_euler', 1, (0, 0, 0)); key(B, 'rotation_euler', FR(3.7), (0, .7, 0)); [setattr(c, 'extrapolation', 'LINEAR') for c in curves(B)]; interp(B, 'LINEAR')
R = random.Random(5); I = empty('impacto', (0, 1.2, .5))
for i in range(26): ray(i + R.uniform(-.3, .3), 26, R.uniform(2.0, 2.7), 11, R.uniform(.12, .36), wh, 0.01 * i, I)
for c in I.children: show(c, [(1, False), (F24(26), True), (F24(36), False)])
for f, s in ((26, .8), (30, 1.1), (36, 1.5)): key(I, 'scale', F24(f), (s, s, s))
for i in range(9): x = R.uniform(-1.9, 1.9); show(mesh(f'vento{i}', [(x - .03, .6, -1.5), (x + .03, .6, -1.5), (x, .6, 2.2)], [(0, 1, 2)], wh, False), [(1, False), (F24(9), True), (F24(17), False)])
for s in (-1, 1):   # poeira no pouso, rente ao chao
    for j in range(3):
        d = ball(f'po{s}{j}', .17 - j * .035, whi); outline(d, .02)
        for f, q, k in ((1, 0, 0), (25, 0, 0), (26, .2, 1), (32, 1, .9), (38, 1.25, 0)): key(d, 'location', F24(f), (s * (.95 + q * (.35 + j * .42)), .1, .10 + .16 * math.sin(math.pi * min(1, q / 1.25)) * (j + 1) * .6)); key(d, 'scale', F24(f), (k,) * 3)
yb = toon('letra', hexc('#FFFFFF'), hexc('#FFE27A'), None, .3); G = empty('palavra', (0, -.2, 3.0))
for i, (p, l) in enumerate(letters(TXT, 1.15, yb, 3.02, extrude=.12, bev=.0, air=min(.10, .6 / max(1, len(TXT))))):
    p.parent = G; p.location.z = (.10, -.02, .08, -.04, .12)[i % 5]; p.rotation_euler = (0, (-.12, .06, -.05, .08, -.10)[i % 5], 0); outline(to_mesh(l), .045); pop(p, 1.08 + i * min(.04, .3 / len(TXT)), .8, 2.6, 6.5)
sh = disc('sombra', .95, (0, 0, 0), glow('sombra', shade(F, .62)), plano=True); sh.rotation_euler = (math.radians(90), 0, 0); sh.location = (0, 0, .01)
for f, k in ((1, 1), (9, .9), (17, .5), (24, .95), (27, 1.25), (32, 1)): key(sh, 'scale', F24(f), (k, 1, k))
mesh('chao', [(-30, -30, 0), (30, -30, 0), (30, 4.8, 0), (-30, 4.8, 0)], [(0, 1, 2, 3)], glow('chao', F), False)
sun = bpy.data.lights.new('luz', 'SUN'); sun.energy = 3.2; sun.angle = 0; so = bpy.data.objects.new('luz', sun); bpy.context.collection.objects.link(so); so.rotation_euler = (.75, -.55, 0)
rig = camera(S, 50, 22); camera_path(rig, [(0, (0, -11.0, 1.9), (0, 0, 1.85), (0, -1, 1)), (D, (0, -10.2, 1.75), (0, 0, 1.85), (0, -1, 1))]); on_twos(S)
if __name__ == '__main__': run(S, A)
