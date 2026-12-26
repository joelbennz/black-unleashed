# chrisjdimarco-524106 — versão vertical 9:16

## Pedido
Crie em JavaScript puro, com canvas e partículas, um samurai estilizado parado no mesmo ponto, executando uma sequência de poses e golpes marciais: guarda baixa, saque da espada, corte diagonal, giro e reverência final. Monte o corpo com articulações e interpole entre poses com easing, deixando um rastro luminoso na lâmina. Ao redor, fogo feito de partículas laranja e vermelhas que sobem e reagem aos golpes, com faíscas e brasas. Fundo escuro, silhueta forte e contraluz quente. Em loop suave. Composição pensada para tela alta: samurai grande no centro-baixo, fogo subindo pela coluna inteira.

## Ficha visual
- Proporção: 9:16, 1080x1920. Duração 8 s, 30 fps, loop sem emenda (pose final = pose inicial). Ritmo: guarda 0-1,5 s; saque 1,5-2,5 s; corte diagonal 2,5-3,5 s (pico em 2,85 s); giro 3,95-5,0 s; embainhar 5,7 s; reverência 6,2-7,4 s; volta à guarda até 8 s.
- Fundo (escuro): gradiente vertical #05030a (topo) -> #140709 (60%) -> #2a0e08 (base). Chão #0c0505 -> #030203 a partir de 78% da altura. Vinheta preta 65% nas bordas.
- Contraluz quente: brilho radial centrado atrás do samurai, rgba(255,150,50) -> rgba(220,70,20) -> rgba(120,20,5,0); intensifica nos golpes.
- Silhueta do samurai: #050304 com halo laranja rgba(255,150,55,0.55); cabo #150b0b com detalhe #caa24a; saya #0b0507.
- Lâmina: #e8f0ff com brilho rgba(255,170,80,0.28); rastro luminoso rgba(255,150-230,60-140) com fio rgba(255,240,200).
- Partículas de fogo, rampa (hex aprox.): #fff5be, #ffcd5a, #ff8c1e, #e14610, #aa1e0a, #5a0f0a. Brasas #ffd27a; faíscas rgba(255,150-240,40-120).
- Tipografia: a peça não tem texto na tela. Se houver legenda, família sem serifa do sistema (Inter/Helvetica), peso 700, mínimo 56 px em 1080x1920, dentro da área segura.
- Área segura: topo 13%, base 22%, esquerda 6%, direita 14%. Samurai e golpes dentro dela; só o fogo e o brilho podem sangrar.
