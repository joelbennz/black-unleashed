<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# navegador-espiao · Navegador de pesquisa

## O que faz
A janela de um navegador genérico (abas, barra de busca, resultados) abre como a tampa de um notebook: deitada para trás, ela levanta girando no eixo de baixo até ficar de pé. A busca é digitada letra a letra, com o cursor piscando. Cada resultado entra na sua palavra, subindo, com a miniatura (a imagem real que a cena manda, ou o ícone do tipo) e a etiqueta do tipo (anúncio · vídeo · página), que bate logo depois. Se o resultado é de outra aba, a aba acende. Na saída, a tampa fecha de novo para trás e a janela some inteira.

## Quando usar
Pesquisa, espionagem de concorrente, "fui ver o que o mercado está fazendo". Interface **genérica**: nada de logo nem nome de plataforma real (nas abas, use Pesquisa, Anúncios, Vídeos).

## Entrada e saída padrão
Sobreposição com alfa, 1080 × 1920, 30 fps, muda. Primeiro e último quadro 100% transparentes (conferido na folha).
Cada momento entra até 2 quadros antes da palavra (`const T`, tempos relativos ao início da peça). Os tempos dos
movimentos ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json`.

Miniaturas: `midia.img0` a `img5` (imagem real com `{src, copia: true}`); o resultado aponta a dele com `imagem`. Sem imagem, entra o ícone do tipo. Até 5 resultados.

## Lugar na tela
A peça se encaixa sozinha no maior lugar livre fora do rosto (acima da cabeça, abaixo do queixo, à esquerda ou à
direita), dentro da zona segura (x 140 a 940, y 230 a 1530) e nunca abaixo de y 1410 (a legenda mora em 1430 a 1580).
Ela só encolhe, nunca cresce, e não fica abaixo de `escala_min` (padrão 0,72): sem lugar nessa escala, vai sobre o
tronco, abaixo do queixo, nunca sobre a cabeça. **Uso normal = `area` do layout dividido** (`area: [x0, y0, x1, y1]`).
O console avisa quando a escala fica abaixo da mínima ou quando a peça toca olhos e boca.

## Marca
Cor, fonte, raio, fio e brilho saem do `marca.json` (variáveis CSS do `montar.py`). Trocar a marca troca a peça inteira.
Texto sobre a cor de destaque usa `bg` (nunca `ink`, por causa da Prumo).

## Como montar
```bash
python3 <efeitos>/_base/montar.py navegador-espiao --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 2 --so navegador-espiao --folha`.

## Som sugerido (o Editor põe na montagem)
whoosh grave na tampa abrindo; teclado (cliques rápidos) na busca; pop leve em cada resultado; tique na etiqueta.

## Conferir na folha
a tampa a meio caminho, a busca digitando, o 2º resultado com a aba acesa, tudo montado, a tampa fechando (nada sobra).
