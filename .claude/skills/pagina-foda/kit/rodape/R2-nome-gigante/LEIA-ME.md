# R2 · nome gigante

**O que faz.** Rodapé com uma linha de links e, embaixo, o nome da marca em letras enormes, ocupando a largura toda e cortado pela borda de baixo, com degradê.

**Quando usar.** Páginas de marca, quando o fim da página deve deixar o nome marcado.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `marca` | string | sim | nome da marca (vai em maiúsculas) |
| `links` | lista de `{ texto, href }` | sim | links do rodapé |
| `className` | string | não | ajustes de espaço |

## Cuidados
- Sem animação, então nada a reduzir.
- Foco por teclado desenha contorno nos links.
- O nome gigante é decorativo para o visual, mas leitor de tela lê o nome uma vez (`aria-label`).
- 360 px: o tamanho da letra acompanha a largura da tela (`clamp`), mas nomes longos ficam pequenos; prefira nomes curtos.
- Não tem dados legais (razão social, CNPJ); se precisar, ponha como link ou use junto com R1.

## Decisões
- O texto não quebra de linha e o corte embaixo é proposital (`translateY`).
- O degradê usa a cor do texto do tema, então muda sozinho com o tema claro/escuro.
