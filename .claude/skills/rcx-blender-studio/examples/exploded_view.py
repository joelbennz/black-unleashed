# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2027 FRACTAL EDITORA LTDA
# SPDX-License-Identifier: GPL-3.0-or-later
# Programa livre, sem garantia: use, mude e repasse nos termos da GNU GPL 3 ou posterior (LICENSE-GPL-3.0.txt, na pasta da skill).
"""Vista explodida: camadas que se separam no ar e voltam de uma vez. 5 s, vertical."""
import sys, os; sys.path.insert(0, os.environ['RCX_BLENDER_STUDIO'])
from studio import *
A = args(); S = begin(A); END = 5
studio_world(S, [((-1, -.35, .75), .3, 1.5, (1, .97, .92, 1), 5), ((1, -.25, .35), .16, 1.8, (.5, .75, 1, 1), 6), ((0, -.35, 1), .75, .3, (1, 1, 1, 1), 3.2), ((-.3, -1, .3), .34, .42, (.9, .95, 1, 1), 1)])
raiz = bpy.data.objects.new('raiz', None); bpy.context.collection.objects.link(raiz)
metal, ouro, cor = principled('metal', (.7, .73, .78, 1), 1, .28), principled('ouro', (1, .62, .26, 1), 1, .24), principled('cor', hexc('#2A6CC0'), .8, .3)
disco = lambda n, r, z, h, m: lathe(n, [(0, z), (r - .02, z), (r, z + .02), (r, z + h - .02), (r - .02, z + h), (0, z + h)], m, 128)
# (peca, altura, espessura): cada topo fica abaixo da base da proxima, senao uma atravessa a outra
pecas = [(disco('base', 1.0, 0, .16, metal), -1.0), (disco('placa', .86, .17, .06, ouro), -.45), (disco('nucleo', .55, .24, .12, cor), .05), (disco('face', .90, .37, .05, cor), .65),
         (lathe('aro', [(.90, .43), (1.0, .43), (1.02, .46), (.98, .54), (.90, .52), (.90, .43)], metal, 160), 1.25), (lathe('tampa', [(0, .55), (.88, .54), (.89, .57), (.5, .60), (0, .61)], clear_cover(), 128), 1.7)]
for i in range(8):
    a = math.radians(45 * i + 20); p = disco('parafuso%d' % i, .05, .235, .06, metal); p.location = (.74 * math.cos(a), .74 * math.sin(a), 0); pecas.append((p, .35))
for p, _ in pecas: p.parent = raiz
explode([(p, (0, 0, z), 1 - abs(z) / 1.7) for p, z in pecas], .5, 3.4, 4.2)
for t, a in ((0, -14), (3.4, 26), (4.3, 0)): key(raiz, 'rotation_euler', t * FPS + 1, (0, 0, math.radians(a)))
fundo = backdrop('fundo', (.012, .045, .135, 1), (0, 0, 0, 1), 7, (0, 7, 0)); area('principal', (-3, -2.5, 4), (0, 0, 0), 1.4, 170, (1, .95, .88)); area('topo', (.3, 2.6, 5.5), (0, 0, 0), 2.6, 150)
rig = camera(S, 55, 3.2); camera_path(rig, [(0, (0, -4.2, 4.0), (0, 0, .25), (0, -.4, .4)), (.8, (-.8, -6.9, 4.0), (0, 0, .5), (0, 0, .4)), (1.8, (-1.2, -7.4, 3.6), (0, 0, .5), (0, 0, .4)), (3.4, (1.3, -6.8, 2.6), (0, 0, .5), (0, 0, .4)), (END, (0, -3.6, 3.9), (0, 0, .25), (0, -.4, .4))])
if __name__ == '__main__': run(S, A)
