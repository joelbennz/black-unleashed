# K4 · `sol-nascente`

> fundo escuro, sol enorme subindo da borda, a resposta dentro do sol

BLACK UNLEASHED · carrossel-unleashed · esqueleto nosso. A cor vem sempre do `marca.json` do cliente: o look só decide **onde** vai cada cor.

## Como é
Fundo escuro com um sol enorme subindo da borda de baixo (degradê de destaque da marca). Título condensado e alto (Anton); uma linha em serifa itálica embaixo; a resposta (o prompt, a frase, o número, a chamada) dentro do sol, em tinta escura. Cara de pôster de filme.

## Para quem
Dicas, prompts, dinheiro e resultado.

## Jeito do texto
- O título faz a pergunta ou a promessa; o sol entrega a resposta.
- Use `caixa` para o prompt ou a frase pronta (até ~30 palavras); `numero` para o dado; `chamada` no último slide.
- A linha em serifa (apoio) é curta: até ~14 palavras.
- Sem `caixa`, o apoio do slide de conteúdo vai para dentro do sol.
- Regras de todos os looks: um slide, uma ideia; o primeiro promete; o último pede uma ação; nada de número, print ou depoimento inventado.

## Onde vai cada cor da marca
céu = `bg` e `bg2`; sol = `degrade_destaque` (ou `destaque`); título = `ink`, destaque do título = `destaque`; texto dentro do sol = `paper_ink`.

## Fontes (OFL, de `estudio-video/fontes/`)
Ver `look.css`: todas com licença ao lado do arquivo da fonte.

## 3 slides de amostra
Usados pelo `carrossel.py amostras <pasta-do-cliente>` para o cliente escolher o look com as fotos dele (`"foto": "@cliente"` = uma das fotos da pasta `fotos/` do cliente). Arquivo: `amostra.json`.

```json
[
 {
  "tipo": "capa",
  "titulo": "O prompt que escreve seu anúncio",
  "destaque": "anúncio",
  "apoio": "Copia e cola."
 },
 {
  "tipo": "conteudo",
  "titulo": "Cola isto no seu chat",
  "destaque": "chat",
  "caixa": "Escreva 5 ganchos para [produto], para [público], em até 12 palavras cada.",
  "apoio": "Troque o que está entre colchetes."
 },
 {
  "tipo": "cta",
  "titulo": "Quer a lista com 30 prompts?",
  "destaque": "30 prompts",
  "chamada": "Comenta PROMPT",
  "apoio": "Eu te mando no direct."
 }
]
```
