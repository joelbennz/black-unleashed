<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# emo · Frase calma sobre b-roll quente

## O que faz
O b-roll real entra num fade lento (1 s) e se aproxima devagar do começo ao fim (Ken Burns, até 1,08). Um véu bem leve na cor `numero` da marca esquenta a imagem. Cada linha aparece na sua palavra num fade longo, subindo poucos px. Uma linha pode ser a "de peso" (`grande`), na fonte de título. Tudo sai num fade lento.

## Quando usar
O momento de emoção: o que a pessoa ganha de verdade (tempo, família, calma). É a peça calma da biblioteca: nada bate, nada pula. Não use para número nem prova.

## Entrada e saída padrão
Cena cheia sobre o bruto, com alfa, 1080 × 1920, 30 fps, muda. Primeiro e último quadro 100% transparentes (fade de entrada e de saída).
Cada momento entra até 2 quadros antes da palavra (`const T`). Os tempos ficam no objeto `RITMO`; a cena ajusta com `ritmo`.

## Lugar na tela
Bloco de texto a partir de y 300, dentro de x 140 a 940; encolhe inteiro se passar de y 1410 (a legenda mora em 1430 a 1580). Esconda a legenda do Editor enquanto as linhas estão na tela.

## Marca
Texto em `ink` (fonte `apoio`; a linha `grande` na `titulo`), véu de leitura em `bg`, tom quente na cor `numero` (`tom: "neutro"` tira o tom).

## Como montar
```bash
python3 <efeitos>/_base/montar.py emo --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
`midia.fundo` = imagem do b-roll; `midia.fundo_video` = b-roll em vídeo. Sem b-roll real a peça não monta.

## Som sugerido (o Editor põe na montagem)
piano ou cama suave subindo no fade de entrada; nenhum efeito por linha; a cama desce no fade de saída.

## Conferir na folha
o b-roll no meio do fade, a 1ª linha entrando, a linha de peso, tudo montado, o fade de saída.
