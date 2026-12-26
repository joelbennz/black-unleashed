---
tipo: legenda
id: legendas/caixa-e-serifa
numero: L13
estado: parametrizada
dono: Vídeo (a legenda é do Editor)
ticket: <id do ticket> (Unleashed v3)
---
# L13 · caixa-e-serifa

**O que se vê.** A frase em **caixa-alta minúscula e bem espaçada** (rótulo da marca) em cima de **uma palavra grande em serifa pesada** (**Playfair Display** 900, OFL): a palavra-chave do grupo (ou, sem chave, a última). A grande sobe no tempo dela; a marcada pelo plano fica em `destaque`.

**Quando usar.** Frases com uma palavra que resume a ideia; editorial, revista.

**Entrada.** O mesmo arquivo de palavras da `legenda` (`T.falas`, JSON de palavras **corrigido**), as `chaves` do plano de cenas, o `esconde` e o `rosto.json` do vídeo inteiro (`scripts/rosto.py`). Campos em `parametros.json` → `_como_preencher`.

**Saída.** Sobreposição 1080×1920 com alfa; primeiro e último quadro transparentes. Uma legenda por vídeo. Cores e fontes do `marca.json`.

**Riscos.** Com `chave_auto: false` e sem chaves, a grande é a última palavra do grupo (às vezes uma palavra de ligação): deixe `chave_auto: true`.

**Som sugerido.** Nenhum.

**Conferir na folha.** 3 quadros (frase curta, frase longa, palavra-chave) sobre o bruto: nada sobre olhos e boca, a leitura em voz baixa cabe no tempo de cada grupo. Ensaio: `python3 _base/teste_legendas.py --folha` (folha em `_teste/legendas-prumo/folha/`).

**Desligar.** É só não pôr a legenda na cena (ou cobrir o trecho com `esconde`).
