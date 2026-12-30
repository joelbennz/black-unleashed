# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2027 FRACTAL EDITORA LTDA
# SPDX-License-Identifier: GPL-3.0-or-later
# Programa livre, sem garantia: use, mude e repasse nos termos da GNU GPL 3 ou posterior (LICENSE-GPL-3.0.txt, na pasta da skill).
"""Motion: palavra em 3D com formas subindo, em fundo transparente, para pousar por cima de um video pronto. Pronto para copiar.
O final sai em .mov com transparencia; quem o poe no video e: film.py over video.mp4 --clip final.mov --at 2
  --set 'texto=NOVO'  forma=coracao|estrela|bola|nenhuma  altura=2.8   (altura da palavra: 2.8 em cima, 0 no meio, -1.9 embaixo)
  --set fica=3.6   segundos na tela, ja com a entrada e a saida; renderize esse tempo: --range 0s-3.6s
  --set 'cor1=#FFF6E6'  'cor2=#D8284F'  'cor3=#FFC24D'   (cada opcao com o seu --set, entre aspas simples: sem elas o terminal come o # e o $)"""
import sys, os; sys.path.insert(0, os.environ['RCX_BLENDER_STUDIO']); sys.dont_write_bytecode = True
from motion import *
A = args(); S = begin(A, *size()); flat(S, '#FFFFFF', None, .8); transparent(S); Z = opt('altura', 2.8); T = opt('texto', 'NOVO'); FICA = opt('fica', 3.6); FIM = FR(FICA) - 2; K = FPS / 24
if FICA < 3: sys.exit('fica pede pelo menos 3 segundos: com menos, a palavra sai antes de assentar.')
print(f'renderize ate o fim da saida: --range 0s-{FICA:g}s')
c1, c2, c3 = (principled(k, color(k, h), m, r) for k, h, m, r in (('cor1', '#FFF6E6', 0, .3), ('cor2', '#D8284F', 0, .25), ('cor3', '#FFC24D', 1, .25)))
G = empty('palavra', (0, 0, Z))
for f, s in ((FIM - 8 * K, 1), (FIM - 5 * K, 1.1), (FIM, .001)): key(G, 'scale', f, (s, s, s))   # sai encolhendo: sem isso some de um quadro para o outro
for i, (p, l) in enumerate(letters(T, 1.0, c1, 3.3, extrude=.16, bev=.02)):
    p.parent = G; x = p.location.x; t = .35 + i * min(.09, .5 / len(T)); spring(p, 'location', t, (x, -2, 4), (x, 0, 0), 1.3, 1.9, 5); spring(p, 'rotation_euler', t, (0, 0, 3.6), (0, 0, 0), 1.4, 1.4, 4.5)
FORMAS = {'coracao': heart, 'estrela': star, 'bola': ball, 'nenhuma': None}; f_ = opt('forma', 'coracao')
if f_ not in FORMAS: sys.exit('forma aceita: ' + ', '.join(FORMAS))
R = random.Random(11)
for i in range(16 if FORMAS[f_] else 0):   # sobem por tras da palavra e somem
    r = R.uniform(.12, .27); h = FORMAS[f_](f'f{i}', r * (.6 if f_ == 'bola' else 1), R.choice([c2, c2, c3, c1])); x, z = R.uniform(-1.6, 1.6), Z - 2.8 + R.uniform(-.4, 1.6); f0 = FR(.5 + i * .13); g = R.uniform(-1, 1); y = R.uniform(.35, 1.1)
    f1 = min(f0 + 52 * K, FIM)
    if f1 - 12 * K <= f0 + 6 * K: h.hide_render = True; continue   # nasceria ja na hora de sair
    for f, s in ((1, 0), (f0, 0), (f0 + 6 * K, 1), (f1 - 12 * K, 1), (f1, 0)): key(h, 'scale', f, (s, s, s))
    for q in range(0, 53, 4): key(h, 'location', f0 + q * K, (x * (1 + q / 90) + .12 * math.sin(q / 6 + i), y, z + q * .055)); key(h, 'rotation_euler', f0 + q * K, (0, .22 * math.sin(q / 7 + i), .7 * math.sin(q / 9 + g * 3)))
area('principal', (-4, -6, Z + 3), (0, 0, Z - 1), 3, 520, (1, .95, .88)); area('lado', (5, -3, Z - 1), (0, 0, Z - 1), 2, 200, (.85, .9, 1))
rig = camera(S, 50, 11); camera_path(rig, [(0, (0, -11.2, .4), (0, 0, .4), (0, 0, 2))])
if __name__ == '__main__': run(S, A)
