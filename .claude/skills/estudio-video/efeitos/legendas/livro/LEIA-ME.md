---
tipo: legenda
id: legendas/livro
numero: L9
estado: parametrizada
dono: Vídeo (a legenda é do Editor)
ticket: <id do ticket> (Unleashed v3)
---
# L9 · livro

**O que se vê.** Serifa de livro (**Playfair Display**, OFL), branca (o `ink` da marca), em caixa normal, **sem destaque nenhum**: quieta. Fade lento por grupo, abaixo do queixo.

**Quando usar.** Aula, depoimento, conteúdo longo.

**Entrada.** O mesmo arquivo de palavras da `legenda` (`T.falas`, JSON de palavras **corrigido**), as `chaves` do plano de cenas, o `esconde` e o `rosto.json` do vídeo inteiro (`scripts/rosto.py`). Campos em `parametros.json` → `_como_preencher`.

**Saída.** Sobreposição 1080×1920 com alfa; primeiro e último quadro transparentes. Uma legenda por vídeo. Cores e fontes do `marca.json`.

**Riscos.** Sem destaque de propósito: se o plano marcar chaves, elas são ignoradas. Frase longa encolhe até 32 px; se ficar pequena demais, baixe `max_car` no `ritmo`.

**Som sugerido.** Nenhum.

**Conferir na folha.** 3 quadros (frase curta, frase longa, palavra-chave) sobre o bruto: nada sobre olhos e boca, a leitura em voz baixa cabe no tempo de cada grupo. Ensaio: `python3 _base/teste_legendas.py --folha` (folha em `_teste/legendas-prumo/folha/`).

**Desligar.** É só não pôr a legenda na cena (ou cobrir o trecho com `esconde`).
