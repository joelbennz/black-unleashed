# H1 · palavra que troca

**O que faz.** Título grande com uma palavra no meio que sobe e some a cada ~2,5 s; a próxima sobe de baixo. Selo pequeno acima, subtítulo e dois botões (principal cheio, secundário contorno).

**Quando usar.** Topo de página em que a promessa tem variações do mesmo tema (ex.: "Venda mais com *copy / oferta / método*").

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `antes` | string | sim | texto antes da palavra |
| `palavras` | string[] | sim | palavras que se revezam |
| `depois` | string | não | texto depois da palavra |
| `selo` | string | não | selo pequeno acima do título |
| `subtitulo` | string | não | linha de apoio |
| `cta` | `{texto, href}` | não | botão principal |
| `ctaSecundario` | `{texto, href}` | não | botão contorno |
| `intervalo` | number (ms) | não | tempo entre trocas, padrão 2500 |

## Cuidados
- Palavras de tamanho parecido ficam melhores (a linha "dança" menos).
- Leitor de tela lê a frase com todas as palavras uma vez, sem anunciar cada troca.
- Reduzir movimento: fica só a primeira palavra, parada.

## Decisões
- No celular o título quebra em mais de uma linha (uma linha só não cabe em 360 px); a palavra que troca nunca quebra ao meio.
