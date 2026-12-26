<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# timeline-burn · A linha do tempo pega fogo

**Saída:** sobreposição com alfa, 1080 × 1920, 30 fps. Mudo.

## Quando usar
Gancho ou virada: "você não precisa mais de X", "X acabou".

## O que faz
Uma linha do tempo de editor se monta em cascata abaixo do queixo: o painel, as trilhas, os blocos caindo no lugar, a régua e o tempo. Um cursor faz duas edições com pausa humana (corta um bloco, arrasta outro). antes da palavra ela esquenta (o degradê de destaque da marca por cima e uma aura acendendo, com um tremor leve); na palavra pega fogo e queima da direita para a esquerda , com uma frente de fogo e línguas, e se desfaz em brasas que sobem e somem . A imagem volta limpa. O fogo é o `degrade_destaque` da marca, não um fogo de banco.

## O que precisa do bruto
Qualquer câmera (é sobreposição de tela, não segue a sala). A caixa do rosto, para a linha do tempo ficar abaixo do queixo. Mão que desce até lá passa por trás (aceitável). A cena precisa de depois da palavra do fogo (queima e brasas).

## Marca
Tudo sai do `marca.json` (cores, fontes, raio, fio, brilho, assuntos, degradê de destaque): trocar a marca troca o efeito inteiro, sem mexer no código. Nada sobre olhos e boca; texto e cartões dentro da zona segura (x 140 a 940, y 230 a 1530).

## Onde falha
Pessoa enquadrada muito baixo (não há espaço abaixo do queixo); cena que termina no fogo (o efeito avisa: precisa do tempo das brasas).

## Som sugerido (o Editor põe na montagem)
clique do cursor em cada edição; sopro ou chama subindo no aquecimento; impacto/queima na palavra; crepitar curto nas brasas.

## Conferir na folha
linha do tempo montada, cada edição, o fogo pegando, meio da queima, brasas, quadro limpo.

## Ritmo
Os tempos de cada movimento são da Página (não vêm do original): ficam no objeto `RITMO` no topo do script e a cena ajusta com `ritmo` no `parametros.json` depois de medir na folha. Critério do ESPEC: dá para ler, assenta sem quicar, entra na palavra.

## Como montar

```bash
python3 $S/efeitos/_base/montar.py timeline-burn --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena no vídeo>]
```

Copie o `parametros.json` desta pasta, preencha com a cena do plano (o bloco `_como_preencher` diz cada campo; ele pode ficar, o efeito ignora) e monte. O montador cola a marca e os tempos na cena (`const T` no topo), prepara a mídia com ffmpeg e refaz o `index.html`. Com `--de`, os tempos de `T` podem vir absolutos do vídeo (do `plano-de-cenas.json`).
