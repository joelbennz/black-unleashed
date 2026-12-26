---
tipo: legenda
id: legendas/vazada
numero: L5
estado: parametrizada
dono: Vídeo (a legenda é do Editor)
ticket: <id do ticket> (Unleashed v3)
---
# L5 · vazada

**O que se vê.** Caixa-alta alta e condensada (fonte `titulo`, estreitada quando a fonte deixa); **a palavra que importa aparece só com o contorno** (vazada), em traço grosso em `destaque`, com uma sombra escura colada ao traço para ler sobre fundo claro. Cada palavra sobe no tempo dela.

**Quando usar.** Reel de energia, nicho fitness e esporte; frase com uma palavra que deve saltar.

**Entrada.** O mesmo arquivo de palavras da `legenda` (`T.falas`, JSON de palavras **corrigido**), as `chaves` do plano de cenas, o `esconde` e o `rosto.json` do vídeo inteiro (`scripts/rosto.py`). Campos em `parametros.json` → `_como_preencher`.

**Saída.** Sobreposição 1080×1920 com alfa; primeiro e último quadro transparentes. Uma legenda por vídeo. Cores e fontes do `marca.json`.

**Riscos.** Fonte de título fina demais deixa o contorno fraco: o traço tem no mínimo 4 px. Fundo cheio de detalhe atrás da palavra vazada: confira a leitura na folha.

**Som sugerido.** Pop curto na palavra vazada.

**Conferir na folha.** 3 quadros (frase curta, frase longa, palavra-chave) sobre o bruto: nada sobre olhos e boca, a leitura em voz baixa cabe no tempo de cada grupo. Ensaio: `python3 _base/teste_legendas.py --folha` (folha em `_teste/legendas-prumo/folha/`).

**Desligar.** É só não pôr a legenda na cena (ou cobrir o trecho com `esconde`).
