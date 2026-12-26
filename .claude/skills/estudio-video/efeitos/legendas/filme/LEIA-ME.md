---
tipo: legenda
id: legendas/filme
numero: L10
estado: parametrizada
dono: Vídeo (a legenda é do Editor)
ticket: <id do ticket> (Unleashed v3)
---
# L10 · filme

**O que se vê.** Legenda de cinema em serifa itálica (**Instrument Serif**, OFL), **baixa no quadro**, em tom quente: o `ink` da marca puxado para a cor mais quente que ela tem (nenhuma cor de fora). Linha única embaixo; a frase entra inteira, **nada de palavra a palavra**.

**Quando usar.** Vídeo de clima, história, depoimento com cara de filme.

**Entrada.** O mesmo arquivo de palavras da `legenda` (`T.falas`, JSON de palavras **corrigido**), as `chaves` do plano de cenas, o `esconde` e o `rosto.json` do vídeo inteiro (`scripts/rosto.py`). Campos em `parametros.json` → `_como_preencher`.

**Saída.** Sobreposição 1080×1920 com alfa; primeiro e último quadro transparentes. Uma legenda por vídeo. Cores e fontes do `marca.json`.

**Riscos.** Marca sem nenhuma cor quente: o tom fica quase o `ink` (troque por `cor`). Queixo muito baixo: a linha sobe para logo abaixo dele e encosta no fim da zona segura.

**Som sugerido.** Nenhum.

**Conferir na folha.** 3 quadros (frase curta, frase longa, palavra-chave) sobre o bruto: nada sobre olhos e boca, a leitura em voz baixa cabe no tempo de cada grupo. Ensaio: `python3 _base/teste_legendas.py --folha` (folha em `_teste/legendas-prumo/folha/`).

**Desligar.** É só não pôr a legenda na cena (ou cobrir o trecho com `esconde`).
