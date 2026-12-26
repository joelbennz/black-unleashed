# B6 · antes e depois

**O que faz:** duas imagens sobrepostas e uma barra que se arrasta (mouse ou toque) revelando "antes" de um lado e "depois" do outro, com rótulos nos cantos.

**Quando usar:** mostrar transformação (página, foto, resultado) com prova visual.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `antes` / `depois` | `string` | obrigatório | URLs das imagens (mesma proporção). |
| `altAntes` / `altDepois` | `string` | obrigatório | Descrição das imagens. |
| `rotuloAntes` / `rotuloDepois` | `string` | `"Antes"` / `"Depois"` | Rótulos dos cantos. |
| `posicao` | `number` | `50` | Onde a barra começa (0 a 100). |
| `proporcao` | `string` | `"16/10"` | Proporção do quadro (CSS `aspect-ratio`). |
| `className` | `string` | | Classes extras. |

## Cuidados
- As duas imagens devem ter o mesmo enquadramento, senão a comparação perde sentido.
- A rolagem vertical continua funcionando ao tocar no quadro; só o arrasto horizontal move a barra.
- Teclado: setas movem 3%, Shift+setas 10%, Home/End vão às pontas.

## Decisões
- Sem movimento automático, por isso não precisa de tratamento especial de "reduzir movimento".
- Barra implementada como `role="slider"` no quadro todo (clicar em qualquer ponto move a barra).
- Para largura total (padrão Q2 da onda 2), basta colocar o componente num contêiner sem `max-w`.
