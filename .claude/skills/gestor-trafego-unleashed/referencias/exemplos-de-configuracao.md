---
status: em-revisao
ticket: <id do ticket>
fonte: passo-a-passo.md (valores vistos na tela da aula; conta em USD)
---

# Exemplos de configuração (valores exatos da aula)

> A conta da aula está em **USD**. Os valores são exemplo de proporção, não meta. Toda criação sai com `status: PAUSED` e ok do dono (SKILL.md, seção 0).

## 1. Campanha Bid Cap (`CA - R1 B - 05/10`, aberta em Editar) · aula 10:25

| Campo | Valor |
|---|---|
| Tipo de compra | `Leilão` |
| Objetivo da campanha | `Vendas` |
| Orçamento | `Advantage+ ativado` · `Orçamento da campanha` |
| Orçamento diário | `$ 1.573,42 USD` |
| Estratégia de lance da campanha | `Limite de lance` |
| Tipo de veiculação | `Padrão` |
| Painel | `Campanha de vendas Advantage+`: `Ativado` |
| Conjuntos | 14 (`01` a `14`); 2 a 4 anúncios nos conjuntos 10 a 14, os únicos abertos; só o `10` fez volume (24 compras, $ 2.492,88) |

## 2. Conjunto da Bid Cap (conjuntos `14`, `11`, `12`) · aula 10:38-13:40

| Campo | Valor |
|---|---|
| Local da conversão | `Site` |
| Meta de desempenho | `Maximizar o número de conversões` |
| Conjunto de dados | `<pixel da conta>` |
| Evento de conversão | `Comprar` |
| Modelo de atribuição | `Padrão` (não muda depois de publicar) |
| Limite de lance | `$ 100,00 USD` (14 e 11) · `$ 150,00 USD` (12) |
| Regras de valor | `Indisponível` com limite de lance |
| Criativo dinâmico | presente |
| Anúncio em vídeo ao vivo | `Desativado` |
| Estratégia de ciclo de vida do cliente | `Obter conversões de todos os públicos` (no 14) · alternativa `Conquiste novos clientes` |
| Regras de valor para o ciclo de vida | `Habilitado: não` |
| Localizações | `Inclusão: Brasil` |
| Idade mínima | `18` |
| Exclusões de público personalizado | `seguidores <expert> 365D` |
| Status da instalação do app | `Qualquer pessoa` |
| Idiomas | `Todos os idiomas` |
| Sugira um público | ligado (Advantage+) |
| Programação | início definido, sem data de término |

### No conector (`ads_create_ad_set`, rascunho para mostrar no ticket)
*Proposta da skill, não vem da aula:* tradução dos campos da tela para a API.
```
status: PAUSED
optimization_goal: OFFSITE_CONVERSIONS
billing_event: IMPRESSIONS
bid_strategy: LOWEST_COST_WITH_BID_CAP   # "Limite de lance"
bid_amount: <CPA máximo em centavos, < 50% do ticket líquido>
promoted_object: { pixel_id: <pixel>, custom_event_type: PURCHASE }
targeting: { geo_locations: { countries: [BR] }, age_min: 18,
             excluded_custom_audiences: [<seguidores do expert 365D>] }
```
Confira os nomes exatos dos campos com `ads_get_field_context` antes de criar.

## 3. Campanhas de referência (período 20 a 23/10) · aula 03:13, 08:52, 22:37

| Campanha | Estrutura | Orçamento diário | Resultado |
|---|---|---|---|
| `CA - P1 - 12/10` (prospecção, teste) | 1 conjunto ativo, 3 anúncios | `$ 3.019,51` | campeão: 64 compras · $ 77,64/compra · gasto $ 4.969,00 · CPM $ 7,97 · CPC $ 0,34 · CTR 2,31% · 642 IC; os outros 2 gastaram $ 0,53 e $ 0,08 (mantidos: bússola) |
| `CA - P2 - 19/10` (teste) | 1 conjunto, 2 anúncios | `$ 179,15` | campanha: 9 compras a $ 201,64 · gasto $ 1.814,77 · anúncio 1: 4 compras a $ 83,08, CPM $ 1,71, CPC $ 0,72, 22 IC · anúncio 2: 5 compras a $ 296,49, CPM $ 9,40, CPC $ 1,16, 75 IC |
| `CA - R1 - 12/10` (meio/fundo 1-2-4 a 5) | 2 conjuntos | `$ 107,34` | 32 compras a $ 46,31, frequência 1,60 |
| `CA - R1 - 16/10 - VSL M` | — (não aberta) | `$ 197,55` | 20 compras a $ 66,74 |
| `CA - R1 B - 05/10` (Bid Cap) | 14 conjuntos | `$ 1.573,42` | 33 compras a $ 104,74 |
| Conta inteira (40 campanhas) | — | — | 175 compras · $ 102,00/compra · $ 17.849,33 gastos |

## 4. Funil comparado (P1 prospecção × R1 B Bid Cap) · aula 19:39-19:54

| Métrica | P1 - 12/10 | R1 B - 05/10 |
|---|---|---|
| Compras / custo por compra | 64 / $ 77,65 | 33 / $ 104,74 |
| CPM | $ 7,96 | $ 5,18 |
| CPC link / CTR link | $ 0,34 / 2,31% | $ 0,33 / 1,55% |
| LPV / Connect rate | 16.305 / 113,00% | 9.683 / 93,56% |
| Conversão Página | 3,94% | 2,27% |
| IC / custo por IC | 642 / $ 7,74 | 220 / $ 15,71 |
| Conversão Checkout | 9,97% | 15,00% |
| Hook rate / Retenção do hook | 35,15% / 35,59% | 18,83% / 19,68% |

## 5. Métricas personalizadas (Personalizar colunas → Criar métrica) · aula 20:07, 20:17

| Nome | Fórmula |
|---|---|
| `Connect rate` | Visualizações da página de destino ÷ Cliques no link |
| `Conversão Página` | Finalizações de compra iniciadas ÷ Visualizações da página de destino (deduzida pelos números; bate em 2 casos) |
| `Conversão Checkout` | Compras ÷ Finalizações de compra iniciadas |
| `Hook rate`, `Retenção do hook` | fórmula não mostrada na aula |

## 6. Orçamentos falados (reais, como proporção do ticket)

| Caso | Ticket | Orçamento diário |
|---|---|---|
| Meio/fundo 1-2-4 a 5 | ~R$ 300 | R$ 600 a 800 (R$ 1.000 com oferta validada) |
| Low ticket 1-1-3 | R$ 50 | R$ 25 a 40 |
| Low ticket 1-4-3 a 5 | R$ 50 | R$ 200 (um ticket por conjunto) |
| Escala do teste | — | +30% a cada 30 min / 1 h com ROI positivo |
| Escala do low ticket | — | +30% por dia |
