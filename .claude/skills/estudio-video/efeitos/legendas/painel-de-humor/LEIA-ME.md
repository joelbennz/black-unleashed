---
tipo: legenda
id: legendas/painel-de-humor
numero: L14
estado: parametrizada
dono: Vídeo (a legenda é do Editor)
ticket: <id do ticket> (Unleashed v3)
---
# L14 · painel-de-humor

**O que se vê.** Uma **linha grossa e arredondada** (apoio da marca, peso 800, traço com cantos redondos) com **uma linha fina em itálico embaixo** (**Instrument Serif**, OFL): a 1ª metade do grupo vai na grossa, o resto na fina. Pequenos brilhos de quatro pontas (SVG nosso) em volta. As palavras ainda não ditas ficam apagadas e acendem no tempo delas.

**Quando usar.** Conteúdo de estilo de vida, moodboard, criador.

**Entrada.** O mesmo arquivo de palavras da `legenda` (`T.falas`, JSON de palavras **corrigido**), as `chaves` do plano de cenas, o `esconde` e o `rosto.json` do vídeo inteiro (`scripts/rosto.py`). Campos em `parametros.json` → `_como_preencher`.

**Saída.** Sobreposição 1080×1920 com alfa; primeiro e último quadro transparentes. Uma legenda por vídeo. Cores e fontes do `marca.json`.

**Riscos.** Grupo de 1 palavra: a fina fica vazia (só a grossa). Fonte de apoio já arredondada fica mais macia; sem ela, o traço redondo faz o trabalho.

**Som sugerido.** Pop suave na entrada do grupo.

**Conferir na folha.** 3 quadros (frase curta, frase longa, palavra-chave) sobre o bruto: nada sobre olhos e boca, a leitura em voz baixa cabe no tempo de cada grupo. Ensaio: `python3 _base/teste_legendas.py --folha` (folha em `_teste/legendas-prumo/folha/`).

**Desligar.** É só não pôr a legenda na cena (ou cobrir o trecho com `esconde`).
