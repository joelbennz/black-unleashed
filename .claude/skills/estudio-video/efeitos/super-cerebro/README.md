<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# super-cerebro · Centro que aprende e espalha

## O que faz
O centro (ícone de cérebro, outro ícone ou um texto curto) acende. Dele saem linhas que crescem até o lugar de cada item, e o item estoura na ponta da linha. Na palavra da ida, um ponto de luz sai do item escolhido e corre até o centro, que pulsa e solta um anel. Na palavra da volta, pontos saem do centro para todos os itens ao mesmo tempo, e cada item pisca quando o ponto chega. Na saída, os itens recolhem pelas linhas para o centro e o centro apaga.

## Quando usar
Memória, sistema central, "o que um aprende, todos sabem".

## Entrada e saída padrão
Sobreposição com alfa, 1080 × 1920, 30 fps, muda. Primeiro e último quadro 100% transparentes (conferido na folha).
Cada momento entra até 2 quadros antes da palavra (`const T`, tempos relativos ao início da peça). Os tempos dos
movimentos ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json`.

De 6 a 12 itens é o melhor; aceita até 16. A roda é grande (860 px): o uso normal é com `area`.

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
python3 <efeitos>/_base/montar.py super-cerebro --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 2 --so super-cerebro --folha`.

## Som sugerido (o Editor põe na montagem)
zumbido elétrico curto no centro acendendo; tiques rápidos nos itens; whoosh na ida; pulso grave + brilho na volta.

## Conferir na folha
as linhas crescendo, a roda completa, o ponto da ida chegando ao centro, os pontos da volta, os itens recolhendo.
