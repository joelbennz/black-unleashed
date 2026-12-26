# Legenda

> Módulo da skill `estudio-video` v2. Abra só quando o roteador (`SKILL.md`) mandar. `S`, `PY` e `P` como no roteador.

**Legenda que não repete a peça:** a palavra que a peça na tela já escreve sai da legenda naquele instante, e a que cai a menos de 0,3 s de uma troca também; a legenda some 0,1 s antes da peça que a esconde. Estilo: `"legenda": {"estilo": "forte"}` (padrão, caixa alta com contorno de 10 px) ou `"discreto"` (menor, sem caixa alta, fundo leve; continua durante o lettering só com as palavras que não estão escritas grandes).

**Legenda (automática):** frase termina em pausa de mais de 0,6 s ou em pontuação; dentro dela, o menor número de telas com até 3 palavras e 14 letras, evitando palavra sozinha e tela terminando em artigo, preposição, "não" ou "R$", e quebrando onde a pessoa respira. Nunca duas telas ao mesmo tempo; mínimo de 0,35 s. Altura por trecho: queixo + 300 px, entre y 1100 e 1400 (1290 sem rosto), repetindo a anterior se a diferença for menor que 40 px e desviando para 1420/1120 se bater no rosto ou numa peça (números em `cenas/estilo-padrao.json`).

**Caminho direção (criativo):** a legenda é desenhada pelo `D.prepara_legenda(esconde, tam, fonte, on, off, stroke)` do arquivo de direção; o `"legenda"` do `plano.json` não vale ali. Para "mais discreta": `tam` menor (ex.: 52 em vez de 66), `stroke` menor e `on` mais perto do `off`.


**VSL de venda:** 1 linha, fonte de apoio 700, 44 px, top 1470, até 5 palavras, a palavra mais longa na cor de destaque, quebra em pausa > 0,3 s ou pontuação. Antes do render, conferir palavra a palavra contra o áudio: o reconhecimento inverte a ordem em pausa e come palavras curtas ("não", "de", "eu", "pro"); nome do produto sempre corrigido. A legenda é do Editor, nunca da Página.
