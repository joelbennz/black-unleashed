<!-- BLACK UNLEASHED · biblioteca de efeitos · código original (sala limpa) -->

# pull-back-reveal · Recuo para a janela

**Saída:** cena cheia, sem alfa (o bruto vai dentro), 1080 × 1920, 30 fps. Mudo.

## Quando usar
Prova: "este vídeo foi feito com…", "olha o que acabou de acontecer", "foram N passos". Gancho ou meio.

## O que faz
Na palavra do recuo, a imagem inteira encolhe e vira um cartão de vídeo tocando dentro de uma janela de programa sobre o fundo da marca. Ao lado, os passos marcam um a um, cada um na sua palavra, com pulso e brilho no ícone de feito; embaixo, a linha do tempo com os blocos dos cortes e um marcador que corre; no canto, o contador sobe até o número dito e chega nele na palavra. Na volta, o cartão cresce até a tela cheia com a mesma curva e a janela some por trás. Primeiro e último quadro: o bruto intocado.

## O que precisa do bruto
Qualquer enquadramento (a imagem inteira vai para o cartão, a pessoa nunca é cortada); câmera parada ou mexendo; sem recorte. Pelo menos sem corte entre o recuo e a volta. Os cortes reais do vídeo (`corte.json`) viram os blocos da linha do tempo.

## Marca
Tudo sai do `marca.json` (cores, fontes, raio, fio, brilho, assuntos, degradê de destaque): trocar a marca troca o efeito inteiro, sem mexer no código. Nada sobre olhos e boca; texto e cartões dentro da zona segura (x 140 a 940, y 230 a 1530).

## Onde falha
Rosto no quarto esquerdo do quadro na altura do meio (a lista cobre: `lado_lista: "dir"`); cabeça encostada no topo (a barra da janela cobre); algo importante no rodapé (a linha do tempo cobre); trecho curto ou com corte.

## Som sugerido (o Editor põe na montagem)
whoosh no recuo e na volta; tique em cada passo; pop curto no número final.

## Conferir na folha
quadro antes do recuo (intocado), meio do recuo, cada passo marcado, contador no número final, meio da volta, quadro depois (intocado).

## Ritmo
Os tempos de cada movimento são da Página (não vêm do original): ficam no objeto `RITMO` no topo do script e a cena ajusta com `ritmo` no `parametros.json` depois de medir na folha. Critério do ESPEC: dá para ler, assenta sem quicar, entra na palavra.

## Como montar

```bash
python3 $S/efeitos/_base/montar.py pull-back-reveal --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena no vídeo>]
```

Copie o `parametros.json` desta pasta, preencha com a cena do plano (o bloco `_como_preencher` diz cada campo; ele pode ficar, o efeito ignora) e monte. O montador cola a marca e os tempos na cena (`const T` no topo), prepara a mídia com ffmpeg e refaz o `index.html`. Com `--de`, os tempos de `T` podem vir absolutos do vídeo (do `plano-de-cenas.json`).
