<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# ilha-de-edicao · Mesa de edição

## O que faz
A mesa liga como um monitor: uma linha de luz abre na horizontal e a mesa abre na vertical a partir dela. O player mostra os quadros um atrás do outro com o tempo no canto andando junto; a tira de miniaturas embaixo tem uma agulha que corre; à direita, a onda do som pulsa e a transcrição aparece linha a linha na palavra; caixas com rótulo marcam o que está na imagem. Sai desligando: fecha numa linha e a linha some.

## Quando usar
Mostrar que o vídeo foi lido, cortado e desmontado (bastidor de edição, análise de anúncio).

`quadros` = imagens (ou quadros tirados do bruto pelo montador, com ffmpeg). Caixas em fração do player.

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

Sem lugar, a mesa encurta (até 520 de altura de referência) e o player acompanha, sempre 9:16. Na saída, conteúdo e mesa saem juntos, num gesto só: a mesa fecha até a linha de luz e a linha fecha na horizontal.

## Marca
Cor, fonte, raio, fio e brilho saem do `marca.json` (variáveis CSS do `montar.py`). Trocar a marca troca a peça inteira.

## Como montar
```bash
python3 <efeitos>/_base/montar.py ilha-de-edicao --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 1 --so ilha-de-edicao --folha`.

## Som sugerido (o Editor põe na montagem)
liga de monitor (zap curto) na entrada; tique de relógio nos quadros; pop em cada caixa; desliga (zap ao contrário) na saída.

## Conferir na folha
a linha de luz, a mesa ligada com a 1ª linha, as caixas, tudo montado, a mesa fechando.
