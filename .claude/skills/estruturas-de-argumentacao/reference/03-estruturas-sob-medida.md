# 03 · Estruturas sob medida (quando 4/5/7/10 não cabe)

Origem: o prompt "Programação GPT" do MCEX (F-05). A lógica do curso foi: pedir 3 estruturas (emocional, lógica, baseada em evidência), dar um exemplo marcado como "não é regra" e depois iterar o tamanho ("amplie para 7", "amplie para 10 mantendo a eficácia", "diminua para 4 mantendo a eficácia"). Aqui a lógica vira procedimento.

## Quando usar

Carrossel de 9 cards, roteiro de 60 s com 6 cortes, sequência de 3 stories, thread de 8 posts, aula com 12 blocos.

## Procedimento

1. **Fixe N** (número de blocos que o formato pede) e a **centralidade** (ação emocional, lógica ou baseada em prova).
2. **Parta da estrutura vizinha** da tabela (N mais próximo).
3. **Para ampliar:** insira pares que mantêm a alternância, na ordem E→P ou L→E, sempre no miolo (nunca mexa na abertura nem no fecho).
4. **Para reduzir:** funda blocos adjacentes do miolo em blocos combinados (ex.: "credibilidade e prova"), preservando abertura e fecho.
5. **Valide** as 4 regras: abertura define a centralidade; sem dois blocos iguais seguidos (exceto fecho combinado); pelo menos 1 de cada letra; fecho com ação.
6. **Gere 3 variantes** e escolha pela que coloca o ativo mais forte do banco na abertura ou no penúltimo bloco.

## Exemplos de derivação

**Carrossel 9 cards, Logos-cêntrico** (base Logos 10, reduzindo 1):
1 L fato chocante (capa) · 2 E fonte · 3 P o que isso faz com você · 4 L por que acontece · 5 E caso real · 6 P o que está em jogo · 7 L o que muda se fizer diferente · 8 E prova do novo jeito · 9 L+P ação (salvar, comentar, link).

**Roteiro 60 s, Pathos-cêntrico, 6 cortes** (base Pathos 5, ampliando 1):
1 P cena (0–3 s) · 2 E quem fala/prova (3–10 s) · 3 L por que acontece (10–25 s) · 4 E print/resultado (25–35 s) · 5 P como fica a vida (35–50 s) · 6 P+CTA (50–60 s). Se o 5 e o 6 ficarem iguais, funda e vire Pathos 5.

**Sequência de 3 stories, Ethos-cêntrica** (base Ethos 4 com fecho em story separado):
Story 1 E print do resultado + L "isso aconteceu porque…" · Story 2 P "se você também…" · Story 3 E+P reafirma a prova + caixinha/link.

## Meta-prompt (versão reescrita para uso em subagente)

"Você é especialista em estruturas de argumentação. Crie 3 estruturas de [N] blocos para provar a tese abaixo, uma de ação emocional, uma lógica e uma baseada em prova, usando ethos, pathos e logos em qualquer ordem, sem dois blocos do mesmo tipo seguidos, abrindo pelo tipo que dá nome à estrutura e fechando com ação. Exemplo apenas para entender o formato, não é regra: [sequência]. Para cada bloco, dê nome, tipo e pergunta-guia. Tese: [tese]. Formato: [formato]."

Depois: "reduza para [N−k] mantendo a eficácia" ou "amplie para [N+k] mantendo a eficácia".
