# Q2 · antes e depois arrastando (largura total)

**O que faz:** duas imagens sobrepostas ocupando toda a largura da tela, com uma barra que se arrasta (mouse, toque ou setas do teclado) para revelar o antes e o depois. Na primeira vez que aparece, a barra faz um pequeno aceno sozinha para mostrar que dá para mexer.

**Quando usar:** transformação visível (página, ambiente, corpo, design). Para um quadro menor dentro de uma coluna, use o B6.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `antes`, `depois` | `string` | obrigatório | Endereços das imagens (mesma proporção). |
| `altAntes`, `altDepois` | `string` | obrigatório | Descrição das imagens. |
| `rotuloAntes`, `rotuloDepois` | `string` | `Antes` / `Depois` | Rótulos nos cantos. |
| `posicao` | `number` | `50` | Posição inicial da barra (0 a 100). |
| `proporcao` | `string` | `16/9` | Proporção do quadro. |
| `alturaMaxima` | `string` | `80vh` | Limite de altura em telas largas. |
| `dica` | `string` | | Legenda de uso; vazio esconde. |

## Cuidados
- As duas imagens precisam ter o mesmo enquadramento, senão a comparação não alinha.
- A imagem é cortada para preencher (`object-cover`); evite texto importante nas bordas.
- Em celular a página ainda rola na vertical sobre a imagem; só o arraste horizontal move a barra.

## Decisões
- Arquivo próprio e autônomo (não importa o B6), com a mesma ideia estendida: sem borda nem cantos arredondados (largura total), altura limitada a 80% da tela, aceno de apresentação e brilho na barra.
- O aceno roda uma vez, só se a pessoa ainda não tocou na barra, e não existe com "reduzir movimento" (a barra fica parada na posição inicial).
- Barra com `role="slider"` e teclado (setas, Home, End; Shift anda mais).
