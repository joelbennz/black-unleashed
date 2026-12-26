# F3 · estilo chat

**O que faz:** cada pergunta é um balão do cliente (à direita, cor principal). Ao clicar, aparecem três pontinhos e, em seguida, a resposta chega como balão do lado oposto (à esquerda). Clicar de novo esconde a resposta.

**Quando usar:** FAQ com tom leve e conversacional; público acostumado a WhatsApp.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `itens` | `{ pergunta: string; resposta: string }[]` | obrigatório | As perguntas. |
| `atendente` | `string` | - | Nome pequeno acima de cada resposta. |
| `tempoDigitando` | `number` | `900` | Duração dos pontinhos (ms). `0` = resposta imediata. |
| `titulo`, `subtitulo`, `className` | | | Opcionais. |

## Cuidados
- Perguntas curtas (cabem em 2 linhas no celular).
- Respostas em texto simples.

## Decisões
- Várias respostas podem ficar abertas ao mesmo tempo (é um chat, não uma sanfona).
- Os pontinhos têm texto "Digitando" para leitor de tela; a resposta é anunciada por `aria-live`.
- Com "reduzir movimento": sem pontinhos, a resposta aparece na hora, sem animação.
