# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2027 FRACTAL EDITORA LTDA
# SPDX-License-Identifier: GPL-3.0-or-later
# Programa livre, sem garantia: use, mude e repasse nos termos da GNU GPL 3 ou posterior (LICENSE-GPL-3.0.txt, na pasta da skill).
"""Produto em estudio: um frasco sobe, gira e troca de material. 5 s, vertical. Troque medidas, cores, textos e tempos."""
import sys, os; sys.path.insert(0, os.environ['RCX_BLENDER_STUDIO'])
from studio import *
A = args(); S = begin(A); F = lambda t: t * FPS + 1
NOME, COR = A.get('nome', 'SUA MARCA'), hexc(A.get('cor', '#2F7D6B')); END = 5
studio_world(S, [((-1, -.35, .55), .28, 1.6, (1, .97, .92, 1), 5.5), ((1, -.25, .35), .16, 1.8, (.6, .8, 1, 1), 6), ((0, -.4, 1), .9, .35, (1, 1, 1, 1), 3), ((-.3, -1, .3), .34, .42, (.9, .95, 1, 1), 1.2)])
backdrop('disco', COR, tuple(c * .05 for c in COR[:3]) + (1,), 1.5, (0, 2.6, 1.0), 1.1)
floor = mesh('chao', [(-20, -10, 0), (20, -10, 0), (20, 20, 0), (-20, 20, 0)], [(0, 1, 2, 3)], principled('chao', (.004, .005, .007, 1), 0, .12), False)
pote = bpy.data.objects.new('pote', None); bpy.context.collection.objects.link(pote)
T_OURO, T_MARMORE = 2.4, 3.6
corpo = rounded_box('corpo', 1.1, .6, 1.25, swap('corpo', [GLASS, GOLD, MARBLE], [T_OURO, T_MARMORE], 0, 1.25)); corpo.parent = pote
tampa = lathe('tampa', [(0, 1.27), (.26, 1.27), (.28, 1.29), (.28, 1.66), (.26, 1.68), (0, 1.68)], principled('tampa', (.95, .72, .42, 1), 1, .2)); tampa.parent = pote
letra = out_of_trace(principled('letra', (.95, .96, 1, 1), .6, .3, **{'Emission Color': (1, 1, 1, 1), 'Emission Strength': .35}))
for soq, claro, escuro in (('Base Color', (.95, .96, 1, 1), (.02, .025, .04, 1)), ('Emission Strength', .35, 0)):  # no marmore branco o nome escurece
    i = letra.node_tree.nodes[letra['p']].inputs[soq]
    for q, v in ((F(T_MARMORE) + 3, claro), (F(T_MARMORE) + 9, escuro)): i.default_value = v; i.keyframe_insert('default_value', frame=q)
t = text('nome', NOME, .13, letra, None, .005, .001); t.rotation_euler = (math.radians(90), 0, 0); t.location = (0, -.306, .58); t.parent = pote  # com arquivo da marca: logo_svg(...) ou logo_png(...)
key(pote, 'location', F(0), (0, 0, -.5)); key(pote, 'location', F(1.4), (0, 0, .02)); interp(pote, 'CUBIC', 'EASE_OUT', 'location')
key(pote, 'rotation_euler', F(0), (0, 0, math.radians(-40))); key(pote, 'rotation_euler', F(END), (0, 0, math.radians(14))); interp(pote, 'SINE', 'EASE_IN_OUT', 'rotation')
area('principal', (-2.6, -2.2, 3.4), (0, 0, .8), 1.4, 90, (1, .95, .88)); area('contorno', (2.4, 2, 2.2), (0, 0, .8), .8, 110, (.6, .8, 1), 2)
rig = camera(S, 50, 2.8); camera_path(rig, [(0, (-.9, -5.6, .7), (0, 0, .85), (0, -.3, .8)), (END, (.35, -4.9, 1.15), (0, 0, .85), (0, -.3, .8))])
if __name__ == '__main__': run(S, A)
