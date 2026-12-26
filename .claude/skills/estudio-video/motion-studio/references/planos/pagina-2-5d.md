# Página em 2.5D, câmera fixa (steep-tilt-glide)

**Ideia.** A página fica de pé como uma parede inclinada a 60°: a borda direita perto da lente, a esquerda some no ponto de fuga. A câmera não se mexe. Quem anda é a página, deslizando no próprio plano, como vagões de trem passando. Se a câmera se mexer, vira outro plano ("exibição de câmera"); aqui o recado é "o produto se mostrando".

**Quando usar.** Página longa ou UI com vários blocos (página de vendas, painel, lista de entregas). Fundo escuro com brilho de cor. Bom no miolo do vídeo de produto. Não usar em lista que precisa ser lida: lista é de frente.

## Constantes (não mudam durante o plano)
- Contêiner da câmera: `perspective: 1100px; perspective-origin: 30% 58%`.
- Parede: `position:absolute; left:40%; top:15%; transform: rotateY(-60deg) rotateZ(-2deg); transform-origin: left top`.
- Dentro dela, a página: `transform-origin: left top; transform: scale(.62) translateX(X)`. **Só o X anima.**
- Faixa útil do ângulo: −55° a −65°. Abaixo de −45° perde a cara; acima de −70° não se lê.
- Em 9:16: a página precisa ter **pelo menos 3 telas de largura** (o original usa 6200×2400 px); suba `left` para ~30% e teste a escala 0,7–0,8 para não sobrar vazio em cima e embaixo.

## Movimento
- X de **+60 → −4100** em 4 s, curva `cubic-bezier(0.3, 0.12, 0.72, 0.9)` (no GSAP: `CustomEase` ou `"power1.inOut"` ajustado; o importante é **a cauda não zerar a velocidade**: a página não para no fim, corta andando).
- Revelação: um véu preto sobre a página `opacity .7 → .4 → 0` em 0 / 0,6 / 1,47 s.
- Brilho de cor no canto esquerdo-baixo (radial) entra de 0,15 a 1 entre 0,47 s e 2,3 s.
- **Rastro de velocidade:** três cópias da página atrás da principal, cada uma na posição de 1,6 / 3,2 / 4,8 quadros antes (0,053 / 0,107 / 0,16 s). Opacidade proporcional à velocidade: `g1 = min(.30, v·.021)`, `g2 = min(.20, v·.014)`, `g3 = min(.11, v·.008)`, com `v` em px por quadro. Rastro de opacidade fixa parece defeito.
- **Pouso flutuante:** os textos e cartões da página começam suspensos (230–280 px "acima" da página, com uma sombra borrada da mesma forma, `blur(9px + h·.13)`, `brightness(.2)`, opacidade ≤ .26) e caem um por um conforme a página passa: queda de 32% do trecho, curva `cubic-bezier(.5,.05,.6,1)` (acelera e pousa macio).
- Grão por cima a 7% em `soft-light`; névoa de profundidade à esquerda (longe mais escuro).

## HyperFrames
Uma função `render(t)` que calcula `X(t)` e escreve o `transform` da página e das 3 cópias (`X(t−0.053)` etc.), mais a opacidade dos rastros por `|X(t−1/30) − X(t+1/30)|/2`. Chame no `onUpdate` de um tween proxy de 0 a 4 s. As cópias podem ser `cloneNode(true)` feitas uma vez no carregamento.

## Armadilhas
- Calibrado em material cinza; com material real, revalide.
- Desenhar uma página de 3 telas dá trabalho: um print longo real da página serve (a lógica não muda).
- Não juntar com "câmera rasante" (câmera anda, página parada) no mesmo trecho.

## No 9:16 (aprendido no teste)
- Ponto de partida que funcionou: `left 16%`, `top 34%`, escala `.74`. Deixa a faixa de cima livre.
- A 60° o texto da página **não se lê**. O recado vai num **título plano por cima**, que troca a cada seção da página ("a página de vendas" → "os criativos" → "a campanha"). Cada título fica ≥ 1,2 s.
- Manchete dentro da parede não pode sair cortada pela borda da tela (o júri pegou "Venda todo di"). Afaste a parede ou encurte as manchetes.
- Para "cortar andando": a curva vai até um pouco depois do corte (ex.: curva de 4,3 s numa cena de 4,2 s).
- Pouso pela posição: cada peça pousa quando a página a traz ~1250 px para dentro da tela, e não numa fração fixa. Vale para qualquer layout.
- Sombra do pouso: um retângulo escuro com a mesma forma pesa menos que duplicar o conteúdo. As cópias de rastro vão sem sombra.
- `check` do HyperFrames: as cópias criadas por script e os títulos com máscara geram aviso; marque `data-layout-allow-occlusion`.
