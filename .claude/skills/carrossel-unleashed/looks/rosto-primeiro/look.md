# K1 · `rosto-primeiro`

> foto do cliente de ponta a ponta, título enorme em caixa-alta acima da cabeça

BLACK UNLEASHED · carrossel-unleashed · esqueleto nosso. A cor vem sempre do `marca.json` do cliente: o look só decide **onde** vai cada cor.

## Como é
A foto do próprio cliente ocupa o slide inteiro, escurecida no alto e embaixo. Título enorme, em caixa-alta, largo e pesado (Montserrat 900), acima da cabeça; o @ pequeno em mono no rodapé. Slide sem foto: parede escura de estúdio com luz suave no meio e grão leve.

## Para quem
Criador que aparece: IA, negócios, finanças, fitness.

## Jeito do texto
- Título curto e afirmativo: 3 a 9 palavras. Ele sai em caixa-alta sozinho; escreva normal.
- Uma ideia por slide. A palavra de `destaque` vai na cor de destaque da marca.
- Apoio de 1 frase (até ~22 palavras), embaixo, por cima do escurecido.
- Fotos: o cliente olhando para a câmera, com espaço acima da cabeça. Se a cabeça está alta, use `"desce": 15` a `30` (o `do_video.py` sugere o número).
- Regras de todos os looks: um slide, uma ideia; o primeiro promete; o último pede uma ação; nada de número, print ou depoimento inventado.

## Onde vai cada cor da marca
fundo e escurecido = `bg`; título = `ink`; palavra de destaque e número da lista = `destaque`; número grande = `numero`; apoio = `ink2`; caixa com fio = `panel` + `destaque`.

## Fontes (OFL, de `estudio-video/fontes/`)
Ver `look.css`: todas com licença ao lado do arquivo da fonte.

## 3 slides de amostra
Usados pelo `carrossel.py amostras <pasta-do-cliente>` para o cliente escolher o look com as fotos dele (`"foto": "@cliente"` = uma das fotos da pasta `fotos/` do cliente). Arquivo: `amostra.json`.

```json
[
 {
  "tipo": "capa",
  "titulo": "O erro que trava o seu resultado",
  "destaque": "trava",
  "apoio": "Quase todo mundo comete no começo.",
  "foto": "@cliente"
 },
 {
  "tipo": "conteudo",
  "titulo": "Você faz muito e mede pouco",
  "destaque": "mede pouco",
  "apoio": "Sem número anotado não dá para saber o que funcionou.",
  "foto": "@cliente"
 },
 {
  "tipo": "cta",
  "titulo": "Quer o modelo que eu uso?",
  "destaque": "modelo",
  "chamada": "Comenta EU QUERO",
  "apoio": "E salva para não perder.",
  "foto": "@cliente"
 }
]
```
