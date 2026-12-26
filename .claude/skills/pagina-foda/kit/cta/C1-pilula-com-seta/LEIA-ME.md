# C1 · pílula com seta

**O que faz.** Botão em pílula com uma seta. No hover (ou foco) a seta desliza para a direita e o fundo escurece.

**Quando usar.** Botão de ação simples e limpo, sem exagero. Serve para o CTA de várias seções.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `texto` | string | sim | texto do botão |
| `href` | string | sim | destino |
| `className` | string | não | ajustes de espaço |

## Cuidados
- Reduzir movimento: a seta não desliza e a transição some.
- Foco por teclado desenha contorno ao redor e faz o mesmo efeito do hover.
- A seta é decorativa (`aria-hidden`); o texto do botão deve dizer a ação sozinho.

## Decisões
- É um link (`<a>`), não um `<button>`, porque sempre leva a algum lugar.
- O fundo escurece com `brightness`, então funciona com qualquer cor primária.
