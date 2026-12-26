<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# before-after · Antes e depois com cortina

**Saída:** cena cheia, sem alfa (o bruto e o depois vão dentro), 1080 × 1920, 30 fps. Mudo.

## Quando usar
Prova: "olha o bruto virando edição".

## O que faz
O bruto cru toca. Na palavra de preparo, uma linha vertical com alça redonda (cor de destaque com brilho) espia da borda direita, recua com mola e espera ao lado da cabeça, já mostrando uma tira do depois. Na virada, a linha varre a tela inteira (acelera no meio e assenta no fim) e deixa para trás a versão editada: cor tratada, legenda da marca com a palavra-chave em destaque, aproximação lenta e contínua e, se quiser, uma palavra atrás da cabeça. As etiquetas ("antes"/"depois" ou o texto da cena) viajam presas à linha. O último quadro é o depois inteiro: a montagem segue na versão editada.

## O que precisa do bruto
Qualquer enquadramento e câmera (os dois lados são os mesmos quadros, nada escorrega). A caixa do rosto diz onde a linha espera. O "depois" é o mesmo trecho com o tratamento feito aqui (ffmpeg: cor, contraste, sombra nas bordas) ou um render pronto do vídeo editado. Recorte só para a palavra atrás da cabeça.

## Marca
Tudo sai do `marca.json` (cores, fontes, raio, fio, brilho, assuntos, degradê de destaque): trocar a marca troca o efeito inteiro, sem mexer no código. Nada sobre olhos e boca; texto e cartões dentro da zona segura (x 140 a 940, y 230 a 1530).

## Onde falha
O depois parecido demais com o antes (bruto já tratado): o efeito não prova nada; troque por outro.

## Som sugerido (o Editor põe na montagem)
tique curto na espiada; whoosh na varredura.

## Conferir na folha
bruto cru, espiada, linha esperando ao lado da cabeça, meio da varredura (os dois lados à vista), depois inteiro.

## Ritmo
Os tempos de cada movimento são da Página (não vêm do original): ficam no objeto `RITMO` no topo do script e a cena ajusta com `ritmo` no `parametros.json` depois de medir na folha. Critério do ESPEC: dá para ler, assenta sem quicar, entra na palavra.

## Como montar

```bash
python3 $S/efeitos/_base/montar.py before-after --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena no vídeo>]
```

Copie o `parametros.json` desta pasta, preencha com a cena do plano (o bloco `_como_preencher` diz cada campo; ele pode ficar, o efeito ignora) e monte. O montador cola a marca e os tempos na cena (`const T` no topo), prepara a mídia com ffmpeg e refaz o `index.html`. Com `--de`, os tempos de `T` podem vir absolutos do vídeo (do `plano-de-cenas.json`).
