---
tipo: legenda
id: legendas/fliperama
numero: L16
estado: parametrizada
dono: Vídeo (a legenda é do Editor)
ticket: <id do ticket> (Unleashed v3)
---
# L16 · fliperama

**O que se vê.** **Letra de pixel** (**Silkscreen**, OFL, `licencas/OFL-Silkscreen.txt`), caixa-alta, como **menu de jogo antigo**: sombra dura deslocada (sem desfoque) num tom da cor de destaque, cada palavra surge seca no tempo dela, e a palavra-chave fica "selecionada" com uma seta ▶ que pisca ao lado.

**Quando usar.** Nicho games, tecnologia, humor, nostalgia.

**Entrada.** O mesmo arquivo de palavras da `legenda` (`T.falas`, JSON de palavras **corrigido**), as `chaves` do plano de cenas, o `esconde` e o `rosto.json` do vídeo inteiro (`scripts/rosto.py`). Campos em `parametros.json` → `_como_preencher`.

**Saída.** Sobreposição 1080×1920 com alfa; primeiro e último quadro transparentes. Uma legenda por vídeo. Cores e fontes do `marca.json`.

**Riscos.** Fonte pixel com acento: Silkscreen tem os acentos do português (confira na folha). Movimento em passos de propósito; nada de suavizar.

**Som sugerido.** Bip de 8 bits na palavra-chave.

**Conferir na folha.** 3 quadros (frase curta, frase longa, palavra-chave) sobre o bruto: nada sobre olhos e boca, a leitura em voz baixa cabe no tempo de cada grupo. Ensaio: `python3 _base/teste_legendas.py --folha` (folha em `_teste/legendas-prumo/folha/`).

**Desligar.** É só não pôr a legenda na cena (ou cobrir o trecho com `esconde`).
