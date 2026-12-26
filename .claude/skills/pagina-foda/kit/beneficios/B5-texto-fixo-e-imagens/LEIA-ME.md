# B5 · texto fixo e imagens passando

**O que faz:** no desktop, o texto fica preso à esquerda enquanto as imagens passam à direita; o texto (título, frase e contador) muda conforme a imagem que está no meio da tela. No celular, cada imagem vem seguida do seu próprio texto.

**Quando usar:** contar uma história em 3 a 6 cenas com imagem.

## Props
| Prop | Tipo | Descrição |
|---|---|---|
| `cenas` | `{ titulo; texto; imagem; alt }[]` | Uma por imagem. |
| `titulo` | `string` | Título da seção (opcional). |
| `className` | `string` | Classes extras. |

## Cuidados
- Precisa de espaço para rolar antes e depois (cada cena ocupa uma tela inteira no desktop).
- Imagens na mesma proporção (4:3).
- Texto curto: a coluna fixa tem metade da largura.

## Decisões
- O "modo fixo" só liga em telas de 1024 px ou mais **e** sem "reduzir movimento". Fora disso, usa o layout simples (imagem + texto juntos), sem nada preso.
- A cena ativa é a que cruza a faixa central da tela (IntersectionObserver).
- O texto fixo tem `aria-live="polite"`; no layout simples cada texto já está ao lado da imagem.
