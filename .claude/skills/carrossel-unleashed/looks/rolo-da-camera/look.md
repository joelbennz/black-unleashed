# K8 · `rolo-da-camera`

> fotos de celular de ponta a ponta, título pastel apertado, bilhete à mão e peças de tela

BLACK UNLEASHED · carrossel-unleashed · esqueleto nosso. A cor vem sempre do `marca.json` do cliente: o look só decide **onde** vai cada cor.

## Como é
Fotos de celular do cliente, de ponta a ponta, título grande e apertado em tom pastel (tirado da cor de destaque da marca), um bilhete escrito à mão ao lado (o apoio, num post-it), pequenas peças de tela de celular por cima: notificação na capa, balões na lista e na chamada, seleção de texto na frase. Sem foto: azulejo em grade.

## Para quem
Criadora jovem, lifestyle, moda, beleza.

## Jeito do texto
- Tom de conversa, minúsculas, como mensagem para amiga.
- Título de até ~8 palavras. Apoio cabe num post-it: até ~18 palavras.
- Lista vira balões de conversa: itens curtos (até ~8 palavras).
- Regras de todos os looks: um slide, uma ideia; o primeiro promete; o último pede uma ação; nada de número, print ou depoimento inventado.

## Onde vai cada cor da marca
título = pastel da `destaque`; palavra de destaque = pastel do `numero`; sem foto: azulejo do `paper` com título `paper_ink` e destaque `destaque_no_claro`; balão "eu" = `destaque`.

## Fontes (OFL, de `estudio-video/fontes/`)
Ver `look.css`: todas com licença ao lado do arquivo da fonte.

## 3 slides de amostra
Usados pelo `carrossel.py amostras <pasta-do-cliente>` para o cliente escolher o look com as fotos dele (`"foto": "@cliente"` = uma das fotos da pasta `fotos/` do cliente). Arquivo: `amostra.json`.

```json
[
 {
  "tipo": "capa",
  "titulo": "o que eu levo na bolsa todo dia",
  "destaque": "bolsa",
  "apoio": "spoiler: é menos do que parece",
  "foto": "@cliente"
 },
 {
  "tipo": "lista",
  "titulo": "os 3 que nunca faltam",
  "destaque": "nunca",
  "itens": [
   "protetor com cor",
   "um batom que vira blush",
   "óculos escuros"
  ]
 },
 {
  "tipo": "cta",
  "titulo": "qual você não vive sem?",
  "destaque": "você",
  "chamada": "me conta aqui",
  "apoio": "respondo todos",
  "foto": "@cliente"
 }
]
```
