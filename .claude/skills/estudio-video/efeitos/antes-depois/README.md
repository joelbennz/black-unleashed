<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# antes-depois · Cartão que vira

## O que faz
O cartão do "antes" é revelado por uma cortina de luz de destaque que corre da esquerda para a direita; os números entram um a um, em tons apagados. Na palavra da virada, o cartão gira no eixo vertical (com um leve recuo no meio do giro) e mostra o "depois", com borda e título de destaque e números na cor `numero`. Mídia opcional em cima dos números (o antes em cinza). Sai fechando a cortina.

## Quando usar
Comparação de um número só: tempo, custo, volume, antes e hoje.

Sem `midia.antes`/`midia.depois`, só o painel.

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
python3 <efeitos>/_base/montar.py antes-depois --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 1 --so antes-depois --folha`.

## Som sugerido (o Editor põe na montagem)
whoosh de cortina na entrada e na saída; virar de carta (flip) na virada; pop leve em cada número do depois.

## Conferir na folha
a cortina no meio, o antes montado, o cartão no meio do giro, o depois montado, a cortina fechando.
