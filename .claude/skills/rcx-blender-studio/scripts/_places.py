# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2027 FRACTAL EDITORA LTDA
# SPDX-License-Identifier: GPL-3.0-or-later
# Programa livre, sem garantia: use, mude e repasse nos termos da GNU GPL 3 ou posterior (LICENSE-GPL-3.0.txt, na pasta da skill).
# Prancha de giros de um lugar: bola de metal e bola fosca, camera olhando para +Y, um quadro por angulo. Chamado por "blend.py places".
import sys, os; sys.path.insert(0, os.environ['RCX_BLENDER_STUDIO'])
from studio import *
A = args(); S = begin(A, 540, 720); turns = [float(v) for v in A['turns'].split(',')]
place(S, A['photo'], strength=float(A.get('light', .35))); mp = next(n for n in S.world.node_tree.nodes if n.type == 'MAPPING')
mesh('mesa', [(-4, -4, 0), (4, -4, 0), (4, 1.6, 0), (-4, 1.6, 0)], [(0, 1, 2, 3)], principled('mesa', (.12, .10, .09, 1), 0, .5), False)
for x, m in ((-.42, principled('metal', (.9, .9, .9, 1), 1, .12)), (.42, principled('fosco', (.6, .6, .6, 1), 0, .6))):
    b = lathe('bola', [(.38 * math.sin(math.pi * k / 40), .38 - .38 * math.cos(math.pi * k / 40)) for k in range(41)], m); b.location = (x, 0, 0)
rig = camera(S, 50, 1.); camera_path(rig, [(0, (0, -4.2, 1.05), (0, 0, .75), (0, 0, .4))])
out = A['out']; os.makedirs(out, exist_ok=True)
for i, t in enumerate(turns):
    mp.inputs['Rotation'].default_value[2] = math.radians(t); run(S, dict(A, frames=str(i + 1)))
