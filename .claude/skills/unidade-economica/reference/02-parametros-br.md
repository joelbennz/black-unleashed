# 02 · Parâmetros BR editáveis: taxas de plataforma, imposto e a conta do low ticket

> **Aviso obrigatório em toda saída:** taxas e alíquotas abaixo são PARÂMETROS com data. Plataformas mudam preço, plano e condição de parcelamento sem aviso; alíquota depende de CNAE, anexo, Fator R e faturamento dos últimos 12 meses. Conferir na página oficial da plataforma e com o contador antes de usar o número para decidir verba.

## 1. Taxas por venda (consulta em 2027-10-22)

Base: levantamento público de terceiros datado de out/2027 e comparativos de 2027, cruzados entre si. Onde as fontes divergem, as duas leituras aparecem. Status de todas as linhas: `[PARÂMETRO · A CONFIRMAR NA PÁGINA OFICIAL]`.

| Plataforma | Taxa padrão por venda (produto digital, BR) | Divergência encontrada | Observações |
|---|---|---|---|
| Hotmart | 9,9 % + R$ 1,00 | um levantamento usa 9,9 % + R$ 2,49 (custo fixo muda com o uso do player de vídeo) | maior programa de afiliados; juros do parcelamento em geral repassados ao comprador |
| Kiwify | 8,99 % + R$ 2,49 | um guia cita 4,99 % (provável plano ou condição específica) | taxa intermediária |
| Eduzz | 4,9 % + R$ 2,49 (venda direta) | 8,9 % + R$ 2,49 via afiliado; artigo antigo cita R$ 1,00 de fixo | taxa extra em venda internacional |

O que a taxa padrão NÃO inclui: imposto, juros de parcelamento (quando o produtor absorve), antecipação de recebíveis, taxa de saque, comissão de afiliado, coprodução. Quando o produtor oferece "parcelamento sem juros", o custo do parcelamento sai do produtor: pedir a tabela da plataforma e somar.

**Order bump e taxa fixa:** o bump costuma entrar na mesma transação do produto principal; a taxa percentual incide sobre ele e a fixa, em geral, uma vez por transação. Upsell de 1 clique costuma ser uma transação nova (nova taxa fixa). `[A CONFIRMAR por plataforma]`

## 2. Imposto (faixas de referência, não é consultoria tributária)

| Regime | Alíquota de referência para a conta | Nota |
|---|---|---|
| Simples Nacional, Anexo III, 1ª faixa | 6 % | infoproduto pode cair no III ou no V conforme CNAE e Fator R |
| Simples Nacional, Anexo V, 1ª faixa | 15,5 % | sem Fator R ≥ 28 % muitos produtores ficam aqui |
| Lucro Presumido | ~13 % a 17 % sobre a receita (PIS, Cofins, IRPJ, CSLL, ISS) | depende do município e da atividade |
| MEI | DAS fixo mensal, não percentual | a maior parte das atividades de infoproduto não é permitida no MEI; confirmar CNAE |
| Pessoa física | carnê-leão progressivo | não recomendado para operação com tráfego |

**Nota sobre a fonte:** o doc de low ticket usa "MEI 6 % / Simples 16 %". O 6 % corresponde à 1ª faixa do Simples Anexo III e os ~16 % se aproximam do Anexo V; MEI paga valor fixo. Por isso a skill usa os anexos e não o MEI.

## 3. A conta (DRV F35, explicitada)

```
Preço                                 P
− taxa plataforma                     P × t% + fixo
− imposto                             P × i%
= preço líquido                       L
CAC de lucro        (regra de ouro)   0,5 × L
CAC de empate       (front empata)    L − margem de segurança (10 % de P)
Conversão mínima    (clique→compra)   CPC ÷ CAC escolhido
Com back-end D0:
  líquido médio por comprador  = L + adesão_bump × L_bump + adesão_upsell × L_upsell
  CAC de empate com back-end   = líquido médio − margem
```

**Coerência com os números da fonte.** A fonte afirma "CAC máx. 50 % do preço líquido" e, ao mesmo tempo, "conversão mínima 5 % com CPC R$ 1" e "meta CAC R$ 12 → conversão ~5,4 %". Pela fórmula, CAC R$ 12 com CPC R$ 1 exige 8,3 %. Os 5–5,4 % só fecham com CAC ≈ R$ 18,50, que é o CAC de EMPATE de um LT de R$ 27 (líquido ≈ R$ 20,50 − margem R$ 2,70 ≈ R$ 17,80 → 5,6 %). Leitura adotada: **5 % é o piso de viabilidade do front empatando; 50 % do líquido é a meta para o LT lucrar sozinho.** Sempre declarar qual régua governa a decisão.

## 4. Tabela pronta, LT de R$ 27 (Simples III 6 %, consulta out/2027)

| Plataforma | Líquido | CAC de lucro (50 %) | CAC de empate | Conv. mín. lucro, CPC R$ 1 | Conv. mín. empate, CPC R$ 1 |
|---|---|---|---|---|---|
| Hotmart (9,9 % + R$ 1,00) | R$ 21,71 | R$ 10,86 | R$ 19,01 | 9,2 % | 5,3 % |
| Kiwify (8,99 % + R$ 2,49) | R$ 20,46 | R$ 10,23 | R$ 17,76 | 9,8 % | 5,6 % |
| Eduzz direta (4,9 % + R$ 2,49) | R$ 21,57 | R$ 10,79 | R$ 18,87 | 9,3 % | 5,3 % |

Mesmo LT no Simples Anexo V (15,5 %), Kiwify: líquido R$ 17,90 → CAC de lucro R$ 8,95.

Sensibilidade a CPC (Kiwify, Simples III): conversão mínima para CAC de lucro = 5,9 % (CPC R$ 0,60) · 7,8 % (R$ 0,80) · 9,8 % (R$ 1,00) · 14,7 % (R$ 1,50). Para empate com bump R$ 17 a 30 % e upsell R$ 97 a 8 %: 2,1 % · 2,8 % · 3,5 % · 5,3 %.

## 5. Como atualizar este arquivo

1. Abrir a página oficial de taxas de cada plataforma.
2. Trocar a linha e a data no topo.
3. Recalcular a tabela 4 (a conta está na seção 3).
4. Registrar a fonte (URL oficial) e a data na linha.
