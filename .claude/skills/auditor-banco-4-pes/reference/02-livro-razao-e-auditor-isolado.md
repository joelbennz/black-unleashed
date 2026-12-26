# 02 · Livro-razão de afirmações, mapa de consertos e auditor isolado

## 1. Livro-razão de afirmações (TRU fase 2)

Instrução da AWAI: reler o corpo enfatizando cada afirmação e promessa e garantir que cada uma está sustentada; se não estiver, descobrir como melhorar.

Como montar:
1. Percorra a peça em ordem. Toda frase que afirma um resultado, um fato, uma superioridade ou um prazo é uma afirmação.
2. Registre: nº, texto (até 15 palavras), seção, prova que aparece **perto** dela (mesmo bloco ou o seguinte), tipo de prova, rótulo.
3. Afirmação sem prova próxima = **órfã**. Afirmação com prova só muito depois = "prova distante" (conta 0,5 na cobertura).
4. Cobertura = (provadas + 0,5 × distantes) ÷ total.

| # | Afirmação | Seção | Prova ao lado | Tipo | Rótulo | Status |
|---|---|---|---|---|---|---|
| A1 | … | lead | … | track record | [FATO] | provada |
| A2 | … | mecanismo | — | — | — | órfã |

Destino das órfãs (Palmer/Ford): provar, ou cortar. Prova que não existe nas entradas nunca é escrita; vira pedido ao expert.

## 2. Mapa de consertos por pé

| Pé fraco | Sintoma típico | Material a pedir | Skill que executa |
|---|---|---|---|
| Ideia | lead troca de assunto; oferta não volta à ideia; teste de remoção não muda nada | frase da big idea aprovada, pesquisa de crenças do público | `teste-de-big-idea`, `ideia-por-tras-da-ideia`, `promessa-primaria` |
| Benefício | lista de módulos e horas de aula; promessa abstrata | entrevistas de aluno (o que mudou de verdade), verbatim | `escada-de-beneficios-profundos`, `entrevista-hot-button`, `motor-emocional` |
| Prova | "muitos alunos", número sem fonte, depoimento genérico | prints, notas, histórico de turmas, estudos, depoimento de cético | `arquiteto-de-provas`, `tres-porques-e-especificidade` |
| Credibilidade | expert só citado pelo nome; bio no fim; autoelogio | currículo, clientes atendidos, mídia, 1 terceiro que apresente | `credibilidade-do-expert` |

Ordem de conserto quando há mais de um pé fraco: Ideia ≤ 3 manda voltar à concepção antes de qualquer outra coisa; fora isso, Credibilidade → Prova → Benefício (caso histórico de Ford: o pé que todo mundo supõe que o leitor já conhece).

## 3. Lista padrão "pedir ao expert"

- [ ] Trajetória em números: anos, clientes, turmas, resultados `[com documento]`
- [ ] 1 a 3 pessoas que possam apresentá-lo (cliente, parceiro, veículo) e autorizem citação literal
- [ ] Prints ou relatórios que sustentem cada afirmação órfã
- [ ] Depoimento de alguém que duvidou antes de comprar
- [ ] Menções em mídia, livros, palestras, com link
- [ ] Prova de que sabe ensinar (turmas anteriores, avaliações, método documentado)

## 4. Prompt do auditor isolado (Task)

```
Você é auditor de resposta direta aplicando o Banco de Quatro Pés (Agora/Ford) a uma peça pronta.
Você NÃO escreveu a peça. Não reescreva a peça. Não comente estilo, clareza ou tédio.
Produto/preço/público/consciência: <…>
Material disponível (provas e credenciais reais): <lista com rótulos>
[PEÇA COM SEÇÕES MARCADAS]

Entregue:
1. Ideia em 1 frase + teste de remoção (1ª frase do lead sem a ideia).
2. Livro-razão: toda afirmação, seção, prova ao lado, tipo, rótulo, órfã sim/não; cobertura %.
3. Matriz seção × Ideia/Benefício/Prova/Credibilidade (✓/parcial/✗) com trecho.
4. Scorecard dos 16 subcritérios (I1–I4, B1–B4, P1–P4, C1–C4), nota 0–2 com trecho; soma por pé.
5. Pé mais fraco.
Regras: prova = o produto funciona; credibilidade = quem fala/empresa merece confiança. Não confunda.
Credencial que não está escrita na peça vale zero. Não invente dado.
```

A skill recebe o retorno, aplica a régua (Tabela 3 do SKILL.md) e escreve o esboço de correção. Sem Task: a skill faz os 5 itens sozinha e carimba `[AUTOAVALIADO]` no placar.

## 5. Comparação com o controle do concorrente (opcional)

Rode o mesmo scorecard no controle do concorrente (texto ou transcrição pública) e monte:

| Pé | Nossa peça | Concorrente | Diferença | O que eles fazem que nós não |
|---|---|---|---|---|

Foi exatamente esse movimento (12 meses de promos do concorrente lado a lado) que revelou o 4º pé na Agora.
