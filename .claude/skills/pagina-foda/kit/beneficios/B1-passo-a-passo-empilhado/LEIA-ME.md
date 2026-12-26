# B1 · passo a passo empilhado

**O que faz:** cartões numerados que ficam presos perto do topo e se empilham, um sobre o outro, conforme a pessoa rola. Cada passo tem título e texto curto.

**Quando usar:** explicar "como funciona" em 3 a 6 etapas, na ordem.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `passos` | `{ titulo: string; texto: string }[]` | obrigatório | Os passos, na ordem. A numeração é automática. |
| `titulo` | `string` | - | Título da seção. |
| `subtitulo` | `string` | - | Linha de apoio. |
| `topo` | `number` | `96` | Distância (px) do topo onde o 1º cartão prende. Aumente se houver cabeçalho fixo. |
| `degrau` | `number` | `18` | Quanto cada cartão fica mais baixo que o anterior (px). |
| `className` | `string` | - | Classes extras. |

## Cuidados
- Use até 6 passos; mais que isso a pilha fica pesada.
- Precisa de espaço para rolar antes e depois da seção.
- Com "reduzir movimento", os cartões não prendem: viram lista comum.

## Decisões
- Só CSS (`position: sticky`), sem biblioteca de animação; o efeito é a própria pilha.
- Cada passo leva "Passo N:" escondido para leitor de tela.
