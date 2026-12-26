# H7 · texto e foto lado a lado

**O que faz.** Texto à esquerda (selo, título, subtítulo, botão e três provas curtas) e foto do especialista à direita, recortada em forma orgânica com um brilho suave atrás. No celular, a foto vem em cima. É a base do `modelo-v6`.

**Quando usar.** Página de venda ou captura em que a autoridade da pessoa é parte da oferta.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `titulo` | string | sim | título |
| `cta` | `{texto, href}` | sim | botão |
| `foto` | `{src, alt}` | sim | foto (retrato 4:5, fundo limpo) |
| `selo` | string | não | selo acima do título |
| `subtitulo` | string | não | linha de apoio |
| `provas` | string[] | não | até 3 provas curtas com ✓ |

## Cuidados
- Foto em 4:5 com rosto no terço de cima; o recorte orgânico corta os cantos.
- Reduzir movimento: tudo aparece de uma vez, sem entrada.

## Decisões
- A forma orgânica é um `border-radius` assimétrico (sem imagem de máscara), então vale para qualquer foto.
- Provas além da terceira são ignoradas.
