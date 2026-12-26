<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# zoom-through · Mergulho entre dois planos

**Saída:** cena cheia, sem alfa (o trecho com o corte vai dentro), 1080 × 1920, 30 fps. Mudo.

## Quando usar
Transição em qualquer ponto: mudança de cenário, de visual, um "assim ó".

## O que faz
A câmera acelera forte para dentro de um ponto do plano A; riscos de borrão saem do centro e crescem com a velocidade; no quadro do corte a imagem passa pelo escuro; o plano B abre a partir do ponto de saída e freia até parar no lugar, sem pulo. Opcional: um brilho fino da cor de destaque no centro do mergulho. Primeiro e último quadro: o bruto intocado.

## O que precisa do bruto
Dois planos com corte seco, a pessoa nos dois, de preferência com roupa escura e lisa no tronco (o ponto do mergulho). Pelo menos de cada lado do corte e de fala depois. O corte na pausa entre palavras. O áudio continua um corte seco (é do Editor).

## Marca
Tudo sai do `marca.json` (cores, fontes, raio, fio, brilho, assuntos, degradê de destaque): trocar a marca troca o efeito inteiro, sem mexer no código. Nada sobre olhos e boca; texto e cartões dentro da zona segura (x 140 a 940, y 230 a 1530).

## Onde falha
Ponto do mergulho em pele, mão ou estampa (o meio fica rosa ou com ruído: mude o ponto); corte no meio de palavra.

## Som sugerido (o Editor põe na montagem)
whoosh que sobe até o corte e assenta depois (um só).

## Conferir na folha
plano A parado, meio do mergulho, quadro do corte, meio da saída, plano B assentado.

## Ritmo
Os tempos de cada movimento são da Página (não vêm do original): ficam no objeto `RITMO` no topo do script e a cena ajusta com `ritmo` no `parametros.json` depois de medir na folha. Critério do ESPEC: dá para ler, assenta sem quicar, entra na palavra.

## Como montar

```bash
python3 $S/efeitos/_base/montar.py zoom-through --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena no vídeo>]
```

Copie o `parametros.json` desta pasta, preencha com a cena do plano (o bloco `_como_preencher` diz cada campo; ele pode ficar, o efeito ignora) e monte. O montador cola a marca e os tempos na cena (`const T` no topo), prepara a mídia com ffmpeg e refaz o `index.html`. Com `--de`, os tempos de `T` podem vir absolutos do vídeo (do `plano-de-cenas.json`).
