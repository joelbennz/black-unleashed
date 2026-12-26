<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# phone-mockup-xl · Celular ao lado da pessoa (versão ampliada, 2x maior)

**Saída:** sobreposição com alfa (com o recorte da pessoa por cima), 1080 × 1920, 30 fps. Mudo.

## Quando usar
Explicar mostrando a tela de que a pessoa fala sem sair dela.

## O que faz
Um celular desenhado (borda de metal neutro tirado das cores da própria marca, reflexo no vidro com um toque de destaque, espessura da lateral, sombra suave) entra voando ao lado da pessoa, no lado com mais espaço, com giro curto e assentamento com mola, e flutua devagar. A tela é uma captura real (imagem ou vídeo) ou um cartão montado com o nome do app, um rótulo, um título, até 4 linhas e um botão. Nas palavras, um dedo invisível toca: ponto de toque com onda que abre e some , o botão muda de estado, linhas são marcadas. Depois o celular sai, mais rápido que entrou.

## O que precisa do bruto
Qualquer fundo (fundo claro ou poluído ganha um escurecimento suave atrás do celular). Recorte da mesma janela para pôr o celular entre o fundo e a pessoa (cabeça e mão passam na frente). O celular precisa estar assentado antes do primeiro toque, e o último toque precisa ser visto antes da saída (o efeito avisa no console).

## Marca
Tudo sai do `marca.json` (cores, fontes, raio, fio, brilho, assuntos, degradê de destaque): trocar a marca troca o efeito inteiro, sem mexer no código. Nada sobre olhos e boca; texto e cartões dentro da zona segura (x 140 a 940, y 230 a 1530).

## Onde falha
Mão estacionada na frente do ponto de toque; pessoa que atravessa o quadro; cena curta demais; sem captura e sem texto que caiba (o efeito não entra).

## Som sugerido (o Editor põe na montagem)
whoosh na entrada e na saída; tique de toque em cada toque; "sucesso" curto quando o botão muda.

## Conferir na folha
celular entrando, assentado, cada toque (com a onda), a tela depois do toque, saída.

## Ritmo
Os tempos de cada movimento são da Página (não vêm do original): ficam no objeto `RITMO` no topo do script e a cena ajusta com `ritmo` no `parametros.json` depois de medir na folha. Critério do ESPEC: dá para ler, assenta sem quicar, entra na palavra.

## Como montar

```bash
python3 $S/efeitos/_base/montar.py phone-mockup --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena no vídeo>]
```

Copie o `parametros.json` desta pasta, preencha com a cena do plano (o bloco `_como_preencher` diz cada campo; ele pode ficar, o efeito ignora) e monte. O montador cola a marca e os tempos na cena (`const T` no topo), prepara a mídia com ffmpeg e refaz o `index.html`. Com `--de`, os tempos de `T` podem vir absolutos do vídeo (do `plano-de-cenas.json`).
