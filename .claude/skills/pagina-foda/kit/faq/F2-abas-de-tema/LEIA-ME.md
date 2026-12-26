# F2 · abas de tema

**O que faz:** abas de assunto (Compra, Acesso, Garantia...) e, dentro de cada uma, uma sanfona com as perguntas daquele tema. Uma pergunta aberta por vez.

**Quando usar:** FAQ longo (mais de 8 perguntas) que se divide bem em temas.

## Props
| Prop | Tipo | Descrição |
|---|---|---|
| `temas` | `{ nome: string; itens: { pergunta: string; resposta: string }[] }[]` | Cada tema vira uma aba. |
| `titulo`, `subtitulo`, `className` | | Opcionais. |

## Cuidados
- Use de 3 a 5 temas, com nomes de uma palavra, para as abas caberem no celular (elas quebram de linha se precisar).
- Trocar de aba fecha a pergunta aberta.
- Teclado: setas esquerda/direita, Home e End mudam de aba.

## Decisões
- A aba inicial é sempre a primeira; todas as perguntas começam fechadas.
- Altura animada por CSS; com "reduzir movimento" sem transição.
- O painel é um só (troca o conteúdo), então `aria-controls` aponta para ele.
