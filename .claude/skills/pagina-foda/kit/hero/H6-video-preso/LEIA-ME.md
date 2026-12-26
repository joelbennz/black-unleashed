# H6 · vídeo preso

**O que faz.** O vídeo ocupa a tela e fica preso enquanto a pessoa rola uma distância definida. Textos curtos aparecem sobre ele em momentos marcados. Depois a seção solta e a página segue.

**Quando usar.** Contar uma história curta (problema, virada, solução) com vídeo ambiente por trás.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `video` | string | sim | vídeo ambiente, mudo e em loop |
| `poster` | string | sim | imagem de capa |
| `momentos` | `{em, texto}[]` | sim | `em` vai de 0 a 1 (ponto da rolagem presa); o texto fica até o próximo momento |
| `distancia` | number | não | alturas de tela de rolagem presa, padrão 3 |

## Cuidados
- Frases curtas (até ~8 palavras), uma por momento.
- O vídeo só toca enquanto está preso; fora disso pausa.
- Reduzir movimento: nada fica preso; vídeo com controles e os textos viram uma lista logo abaixo.
- O arquivo `demo-fundo.webm` é só da demo.

## Decisões
- Cada texto fica visível do seu `em` até o `em` do próximo; o último fica até o fim da distância.
