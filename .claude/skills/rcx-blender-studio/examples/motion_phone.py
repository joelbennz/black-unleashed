# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2027 FRACTAL EDITORA LTDA
# SPDX-License-Identifier: GPL-3.0-or-later
# Programa livre, sem garantia: use, mude e repasse nos termos da GNU GPL 3 ou posterior (LICENSE-GPL-3.0.txt, na pasta da skill).
"""Motion: celular girando, com cartoes que saltam da tela. Bom para aplicativo, loja, agendamento, pedido. Pronto para copiar.
  --set 'aviso=Pedido novo'  'aviso2=agora mesmo'  'botao=Vamos marcar?'  'barras=35,55,48,82'   (vazio tira o cartao: 'botao=')
  --set 'tela=CAMINHO.png'   print do aplicativo ou site da pessoa, em pe, na tela do celular
  --set 'fundo=#7C6BFF'  'cor1=#6C4DFF'  'cor2=#FF6B5E'  'cor3=#1FBF8F'   dur=3.4
As barras do exemplo desenham um crescimento inventado: use numeros da pessoa ou tire com 'barras='. Cada opcao leva o seu --set, entre aspas simples."""
import sys, os; sys.path.insert(0, os.environ['RCX_BLENDER_STUDIO']); sys.dont_write_bytecode = True
from motion import *
A = args(); S = begin(A, *size()); D = opt('dur', 3.4)
F = color('fundo', '#7C6BFF'); flat(S, F, shade(F, .8), .95); wall(principled('parede', F, 0, .9))
c1, c2, c3 = (principled(k, color(k, h), 0, .35) for k, h in (('cor1', '#6C4DFF'), ('cor2', '#FF6B5E'), ('cor3', '#1FBF8F')))
W = principled('branco', (1, 1, 1, 1), 0, .45); ink = principled('tinta', hexc('#1C1B3A'), 0, .4); gry = principled('cinza', hexc('#AEB5E6'), 0, .5); soft = principled('texto claro', hexc('#8A8FB5')); body = principled('corpo', hexc('#17162B'), .6, .28)
fone = empty('fone'); card('corpo', 2.35, 4.75, body, .36, .22).parent = fone; tela = opt('tela', '')
sc = picture(tela, 2.18, 4.58, .29) if tela else card('tela', 2.18, 4.58, principled('tela', hexc('#DDE0FF'), 0, .6), .29, .02); sc.location = (0, -.115, 0); sc.parent = fone
def row(z, w, m, h=.13): r = card('linha', w, h, m, h / 2, .02); r.location = (-.85 + w / 2, -.135, z); r.parent = fone
if not tela:   # sem imagem: linhas no lugar do texto da tela
    row(1.85, .9, ink); row(1.62, 1.4, gry, .09)
    for i, z in enumerate((-.75, -1.2, -1.65)): row(z, 1.7 - i * .3, gry, .24)
AVISO, AVISO2, BOTAO = opt('aviso', 'Pedido novo'), opt('aviso2', 'agora mesmo'), opt('botao', 'Vamos marcar?'); leftover(('aviso', AVISO, 'Pedido novo'), ('aviso2', AVISO and AVISO2, 'agora mesmo'), ('botao', BOTAO, 'Vamos marcar?'))
def jump(t, at, w, h, mat, tilt=0, r=.14):   # cartao que sai da tela com mola
    e = empty('cartao', at, fone); card('cartao', w, h, mat, r, .07).parent = e; pop(e, t)
    spring(e, 'location', t, (at[0] * .25, -.1, at[2] * .7), at, 1.2, 1.9, 5); spring(e, 'rotation_euler', t, (0, 0, tilt + 1.), (0, 0, tilt), 1.2, 1.6, 5); return e
if AVISO == 'Pedido novo': print('ATENCAO: o cartao "Pedido novo" e de exemplo. Confirme com a pessoa ou troque com aviso=.')
if AVISO:
    a = jump(.45, (-.20, -.95, 1.0), 2.05, .72, W, .12); label(AVISO, .25, ink, (-.44, -.05, .05 if AVISO2 else -.05), a, 'LEFT', width=1.32); AVISO2 and label(AVISO2, .19, soft, (-.44, -.05, -.20), a, 'LEFT', REGULAR, width=1.32)
    k = card('icone', .42, .42, c2, .13, .06); k.location = (-.76, -.06, 0); k.parent = a
BR = opt('barras', ['35', '55', '48', '82']); V = [number(v)[0] for v in BR]
if V and (min(V) < 0 or max(V) <= 0): sys.exit('barras aceita valores de zero para cima, com pelo menos um maior que zero.')
if BR == '35,55,48,82'.split(','): print('ATENCAO: as barras do cartao sao de exemplo e mostram um crescimento inventado. Troque com barras= ou tire (barras vazio).')
if V:
    b = jump(.85, (.62, -1.25, -.2), 1.6, 1.3, W, -.14); n = len(V); st = 1.4 / n
    for i, v in enumerate(V):
        h = max(.05, .85 * v / (max(V) or 1)); e = empty('barra', ((i - (n - 1) / 2) * st, -.06, -.48), b); c = card('b', st * .63, h, c1 if i == n - 1 else gry, .06, .05); c.location = (0, 0, h / 2); c.parent = e; spring(e, 'scale', 1.1 + i * .36 / n, (1, 1, .01), (1, 1, 1), .9, 2.2, 6)
if BOTAO: c = jump(1.25, (-.10, -1.35, -1.5), 1.95, .62, c1, .1, .30); label(BOTAO, .27, W, (0, -.05, -.09), c, width=1.65)
d = jump(1.55, (.88, -1.0, 2.0), .8, .8, c3, -.2, .4); tube('certo', [(-.17, -.07, .0), (-.11, -.07, -.06), (-.05, -.07, -.12), (-.045, -.07, -.125), (-.03, -.07, -.11), (.06, -.07, .0), (.19, -.07, .15)], .045, W).parent = d
key(fone, 'rotation_euler', FR(0), (.06, 0, .62)); key(fone, 'rotation_euler', FR(D), (-.04, 0, -.20)); interp(fone, 'SINE', 'EASE_IN_OUT', 'rotation'); spring(fone, 'location', 0, (0, 0, -6), (0, 0, 0), 1.3, 1.3, 4.6)
area('principal', (-5, -7, 7), (0, 0, 0), 3.5, 760, (1, .97, .94)); area('lado', (6, -4, 1), (0, 0, 0), 3, 200, (1, .75, .9))
rig = camera(S, 50, 6); camera_path(rig, [(0, (0, -11.4, .4), (0, 0, .1), (0, -.6, 0)), (D, (0, -10.4, .1), (0, 0, .1), (0, -.6, 0))], True)
if __name__ == '__main__': run(S, A)
