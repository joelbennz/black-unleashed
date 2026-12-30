# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2027 FRACTAL EDITORA LTDA
# SPDX-License-Identifier: GPL-3.0-or-later
# Programa livre, sem garantia: use, mude e repasse nos termos da GNU GPL 3 ou posterior (LICENSE-GPL-3.0.txt, na pasta da skill).
"""Motion: fundo em onda que recomeca sem emenda. Bom atras de texto, de produto ou de pessoa recortada. Pronto para copiar.
Renderize a volta inteira: --range 0s-4s (com volta=6, 0s-6s). O arquivo pode ser repetido quantas vezes quiser.
  --set 'cores=#5B3BE8,#6D4BFF,#8A5CFF,#B06BFF,#FF7AC6'   do centro para a borda   --set 'fundo=#1B1140'  --set volta=4   (aspas simples: sem elas o terminal come o #)"""
import sys, os; sys.path.insert(0, os.environ['RCX_BLENDER_STUDIO']); sys.dont_write_bytecode = True
from motion import *
A = args(); S = begin(A, *size()); S.render.use_motion_blur = False; F = color('fundo', '#1B1140'); flat(S, F, F, .35)
L = opt('volta', 4.) * FPS
if L < 2 * FPS: sys.exit('volta pede pelo menos 2 segundos.')
NX, NZ = (37 if size()[0] > size()[1] else 23 if size()[0] == size()[1] else 15), 23
M = [principled(f'cor{i}', c, 0, .28) for i, c in enumerate(colors('cores', ['#5B3BE8', '#6D4BFF', '#8A5CFF', '#B06BFF', '#FF7AC6']))]; far = math.hypot(NX * .56 / 2 * .9, NZ * .56 / 2 * .8) * .78; forma = []
for m in M: b = card(m.name, .5, .5, m, .10, 1.0); forma.append(b.data); bpy.data.objects.remove(b)
for i in range(NX):
    for j in range(NZ):
        x, z = (i - NX // 2) * .56, (j - NZ // 2) * .56; d = math.hypot(x * .9 + .6, z * .8 - 1)
        o = bpy.data.objects.new(f'q{i}_{j}', forma[min(len(M) - 1, int(d / far * len(M)))]); bpy.context.collection.objects.link(o); v = o.modifiers.new('b', 'BEVEL'); v.width = .03; v.segments = 2; v.limit_method = 'ANGLE'
        for k in range(9): key(o, 'location', 1 + k * L / 8, (x, -.85 * math.sin(2 * math.pi * k / 8 - d * 1.25), z))
        for c in curves(o): c.modifiers.new('CYCLES')   # entra e sai da volta na mesma velocidade
area('principal', (-6, -5, 6), (0, 0, 0), 3, 900, (1, .9, 1)); area('lado', (6, -3, -4), (0, 0, 0), 3, 700, (1, .5, .8))
rig = camera(S, 50, 6); camera_path(rig, [(0, (2.6, -10.2, -2.4), (0, 0, 0), (0, 0, 0))])
if __name__ == '__main__': run(S, A)
