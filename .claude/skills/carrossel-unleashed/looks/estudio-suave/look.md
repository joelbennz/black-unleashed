# K6 · `estudio-suave`

> foto de ponta a ponta em luz suave, serifa alta e fina, brilhinhos e pílulas claras

BLACK UNLEASHED · carrossel-unleashed · esqueleto nosso. A cor vem sempre do `marca.json` do cliente: o look só decide **onde** vai cada cor.

## Como é
Fotos do cliente de ponta a ponta, em luz suave, sem escurecer (um véu claro só onde o texto mora). Títulos em serifa alta e fina (Instrument Serif) com uma palavra em itálico; brilhinhos de quatro pontas nos cantos; pílulas claras para o @, o "arrasta" e a chamada.

## Para quem
Pilates, yoga, bem-estar, beleza, estética.

## Jeito do texto
- Tom acolhedor e calmo; frases que convidam, não que mandam.
- Título de até ~10 palavras; o destaque em itálico é a palavra do sentimento.
- `"texto_no_alto": true` põe o texto no alto quando o rosto está embaixo na foto.
- Regras de todos os looks: um slide, uma ideia; o primeiro promete; o último pede uma ação; nada de número, print ou depoimento inventado.

## Onde vai cada cor da marca
véu e fundo = `paper` (com um toque de `destaque`); texto = `paper_ink`; itálico e brilhos = `destaque_no_claro`; pílulas = `paper` translúcido.

## Fontes (OFL, de `estudio-video/fontes/`)
Ver `look.css`: todas com licença ao lado do arquivo da fonte.

## 3 slides de amostra
Usados pelo `carrossel.py amostras <pasta-do-cliente>` para o cliente escolher o look com as fotos dele (`"foto": "@cliente"` = uma das fotos da pasta `fotos/` do cliente). Arquivo: `amostra.json`.

```json
[
 {
  "tipo": "capa",
  "titulo": "Cinco minutos que mudam o seu dia",
  "destaque": "mudam",
  "apoio": "Uma pausa simples, sem sair de casa.",
  "foto": "@cliente"
 },
 {
  "tipo": "conteudo",
  "titulo": "Respire antes de começar",
  "destaque": "Respire",
  "apoio": "Três respirações longas já mudam a postura.",
  "foto": "@cliente"
 },
 {
  "tipo": "cta",
  "titulo": "Vamos juntas na próxima aula?",
  "destaque": "juntas",
  "chamada": "Agende pelo link da bio",
  "foto": "@cliente"
 }
]
```
