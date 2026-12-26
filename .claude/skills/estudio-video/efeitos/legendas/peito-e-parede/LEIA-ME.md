---
tipo: legenda
id: legendas/peito-e-parede
numero: L4
estado: parametrizada
dono: Vídeo (a legenda é do Editor)
ticket: <id do ticket> (Unleashed v3)
---
# L4 · peito-e-parede

**O que se vê.** Minúsculas pesadas sobre o peito, palavra a palavra; **as palavras que o plano marca** vão gigantes **atrás da cabeça**: a palavra gigante fica numa camada por baixo do recorte da pessoa, então a cabeça passa na frente. O recorte só aparece enquanto há palavra gigante.

**Quando usar.** Gancho e frase-chave com câmera parada e fundo limpo atrás da cabeça.

**Entrada.** O mesmo arquivo de palavras da `legenda` (`T.falas`, JSON de palavras **corrigido**), as `chaves` do plano de cenas, o `esconde` e o `rosto.json` do vídeo inteiro (`scripts/rosto.py`). Campos em `parametros.json` → `_como_preencher`.

**Saída.** Sobreposição 1080×1920 com alfa; primeiro e último quadro transparentes. Uma legenda por vídeo. Cores e fontes do `marca.json`.

**Riscos.** **Precisa do recorte** (`$PY scripts/recorte_cena.py $P --cena <id>`, `midia.recorte`) **e de câmera parada**. Sem recorte, ou com `camera_parada: false`, **cai sozinha para L3** (`data-queda` na cena). Recorte ruim (cabelo, mãos) aparece em volta da cabeça enquanto a palavra está atrás: confira na folha. Sem `chaves` no plano, não há palavra gigante (só o peito).

**Som sugerido.** Impacto grave curto na palavra gigante.

**Conferir na folha.** 3 quadros (frase curta, frase longa, palavra-chave) sobre o bruto: nada sobre olhos e boca, a leitura em voz baixa cabe no tempo de cada grupo. Ensaio: `python3 _base/teste_legendas.py --folha` (folha em `_teste/legendas-prumo/folha/`).

**Desligar.** É só não pôr a legenda na cena (ou cobrir o trecho com `esconde`).
