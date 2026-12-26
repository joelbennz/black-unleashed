---
tipo: legenda
id: legendas/minuscula-gigante
numero: L3
estado: parametrizada
dono: Vídeo (a legenda é do Editor)
ticket: <id do ticket> (Unleashed v3)
---
# L3 · minuscula-gigante

**O que se vê.** Minúsculas enormes e apertadas (fonte `titulo`, peso 800), **no máximo 3 palavras** na tela, ocupando a largura da zona segura, abaixo do queixo. O grupo quebra pela respiração da fala (pausa curta); as palavras ainda não ditas ficam meio apagadas e acendem no tempo delas. Palavra-chave em `destaque`.

**Quando usar.** Reel de ritmo, frase de efeito. É também a **queda** do L4 e do L15 quando o bruto não serve.

**Entrada.** O mesmo arquivo de palavras da `legenda` (`T.falas`, JSON de palavras **corrigido**), as `chaves` do plano de cenas, o `esconde` e o `rosto.json` do vídeo inteiro (`scripts/rosto.py`). Campos em `parametros.json` → `_como_preencher`.

**Saída.** Sobreposição 1080×1920 com alfa; primeiro e último quadro transparentes. Uma legenda por vídeo. Cores e fontes do `marca.json`.

**Riscos.** Close com o queixo muito baixo: sobra pouco espaço e a linha encosta no fim da zona segura. Palavra muito longa encolhe até ~96 px.

**Som sugerido.** Nenhum (o peso da letra já marca).

**Conferir na folha.** 3 quadros (frase curta, frase longa, palavra-chave) sobre o bruto: nada sobre olhos e boca, a leitura em voz baixa cabe no tempo de cada grupo. Ensaio: `python3 _base/teste_legendas.py --folha` (folha em `_teste/legendas-prumo/folha/`).

**Desligar.** É só não pôr a legenda na cena (ou cobrir o trecho com `esconde`).
