# K4 · tela cheia

**O que faz:** seção de tela inteira em duas colunas. À esquerda, imagem de fundo com título, texto e argumentos com ✓. À direita, o formulário. No celular, o formulário vem primeiro e o argumento fica embaixo.

**Quando usar:** página dedicada de captura (lead magnet, aula, diagnóstico).

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `imagem` / `alt` | `string` | obrigatório / `""` | Imagem da coluna do argumento. |
| `titulo` / `texto` | `string` | obrigatório / - | Argumento principal. |
| `argumentos` | `string[]` | - | Itens curtos com ✓. |
| `tituloFormulario` | `string` | - | Título do formulário. |
| `campos` | `{ nome; rotulo; tipo?; placeholder?; autoComplete? }[]` | obrigatório | `tipo`: `"text" \| "email" \| "tel"`. Todos obrigatórios. |
| `textoBotao` | `string` | `"Enviar"` | |
| `onSubmit` | `(valores) => void \| Promise<void>` | | Recebe os valores por `nome`. |
| `mensagemSucesso` | `string` | `"Recebemos seus dados."` | Substitui o formulário depois do envio. |
| `className` | `string` | | |

## Cuidados
- Escolha imagem com área calma na parte de baixo: o texto fica sobre um degradê do fundo.
- A seção usa `min-h-screen`; coloque-a no topo da página ou sozinha.

## Decisões
- A ordem no celular é feita só com CSS (`order`), então a ordem do leitor de tela segue o visual.
- Sem movimento, portanto nada a tratar em "reduzir movimento" além do spinner, que para.
