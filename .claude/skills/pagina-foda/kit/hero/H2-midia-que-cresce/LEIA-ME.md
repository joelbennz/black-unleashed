# H2 · mídia que cresce

**O que faz.** Título no topo; abaixo, um vídeo (ou imagem) pequeno e centralizado que cresce até a tela cheia conforme a pessoa rola. O título se abre para os lados e some. Ao chegar na tela cheia, a rolagem segue normal.

**Quando usar.** Abertura de página com VSL ou prova visual forte.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `midia` | string | sim | endereço do vídeo (.mp4/.webm) ou da imagem |
| `poster` | string | não | imagem de capa do vídeo (use sempre com vídeo) |
| `titulo` | string | sim | título (dividido ao meio para abrir nos lados) |
| `alt` | string | não | descrição da mídia |

## Cuidados
- O vídeo é mudo e só começa a tocar quando a pessoa começa a rolar; os controles aparecem ao chegar na tela cheia (aí ela liga o som).
- Carrega sob demanda (`preload="none"`).
- Reduzir movimento: sem rolagem presa; título e mídia aparecem já em tamanho final, empilhados, com controles.

## Decisões
- A mídia chega à tela cheia com 70% do trecho de rolagem; os 30% finais seguram a imagem cheia antes de soltar.
- Tipo (vídeo ou imagem) é detectado pela extensão do endereço.
