# Biblioteca utility (7 famílias)

Fonte: swipe "Modelo de msgs utility aprovadas" (MCEX, extração 05 F-16; texto bruto conferido; créditos no doc a Gabriel Ramalho). Os esqueletos abaixo são reescritos pela skill a partir da lógica da fonte; não são transcrição. O exemplo usa o caso FICTÍCIO "Semana da Marcenaria em Casa" (Rafa Toledo).

## O que a fonte ensina

1. Utility que passa fala como **secretaria do evento**, não como vendedor: confirma, lembra, instrui.
2. **Canal** como destino: "canal com atualizações, instruções e tudo que você precisa para as próximas etapas" justifica o clique sem prometer nada.
3. **Assinatura do expert** dá tom pessoal sem adjetivo de venda.
4. **Horário exato e quebrado** ("19h59 em ponto") lembra compromisso marcado.
5. **No máximo 1 promessa curta** no fim da mensagem de aula ("nela você vai…").
6. A fonte relata que ~95 % desses modelos foram reclassificados para marketing na criação e que > 90 % voltaram para utility após pedido de revisão no painel `[REFERÊNCIA DA FONTE, sem data; processo atual A CONFIRMAR na documentação da Meta]`.

## Famílias

### 1 · Confirmação de vaga
Momento: logo após a inscrição. Variáveis: nome, evento.
```
*Sua vaga para a {{1}} foi confirmada.*
Para facilitar sua participação, criamos um canal com as atualizações e as instruções de cada etapa.
Clique abaixo para entrar no canal.
Rafa Toledo
[Botão URL: Entrar no canal]
```
Variação: com nome no início ("Opa, {{1}}! Rafa aqui.") e evento na linha seguinte (evita corpo começando com variável `[A CONFIRMAR]`).

### 2 · Lembrete D-2 e D0
```
*Lembrete:* a {{1}} começa {{2}} e sua vaga está confirmada e reservada.
Para entrar no canal e receber as instruções e atualizações, clique no botão abaixo.
Rafa Toledo
```
{{2}} = "em 2 dias, na segunda-feira" ou "hoje".

### 3 · Convite a alunos (evento exclusivo)
```
Opa, {{1}}! Você foi convidado para o encontro de {{2}} anos da Oficina do Rafa.
Preparamos {{3}} aulas ao vivo entre {{4}}, com conteúdo inédito para alunos.
Para acompanhar, acesse o grupo pelo botão abaixo.
Rafa Toledo
```
Risco: médio ("convidado", "inédito"). Alternativa de menor risco: "Você está inscrito no encontro de alunos…" quando a inscrição for automática para alunos `[A CONFIRMAR se houve opt-in]`.

### 4 · Recuperação de quem não entrou no canal
```
Opa, {{1}}! Rafa aqui.
Ontem avisei que sua vaga na {{2}} está confirmada. Vi que você ainda não entrou no canal onde vão os links, materiais e instruções.
Para entrar, clique abaixo. As aulas começam {{3}} e te espero lá.
```

### 5 · Lembrete de aula (manhã)
```
Opa, Rafa aqui.
Lembrete: você está inscrito na {{1}}. A aula {{2}} é hoje às {{3}} em ponto.
É um aviso para você se organizar e chegar com papel e caneta.
Se quiser o lembrete 20 minutos antes, clique no botão.
[Botão resposta rápida: Quero o lembrete]
```
O clique abre a janela de 24 h `[A CONFIRMAR]`: o lembrete de 20 min sai como mensagem livre.

### 6 · Aula começando
```
Opa, Rafa aqui. Em instantes começa a {{1}} da *{{2}}*. Seu cadastro está aprovado.
*Lembrete:* começa às {{3}}. Aqui está o link direto da aula.
Nela você vai ver {{4}}.
[Botão URL: Assistir]
```
Fechos de {{4}} da fonte (escolher 1, sempre verdadeiro):
- benefício direto ("as 4 ferramentas que bastam para começar");
- continuidade ("o que mais perguntaram no chat ontem");
- conquista sem barreira ("como montar a primeira peça sem serra de bancada");
- "mesmo que" ("o que fazer para montar a bancada mesmo que more em apartamento");
- sem fecho (risco mais baixo).
"Não terá replay": conferir com o dono.

### 7 · Aula extra
Igual às famílias 5 e 6, com "aula extra" e o tema. Usar quando o evento ganha sessão adicional (repeteco, tira-dúvidas).

## Léxico

| Ajuda a passar como utility | Eleva o risco de marketing |
|---|---|
| confirmada, reservada, cadastro aprovado | desconto, oferta, promoção, condição especial |
| lembrete, hoje, às [hora] em ponto | garanta, aproveite, imperdível, última chance |
| canal, instruções, atualizações, materiais | vagas limitadas, só hoje, preço |
| link direto, acesso | bônus, compre, inscreva-se já |
| assinatura do expert | adjetivos de exaltação, exclamação em série |

## Checklist por template utility

- [ ] Responde a uma ação da pessoa (inscrição, cadastro, compra)
- [ ] Nenhum termo da coluna da direita
- [ ] No máximo 1 promessa curta
- [ ] Horário e "replay" conferidos com o dono
- [ ] Variáveis com exemplo, sem começar ou terminar o corpo com variável `[A CONFIRMAR]`
- [ ] Botão de logística (entrar, assistir, lembrete)
