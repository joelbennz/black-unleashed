<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# pastas · Da bagunça às pastas

## O que faz
Arquivos soltos com nomes bagunçados caem rodando de cima, quicam e param tortos. Na palavra das pastas, a grade de pastas (2 colunas, cada uma com o seu ícone) entra uma por uma. Na palavra de organizar, cada arquivo é sugado para dentro de uma pasta, que incha ao receber. Por fim a busca aparece em cima e é digitada letra a letra; a pasta que a busca acha acende na cor de destaque. Na saída, a caixa inteira encolhe e some.

## Quando usar
Organização, "tudo no lugar", antes e depois de um sistema de arquivos.

## Entrada e saída padrão
Sobreposição com alfa, 1080 × 1920, 30 fps, muda. Primeiro e último quadro 100% transparentes (conferido na folha).
Cada momento entra até 2 quadros antes da palavra (`const T`, tempos relativos ao início da peça). Os tempos dos
movimentos ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json`.

Até 8 soltos e 8 pastas. `destino` diz em que pasta cada arquivo entra; `semente` muda o jeito da queda (o mesmo em todo render).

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
python3 <efeitos>/_base/montar.py pastas --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 2 --so pastas --folha`.

## Som sugerido (o Editor põe na montagem)
papéis caindo (vários toques secos) na entrada; whoosh de sucção em organizar; teclado na busca; tique quando a pasta acende.

## Conferir na folha
os arquivos caídos e tortos, as pastas entrando, os arquivos sendo sugados, a busca com a pasta acesa, a caixa saindo.
