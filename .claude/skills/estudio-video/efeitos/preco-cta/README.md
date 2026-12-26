<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# preco-cta · Preço parcelado e botão

## O que faz
O rótulo entra abrindo o espaçamento. O preço parcelado aparece com cada dígito rolando de 0 até o seu número (como um contador de bomba de gasolina), da esquerda para a direita, no degradê de destaque; vírgula parada. O à vista entra pequeno embaixo. A seta desce e quica (idas contadas até a saída) e o botão nasce de um ponto e se abre na largura, com o texto em `paper_ink` sobre `destaque` (nunca `ink` sobre destaque). Sai descendo.

## Quando usar
O bloco de preço da VSL ou do anúncio. Em destaque, só o parcelado. O `a_vista` fica vazio por padrão e só entra se a cena pedir.

Versão de preço: troque só `parcelas`, `valor` e `a_vista` (uma montagem por variante).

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
python3 <efeitos>/_base/montar.py preco-cta --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 1 --so preco-cta --folha`.

## Som sugerido (o Editor põe na montagem)
tique-tique rápido na rolagem dos dígitos com caixa registradora no fim; pop no botão.

## Conferir na folha
o rótulo, os dígitos no meio da rolagem, o preço assentado com o à vista, o botão aberto com a seta, a saída. Conferir o valor dígito a dígito.
