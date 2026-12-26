# C3 · faixa rolando

**O que faz.** Faixa larga na cor primária com a frase repetida correndo na horizontal e, no centro, o botão.

**Quando usar.** Chamada final de impacto ou separador entre blocos, com frase curta de urgência ou promessa.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `frase` | string | sim | frase que se repete (2 a 4 palavras) |
| `texto` | string | sim | texto do botão |
| `href` | string | sim | destino |

## Cuidados
- Frase curta; a repetição decorativa fica escondida do leitor de tela, que lê a frase uma vez.
- Pausa com o mouse em cima. No toque não pausa (o botão precisa continuar fácil de tocar).
- Reduzir movimento: a faixa fica parada.

## Decisões
- O botão é fixo no centro da faixa; o texto corre atrás dele.
