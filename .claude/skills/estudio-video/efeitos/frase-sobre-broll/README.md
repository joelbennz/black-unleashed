<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# frase-sobre-broll · Frase sobre b-roll

## O que faz
O b-roll real abre sobre o bruto num círculo que cresce do meio do quadro (íris) até cobrir a tela. O kicker entra no alto e a frase grande entra letra a letra, cada letra saindo do desfoque para o foco. A palavra-chave fica na cor de destaque da marca. Na saída, o texto some e a íris fecha de volta: o bruto reaparece.

## Quando usar
Cenário e futuro: "daqui a um mês", "imagina a sua loja…", virada de capítulo. Uma frase só, curta (até umas 6 palavras).

## Entrada e saída padrão
Cena cheia sobre o bruto, com alfa, 1080 × 1920, 30 fps, muda. Primeiro e último quadro 100% transparentes (a íris está fechada): a peça cai em qualquer ponto do bruto.
Cada momento entra até 2 quadros antes da palavra (`const T`). Os tempos dos movimentos ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo`.

## Lugar na tela
Kicker em y 330 e frase a partir de y 520, dentro de x 140 a 940. A frase encolhe sozinha para caber em 800 px e nunca desce além de y 1410 (a legenda mora em 1430 a 1580). Esconda a legenda do Editor enquanto a frase está na tela (ela já escreve a fala).

## Marca
Texto em `ink`, chave em `destaque`, kicker em `ink` sobre `bg` translúcido; véu de leitura em `bg`. Fontes `titulo` e `rotulo`. Nada de `ink` sobre `destaque`.

## Como montar
```bash
python3 <efeitos>/_base/montar.py frase-sobre-broll --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
`midia.fundo` = imagem do b-roll; `midia.fundo_video` = b-roll em vídeo (com ffmpeg o montador corta o trecho; `copia: true` usa como veio). Sem b-roll real a peça não monta.

## Som sugerido (o Editor põe na montagem)
whoosh grave na abertura da íris; cama de ambiente do b-roll baixa; whoosh curto invertido no fechamento.

## Conferir na folha
a íris no meio da abertura, a frase no meio das letras (desfoque), a frase inteira com a chave em destaque, a íris fechando.
