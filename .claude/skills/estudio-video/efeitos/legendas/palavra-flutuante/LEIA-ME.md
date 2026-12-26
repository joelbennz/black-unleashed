---
tipo: legenda
id: legendas/palavra-flutuante
numero: L15
estado: parametrizada
dono: Vídeo (a legenda é do Editor)
ticket: <id do ticket> (Unleashed v3)
---
# L15 · palavra-flutuante

**O que se vê.** **Uma palavra por vez**, com brilho suave, **acima da cabeça**, embaixo de um **título em letra de mão** (**Caveat**, OFL) que fica o vídeo todo. O título vem da **copy aprovada** (`titulo`).

**Quando usar.** Plano aberto com céu ou parede livre acima da cabeça.

**Entrada.** O mesmo arquivo de palavras da `legenda` (`T.falas`, JSON de palavras **corrigido**), as `chaves` do plano de cenas, o `esconde` e o `rosto.json` do vídeo inteiro (`scripts/rosto.py`). Campos em `parametros.json` → `_como_preencher`.

**Saída.** Sobreposição 1080×1920 com alfa; primeiro e último quadro transparentes. Uma legenda por vídeo. Cores e fontes do `marca.json`.

**Riscos.** **Precisa de espaço acima da cabeça** (padrão ~230 px entre o topo da zona segura e o topo da cabeça). **Sem espaço, cai sozinha para L3** (`data-queda` na cena), sem título. Pessoa que sobe a cabeça no vídeo: o `rosto.json` do vídeo inteiro já usa o topo mais alto.

**Som sugerido.** Nenhum.

**Conferir na folha.** 3 quadros (frase curta, frase longa, palavra-chave) sobre o bruto: nada sobre olhos e boca, a leitura em voz baixa cabe no tempo de cada grupo. Ensaio: `python3 _base/teste_legendas.py --folha` (folha em `_teste/legendas-prumo/folha/`).

**Desligar.** É só não pôr a legenda na cena (ou cobrir o trecho com `esconde`).
