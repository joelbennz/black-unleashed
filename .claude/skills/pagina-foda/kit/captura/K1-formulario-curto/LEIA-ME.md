# K1 · formulário curto

**O que faz:** formulário de 2 ou 3 campos com validação (erro embaixo de cada campo), estado "enviando" no botão e, depois de enviar, uma chuva de confete curta (feita em canvas próprio, sem biblioteca) e a mensagem de sucesso.

**Quando usar:** captura de lead simples (nome, e-mail, telefone).

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `campos` | `{ nome; rotulo; tipo?; placeholder?; obrigatorio?; autoComplete? }[]` | obrigatório | `tipo`: `"text" \| "email" \| "tel"`. `obrigatorio` padrão `true`. |
| `onSubmit` | `(valores: Record<string,string>) => void \| Promise<void>` | - | Recebe os valores por `nome`. Se rejeitar/lançar erro, aparece `mensagemErroEnvio` e o formulário continua. |
| `titulo` | `string` | - | Título dentro do cartão. |
| `textoBotao` / `textoEnviando` | `string` | `"Enviar"` / `"Enviando..."` | Rótulos do botão. |
| `tituloSucesso` / `mensagemSucesso` | `string` | `"Tudo certo!"` / `"Recebemos seus dados."` | Tela de sucesso. |
| `mensagemErroEnvio` | `string` | `"Não foi possível enviar. Tente de novo."` | |
| `className` | `string` | | |

## Cuidados
- Peça o mínimo; cada campo extra derruba a conversão.
- Validação: obrigatório, e-mail com formato válido, telefone com pelo menos 10 dígitos.
- O confete usa as cores do tema (`primary`, `accent`, `foreground`) e dura menos de 2 s.

## Decisões
- Sem biblioteca de confete: ~40 linhas de canvas, desenhado em tela cheia sem capturar cliques.
- Com "reduzir movimento": sem confete, só a mensagem de sucesso.
- Erro de envio não limpa o que a pessoa digitou.
