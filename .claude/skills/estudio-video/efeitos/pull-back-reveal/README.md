<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# pull-back-reveal · Recuo para a janela

## O que faz
Na palavra do recuo, a imagem inteira encolhe e vira um cartão de vídeo tocando dentro de uma janela de programa sobre o fundo da marca. Ao lado, os passos marcam um a um, cada um na sua palavra, com pulso e brilho no ícone de feito. Embaixo fica a linha do tempo com os blocos dos cortes e um marcador que corre. No canto, o contador sobe até o número dito e chega nele na palavra. Na volta, o cartão cresce até a tela cheia com a mesma curva e a janela some por trás.

## Quando usar
Prova: "este vídeo foi feito com…", "olha o que acabou de acontecer", "foram N passos". Gancho ou meio.

## O que precisa do bruto
Qualquer enquadramento (a imagem inteira vai para o cartão, a pessoa nunca é cortada); câmera parada ou mexendo; sem recorte. Um plano contínuo, sem corte, entre o recuo e a volta. Os cortes reais do vídeo (`corte.json`) viram os blocos da linha do tempo.

## Entrada e saída padrão
Cena cheia, sem alfa (o bruto vai dentro), 1080 × 1920, 30 fps, muda. Primeiro e último quadro: o bruto intocado.
Cada momento entra até 2 quadros antes da palavra (`const T`, tempos relativos ao início da peça). O recuo e a volta duram `ritmo.recuo` (padrão 0,66 s).

## Lugar na tela
A janela ocupa x 100 a 980, y 250 a 1430; a lista vai à esquerda (`lado_lista: "esq"`, padrão) ou à direita (`"dir"`, quando o rosto está no quarto esquerdo do quadro na altura do meio). Texto e cartões dentro da zona segura (x 140 a 940, y 230 a 1530). Nada sobre olhos e boca.

## Onde falha
Rosto no quarto esquerdo do quadro na altura do meio (a lista cobre: use `lado_lista: "dir"`); cabeça encostada no topo (a barra da janela cobre); algo importante no rodapé (a linha do tempo cobre); trecho curto ou com corte.

## Marca
Cor, fonte, raio, fio, brilho, assuntos e degradê saem do `marca.json` (variáveis CSS do `montar.py`). Trocar a marca troca a peça inteira.

## Como montar
```bash
python3 <efeitos>/_base/montar.py pull-back-reveal --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. O montador recorta o trecho do bruto com ffmpeg (`midia.bruto` = `{src, de}`).

## Som sugerido (o Editor põe na montagem)
whoosh no recuo e na volta; tique em cada passo; pop curto no número final.

## Conferir na folha
quadro antes do recuo (intocado), meio do recuo, cada passo marcado, contador no número final, meio da volta, quadro depois (intocado).

## Histórico
Feita (`efeito.html` + `LEIA-ME.md`); convertida para o formato v1 no lote 2 (SQB-18) sem lógica nova: só o nome dos arquivos, o cabeçalho e todo `fromTo` com `immediateRender: false` (`FX.ft`). O original está em `_backup/2027-10-27-SQB-18/pull-back-reveal/`.
