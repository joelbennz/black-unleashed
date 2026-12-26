<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# instalar · Instalação em 1 clique

## O que faz
Uma janela pequena nasce do ponto exato onde o cursor vai clicar (cresce a partir do botão). O cursor entra de baixo à direita, anda até o botão e clica na palavra do clique: o botão afunda e uma onda sai do ponto. A barra enche do clique até a palavra de pronto, quando o "✓ instalado" aparece e a barra brilha uma vez. Na saída, a janela volta a encolher para o ponto do botão, com o cursor junto.

## Quando usar
Instalação, "1 clique", setup que parece difícil e é fácil.

## Entrada e saída padrão
Sobreposição com alfa, 1080 × 1920, 30 fps, muda. Primeiro e último quadro 100% transparentes (conferido na folha).
Cada momento entra até 2 quadros antes da palavra (`const T`, tempos relativos ao início da peça). Os tempos dos
movimentos ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json`.

Nome de programa real nunca entra na barra de título: use "Seu computador", "Seu painel".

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
python3 <efeitos>/_base/montar.py instalar --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 2 --so instalar --folha`.

## Som sugerido (o Editor põe na montagem)
pop na janela nascendo; clique de mouse no clique; zumbido curto subindo enquanto a barra enche; "ding" no pronto.

## Conferir na folha
a janela nascendo do botão, o cursor chegando, o clique com a onda, a barra cheia com o ✓, a janela encolhendo.
