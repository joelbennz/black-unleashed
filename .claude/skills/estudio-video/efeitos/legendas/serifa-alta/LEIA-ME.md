---
tipo: legenda
id: legendas/serifa-alta
numero: L11
estado: parametrizada
dono: Vídeo (a legenda é do Editor)
ticket: <id do ticket> (Unleashed v3)
---
# L11 · serifa-alta

**O que se vê.** Serifa alta e fina (**Instrument Serif**, OFL) em tom creme (o `ink` levemente aquecido); **as palavras-chave em itálico na cor `destaque`**. Cada palavra sobe e aparece no tempo dela; a chave entra um pouco maior e assenta.

**Quando usar.** Marca elegante, beleza, moda, consultoria.

**Entrada.** O mesmo arquivo de palavras da `legenda` (`T.falas`, JSON de palavras **corrigido**), as `chaves` do plano de cenas, o `esconde` e o `rosto.json` do vídeo inteiro (`scripts/rosto.py`). Campos em `parametros.json` → `_como_preencher`.

**Saída.** Sobreposição 1080×1920 com alfa; primeiro e último quadro transparentes. Uma legenda por vídeo. Cores e fontes do `marca.json`.

**Riscos.** Serifa fina sobre fundo muito claro pede a sombra (já vem); confira na folha. Até 4 palavras por grupo.

**Som sugerido.** Nenhum.

**Conferir na folha.** 3 quadros (frase curta, frase longa, palavra-chave) sobre o bruto: nada sobre olhos e boca, a leitura em voz baixa cabe no tempo de cada grupo. Ensaio: `python3 _base/teste_legendas.py --folha` (folha em `_teste/legendas-prumo/folha/`).

**Desligar.** É só não pôr a legenda na cena (ou cobrir o trecho com `esconde`).
