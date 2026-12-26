# D5 · carrossel de perfis

**O que faz.** Carrossel horizontal de cartões de perfil: foto redonda, nome, resultado em destaque e uma frase. Arrasta com o dedo ou o mouse, ou usa as setas.

**Quando usar.** Quando cada pessoa tem um resultado para mostrar (ex.: "+120 clientes em 3 meses"). Bom para prova social com números.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `perfis` | lista de `{ foto, nome, resultado, frase }` | sim | os cartões (os quatro campos são obrigatórios) |
| `className` | string | não | ajustes de espaço |

## Cuidados
- Reduzir movimento: as setas rolam sem suavizar (pulam direto). Não há outra animação.
- Foco: a faixa recebe foco e rola com as setas do teclado; os botões "Anterior" e "Próximo" têm 44 px e contorno. Ficam desativados no começo e no fim.
- O toque rola nativamente; o arrasto com mouse foi feito à mão e, ao soltar, encaixa no cartão mais próximo.
- 360 px: cada cartão ocupa 78% da largura, então o próximo aparece espiando e indica que dá para rolar.
- A foto tem texto alternativo "Foto de {nome}".

## Decisões
- Usa rolagem nativa com encaixe (`snap`) em vez de uma biblioteca de carrossel: menos código e funciona bem no celular.
- O resultado vem em destaque porque é o que convence; a frase fica em segundo plano.
