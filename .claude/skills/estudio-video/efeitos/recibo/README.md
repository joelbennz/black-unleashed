<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# recibo · Recibo que imprime

## O que faz
Uma fenda aparece e o papel (cor `paper`, tinta `paper_ink`, borda serrilhada) sai dela de cima para baixo. Cada linha é impressa na sua palavra: o papel cresce e o valor conta de 0 até o número, com vírgula. O total fecha com fio pontilhado e conta na cor `destaque_no_claro` da marca (ou na tinta do papel, nunca destaque sobre paper). O carimbo bate inclinado. Na saída, o papel é puxado de volta para a fenda.

## Quando usar
Custo baixo, conta feita na frente da pessoa, "tudo isso por". Só número verdadeiro: o total é o que foi dito, não é calculado.

`valor` número conta; `valor` texto aparece como está.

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

O carimbo bate no rodapé, abaixo do total; se o rodapé faz o recibo cair abaixo da escala mínima, ele vai menor para o vão vazio à esquerda do valor total (`carimbo.lugar`: rodape · total força). Nunca cobre número nem rótulo.

## Marca
Cor, fonte, raio, fio e brilho saem do `marca.json` (variáveis CSS do `montar.py`). Trocar a marca troca a peça inteira.

## Como montar
```bash
python3 <efeitos>/_base/montar.py recibo --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 1 --so recibo --folha`.

## Som sugerido (o Editor põe na montagem)
impressora térmica (zumbido curto) na saída do papel; tique em cada linha; carimbo seco no carimbo.

## Conferir na folha
o papel saindo da fenda, a 2ª linha contando, o total, o carimbo, o papel voltando.
