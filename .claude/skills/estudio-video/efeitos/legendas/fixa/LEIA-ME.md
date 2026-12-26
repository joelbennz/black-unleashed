---
tipo: legenda
id: legendas/fixa
numero: L1
estado: parametrizada
dono: Vídeo (a legenda é do Editor)
ticket: <id do ticket> (Unleashed v3)
---
# L1 · fixa

**O que se vê.** Uma linha de sans grossa e limpa (fonte `apoio` da marca, peso 800), **sempre no mesmo ponto do quadro**: o ponto sai do queixo mais baixo do vídeo inteiro (o `rosto.json` resume o vídeo), então a legenda não pula de lugar entre frases. Grupos de até 5 palavras, troca seca; palavra-chave em `destaque` (ou `degrade`).

**Quando usar.** Reel falado comum, quando a legenda deve sumir na leitura e não disputar com a pessoa.

**Entrada.** O mesmo arquivo de palavras da `legenda` (`T.falas`, JSON de palavras **corrigido**), as `chaves` do plano de cenas, o `esconde` e o `rosto.json` do vídeo inteiro (`scripts/rosto.py`). Campos em `parametros.json` → `_como_preencher`.

**Saída.** Sobreposição 1080×1920 com alfa; primeiro e último quadro transparentes. Uma legenda por vídeo. Cores e fontes do `marca.json`.

**Riscos.** Pessoa que se mexe muito para baixo: o ponto fica baixo para o vídeo todo; se passar do fim da zona segura, a linha cola no fim dela (y 1530). Frase com palavra muito longa: a linha encolhe até 70% para caber.

**Som sugerido.** Nenhum.

**Conferir na folha.** 3 quadros (frase curta, frase longa, palavra-chave) sobre o bruto: nada sobre olhos e boca, a leitura em voz baixa cabe no tempo de cada grupo. Ensaio: `python3 _base/teste_legendas.py --folha` (folha em `_teste/legendas-prumo/folha/`).

**Desligar.** É só não pôr a legenda na cena (ou cobrir o trecho com `esconde`).
