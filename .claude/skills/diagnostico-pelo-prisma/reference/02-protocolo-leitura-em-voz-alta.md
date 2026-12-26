# 02 · Prisma mínimo, leitura em voz alta e auditoria

## 1. Prisma mínimo (quando não existe prisma pronto)

Use só para não travar o diagnóstico. Tudo leva `[INFERÊNCIA]` e o relatório recomenda `prisma-pensa-sente-deseja`.

```markdown
PERSONA ÚNICA: <apelido fictício, idade, situação concreta> · Data: <hoje> · Válido até: <+90 dias>
Fonte: <briefing | voz do cliente | comentários | suposição>

DESEJOS
- Superfície: __
- Médio: __
- Profundo: __

PENSAMENTOS (o que acredita agora sobre o tema)
- __ ("verbatim, se houver")
- __

SENTIMENTOS / NOÇÕES (além de medo e ganância)
| Sentimento | Noção | A favor/contra a peça | Não dizer |
|---|---|---|---|

EMOÇÃO DOMINANTE: __ · SECUNDÁRIA: __
NÍVEL (Conversa Unleashed): Comunicação 1 | Comunicação 2
```

## 2. Prompt do subagente-leitor (pensar em voz alta)

O leitor recebe só o cartão da persona (sem a lista de violações e sem o prisma completo), para não "procurar" defeitos.

```
Você é <apelido>. Abaixo está quem você é e como você está hoje.
<cartão: situação, o que pensa sobre o tema, como se sente, o que quer, como chegou a esta página>

Leia a peça seção por seção. Ao terminar CADA seção, escreva em primeira pessoa, sem filtro:
- Agora eu penso: …
- Agora eu sinto: …
- Agora eu quero: …
- Recuei? (sim/não) Em qual frase? Por quê, em até 20 palavras.
- Vontade de continuar (1 a 4): 1 = paro aqui · 2 = provavelmente paro · 3 = sigo, desconfiada · 4 = sigo com vontade

Não avalie técnica. Não sugira texto. Seja honesta como seria com uma amiga.
Responda em tabela: | Seção | Penso | Sinto | Quero | Recuei? frase | Por quê | Vontade 1–4 |
```

A escala de vontade é a do Peer Review (Agora, BBB1 G3): mede quanto será lido e quão aberta a leitora estará.

## 3. Prompt do auditor (fio principal ou 2º subagente)

```
Você recebe: (a) o prisma completo, (b) a peça fatiada e rotulada E/L/O, (c) a tabela do leitor.
Para cada seção:
1. Escreva o Pensa/Sente/Deseja ESPERADO segundo o prisma (cite o item do prisma).
2. Compare com o que a seção faz e com o que o leitor relatou.
3. Classifique violações V1–V9 (reference/01) com o trecho exato.
4. Meça a pressão 0–3 nas seções O e no CTA.
5. Dê a sintonia 0/1/2 em Pensa, Sente, Deseja, Ordem e pressão (/8).
Regra: um recuo do leitor sem violação identificável é registrado como "recuo sem causa no prisma"
e marcado [A CONFIRMAR]. Uma violação sem recuo do leitor também vale, mas com severidade um nível abaixo.
```

## 4. Checagem da ordem (passo 5)

1. Liste as seções na ordem com o rótulo E, L ou O.
2. Marque a primeira seção E com intensidade ≥ 4 (o 1º clímax emocional).
3. Qualquer L antes desse ponto = V5 (exceto uma frase de credencial curta no lead).
4. Existe ao menos um bloco L entre o último clímax e a oferta? Se não = V6.
5. Alguma O antes do 1º clímax = candidata a V7.

## 5. Medidor de pressão (passo 6), contagem objetiva

| Sinal | Conta |
|---|---|
| Imperativo de compra ("compre", "garanta", "clique") | 1 por ocorrência |
| "Última chance", "só hoje", "acaba agora" | 1 por ocorrência; +2 se não houver data nem motivo |
| Frase de culpa ou vergonha dirigida à leitora | +2 cada |
| Palavras em caixa alta para gritar | 1 por bloco |
| 3+ exclamações seguidas | 1 |

Soma na seção: 0–1 → nível 0 · 2–3 → nível 1 · 4–5 → nível 2 · 6+ ou qualquer culpa → nível 3. Calibração do Arsenal `[INFERÊNCIA]`.

## 6. Reverificação

- Subagente-leitor novo, mesmo cartão, só as seções corrigidas e as vizinhas.
- Mostre a sintonia antes/depois. Se uma seção corrigida não subiu, a violação estava mal diagnosticada: volte ao passo 4 naquela seção.
