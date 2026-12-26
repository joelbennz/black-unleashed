# P1 · oferta única

**O que faz.** Um cartão de preço central, com uma luz que circula pela borda. Mostra selo, nome, preço de e por, parcelas, lista de itens, botão e garantia.

**Quando usar.** Quando você vende uma coisa só, com um preço só. É o formato mais direto.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `selo` | string | não | selo pequeno no topo (ex.: oferta de lançamento) |
| `nome` | string | sim | nome da oferta |
| `de` | string | não | preço cheio, aparece riscado (texto já formatado) |
| `por` | string | sim | preço da oferta (texto já formatado) |
| `parcelas` | string | não | linha de parcelamento |
| `itens` | lista de strings | sim | o que está incluso |
| `cta` | `{ texto, href }` | sim | botão |
| `garantia` | string | não | texto pequeno abaixo do botão |
| `className` | string | não | ajustes de espaço |

## Cuidados
- Reduzir movimento: a luz da borda fica parada.
- Foco por teclado desenha contorno no botão.
- Os preços entram como texto: formate antes (ex.: "R$ 297").
- 360 px: o cartão tem largura máxima de 28rem e cabe inteiro, com o preço em corpo grande.

## Decisões
- A borda de luz é um degradê cônico girando atrás do cartão, usando as cores primária e de destaque do tema.
- Os itens têm chave pelo próprio texto; não repita o mesmo item.
