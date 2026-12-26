<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# cards-categoria · Categorias com contagem e chips

## O que faz
Os cards ficam numa grade (2 colunas por padrão). Cada card vira como uma carta, de lado para de frente, preso pela
borda esquerda, na sua palavra. A contagem (fonte de título, cor de destaque) conta de 0 até o número e os chips (os nomes
dentro da categoria) entram em cascata curta; um chip tracejado opcional (`mais`) fecha a lista. Num `acende` opcional, as
bordas acendem uma a uma na cor de destaque. Na saída, as cartas viram de volta em escada e a caixa some com elas.

## Quando usar
Bônus, acervo, biblioteca: "são 4 categorias, 32 receitas". Contagem verdadeira: o número é o que foi dito.

## Entrada e saída padrão
Sobreposição com alfa, 1080 × 1920, 30 fps, muda. Primeiro e último quadro 100% transparentes (conferido na folha).
Cada momento entra até 2 quadros antes da palavra (`const T`, tempos relativos ao início da peça). Os tempos dos
movimentos ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json`.

## Lugar na tela
**Uso normal = `area` do layout dividido** (ex. `[60, 140, 1020, 940]`). Sem `area`, a peça se encaixa sozinha no maior
lugar livre fora do rosto, dentro da zona segura (x 140 a 940, y 230 a 1530) e nunca abaixo de y 1410 (a legenda mora em
1430 a 1580). Ela só encolhe, nunca cresce, e não desce de escala 0,72 (`escala_min`): sem lugar livre nessa escala, vai
sobre o tronco, abaixo do queixo. O console avisa quando fica abaixo da mínima ou quando toca olhos e boca.

## Marca
Cor, fonte, raio, fio e brilho saem do `marca.json` (variáveis CSS do `montar.py`). Trocar a marca troca a peça inteira.

## Como montar
```bash
python3 <efeitos>/_base/montar.py cards-categoria --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 2 --so cards-categoria --folha`.

## Som sugerido (o Editor põe na montagem)
virar de carta (flip) em cada card; tique leve nos chips; brilho curto no `acende`.

## Conferir na folha
o 1º card virando, a grade com 2 cards e os chips entrando, a grade completa com as bordas acesas, as cartas virando de volta.
