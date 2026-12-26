# K3 · formulário que abre do botão

**O que faz:** um botão que, ao clicar, se expande numa pequena janela ancorada nele, com o formulário. A janela fecha ao enviar, ao tocar fora, no X ou com Esc. Depois de enviar, o botão dá lugar a uma mensagem de confirmação.

**Quando usar:** captura rápida no meio da página, sem mandar a pessoa para outra tela.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `textoBotao` | `string` | obrigatório | Texto do botão. |
| `titulo` | `string` | obrigatório | Título da janela. |
| `campos` | `{ nome; rotulo; tipo?; placeholder?; autoComplete? }[]` | obrigatório | 1 a 3 campos, todos obrigatórios. `tipo`: `"text" \| "email" \| "tel"`. |
| `textoEnviar` | `string` | `"Enviar"` | Botão da janela. |
| `onSubmit` | `(valores) => void \| Promise<void>` | | Recebe os valores por `nome`. Erro mantém a janela aberta. |
| `mensagemEnviado` | `string` | | Texto que substitui o botão depois do envio. Sem ele, o botão volta. |
| `alinhar` | `"inicio" \| "centro" \| "fim"` | `"centro"` | Lado do botão em que a janela se prende. |
| `direcao` | `"baixo" \| "cima"` | `"baixo"` | Para onde a janela cresce. |
| `className` | `string` | | |

## Cuidados
- Use `direcao="cima"` se o botão estiver perto do fim da página; `alinhar="fim"` se estiver na ponta direita (no celular a janela tem no máximo a largura da tela menos 2rem).
- A validação é a nativa do navegador (`required`, tipo email/tel).

## Decisões
- A janela cobre o botão (que fica invisível) e cresce a partir dele, para parecer que o botão virou o formulário.
- Foco vai ao primeiro campo ao abrir e volta ao botão ao fechar. Não prende o foco (é um popover, não uma tela bloqueante).
- Com "reduzir movimento": abre e fecha sem escala.
