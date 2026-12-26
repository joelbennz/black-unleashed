# K5 · `jornal-mural`

> papel quadriculado, títulos maciços alternando tinta e destaque, cartões escuros como prints

BLACK UNLEASHED · carrossel-unleashed · esqueleto nosso. A cor vem sempre do `marca.json` do cliente: o look só decide **onde** vai cada cor.

## Como é
Papel claro quadriculado com cabeçalho de jornal (fio duplo, @, etiqueta). Títulos maciços (Bricolage Grotesque 800) com as linhas alternando a tinta e a cor de destaque. Cartões escuros que parecem prints largados na página, presos com fita adesiva.

## Para quem
Opinião forte, notícia, mito × verdade.

## Jeito do texto
- Tom de manchete: afirmação forte, sem rodeio.
- `rotulo` vira a etiqueta do alto ("opinião", "mito", "verdade", "notícia").
- O apoio aparece dentro de um cartão-print: escreva como um post (até ~30 palavras).
- Na frase, o título vira o próprio post, com o nome e o @ do cliente.
- Regras de todos os looks: um slide, uma ideia; o primeiro promete; o último pede uma ação; nada de número, print ou depoimento inventado.

## Onde vai cada cor da marca
papel e quadriculado = `paper` + `paper_ink`; linhas alternadas = `paper_ink` e `destaque_no_claro`; cartões = `bg`; fita = `destaque` translúcido.

## Fontes (OFL, de `estudio-video/fontes/`)
Ver `look.css`: todas com licença ao lado do arquivo da fonte.

## 3 slides de amostra
Usados pelo `carrossel.py amostras <pasta-do-cliente>` para o cliente escolher o look com as fotos dele (`"foto": "@cliente"` = uma das fotos da pasta `fotos/` do cliente). Arquivo: `amostra.json`.

```json
[
 {
  "tipo": "capa",
  "titulo": "Postar todo dia não faz você crescer",
  "destaque": "não",
  "rotulo": "mito",
  "apoio": "O que faz crescer é postar o que as pessoas salvam."
 },
 {
  "tipo": "frase",
  "titulo": "Constância sem método é só cansaço.",
  "destaque": "cansaço"
 },
 {
  "tipo": "cta",
  "titulo": "Concorda ou discorda?",
  "destaque": "discorda",
  "chamada": "Comenta aqui",
  "apoio": "Eu respondo todo mundo."
 }
]
```
