<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# ui-world · A pessoa na frente da tela do programa

**Saída:** cena cheia, sem alfa (o bruto e o recorte vão dentro), 1080 × 1920, 30 fps. Mudo.

## Quando usar
Explicar: "tudo o que você faz é X, depois Y". Abertura, meio ou fechamento.

## O que faz
Uma tela da marca desce do topo com peso e ocupa a parte de cima até o meio do peito; a pessoa recortada fica na frente; embaixo, a sala real. Ao mesmo tempo o plano se reenquadra (aproxima e desce) para sobrar tela acima da cabeça. A tela trabalha com a fala: mensagens entram na caixa, uma linha é digitada caractere a caractere e enviada (botão de enviar na cor de destaque), chega a resposta, passos são marcados (ao lado do corpo; em plano fechado, dentro da caixa) e um cartão de resultado aparece ao lado da cabeça. Opcional: na palavra `sobe`, a tela vai embora e o plano volta ao enquadramento do bruto.

## O que precisa do bruto
Um plano sem corte de 3 a 6 s, de frente, cabeça e ombros no quadro, plano médio ou aberto (cabeça pequena é aproximada um pouco e o plano desce). Recorte bom da MESMA janela (`scripts/recorte_cena.py`): é o efeito que mais denuncia contorno ruim. de sobra depois do último item.

## Marca
Tudo sai do `marca.json` (cores, fontes, raio, fio, brilho, assuntos, degradê de destaque): trocar a marca troca o efeito inteiro, sem mexer no código. Nada sobre olhos e boca; texto e cartões dentro da zona segura (x 140 a 940, y 230 a 1530).

## Onde falha
Selfie fechada (a tela vira uma tira); pessoa que sobe e desce ou anda; mão acima da cabeça (corta a caixa de mensagem); duas pessoas no quadro; cabeça já perto do rodapé. O efeito avisa no console quando sobra pouca tela acima da cabeça.

## Som sugerido (o Editor põe na montagem)
whoosh pesado na descida; tique por item; teclado baixinho na digitação; "enviar" curto no envio; pop no resultado.

## Conferir na folha
antes da tela, tela assentada, cada item, cartão de resultado, saída (se houver). Olhe a linha dos ombros em todos.

## Ritmo
Os tempos de cada movimento são da Página (não vêm do original): ficam no objeto `RITMO` no topo do script e a cena ajusta com `ritmo` no `parametros.json` depois de medir na folha. Critério do ESPEC: dá para ler, assenta sem quicar, entra na palavra.

## Como montar

```bash
python3 $S/efeitos/_base/montar.py ui-world --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena no vídeo>]
```

Copie o `parametros.json` desta pasta, preencha com a cena do plano (o bloco `_como_preencher` diz cada campo; ele pode ficar, o efeito ignora) e monte. O montador cola a marca e os tempos na cena (`const T` no topo), prepara a mídia com ffmpeg e refaz o `index.html`. Com `--de`, os tempos de `T` podem vir absolutos do vídeo (do `plano-de-cenas.json`).
