# R3 · rodapé revelado

**O que faz.** O rodapé fica fixo no fundo da tela, atrás da página. No fim da rolagem, a página sobe e revela o rodapé por baixo.

**Quando usar.** Final de página com efeito de entrada, com um rodapé que mereça a revelação (chamada final, contato, links).

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `children` | nó React | sim | a página inteira que cobre o rodapé |
| `rodape` | nó React | sim | o rodapé em si (pode ser R1, R2 ou o seu) |
| `alturaMinima` | número (px) | não | altura mínima do rodapé se a medição falhar; padrão 420 |
| `className` | string | não | ajustes de espaço |

## Cuidados
- Reduzir movimento: vira um rodapé comum depois da página, sem nada fixo.
- A altura do rodapé é medida e acompanhada (`ResizeObserver`); a janela de revelação bate com o tamanho real.
- A página precisa ter fundo opaco (já tem `bg-background`), senão o rodapé aparece por trás.
- Links e botões do rodapé ficam cobertos até o fim da rolagem; Tab pode chegar neles antes de aparecerem. Teste o foco.
- 360 px: se o rodapé for mais alto que a tela, ele é cortado (`overflow-hidden`). Mantenha-o curto no celular.
- Use só um por página, no fim.

## Decisões
- A página reserva espaço embaixo igual à altura do rodapé; é isso que forma a "janela".
- Fixa sem JavaScript de rolagem: só posição fixa e camadas, o que é leve.
