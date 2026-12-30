# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2027 FRACTAL EDITORA LTDA
# SPDX-License-Identifier: GPL-3.0-or-later
# Programa livre, sem garantia: use, mude e repasse nos termos da GNU GPL 3 ou posterior (LICENSE-GPL-3.0.txt, na pasta da skill).
"""Objeto num lugar com cara de foto: luz e fundo vem de uma foto de 360 graus, o objeto se apoia numa mesa, a lente desfoca o resto.
Provar outro lugar sem mexer no arquivo: --set photo=city --set turn=90 --set light=.4 --set nome="MINHA MARCA"
Trocar: PHOTO por um .exr da pessoa (nitido, bem melhor), a mesa por photo_material(...), e o objeto."""
import sys, os; sys.path.insert(0, os.environ['RCX_BLENDER_STUDIO'])
from studio import *
A = args(); S = begin(A); PHOTO = A.get('photo', 'interior')
place(S, PHOTO, strength=float(A.get('light', .42)), turn=float(A.get('turn', 225)))
area('janela', (-3.0, -.3, 2.6), (0, 0, .5), 1.3, 210, (1, .92, .82), 2.0)     # a janela do lugar, de um lado so
area('rebatedor', (3.0, -2.4, 1.6), (0, 0, .7), 1.8, 28, (.75, .85, 1))        # o outro lado, fraco
planks('mesa')   # tabuas; com fotos do material, um tampo de photo_material(...)
verde = principled('papel', hexc('#1F4A3D'), 0, .55); creme = principled('faixa', hexc('#E9DFCB'), 0, .6); metal = principled('tampa', hexc('#B08A4E'), 1, .30); tinta = principled('tinta', hexc('#1F4A3D'), 0, .6)
caixa = round_rect('caixa', .95, .55, 1.65, verde, .03, bv=.012, at=(-.42, .35)); faixa = round_rect('faixa', .956, .556, .62, creme, .032, .52, .004, (-.42, .35))
lata = lathe('lata', [(0, 0), (.36, 0), (.38, .02), (.38, .82), (.37, .84), (0, .84)], verde); lata.location = (.50, -.10, 0); tampa = lathe('tampa', [(0, .84), (.395, .84), (.395, .95), (.38, .965), (0, .965)], metal); tampa.location = lata.location
t = text('nome', A.get('nome', 'SUA MARCA'), .13, tinta, None, .002, 0); t.location = (-.42, .35 - .556 / 2 - .003, .80); t.rotation_euler[0] = math.radians(90)
rig = camera(S, 85, 1.8); d = fit_distance(1.8 * 16 / 9, 85)   # em video vertical quem limita e a largura: 1,8 x 16/9
# o alvo baixo deixa o produto acima de y 1300: sobra lugar para o botao embaixo e para o nome em cima
camera_path(rig, [(0, (-.5, -d, 1.15), (0, 0, .56), (0, 0, .7)), (5, (.5, -d * .92, 1.05), (0, 0, .56), (0, 0, .7))])
if __name__ == '__main__': run(S, A)
