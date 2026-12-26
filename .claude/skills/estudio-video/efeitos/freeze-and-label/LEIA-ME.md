<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# freeze-and-label · Congela e etiqueta

**Saída:** sobreposição com alfa (transparente fora do congelamento), 1080 × 1920, 30 fps. Mudo.

## Quando usar
Explicar ou apresentar ("esse é o fulano: dono de agência, 10 anos de tráfego"). Também gancho com 2 etiquetas.

## O que faz
Na palavra, a imagem congela (instantâneo) enquanto a voz continua: o fundo perde foco e escurece puxando para o `bg` da marca , a pessoa fica nítida por cima. Cada etiqueta abre na sua palavra: o ponto acende no corpo (cabeça, ombro, peito, mão), a linha fina se desenha até a etiqueta e ela abre logo depois. Etiquetas ficam dentro da zona segura e nunca sobre olhos e boca (descem até sair). Na palavra da volta, corte seco para o vídeo vivo.

## O que precisa do bruto
Plano médio ou aberto, com espaço ao lado ou acima da pessoa (fechado só com 1 ou 2 etiquetas curtas). Três imagens do MESMO quadro, o mais nítido perto da palavra do congelamento: o quadro (`corte.mp4`), o mesmo quadro desfocado (o montador faz) e o recorte da pessoa (`scripts/recorte_cena.py`, um quadro só).

## Marca
Tudo sai do `marca.json` (cores, fontes, raio, fio, brilho, assuntos, degradê de destaque): trocar a marca troca o efeito inteiro, sem mexer no código. Nada sobre olhos e boca; texto e cartões dentro da zona segura (x 140 a 940, y 230 a 1530).

## Onde falha
Sem espaço livre (as etiquetas acabam sobre o corpo; nunca sobre a cabeça); recorte ruim no contorno do cabelo e dos ombros (o fundo desfocado denuncia); quadro tremido.

## Som sugerido (o Editor põe na montagem)
impacto seco ou "freeze" no congelamento; pop em cada etiqueta; nenhum som na volta (corte seco).

## Conferir na folha
último quadro vivo, congelado com o fundo já desfocado, cada etiqueta aberta, primeiro quadro vivo depois.

## Ritmo
Os tempos de cada movimento são da Página (não vêm do original): ficam no objeto `RITMO` no topo do script e a cena ajusta com `ritmo` no `parametros.json` depois de medir na folha. Critério do ESPEC: dá para ler, assenta sem quicar, entra na palavra.

## Como montar

```bash
python3 $S/efeitos/_base/montar.py freeze-and-label --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena no vídeo>]
```

Copie o `parametros.json` desta pasta, preencha com a cena do plano (o bloco `_como_preencher` diz cada campo; ele pode ficar, o efeito ignora) e monte. O montador cola a marca e os tempos na cena (`const T` no topo), prepara a mídia com ffmpeg e refaz o `index.html`. Com `--de`, os tempos de `T` podem vir absolutos do vídeo (do `plano-de-cenas.json`).
