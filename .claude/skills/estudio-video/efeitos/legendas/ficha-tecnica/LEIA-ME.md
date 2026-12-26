---
tipo: legenda
id: legendas/ficha-tecnica
numero: L6
estado: parametrizada
dono: Vídeo (a legenda é do Editor)
ticket: <id do ticket> (Unleashed v3)
---
# L6 · ficha-tecnica

**O que se vê.** Caixa-alta pequena e bem espaçada (fonte `rotulo`), como ficha técnica, abaixo do queixo. **Só número dito na fala vira etiqueta**: no tempo do número, uma etiqueta grande e um pouco torta, fundo em `destaque` e letra na cor de fundo da marca, cai logo abaixo da linha (com a unidade dita logo depois, como "minutos").

**Quando usar.** Fala com números (prazo, preço, resultado, quantidade).

**Entrada.** O mesmo arquivo de palavras da `legenda` (`T.falas`, JSON de palavras **corrigido**), as `chaves` do plano de cenas, o `esconde` e o `rosto.json` do vídeo inteiro (`scripts/rosto.py`). Campos em `parametros.json` → `_como_preencher`.

**Saída.** Sobreposição 1080×1920 com alfa; primeiro e último quadro transparentes. Uma legenda por vídeo. Cores e fontes do `marca.json`.

**Riscos.** Número por extenso só de "dois" em diante ("um/uma" é artigo demais). Número errado na transcrição vira etiqueta errada: confira o JSON de palavras. Ângulo da etiqueta é fixo pela ordem (nada de acaso).

**Som sugerido.** Carimbo ou pop na etiqueta.

**Conferir na folha.** 3 quadros (frase curta, frase longa, palavra-chave) sobre o bruto: nada sobre olhos e boca, a leitura em voz baixa cabe no tempo de cada grupo. Ensaio: `python3 _base/teste_legendas.py --folha` (folha em `_teste/legendas-prumo/folha/`).

**Desligar.** É só não pôr a legenda na cena (ou cobrir o trecho com `esconde`).
