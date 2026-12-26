---
tipo: legenda
id: legendas/prompt
numero: L7
estado: parametrizada
dono: Vídeo (a legenda é do Editor)
ticket: <id do ticket> (Unleashed v3)
---
# L7 · prompt

**O que se vê.** A frase entra **digitada** num campo de prompt, em fonte de código (**JetBrains Mono**, OFL), letra a letra no tempo de cada palavra, com cursor piscando no fim. A palavra que o plano marca entra **grande em serifa itálica** (**Instrument Serif**, OFL) em `destaque`, logo abaixo do campo.

**Quando usar.** Nicho IA e tecnologia; vídeo que fala de ferramenta, automação, prompt.

**Entrada.** O mesmo arquivo de palavras da `legenda` (`T.falas`, JSON de palavras **corrigido**), as `chaves` do plano de cenas, o `esconde` e o `rosto.json` do vídeo inteiro (`scripts/rosto.py`). Campos em `parametros.json` → `_como_preencher`.

**Saída.** Sobreposição 1080×1920 com alfa; primeiro e último quadro transparentes. Uma legenda por vídeo. Cores e fontes do `marca.json`.

**Riscos.** As duas fontes vêm de `fontes/` pelo `fontes_estilo` (licenças em `licencas/`). Fala muito corrida: a digitação de cada palavra cabe no tempo dela (no máximo 0,3 s). Até 6 palavras por campo.

**Som sugerido.** Teclado bem baixo opcional (som do Editor).

**Conferir na folha.** 3 quadros (frase curta, frase longa, palavra-chave) sobre o bruto: nada sobre olhos e boca, a leitura em voz baixa cabe no tempo de cada grupo. Ensaio: `python3 _base/teste_legendas.py --folha` (folha em `_teste/legendas-prumo/folha/`).

**Desligar.** É só não pôr a legenda na cena (ou cobrir o trecho com `esconde`).
