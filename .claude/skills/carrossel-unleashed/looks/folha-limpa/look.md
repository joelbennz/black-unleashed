# K3 · `folha-limpa`

> papel claro, moldura fina com marcas nos cantos, título limpo com uma palavra em serifa itálica

BLACK UNLEASHED · carrossel-unleashed · esqueleto nosso. A cor vem sempre do `marca.json` do cliente: o look só decide **onde** vai cada cor.

## Como é
Papel claro, uma cor de destaque, títulos limpos e grossos (Figtree 800) com uma palavra em serifa itálica (Instrument Serif), moldura fina com marcas nos cantos. Foto, quando há, entra num quadro no alto.

## Para quem
Lista, passo a passo, método: o post que se salva.

## Jeito do texto
- Escreva como um manual: verbo no começo ("Anote", "Troque", "Corte").
- Lista de 3 a 5 itens, cada item com até ~10 palavras.
- `caixa` serve para o que se copia (prompt, frase, script); `caixa_rotulo` muda o "copie".
- `rotulo` muda o texto do rodapé (padrão "salva para depois").
- Regras de todos os looks: um slide, uma ideia; o primeiro promete; o último pede uma ação; nada de número, print ou depoimento inventado.

## Onde vai cada cor da marca
papel = `paper`; tinta = `paper_ink`; destaque, cantos, números = `destaque_no_claro` (nunca `destaque` sobre `paper`).

## Fontes (OFL, de `estudio-video/fontes/`)
Ver `look.css`: todas com licença ao lado do arquivo da fonte.

## 3 slides de amostra
Usados pelo `carrossel.py amostras <pasta-do-cliente>` para o cliente escolher o look com as fotos dele (`"foto": "@cliente"` = uma das fotos da pasta `fotos/` do cliente). Arquivo: `amostra.json`.

```json
[
 {
  "tipo": "capa",
  "titulo": "Como montar sua semana em 15 minutos",
  "destaque": "15 minutos",
  "apoio": "Um método simples, em 3 passos."
 },
 {
  "tipo": "lista",
  "titulo": "Os 3 passos",
  "destaque": "passos",
  "itens": [
   "Liste tudo o que precisa sair",
   "Escolha só 3 prioridades",
   "Bloqueie o horário de cada uma"
  ]
 },
 {
  "tipo": "cta",
  "titulo": "Salva e testa na segunda",
  "destaque": "segunda",
  "chamada": "Salva o post",
  "apoio": "Depois me conta como foi."
 }
]
```
