# D4 · cartas empilhadas

**O que faz.** Pilha de cartas com depoimentos. Arraste a de cima para o lado e ela vai para o fim da pilha. Aparecem até 3 cartas por vez, levemente giradas.

**Quando usar.** Depoimentos de texto curto, em página pensada para celular, em que arrastar é natural.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `depoimentos` | lista de `{ frase, nome, papel? }` | sim | as cartas |
| `className` | string | não | ajustes de espaço |

## Cuidados
- Reduzir movimento: as cartas não giram e a troca é instantânea. Arrastar ainda funciona.
- Os botões "Anterior" e "Próximo" fazem o mesmo que arrastar, para teclado e leitor de tela. Têm 44 px e contorno no foco.
- Só a carta de cima é lida por leitor de tela; as de baixo são `aria-hidden`.
- O contador "2 / 5" é `aria-live`.
- 360 px: a pilha tem largura máxima de 28rem e cabe sem rolagem lateral. O gesto na vertical continua rolando a página (`touch-action: pan-y`).
- Cartas com frases de tamanhos muito diferentes deixam a pilha irregular; mantenha frases parecidas.

## Decisões
- Passar uma carta sempre a manda para o fim: ninguém fica sem ser visto.
- Arrastar passa a carta com 90 px de deslocamento ou um gesto rápido; menos que isso ela volta.
