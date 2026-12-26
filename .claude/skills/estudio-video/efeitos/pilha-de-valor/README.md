<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# pilha-de-valor · Pilha do que a pessoa leva

## O que faz
Cada item entra da esquerda com mola curta na sua palavra e o visto acende à direita, na cor de destaque. Cada ícone pega uma cor dos assuntos da marca. Um item pode abrir uma sublista presa por um fio vertical de destaque (o item ganha borda de destaque enquanto ela está aberta); no `recolhe_em`, a sublista fecha e a pilha sobe. Sai item a item, de baixo para cima, escorregando para a direita.

## Quando usar
Oferta: "o que você leva", entregáveis, bônus. Até 6 itens no lugar livre; pilha maior pede layout dividido.

Ícones: os da biblioteca (lista no `_como_preencher`) ou um .svg da marca.

## Entrada e saída padrão
Sobreposição com alfa, 1080 × 1920, 30 fps, muda. Primeiro e último quadro 100% transparentes (conferido na folha).
Cada momento entra até 2 quadros antes da palavra (`const T`, tempos relativos ao início da peça). Os tempos dos
movimentos ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json`.

## Lugar na tela
**Uso normal = `area` do layout dividido** (`area: [x0, y0, x1, y1]`, ex. `[60, 140, 1020, 940]` com a pessoa na metade de baixo).
Sem `area`, a peça nunca fica abaixo de `escala_min` (padrão 0,72, legível no celular): sem lugar livre nessa escala, ela vai sobre o tronco (abaixo do queixo, acima da legenda), nunca sobre a cabeça.
A peça se encaixa sozinha no maior lugar livre fora do rosto (acima da cabeça, abaixo do queixo, à esquerda ou à
direita), dentro da zona segura (x 140 a 940, y 230 a 1530) e nunca abaixo de y 1410 (a legenda mora em 1430 a 1580).
Ela só encolhe, nunca cresce. O console avisa quando a escala fica abaixo da mínima ou quando a peça toca olhos e boca.

## Marca
Cor, fonte, raio, fio e brilho saem do `marca.json` (variáveis CSS do `montar.py`). Trocar a marca troca a peça inteira.

## Como montar
```bash
python3 <efeitos>/_base/montar.py pilha-de-valor --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 1 --so pilha-de-valor --folha`.

## Som sugerido (o Editor põe na montagem)
pop leve por item; tique no visto; whoosh curto quando a sublista fecha.

## Conferir na folha
o 1º item entrando, a sublista aberta com o fio, a pilha depois de recolher, tudo montado, a saída.
