---
tipo: legenda
id: legendas/discreta
numero: L8
estado: parametrizada
dono: Vídeo (a legenda é do Editor)
ticket: <id do ticket> (Unleashed v3)
---
# L8 · discreta

**O que se vê.** Legenda pequena e calma embaixo (fonte `apoio`, fade curto por grupo, sem pulo) e um **título fixo numa pílula no alto** durante o vídeo todo. O título vem da **copy aprovada** (`titulo`, o tema do vídeo); sem título aprovado, a pílula não entra.

**Quando usar.** Aula, explicação, conteúdo longo; quando o tema precisa ficar na tela o tempo todo.

**Entrada.** O mesmo arquivo de palavras da `legenda` (`T.falas`, JSON de palavras **corrigido**), as `chaves` do plano de cenas, o `esconde` e o `rosto.json` do vídeo inteiro (`scripts/rosto.py`). Campos em `parametros.json` → `_como_preencher`.

**Saída.** Sobreposição 1080×1920 com alfa; primeiro e último quadro transparentes. Uma legenda por vídeo. Cores e fontes do `marca.json`.

**Riscos.** A pílula fica no topo da zona segura: em close com a cabeça muito alta ela pode encostar no cabelo (nunca nos olhos; confira na folha). Palavra-chave só a que o plano marca.

**Som sugerido.** Nenhum.

**Conferir na folha.** 3 quadros (frase curta, frase longa, palavra-chave) sobre o bruto: nada sobre olhos e boca, a leitura em voz baixa cabe no tempo de cada grupo. Ensaio: `python3 _base/teste_legendas.py --folha` (folha em `_teste/legendas-prumo/folha/`).

**Desligar.** É só não pôr a legenda na cena (ou cobrir o trecho com `esconde`).
