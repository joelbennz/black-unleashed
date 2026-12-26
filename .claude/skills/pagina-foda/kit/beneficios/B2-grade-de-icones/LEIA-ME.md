# B2 · grade de ícones

**O que faz:** grade de cartões (3 colunas no desktop, 2 no tablet, 1 no celular) com ícone, título e frase. No hover, no foco de teclado ou ao tocar, o cartão sobe 4 px e o ícone ganha a cor de destaque.

**Quando usar:** listar 6 benefícios curtos e parecidos entre si.

## Props
| Prop | Tipo | Descrição |
|---|---|---|
| `itens` | `{ icone: ReactNode; titulo: string; texto: string }[]` | Os cartões. `icone` é um elemento, ex.: `<Zap />` do lucide-react. |
| `titulo` | `string` | Título da seção (opcional). |
| `subtitulo` | `string` | Linha de apoio (opcional). |
| `className` | `string` | Classes extras. |

## Cuidados
- Ícones de mesma família e estilo; o tamanho é ajustado sozinho (24 px).
- O ideal são 6 itens (3x2), mas qualquer número funciona.
- Com "reduzir movimento" o cartão não sobe; só a cor muda.

## Decisões
- O cartão recebe foco de teclado (`tabIndex=0`) para o efeito ter equivalente sem mouse.
- Ícone passa como `ReactNode` para não prender o kit a uma biblioteca de ícones.
