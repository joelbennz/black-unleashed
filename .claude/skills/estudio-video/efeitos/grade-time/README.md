<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# grade-time · Líder em cima, time nascendo em grade

## O que faz
O líder (disco com aro `destaque` e etiqueta em `destaque` com texto na cor `bg`) cai do topo e assenta com um amasso curto; um fio desce dele até a grade. Na palavra, o time nasce em onda diagonal: cada célula (cartão `panel` com ícone e rótulo) cresce do zero, da ponta de cima à esquerda até a de baixo à direita. Com `pulso`, uma onda de brilho (aro `destaque`) percorre a grade na mesma diagonal. Na saída, a grade some na diagonal ao contrário e o líder sobe.

## Quando usar
Apresentar o time, "cada um com a sua função", um sistema de várias partes sob um comando. Até 12 membros (3 linhas de 4).

## Entrada e saída padrão
Sobreposição com alfa, 1080 × 1920, 30 fps, muda. Primeiro e último quadro 100% transparentes (conferido na folha).
Cada momento entra até 2 quadros antes da palavra (`const T`, tempos relativos ao início da peça). Os tempos dos
movimentos ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json`.

## Lugar na tela
**Uso normal = `area` do layout dividido.** Sem `area`, a peça se encaixa sozinha no maior lugar livre fora do rosto,
dentro da zona segura (x 140 a 940, y 230 a 1530) e nunca abaixo de y 1410 (a legenda mora em 1430 a 1580). Ela só
encolhe, nunca cresce, e não fica abaixo de `escala_min` (0,72): sem lugar nessa escala, vai sobre o tronco, abaixo do
queixo, nunca sobre a cabeça.

## Marca
Cor, fonte, raio, fio e brilho saem do `marca.json` (variáveis CSS do `montar.py`). Trocar a marca troca a peça inteira.
Na etiqueta do líder, o texto é `bg` sobre `destaque` (nunca `ink` sobre `destaque`).

## Como montar
```bash
python3 <efeitos>/_base/montar.py grade-time --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 2 --so grade-time --folha`.

## Som sugerido (o Editor põe na montagem)
impacto seco quando o líder assenta; sequência de pops curtos (um por diagonal) no nascer do time; brilho (shimmer) no pulso.

## Conferir na folha
o líder assentando, a onda diagonal pela metade, a grade inteira com os rótulos certos, o pulso passando, a saída.
