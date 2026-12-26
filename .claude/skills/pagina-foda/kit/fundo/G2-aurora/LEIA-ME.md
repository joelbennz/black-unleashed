# G2 · aurora

**O que faz:** três manchas grandes e desfocadas (cores primária e de destaque) que derivam devagar atrás do conteúdo, ciclo de 20 s.

**Quando usar:** hero ou seção de destaque com clima suave e moderno.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `children` | `ReactNode` | | Conteúdo que fica por cima do fundo. |
| `className` | `string` | | Classes extras (use para definir a altura). |
| `ciclo` | `number` | `20` | Duração do ciclo, em segundos. |

## Cuidados
- O fundo é `pointer-events-none` e `aria-hidden`.
- Cores vêm de `--primary` e `--accent`. Funciona melhor em tema escuro; confira o contraste do texto no DESIGN.md da página.
- Só CSS, sem WebGL. Testado em 360 e 1440 px.

## Decisões
- As manchas começam defasadas no ciclo para a aurora nunca "pulsar" toda junta.
- Um degradê leve para `--background` na base ajuda o texto a manter contraste.
- Com "reduzir movimento" as manchas ficam paradas na posição inicial.
