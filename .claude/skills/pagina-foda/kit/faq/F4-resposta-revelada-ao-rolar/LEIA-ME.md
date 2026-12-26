# F4 · resposta revelada ao rolar

**O que faz:** lista longa de perguntas, todas já abertas. A resposta de cada uma começa esmaecida e levemente desfocada e fica nítida conforme a pergunta sobe na tela.

**Quando usar:** FAQ de leitura contínua (6 a 12 perguntas), onde esconder as respostas atrapalharia.

## Props
| Prop | Tipo | Descrição |
|---|---|---|
| `itens` | `{ pergunta: string; resposta: string }[]` | As perguntas. |
| `titulo`, `subtitulo`, `className` | | Opcionais. |

## Cuidados
- Precisa de espaço para rolar depois da seção, senão as últimas respostas nunca ficam 100% nítidas. O efeito termina com o início da pergunta a 55% da altura da tela, então o fim da página deve ter folga.
- Não esconde nada de leitor de tela: o texto sempre existe no HTML.

## Decisões
- O efeito é guiado pela rolagem (vai e volta com ela), não dispara uma vez só.
- Com "reduzir movimento" todas as respostas aparecem nítidas, sem animação.
- Último item: se a página termina logo depois, reduza a folga mudando o `offset` no código.
