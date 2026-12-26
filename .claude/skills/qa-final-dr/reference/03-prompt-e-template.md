# 03 · Prompt do auditor isolado e template completo do relatório

## 1. Prompt do subagente auditor (Task)

```
Você é auditor de copy de resposta direta. Não escreveu esta peça e não sabe quem escreveu.
Sua tarefa é verificar itens, não elogiar nem reescrever.

Contexto: formato __ · canal __ · público __ (consciência __) · oferta __ · nicho regulado: __

Itens a auditar: <cole só os itens aplicáveis de reference/01 e reference/02, com as âncoras>

Para CADA item responda:
- nota: S (2), P (1), N (0) ou NA
- evidência: trecho literal entre aspas; se N, descreva exatamente o que falta e onde deveria estar
- se NA: por que não se aplica a este formato

Regras:
- Sem trecho, não existe S.
- Não invente o que não está na peça (prazo, prova, bônus): marque como ausente.
- Liste também, à parte, toda afirmação factual da peça (números, resultados, depoimentos, estudos)
  com a prova que aparece ao lado dela ou "sem prova".

Responda só nas tabelas:
| Item | Nota | Evidência / ausência | Observação curta |
| Afirmação factual | Trecho | Prova na peça |

<peça>
```

## 2. Prompt de reauditoria (subagente novo)

```
Audite somente estes itens: <lista>, nesta versão da peça. Mesmas regras e âncoras.
Você não viu a versão anterior.
```

## 3. Cálculo do Índice QA

```
Para cada módulo m aplicável:
  pct(m) = pontos(m) / (2 × itens_aplicáveis(m))
Índice = Σ peso(m) × pct(m) / Σ peso(m) × 100
Pesos: M1 30 · M2 20 · M3 25 · M4 10 · M5 15 (M6 não pontua)
Módulo 100% NA sai do numerador e do denominador.
```

Exemplo sem M5: pesos aplicáveis = 85. Exemplo de anúncio estático com M2 reduzido: todos os 5 módulos entram, M2 com 7 itens.

## 4. Template completo do relatório

```markdown
# QA final DR · <projeto> · <peça> · <data> · [AUDITOR ISOLADO | AUTOAVALIADO]

## Ficha
Formato: __ · Canal: __ · Tamanho: __ palavras / __ min
Público: __ · Consciência: __ · Tráfego: __
Oferta: preço __ · parcelamento __ · entrega __ · bônus __ · garantia __ · prazo __
Nicho regulado: S/N (qual)
Portão 1: lead __ no Peer Review (fonte) · Live Read: __ · CUB: __

## Placar
| Módulo | Itens aplicáveis | Pontos | % | Peso |
|---|---|---|---|---|
| M1 · 12 de Ford | | | | 30 |
| M2 · AWAI 11 + 10 | | | | 20 |
| M3 · Coerência DR | | | | 25 |
| M4 · HGL | | | | 10 |
| M5 · Ogilvy | | | | 15 |
Índice QA: __
Bloqueantes: B2 __ · B3 __ · B5 __ · Observações (não reprovam): B1 __ · B4 __ · B6 __
Veredito: REPROVADO | CORRIGIR | VOLTAR À ESTRUTURA | APROVADO PARA PORTÕES FINAIS

## Afirmações factuais
| Afirmação | Trecho | Prova na peça | Status |

## Itens
| Item | Pergunta | Nota | Evidência | Correção |

## Top 10 correções (ordem de impacto)
1. [B?/lead/oferta/CTA/prova/resto] Onde: __ · Antes: "__" · Depois: "__" · Criado: [INVENTADO] __

## Reauditoria
| Item | Antes | Depois |
Índice: __ → __ · Bloqueantes restantes: __

## Triagem de saída (M6)
| Cód. | Trecho | Encaminhar |

## Acabamento (não segura o selo)
1. anti-ia · status · data · alterações feitas
2. revisão de risco do copy-unleashed (opcional, só se o dono pedir) · provas a guardar antes de subir

## Selo
PUBLICÁVEL | PUBLICÁVEL COM RESSALVA (descrever e registrar aceite da pessoa) | BLOQUEADO (motivo)
```

## 5. Regras de prioridade das correções

1. Bloqueantes (B2, B3, B5), na ordem em que aparecem na peça.
2. Lead e headline (M1.1, M2.1, M2.7, M2.13).
3. Oferta, garantia e pedido (M1.8, M1.10, M1.11, M1.12, M3.1).
4. CTA e urgência (M1.9, M3.3, M3.8).
5. Prova e credibilidade (M1.2, M1.4).
6. Estrutura, densidade e estilo (resto).

Dentro do mesmo nível, primeiro o que aparece mais cedo na peça: cada leitor perdido no topo não chega ao resto.
