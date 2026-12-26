# K7 · `convite`

> papel marfim, moldura de filete duplo com ornamentos, caixa-alta clássica e uma linha cursiva

BLACK UNLEASHED · carrossel-unleashed · esqueleto nosso. A cor vem sempre do `marca.json` do cliente: o look só decide **onde** vai cada cor.

## Como é
Papel marfim com grão fino e moldura de filete duplo com pequenos ornamentos. Caixa-alta de alto contraste para o título (Playfair Display), uma linha em letra cursiva por cima (campo `rotulo`). Variações por slide (`variacao`): `marfim`, `escuro` (padrão na capa e no último), `renda` (cartão com borda recortada), `fichario` (página com furos e pauta).

## Para quem
Luxo discreto, eventos, consultoria de alto valor.

## Jeito do texto
- Tom elegante, frases completas e curtas; sem gíria.
- Título de até ~8 palavras; o destaque sai em itálico, sem caixa-alta.
- `rotulo` é a linha cursiva ("um convite", "para você", "reserve a data").
- Regras de todos os looks: um slide, uma ideia; o primeiro promete; o último pede uma ação; nada de número, print ou depoimento inventado.

## Onde vai cada cor da marca
marfim = `paper` com `paper_ink`; escuro = `bg` com `ink`; ornamentos, itálico e chamada = `destaque_no_claro` (no escuro, `destaque`).

## Fontes (OFL, de `estudio-video/fontes/`)
Ver `look.css`: todas com licença ao lado do arquivo da fonte.

## 3 slides de amostra
Usados pelo `carrossel.py amostras <pasta-do-cliente>` para o cliente escolher o look com as fotos dele (`"foto": "@cliente"` = uma das fotos da pasta `fotos/` do cliente). Arquivo: `amostra.json`.

```json
[
 {
  "tipo": "capa",
  "titulo": "Uma noite para pensar o seu próximo ano",
  "destaque": "próximo ano",
  "rotulo": "um convite"
 },
 {
  "tipo": "conteudo",
  "titulo": "Vagas limitadas",
  "destaque": "limitadas",
  "apoio": "Doze lugares, à mesa, com hora para começar e terminar.",
  "variacao": "renda"
 },
 {
  "tipo": "cta",
  "titulo": "Reserve o seu lugar",
  "destaque": "seu lugar",
  "chamada": "Responda este post",
  "rotulo": "para você"
 }
]
```
