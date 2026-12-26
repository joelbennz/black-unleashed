<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# pointer-callout-xl · Cartões que seguem a pessoa (versão ampliada, 2x maior)

**Saída:** sobreposição com alfa, 1080 × 1920, 30 fps. Mudo.

## Quando usar
Explicar quando a pessoa lista 2 a 4 coisas: um cartão por coisa, na palavra dela.

## O que faz
Cada cartão abre parado na sua palavra (escala curta e fade,) e a linha se desenha junto. A pessoa continua viva: a ponta da linha acompanha o ponto do corpo quadro a quadro, com suavização leve para não tremer, e a linha curva para o lado do movimento (estica e balança); o cartão fica onde está. Todos saem juntos antes do fim. Mesma família visual das etiquetas do Congela e etiqueta, com ícone opcional com brilho.

## O que precisa do bruto
Plano médio ou aberto, com espaço ao lado ou acima. Funciona melhor quando a pessoa se mexe ou aponta. A trilha do rosto em todos os quadros da cena vem de `_base/trilha.py` (o mesmo detector do `rosto.py`); a caixa típica, do `rosto.json`.

## Marca
Tudo sai do `marca.json` (cores, fontes, raio, fio, brilho, assuntos, degradê de destaque): trocar a marca troca o efeito inteiro, sem mexer no código. Nada sobre olhos e boca; texto e cartões dentro da zona segura (x 140 a 940, y 230 a 1530).

## Onde falha
Câmera que gira muito (a cabeça varre a tela e tira o espaço); mão que some do quadro (ancore na cabeça ou no ombro, ou passe a trilha da mão); pessoa parada (vira um diagrama estático: ainda serve, perde a graça). Cada cartão precisa de pelo menos 1 s (o efeito avisa no console).

## Som sugerido (o Editor põe na montagem)
pop em cada cartão; whoosh curto na saída.

## Conferir na folha
cada cartão no momento em que abre e no meio da vida dele, com a ponta da linha no ponto certo.

## Ritmo
Os tempos de cada movimento são da Página (não vêm do original): ficam no objeto `RITMO` no topo do script e a cena ajusta com `ritmo` no `parametros.json` depois de medir na folha. Critério do ESPEC: dá para ler, assenta sem quicar, entra na palavra.

## Como montar

```bash
python3 $S/efeitos/_base/montar.py pointer-callout --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena no vídeo>]
```

Copie o `parametros.json` desta pasta, preencha com a cena do plano (o bloco `_como_preencher` diz cada campo; ele pode ficar, o efeito ignora) e monte. O montador cola a marca e os tempos na cena (`const T` no topo), prepara a mídia com ffmpeg e refaz o `index.html`. Com `--de`, os tempos de `T` podem vir absolutos do vídeo (do `plano-de-cenas.json`).
