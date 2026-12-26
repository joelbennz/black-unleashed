---
tipo: legenda
id: legendas/placa
numero: L2
estado: parametrizada
dono: Vídeo (a legenda é do Editor)
ticket: <id do ticket> (Unleashed v3)
---
# L2 · placa

**O que se vê.** Letras largas em caixa-alta sobre uma placa escura fosca (vidro escuro, com o raio da marca), logo abaixo do queixo. As palavras do grupo ficam apagadas e cada uma **acende** no tempo em que é falada; a palavra-chave acende em `destaque`, com o brilho da marca.

**Quando usar.** Fundo muito movimentado ou claro, onde texto solto não lê; reels de tom institucional.

**Entrada.** O mesmo arquivo de palavras da `legenda` (`T.falas`, JSON de palavras **corrigido**), as `chaves` do plano de cenas, o `esconde` e o `rosto.json` do vídeo inteiro (`scripts/rosto.py`). Campos em `parametros.json` → `_como_preencher`.

**Saída.** Sobreposição 1080×1920 com alfa; primeiro e último quadro transparentes. Uma legenda por vídeo. Cores e fontes do `marca.json`.

**Riscos.** A placa nunca cobre a boca (fica abaixo do queixo do vídeo inteiro). Num quadro de sobreposição a placa não desfoca o bruto (o vidro é escuro e quase opaco); se pedirem vidro de verdade, é efeito de cena cheia. Até 4 palavras por placa.

**Som sugerido.** Tique bem baixo opcional na troca de placa.

**Conferir na folha.** 3 quadros (frase curta, frase longa, palavra-chave) sobre o bruto: nada sobre olhos e boca, a leitura em voz baixa cabe no tempo de cada grupo. Ensaio: `python3 _base/teste_legendas.py --folha` (folha em `_teste/legendas-prumo/folha/`).

**Desligar.** É só não pôr a legenda na cena (ou cobrir o trecho com `esconde`).
