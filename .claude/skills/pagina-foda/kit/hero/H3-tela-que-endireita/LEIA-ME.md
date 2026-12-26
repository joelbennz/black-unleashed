# H3 · tela que endireita

**O que faz.** Título e, embaixo, um quadro (print ou mockup) inclinado em 3D que fica reto conforme a pessoa rola.

**Quando usar.** Mostrar um produto digital, painel ou app logo na abertura.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `titulo` | string | sim | título |
| `imagem` | string | sim | print ou mockup (proporção 16:10) |
| `alt` | string | não | descrição da imagem |
| `subtitulo` | string | não | linha de apoio |

## Cuidados
- Use imagem em 16:10; outra proporção será cortada.
- Reduzir movimento: o quadro aparece reto, parado.
- O quadro termina reto quando seu centro chega ao meio da tela.

## Decisões
- Brilho sob o quadro usa a cor primária do tema.
