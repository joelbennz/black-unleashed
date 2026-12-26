# D6 · vídeo e frase

**O que faz.** De um lado, um vídeo de depoimento com capa e botão de tocar. Do outro, a frase principal bem grande, com nome e papel.

**Quando usar.** Um depoimento em vídeo forte, para ser o centro da seção.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `video` | string | sim | endereço do vídeo |
| `poster` | string | sim | imagem de capa |
| `posterAlt` | string | não | texto alternativo da capa; padrão vazio (decorativa) |
| `frase` | string | sim | frase em destaque |
| `nome` | string | sim | nome da pessoa |
| `papel` | string | não | cargo ou resultado |
| `rotuloTocar` | string | não | nome acessível do botão; padrão "Assistir ao depoimento" |
| `className` | string | não | ajustes de espaço |

## Cuidados
- O vídeo nunca toca sozinho: só carrega (`preload="none"`) e toca com som depois do clique.
- Reduzir movimento: o botão só deixa de crescer no hover; não há autoplay a desligar.
- Foco: o botão de tocar cobre a capa toda e mostra contorno por dentro.
- Ao terminar, volta para a capa.
- 360 px: o vídeo (16:9) vem em cima e a frase embaixo, em uma coluna.

## Decisões
- Sem autoplay para não gastar dados nem assustar com som.
- A capa é obrigatória: sem ela o espaço do vídeo fica vazio até o clique.
