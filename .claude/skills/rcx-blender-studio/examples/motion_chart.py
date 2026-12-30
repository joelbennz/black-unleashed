# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2027 FRACTAL EDITORA LTDA
# SPDX-License-Identifier: GPL-3.0-or-later
# Programa livre, sem garantia: use, mude e repasse nos termos da GNU GPL 3 ou posterior (LICENSE-GPL-3.0.txt, na pasta da skill).
"""Motion: barras que crescem com mola e o numero que sobe junto. Bom para resultado, comparacao, pesquisa. Pronto para copiar.
Os numeros do exemplo sao inventados: use so numeros que a pessoa deu.
  --set 'titulo=Pedidos da semana'  'valores=10,14,12,20,33'  'nomes=SEG,TER,QUA,QUI,SEX'   (de 2 a 7 barras; sem nomes: 'nomes=')
  --set 'valores=12,5;14;20'   com casas decimais, separe por ponto e virgula       --set 'antes=R$ '  'depois=%'
  --set destaque=5   a barra que ganha a cor e o numero grande (padrao: a ultima)   --set confete=0   --set numeros=0 (so o do destaque)
  --set 'fundo=#0F4A47'  'cor1=#2F7D6B'  'cor2=#FFB84D'   dur=3.8
Cada opcao leva o seu --set, sempre entre aspas simples: sem elas o terminal come o # e o $."""
import sys, os; sys.path.insert(0, os.environ['RCX_BLENDER_STUDIO']); sys.dont_write_bytecode = True
from motion import *
A = args(); S = begin(A, *size()); D = opt('dur', 3.8)
# para gravar no arquivo o que foi aprovado, troque estas tres linhas
VALORES = ['10', '14', '12', '20', '33']
NOMES = ['SEG', 'TER', 'QUA', 'QUI', 'SEX']
TITULO = 'Pedidos da semana'
VAL = opt('valores', VALORES); EXEMPLO = VAL == '10,14,12,20,33'.split(','); DAQUI = VAL == VALORES   # numeros novos no --set nao herdam o titulo e os nomes do arquivo
Q = [number(v) for v in VAL]; V = [q[0] for q in Q]; N_ = len(V); nomes = opt('nomes', NOMES if DAQUI else []) or [''] * N_; TIT = opt('titulo', TITULO if DAQUI else '')
print('ATENCAO: numeros de exemplo, inventados. Nao entregue assim: peca os da pessoa.' if EXEMPLO else 'valores entendidos: ' + ' | '.join(br(*q) for q in Q) + f' ; titulo: {TIT or "nenhum"} ; nomes: {" | ".join(filter(None, nomes)) or "nenhum"}')
if not 2 <= N_ <= 7: sys.exit('O grafico aceita de 2 a 7 barras.')
if len(nomes) != N_: sys.exit(f'Sao {N_} valores e {len(nomes)} nomes: os dois precisam ter a mesma quantidade.')
if min(V) < 0 or max(V) <= 0: sys.exit('O grafico aceita valores de zero para cima.')
H = opt('destaque', N_) - 1
if not 0 <= H < N_: sys.exit(f'destaque vai de 1 a {N_}.')
F = color('fundo', '#0F4A47'); flat(S, F, shade(F, .1), .7); sweep(matte('chao', F)); W = principled('branco', hexc('#FFF7E8'), 0, .4); base, forte = color('cor1', '#2F7D6B'), color('cor2', '#FFB84D')
AR = size()[0] / size()[1]; K = 1. if AR < .7 else 1.15 if AR < .9 else 1.5 if AR < 1.2 else 2.1; st = min(.84 * K, 3.2 / (N_ - .08) if K == 1 else 4.2 * K / N_) if N_ > 3 else 1.1 * min(K, 1.6); w = st * .76; alt = [max(.05, 3.3 * v / max(V)) for v in V]; X = [(i - (N_ - 1) / 2) * st for i in range(N_)]
topo = [h + .08 for h in alt]   # ate onde cada barra ocupa, ja com o numero dela
for i, (x, h) in enumerate(zip(X, alt)):
    e = empty('barra', (x, 0, 0)); b = round_rect(f'c{i}', w, min(w, .9), h, principled(f'b{i}', forte if i == H else base, 0, .3), r=.12, bv=min(.05, h / 3)); b.parent = e
    spring(e, 'scale', (.25 + i * .88 / N_ + .35) if i == H else .25 + i * .88 / N_, (1, 1, .005), (1, 1, 1), 1.3, 1.3 if i == H else 1.7, 4 if i == H else 5.2)
    if i != H and opt('numeros', 1): vn = empty(f'valor{i}', (x, 0, h)); vl = label(opt('antes', '') + br(*Q[i]) + opt('depois', ''), .40 * min(K, 1.4), W, (0, 0, .14), vn, font=BLACK, extrude=.05, width=st * .86); topo[i] = h + .24 + vl.dimensions.y; pop(vn, .25 + i * .88 / N_ + .75, damp=10)   # menor que o do destaque, quando a barra assenta
    if nomes[i]: l = label(nomes[i], .24 * min(K, 1.4), W, (x, -.75, .02), font=BLACK, extrude=.015, width=st * .92); l.rotation_euler = (math.radians(50), 0, 0)
# contador: um texto por valor, cada um aparece no seu instante, subindo com a barra
t0 = .25 + H * .88 / N_ + .6 - .07; h = alt[H]; antes, depois = opt('antes', ''), opt('depois', ''); casas = Q[H][1]; passo = max(1, round(FPS / 12)); txt = lambda v: antes + br(v, casas) + depois
m = label(txt(V[H]), .72, W, (0, 0, 0), font=BLACK, width=2.6 * K); larg, corpo = m.dimensions.x, m.data.size; bpy.data.objects.remove(m); lim = 1.68 * K - larg / 2; nx = max(-lim, min(lim, X[H]))   # numero largo nao sai do quadro
sobe = max([-h] + [topo[i] - h - .22 for i in range(N_) if i != H and abs(X[i] - nx) < larg / 2 + st * .43])   # vizinha quase da mesma altura: o numero grande sobe e nao encosta nela
if sobe > .6: corpo *= min(1, st * .95 / larg); nx, sobe = X[H], -h   # vizinha bem mais alta: em vez de subir, o numero cabe na largura da barra
para, sobe = sobe > -.06 * h, max(0, sobe)   # vizinha perto: depois do pulo ele para na altura final, sem descer com o balanco da barra
n = empty('numero', (nx, 0, h)); f0 = round(FR(t0))
for k in range(13):
    q = label(txt(V[H] * min(1, bounce(k / 12 * .55 + .02, .5, 5)) if k < 12 else V[H]), corpo, W, (0, 0, .22), n, font=BLACK, extrude=.10, bev=.012)
    show(q, [(1, False), (f0 + k * passo, True)] + ([(f0 + (k + 1) * passo, False)] if k < 12 else []))
fb = round(FR(.25 + H * .88 / N_ + .35))   # o numero anda colado no topo da barra: com outro tempo, ele nasceria dentro dela
for f in range(round(1.3 * FPS) + 1): b = bounce(f / FPS, 1.3, 4) if f < round(1.3 * FPS) else 1; key(n, 'location', fb + f, (nx, 0, h * b + (max(0, sobe - h * (b - 1 if f / FPS > .38 else max(0, b - 1))) if para else 0)))   # no pulo da mola ele ja esta alto: a subida extra desconta, e o titulo fica livre
interp(n, 'LINEAR')
if TIT: tt = label(TIT, .40 * min(K, 1.4), W, (0, .4, 5.0), font=BLACK, extrude=.02, width=3.2 if K == 1 else 3.9 * K); spring(tt, 'location', .05, (0, .4, 8), (0, .4, 5.0), 1.1, 1.8, 5.5)
R = random.Random(3); C = [glow(f'confete{i}', c) for i, c in enumerate((forte, hexc('#FF6B5E'), hexc('#5BE0B3'), hexc('#FFF7E8')))]; fc = f0 + round(.54 * FPS)
for i in range(46 if opt('confete', 1) else 0):   # sai de tras do numero; com titulo, sobe pouco e vira antes dele
    c = mesh(f'conf{i}', [(-.06, 0, -.09), (.06, 0, -.09), (.06, 0, .09), (-.06, 0, .09)], [(0, 1, 2, 3)], R.choice(C), False); a, v, u, g = R.uniform(0, 6.28), R.uniform(1., 3.2), R.uniform(*((1.6, 3.4) if TIT else (3.5, 6.5))), R.uniform(5, 7)
    for f, s in ((1, 0), (fc + 1, 0), (fc + round(.25 * FPS), 1)): key(c, 'scale', f, (s, s, s))
    for j in range(0, round(2.3 * FPS), 2): t = j / FPS; key(c, 'location', fc + j, (nx + math.cos(a) * v * t * .9, abs(math.sin(a)) * v * t * .6 + .9, h + .5 + u * t - 4.9 * t * t)); key(c, 'rotation_euler', fc + j, (t * g + i, t * 9 + i, t * 4))
area('principal', (-4, -6, 8), (0, 0, 1.5), 3, 950, (1, .95, .88)); area('contorno', (5, 5, 5), (0, 0, 2), 3, 160, (.5, 1, .85))
rig = camera(S, 50, 6); camera_path(rig, [(0, (-3.8, -11.0, 3.4), (-.1, 0, 2.2), (0, 0, 1)), (D, (1.3, -11.4, 3.8), (.1, 0, 2.22), (1, 0, 2))], True)
if __name__ == '__main__': run(S, A)
