# F1 · sanfona simples

**O que faz:** lista de perguntas; clicar abre a resposta e fecha a anterior (uma aberta por vez). O ícone +/− gira e a altura anima suavemente.

**Quando usar:** FAQ curto ou médio (4 a 10 perguntas), sem separação por tema.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `itens` | `{ pergunta: string; resposta: string }[]` | obrigatório | As perguntas. |
| `aberta` | `number` | `-1` | Índice aberto no início (`-1` = todas fechadas). |
| `titulo`, `subtitulo`, `className` | | | Opcionais. |

## Cuidados
- Respostas em texto simples (uma frase ou parágrafo curto). Para listas ou links dentro da resposta, troque o `<p>` por conteúdo próprio.
- Clicar na pergunta aberta fecha tudo.

## Decisões
- Altura animada por CSS (`grid-template-rows` de 0fr para 1fr), sem medir altura em JS.
- Resposta fechada fica `inert`: não recebe foco nem é lida por leitor de tela.
- Com "reduzir movimento" abre e fecha sem transição.
