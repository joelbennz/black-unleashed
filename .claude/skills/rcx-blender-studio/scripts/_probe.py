# SPDX-FileCopyrightText: 2027 FRACTAL EDITORA LTDA
# SPDX-License-Identifier: GPL-3.0-or-later
# Programa livre, sem garantia: use, mude e repasse nos termos da GNU GPL 3 ou posterior (LICENSE-GPL-3.0.txt, na pasta da skill).
# Cena minima para o teste do ambiente: metal, vidro e o tracado de tela, que e o que costuma travar.
import sys, os; sys.path.insert(0, os.environ['RCX_BLENDER_STUDIO'])
from studio import *
A = args(); S = begin(A); studio_world(S, [((-1, -.4, .6), .3, 1.4, (1, 1, 1, 1), 4)]); backdrop('b', (.1, .3, .8, 1), (0, 0, 0, 1), 2, (0, 2, .6))
rounded_box('m', .8, .5, 1, principled('m', (1, .6, .2, 1), 1, .2)); g = rounded_box('g', .5, .4, .7, glass('g')); g.location = (.7, -.3, 0)
rig = camera(S); camera_path(rig, [(0, (0, -5, 1), (0, 0, .5), (0, 0, .5))]); run(S, A)
