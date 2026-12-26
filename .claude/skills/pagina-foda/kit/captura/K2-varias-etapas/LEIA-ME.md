# K2 · várias etapas

**O que faz:** uma pergunta por tela, com barra de progresso, botões Voltar/Avançar, resposta de múltipla escolha ou campo de texto, e uma tela de resumo (com "Editar" em cada resposta) antes do envio.

**Quando usar:** quiz, diagnóstico, qualificação de lead.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `etapas` | `EtapaQuiz[]` | obrigatório | Perguntas, na ordem. |
| `etapas[].id` | `string` | | Chave da resposta. |
| `etapas[].pergunta` / `descricao` | `string` | | Texto da tela. |
| `etapas[].tipo` | `"opcoes" \| "texto" \| "email" \| "tel"` | `"opcoes"` | `"opcoes"` usa `opcoes`; os outros mostram um campo. |
| `etapas[].opcoes` | `(string \| { valor; rotulo })[]` | | Alternativas (uma resposta). |
| `etapas[].placeholder` / `obrigatoria` | | `obrigatoria: true` | |
| `onConcluir` | `(respostas: Record<string,string>) => void \| Promise<void>` | | Chamado ao enviar o resumo. |
| `tituloResumo`, `textoEnviar`, `tituloFinal`, `mensagemFinal`, `className` | `string` | | Textos das telas finais. |

## Cuidados
- 3 a 7 perguntas; mais que isso cansa.
- Cada pergunta é validada antes de avançar (escolha obrigatória, e-mail e telefone com formato).
- Ao trocar de tela, o foco vai para o título da pergunta (bom para leitor de tela e teclado). Enter avança.

## Decisões
- Escolha múltipla **não** avança sozinha ao tocar: o botão Avançar evita erro de toque.
- Barra de progresso conta perguntas respondidas (chega a 100% no envio concluído).
- Com "reduzir movimento": troca de tela sem deslize, barra sem transição.
