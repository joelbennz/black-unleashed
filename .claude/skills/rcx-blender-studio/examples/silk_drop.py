# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2027 FRACTAL EDITORA LTDA
# SPDX-License-Identifier: GPL-3.0-or-later
# Programa livre, sem garantia: use, mude e repasse nos termos da GNU GPL 3 ou posterior (LICENSE-GPL-3.0.txt, na pasta da skill).
"""Seda caindo em camera lenta sobre um objeto escondido, num lugar real. Vertical. O pano toca o objeto perto do segundo INI: o plano comeca ali (--range 1.5s-5s)."""
import sys, os; sys.path.insert(0, os.environ['RCX_BLENDER_STUDIO'])
from studio import *
A = args(); S = begin(A); INI, END = 1.5, 5.
place(S, A.get('photo', 'interior'), .5, float(A.get('turn', 0))); area('janela', (-3.2, -1.6, 2.6), (0, 0, .6), 1.4, 110, (1, .86, .70), 2.2); area('rebatedor', (3, -2, 2), (0, 0, .6), 1.8, 22, (.75, .85, 1))
solid(planks('mesa'))
solid(lathe('forma', [(0, 0), (.30, 0), (.30, .78)] + [(.30 * math.cos(k * math.pi / 32), .78 + .30 * math.sin(k * math.pi / 32)) for k in range(1, 17)], principled('forma', (.1, .1, .1, 1)), 96), .02)
seda = principled('seda', hexc(A.get('cor', '#176A55')), .28, .34, **{'Sheen Weight': .1, 'Specular IOR Level': .7})
cloth('seda', 2.5, 1.62, seda, END)
rig = camera(S, 60, 2.2); camera_path(rig, [(INI, (.95, -4.9, 1.45), (0, 0, .85), (0, -.35, .8)), (END, (.1, -4.2, 1.0), (0, 0, .62), (0, -.38, .6))])
if __name__ == '__main__': run(S, A)
