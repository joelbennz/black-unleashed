# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2027 FRACTAL EDITORA LTDA
# SPDX-License-Identifier: GPL-3.0-or-later
# Programa livre, sem garantia: use, mude e repasse nos termos da GNU GPL 3 ou posterior (LICENSE-GPL-3.0.txt, na pasta da skill).
"""Motion: letras que caem com mola. Bom para abertura e palavra de impacto. Pronto para copiar.
  --set 'texto=PROMO'  'texto2=DE NATAL'  'apoio=so hoje'   (texto2 e apoio podem ficar vazios: 'texto2=')
  --set 'fundo=#FF7A59'  'cor1=#FFF4E4'  'cor2=#2A1A5E'  'cor3=#FFC93C'  'cor4=#7CE0C3'   dur=3.4
Cada opcao leva o seu --set, sempre entre aspas simples: sem elas o terminal come o # e o $."""
import sys, os; sys.path.insert(0, os.environ['RCX_BLENDER_STUDIO']); sys.dont_write_bytecode = True
from motion import *
A = args(); S = begin(A, *size()); D = opt('dur', 3.4)
T1, T2, T3 = opt('texto', 'MOTION'), opt('texto2', 'EM 3D'), opt('apoio', 'letra por letra'); leftover(('texto', T1, 'MOTION'), ('texto2', T2, 'EM 3D'), ('apoio', T3, 'letra por letra')); AR = size()[0] / size()[1]; LARGURA, K, ABRE = (3.4, 1., 1.) if AR < .7 else (4.3, 1.1, 1.35) if AR < .9 else (5.6, 1.25, 1.75) if AR < 1.2 else (8.6, 1.3, 3.1)   # largura do texto, tamanho e quanto as formas se afastam, por formato
F = color('fundo', '#FF7A59'); flat(S, F, shade(F, .85)); wall(principled('parede', shade(F, .82), 0, .8), .9)
c1, c2, c3, c4 = (principled(k, color(k, h), 0, .34) for k, h in (('cor1', '#FFF4E4'), ('cor2', '#2A1A5E'), ('cor3', '#FFC93C'), ('cor4', '#7CE0C3')))
Z = .55 if T2 else -.3; g1 = empty('linha1', (0, 0, Z * K)); g2 = empty('linha2', (0, 0, -1.25 * K)); g3 = empty('linha3', (0, 0, (-2.45 if T2 else -1.55) * K))
for g in (g1, g2, g3): g.scale = (K, K, K)
for i, (p, l) in enumerate(letters(T1, 1.12 if T2 else 1.5, c1, LARGURA / K, extrude=.22)):   # cada letra cai girando
    p.parent = g1; x = p.location.x; t = .10 + i * min(.07, .5 / len(T1))
    spring(p, 'location', t, (x, -1.5, 6.5), (x, 0, 0), 1.3, 1.9, 5.2); spring(p, 'rotation_euler', t, (1.5, (-1) ** i * .9, .6), (0, 0, 0), 1.3, 1.7, 4.6)
for i, (p, l) in enumerate(letters(T2, 1.42, c2, LARGURA / K, extrude=.26)):   # a segunda palavra brota e empurra a primeira
    p.parent = g2; t = .85 + i * min(.06, .4 / len(T2)); pop(p, t, 1.1, 2.4); spring(p, 'rotation_euler', t, (0, 0, -2.6), (0, 0, 0), 1.2, 1.6, 5)
if T2: spring(g1, 'location', .82, (0, 0, (Z - .4) * K), (0, 0, Z * K), .9, 2.4, 6.5)
if T3:
    lum = lambda k, h: sum(a * b for a, b in zip(color(k, h), (.21, .72, .07))) + .05; f = lum('cor3', '#FFC93C'); a, b = lum('cor1', '#FFF4E4'), lum('cor2', '#2A1A5E'); tinta = c1 if max(a, f) / min(a, f) > max(b, f) / min(b, f) else c2   # a que mais se le sobre a faixa
    q = label(T3, .36, tinta, (0, -.13, -.11), g3, font=BLACK, extrude=.03, width=min(3.3, LARGURA / K - .75)); w = q.dimensions.x + .75
    b = card('faixa', w, .62, c3, .31, .2); b.parent = g3; pop(b, 1.45, 1., 2.2); q.parent = b   # texto preso na faixa: balancam juntos, e ele nunca passa da borda
for i, (x, y, z, r, m, k) in enumerate(((-1.75, .1, 2.35, .34, c3, ball), (1.5, .2, 2.55, .36, c2, ring), (-1.7, .1, -3.65, .36, c4, ring), (1.75, -.1, -3.2, .28, c1, ball), (-.2, .3, 3.0, .2, c4, ball), (.35, .2, -3.75, .22, c3, ball))):   # formas soltas em volta
    x *= ABRE; o = k(f'forma{i}', r, m); pop(o, .5 + i * .16)
    for f, q in ((0, 0), (max(3.6, D), 1)): key(o, 'location', FR(f), (x, y, z + (.35 * q - .15) * (-1) ** i)); key(o, 'rotation_euler', FR(f), (1.1 + q * 1.5, .5 + q * 2 * (-1) ** i, 0))
area('principal', (-4, -7, 7), (0, 0, 0), 3, 470, (1, .96, .9)); area('lado', (5, -4, 1), (0, 0, 0), 2, 260, (1, .75, .85))
rig = camera(S, 50, 8); camera_path(rig, [(0, (1.6, -11.6, -1.6), (0, 0, -.5), (0, 0, 0)), (D, (-1.5, -11.0, .9), (0, 0, -.5), (0, 0, 0))], True)
if __name__ == '__main__': run(S, A)
