# H4 · vídeo de fundo com moldura

**O que faz.** Vídeo em loop, mudo, dentro de uma moldura arredondada que cresce até a borda da tela ao carregar. Título, subtítulo e botão entram em cascata, um após o outro, com 120 ms de intervalo.

**Quando usar.** Abertura de página com clima de marca ou produto em uso, quando existe um vídeo curto bonito.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `video` | string | sim | vídeo em loop (leve, até ~3 MB) |
| `poster` | string | sim | imagem de capa, aparece antes do vídeo carregar |
| `titulo` | string | sim | título |
| `subtitulo` | string | não | linha de apoio |
| `cta` | `{texto, href}` | sim | botão |

## Cuidados
- O vídeo fica sob um degradê escuro para o texto ler bem; escolha vídeo sem texto embutido.
- Reduzir movimento: sem autoplay (fica o poster), moldura já na borda, texto sem cascata.
- O arquivo `demo-fundo.webm` é só da demo.

## Decisões
- O crescimento da moldura acontece ao carregar (não pela rolagem), pois o herói ocupa a tela inteira.
- `preload="auto"` porque está acima da dobra.
