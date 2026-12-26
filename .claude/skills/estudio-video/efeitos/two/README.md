<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# two · Frase em dois tamanhos

## O que faz
Uma linha pequena entra subindo; na palavra gatilho, a palavra grande bate na tela vindo maior (1,35 para 1), na fonte de título da marca, em `ink` ou no degradê de destaque. Uma lista em `grande` empilha linhas, cada uma logo depois da outra. Encolhe sozinha para caber em 800 px. Sai num fade curto em `ate`.

## Quando usar
Virada de raciocínio, número ou nome que precisa ficar na cabeça ("o que muda tudo é UM PASSO"). Uma por cena; não use para frase longa.

`posicao`: topo · abaixo-do-queixo · centro. `centro` só vale se não tocar olhos e boca (senão vai para o maior lugar livre).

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
python3 <efeitos>/_base/montar.py two --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 1 --so two --folha`.

## Som sugerido (o Editor põe na montagem)
whoosh curto na linha pequena; impacto seco (boom baixo) na palavra grande.

## Conferir na folha
a linha pequena entrando, a grande no quadro da batida, as duas montadas, a saída. Texto igual à fala, acento conferido.
