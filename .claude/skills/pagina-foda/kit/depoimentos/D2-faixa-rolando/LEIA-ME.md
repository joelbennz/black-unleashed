# D2 · faixa rolando

**O que faz.** Uma faixa de cartões curtos que corre na horizontal sem parar, com as pontas esmaecendo. Cada cartão tem frase, nome, papel e uma foto pequena redonda (opcional).

**Quando usar.** Muitos depoimentos curtos, para passar sensação de volume. Boa logo abaixo da dobra ou perto do preço.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `depoimentos` | lista de `{ frase, nome, papel?, foto? }` | sim | os cartões |
| `duracao` | número (segundos) | não | tempo de uma volta completa; padrão 40 |
| `className` | string | não | ajustes de espaço |

## Cuidados
- Reduzir movimento: não anima. Vira uma fileira que se rola à mão, com foco por teclado.
- Pausa no hover, no foco e, no toque, com um toque (outro toque retoma).
- A segunda cópia dos cartões (necessária para o laço) é `aria-hidden` e `inert`: leitor de tela e Tab não passam por ela.
- 360 px: os cartões têm 288 px de largura, então um cabe inteiro na tela.
- Use pelo menos uns 5 cartões; com poucos, a faixa fica com buracos.

## Decisões
- A animação é só CSS (`translateX` de 0 a -50%), leve para a página.
- A foto não é obrigatória: cartão só com texto também fica bom.
