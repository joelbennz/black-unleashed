# R1 · mínimo

**O que faz.** Rodapé de uma linha: links de um lado e, do outro, razão social, CNPJ e ano, em fonte mono pequena.

**Quando usar.** Página de vendas direta, que só precisa do básico legal no fim.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `links` | lista de `{ texto, href }` | sim | links (ex.: termos, privacidade, contato) |
| `razao` | string | sim | razão social |
| `cnpj` | string | sim | CNPJ já formatado |
| `ano` | número | não | ano mostrado; sem ele, usa o ano atual |
| `className` | string | não | ajustes de espaço |

## Cuidados
- Sem animação, então nada a reduzir.
- Foco por teclado desenha contorno nos links; o hover só sublinha e clareia.
- Os links ficam numa `<nav>` com nome "Links do rodapé".
- 360 px: links quebram de linha e o texto legal vai para baixo, em coluna.
- Sem `ano`, o ano muda sozinho todo janeiro.

## Decisões
- Fonte pequena de propósito: é rodapé, não deve competir com a oferta.
- Não é interativo, então funciona sem JavaScript.
