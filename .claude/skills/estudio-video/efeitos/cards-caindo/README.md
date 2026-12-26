<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# cards-caindo · Entregas que caem com visto

## O que faz
Cada card (cartão `panel` com ícone e texto) cai de cima na sua palavra, levemente torto, quica ao chegar e endireita. Logo depois, o selo de visto estala no canto de cima (disco `destaque` com o visto em `bg`), com um anel que se abre. Na saída, os cards tombam para trás um atrás do outro e somem.

## Quando usar
Entregas, resultados, "o que sai pronto", o que a pessoa colhe. 2 a 8 cards de 1 a 2 palavras.

## Entrada e saída padrão
Sobreposição com alfa, 1080 × 1920, 30 fps, muda. Primeiro e último quadro 100% transparentes (conferido na folha).
Cada momento entra até 2 quadros antes da palavra (`const T`, tempos relativos ao início da peça). Os tempos dos
movimentos ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json`.

## Lugar na tela
**Uso normal = `area` do layout dividido.** Sem `area`, a peça se encaixa sozinha no maior lugar livre fora do rosto,
dentro da zona segura (x 140 a 940, y 230 a 1530) e nunca abaixo de y 1410 (a legenda mora em 1430 a 1580). Ela só
encolhe, nunca cresce, e não fica abaixo de `escala_min` (0,72): sem lugar nessa escala, vai sobre o tronco, abaixo do
queixo, nunca sobre a cabeça. A queda acontece dentro do lugar da peça (o card aparece pela borda de cima dela): nunca
passa pelo rosto.

## Marca
Cor, fonte, raio, fio e brilho saem do `marca.json` (variáveis CSS do `montar.py`). Trocar a marca troca a peça inteira.
O visto é `bg` sobre `destaque` (nunca `ink` sobre `destaque`).

## Como montar
```bash
python3 <efeitos>/_base/montar.py cards-caindo --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 2 --so cards-caindo --folha`.

## Som sugerido (o Editor põe na montagem)
baque surdo (thud) em cada card que cai; pop agudo no visto.

## Conferir na folha
o 1º card quicando, o 3º caindo com os dois primeiros já com visto, todos montados, os cards tombando na saída.
