<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# legendas/assinatura · Assinatura

**Saída:** sobreposição com alfa, 1080 × 1920, 30 fps. Uma legenda por vídeo.

## O que se vê
Caixa alta larga e limpa (fonte de apoio). Nos momentos grandes (frase com palavra-chave), o resto da frase vem num itálico pesado na fonte de título, em `ink` e a palavra-chave é escrita por cima em manuscrita na cor de destaque, da esquerda para a direita . Marca sem manuscrita (o BLACK UNLEASHED): a palavra sai na fonte de título, 800, no degradê de destaque, com a mesma escrita da esquerda para a direita.

## Regras (comuns às 5 legendas do DNA Editorial)
- Fonte e cor da marca. Serifa e manuscrita só se a marca tem; senão a serifa cai para a fonte de título da marca e a manuscrita não entra. O fallback do DNA Editorial (Instrument Serif + Caveat) só com `fonte_extra_permitida: true`, quando a marca não proíbe fonte a mais.
- Cada palavra entra no tempo dela (até 2 quadros antes). Até 2 linhas: frase longa quebra sozinha em pedaços e vira legendas seguidas.
- Dentro da zona segura, abaixo do queixo ou acima da cabeça (`posicao: auto` escolhe onde sobra mais espaço pelo `rosto.json`).
- Some onde uma peça já escreve a mesma fala (`esconde`).
- Palavra-chave = a que o plano de cenas marca, no máximo 1 por frase (`chaves`).

## O que precisa do bruto
Só a fala com a palavra no tempo (`palavras_onda.py`) e o trecho do `rosto.json`.

## Conferir na folha
Uma frase comum e uma frase com palavra-chave, sobre o quadro do bruto.

## Ritmo
Os tempos de cada movimento são da Página (não vêm do original): ficam no objeto `RITMO` no topo do script e a cena ajusta com `ritmo` no `parametros.json` depois de medir na folha. Critério do ESPEC: dá para ler, assenta sem quicar, entra na palavra.

## Como montar

```bash
python3 $S/efeitos/_base/montar.py legendas/assinatura --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena no vídeo>]
```

Copie o `parametros.json` desta pasta, preencha com a cena do plano (o bloco `_como_preencher` diz cada campo; ele pode ficar, o efeito ignora) e monte. O montador cola a marca e os tempos na cena (`const T` no topo), prepara a mídia com ffmpeg e refaz o `index.html`. Com `--de`, os tempos de `T` podem vir absolutos do vídeo (do `plano-de-cenas.json`).
