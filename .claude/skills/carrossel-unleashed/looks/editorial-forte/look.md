# K2 · `editorial-forte`

> minúsculas enormes e apertadas, uma palavra em serifa itálica ou circulada à mão

BLACK UNLEASHED · carrossel-unleashed · esqueleto nosso. A cor vem sempre do `marca.json` do cliente: o look só decide **onde** vai cada cor.

## Como é
Minúsculas enormes, pesadas e apertadas (Inter 900). Uma palavra vira serifa itálica na cor de destaque (slides ímpares) ou é circulada à mão (pares); force com `"destaque_modo": "serifa"` ou `"circulo"`. Fotos com tom quente; sem foto, blocos de cor chapada que alternam escuro, destaque e claro. Grão leve em todos.

## Para quem
Agência, estúdio criativo, marca premium.

## Jeito do texto
- Frases de efeito curtas, sem ponto de exclamação. Sai tudo em minúsculas.
- Título de 3 a 8 palavras; o destaque é UMA palavra (o círculo fica feio em duas linhas).
- Apoio seco, de uma linha, com no máximo um `**negrito**`.
- Regras de todos os looks: um slide, uma ideia; o primeiro promete; o último pede uma ação; nada de número, print ou depoimento inventado.

## Onde vai cada cor da marca
bloco escuro = `bg` com `ink`; bloco de destaque = `destaque` com `paper_ink` (nunca `ink` sobre `destaque`); bloco claro = `paper` com `paper_ink` e destaque em `destaque_no_claro`.

## Fontes (OFL, de `estudio-video/fontes/`)
Ver `look.css`: todas com licença ao lado do arquivo da fonte.

## 3 slides de amostra
Usados pelo `carrossel.py amostras <pasta-do-cliente>` para o cliente escolher o look com as fotos dele (`"foto": "@cliente"` = uma das fotos da pasta `fotos/` do cliente). Arquivo: `amostra.json`.

```json
[
 {
  "tipo": "capa",
  "titulo": "o seu cliente não lê, ele escaneia",
  "destaque": "escaneia",
  "foto": "@cliente"
 },
 {
  "tipo": "conteudo",
  "titulo": "clareza vende mais que criatividade",
  "destaque": "clareza",
  "apoio": "Diga o que é, para quem é e o que muda."
 },
 {
  "tipo": "cta",
  "titulo": "salva para usar na próxima peça",
  "destaque": "salva",
  "chamada": "segue o perfil"
 }
]
```
