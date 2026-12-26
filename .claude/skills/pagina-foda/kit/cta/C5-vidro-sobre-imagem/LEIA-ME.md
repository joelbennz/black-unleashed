# C5 · vidro sobre imagem

**O que faz.** Imagem de fundo e, por cima, um cartão de vidro fosco (fundo desfocado) com título, uma linha de texto e o botão.

**Quando usar.** Chamada final com clima de marca; funciona com foto de ambiente, produto ou paisagem.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `imagem` | string | sim | imagem de fundo |
| `titulo` | string | sim | título do cartão |
| `texto` | string | sim | uma linha de apoio |
| `cta` | `{texto, href}` | sim | botão |
| `alt` | string | não | descrição da imagem (vazio = decorativa) |

## Cuidados
- Imagem muito clara reduz a leitura: o vidro escurece um pouco, mas prefira fotos médias ou escuras.
- Sem animação, então nada muda em reduzir movimento.

## Decisões
- O desfoque usa `backdrop-filter`; onde não houver suporte, sobra o fundo semitransparente, que ainda lê bem.
