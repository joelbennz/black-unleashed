---
tipo: legenda
id: legendas/calma-e-brilho
numero: L12
estado: parametrizada
dono: Vídeo (a legenda é do Editor)
ticket: <id do ticket> (Unleashed v3)
---
# L12 · calma-e-brilho

**O que se vê.** Minúsculas pequenas e calmas (apoio da marca). **De vez em quando** (no grupo com a palavra que o plano marca) a linha vira grande em serifa itálica (**Instrument Serif**, OFL) com **brilhinhos de quatro pontas** em volta (desenho nosso, SVG, na cor `destaque`), que acendem e piscam devagar.

**Quando usar.** Conteúdo leve, lifestyle, criador; o momento grande é a frase de efeito.

**Entrada.** O mesmo arquivo de palavras da `legenda` (`T.falas`, JSON de palavras **corrigido**), as `chaves` do plano de cenas, o `esconde` e o `rosto.json` do vídeo inteiro (`scripts/rosto.py`). Campos em `parametros.json` → `_como_preencher`.

**Saída.** Sobreposição 1080×1920 com alfa; primeiro e último quadro transparentes. Uma legenda por vídeo. Cores e fontes do `marca.json`.

**Riscos.** Só a palavra marcada pelo plano chama a linha grande: use pouco (1 ou 2 por vídeo). Os brilhos ficam em volta da linha, nunca sobem para o rosto (a linha fica abaixo do queixo).

**Som sugerido.** Brilho curto ("tinkle") na linha grande.

**Conferir na folha.** 3 quadros (frase curta, frase longa, palavra-chave) sobre o bruto: nada sobre olhos e boca, a leitura em voz baixa cabe no tempo de cada grupo. Ensaio: `python3 _base/teste_legendas.py --folha` (folha em `_teste/legendas-prumo/folha/`).

**Desligar.** É só não pôr a legenda na cena (ou cobrir o trecho com `esconde`).
