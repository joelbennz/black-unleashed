<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# pagina-celular · A página rolando no celular

## O que faz
Um celular sobe de dentro do seu lugar (recortado: nunca cruza a legenda) com a tela apagada, e a tela acende. A página real desce e para em cada dobra na sua palavra: imagem longa que rola por CSS (0 = topo, 1 = fim) ou a gravação real da página. Em cada parada, um pulso de luz de destaque na borda e, se houver, uma etiqueta na parte de baixo da tela. Na saída, a tela apaga e o celular desce.

## Quando usar
Mostrar a página no ar, dobra a dobra, enquanto a pessoa fala dela. Só com a página real; sem imagem ou vídeo, a peça não monta.

`lado`: esq · dir · abaixo · topo · auto.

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

Sem lugar, o celular encurta até 16:9 (nunca menos) para caber na escala mínima.

## Marca
Cor, fonte, raio, fio e brilho saem do `marca.json` (variáveis CSS do `montar.py`). Trocar a marca troca a peça inteira.

## Como montar
```bash
python3 <efeitos>/_base/montar.py pagina-celular --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 1 --so pagina-celular --folha`.

## Som sugerido (o Editor põe na montagem)
whoosh curto na subida; rolagem (scroll) suave entre as dobras; tique em cada parada.

## Conferir na folha
o celular subindo apagado, a 1ª dobra, uma dobra do meio com a etiqueta, a última dobra, a saída.
