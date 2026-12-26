# H5 · fita de imagens

**O que faz.** Duas ou três fileiras de fotos correndo devagar em sentidos opostos atrás do título. Pausa quando o mouse passa, quando algo na seção recebe foco, ou com um toque na tela (toca de novo para voltar).

**Quando usar.** Mostrar volume de clientes, trabalhos, produtos ou ambientes sem precisar de um vídeo.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `imagens` | `{src, alt?}[]` | sim | fotos (6 ou mais ficam melhores; repete se faltar) |
| `titulo` | string | sim | título |
| `subtitulo` | string | não | linha de apoio |
| `cta` | `{texto, href}` | sim | botão |
| `fileiras` | 2 ou 3 | não | padrão 3 |
| `duracao` | number (s) | não | segundos por volta, padrão 60 |

## Cuidados
- As fotos ficam suaves e escurecidas atrás do texto para garantir leitura; as fotos são decorativas (sem leitura por leitor de tela).
- Reduzir movimento: as fileiras ficam paradas.
- Fotos com cara de rosto funcionam melhor que paisagens.

## Decisões
- As fotos são distribuídas entre as fileiras em rodízio.
- Em toque, o primeiro toque pausa e o seguinte retoma (equivalente ao hover).
