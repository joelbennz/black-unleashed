---
tipo: molde
area: trafego
status: aprovado
criado: 2027-11-16
---

# Molde da planilha de tráfego

> Base do agente Tráfego. É **só a estrutura**: os exemplos são fictícios. A planilha de cada negócio nasce adaptada: o agente monta só as abas e as colunas que fazem sentido para ele.

## Como o agente usa este molde
1. **Pergunta antes de montar** (no máximo 3 perguntas, e só o que o `Funil.md` e a COP não respondem): onde a pessoa anuncia (Meta, Google/YouTube, TikTok), quantos produtos e funis tem, e se o funil tem vídeo de vendas, página, checkout próprio ou conversa (WhatsApp/Direct).
2. **Monta só as abas e colunas que fazem sentido** (tabela "O que adaptar", no fim).
3. **Cria a planilha** pelo conector do Google, ou pede uma planilha em branco com acesso de edição e monta nela.
4. **Registra o link** em `3-Estrategia/Rastreamento/Links.md` (seção "Planilhas e painéis deste projeto"). Nenhuma planilha fica sem endereço no cofre.
5. Enquanto os links couberem em ~100 linhas e ninguém precisar de conta, **não cria planilha**: usa a tabela do `Links.md`.

## As abas

### 0 · Como usar (sempre)
Texto curto: para que serve cada aba, de onde vem cada número, quem atualiza e de quanto em quanto tempo, e a legenda de cores (cinza = fórmula, não digitar; amarelo = preencher à mão). Uma linha dizendo o que foi adaptado para este negócio.

### 1 · Config (sempre)
| Campo | Exemplo fictício | Para que serve |
|---|---|---|
| Negócio / projeto | Clínica Exemplo / P.OF-Avaliacao | cabeçalho |
| Plataformas de anúncio | Meta | define as colunas de origem |
| Moeda | BRL | formato |
| Ticket líquido do produto principal | 300,00 | base da trava de custo |
| Teto de custo por venda (trava) | =Ticket líquido × 50% | o Tráfego não escala acima disso |
| Teto diário da conta | 150,00 | decisão do dono; é o mesmo número de `trafego_teto_diario` no `_Sistema/config.md` (um lugar só: a soma dos funis da conta nunca passa dele) |
| Meta do período | 40 vendas até 30/12 | vem de `1-Direcao/Metas.md` |

### 2 · Ofertas (se há mais de um preço ou produto)
| Código | Oferta | Identificador no checkout | À vista | Parcelado | Líquido | Teto de custo por venda |
|---|---|---|---|---|---|---|
| a1 | Principal · 12x 29,90 | (id) | 297,00 | 12x 29,90 | 268,00 | =Líquido × 50% |
| u1 | Upsell · 12x 59,90 | (id) | 597,00 | 12x 59,90 | 540,00 | — |

### 3 · Links (sempre que há página ou checkout)
| Código | Funil | Etapa | URL | Preço | Aberta ou fechada | Uso (frio, remarketing, bio) | Vídeo/player | Checkout | UTM padrão | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| a1 | Perpetuo | página | https://exemplo.com/a1 | 12x 29,90 | fechada | frio | (id do player) | (link) | utm_source=meta&utm_medium=pago&utm_campaign=perpetuo-vendas-202711 | no ar |
| bio-ig | Perpetuo | bio | https://exemplo.com/a1?utm_source=instagram&utm_medium=bio | — | — | bio | — | — | — | no ar |

### 4 · Diário (sempre): uma linha por dia, tudo somado
Regra: **uma linha por dia, nunca duas do mesmo dia**; o dia em andamento leva "(parcial, HH:MM)"; linha TOTAL no fim.

| # | Coluna | De onde vem | Fórmula |
|---|---|---|---|
| 1 | Data | — | — |
| 2 | Investimento total | plataforma de anúncio, a conta inteira no dia | — |
| 3 | Impressões | plataforma de anúncio | — |
| 4 | Cliques no link | plataforma de anúncio | — |
| 5 | Visualizações da página | ferramenta de vídeo ou de análise da página | — |
| 6 | Plays no vídeo de vendas | ferramenta de vídeo | — |
| 7 | Chegaram na oferta (pitch) | ferramenta de vídeo, pelo tempo em que a oferta aparece | — |
| 8 | % que chegou na oferta | — | =col7 ÷ col6 |
| 9 | Cliques no botão de compra | evento do pixel ou do player | — |
| 10 | Checkouts iniciados (pessoas) | plataforma de venda, pessoas únicas no dia, sem testes (aba Apoio) | — |
| 11 | Vendas (principal + upsell) | plataforma de venda | — |
| 12 | Faturamento bruto | plataforma de venda | — |
| 13 | Faturamento líquido | plataforma de venda (parceiro ou afiliado deixa menos líquido) | — |
| 14 | Retorno (bruto e líquido) | — | =col12 ÷ col2 e =col13 ÷ col2 |
| 15 | Resultado líquido | — | =col13 − col2 |
| 16 | Custo por venda | — | =col2 ÷ col11 (alerta se passar do teto da Config) |

Exemplo fictício: `2027-11-10 · 120,00 · 8.400 · 190 · 160 · 95 · 31 · 33% · 22 · 9 · 3 · 891,00 · 804,00 · 7,4 / 6,7 · 684,00 · 40,00`

### 5 · Criativos (se há tráfego pago): uma linha por dia e por anúncio
| Data | Campanha | Conjunto | Anúncio | Peça no cofre | Camada (topo, meio, fundo) | Ângulo | Investimento | Impressões | Cliques | CTR | CPC | CPM | Vídeo visto até o fim | Resultado | Custo por resultado | Estado (o `estado_anuncio:` da peça) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

A coluna "Peça no cofre" leva o nome do arquivo em `4-Entregas/Anuncios/`: o número diário mora aqui; o resumo (7 dias, total) vai para o cabeçalho da peça.

### 6 · Públicos (se usa públicos salvos ou personalizados)
| Nome | Identificador | Regra | Criado em | Usado em |
|---|---|---|---|---|
| Visitou a página · 30 dias | (id) | qualquer página do domínio, 30 dias | 2027-11-01 | remarketing |

### 7 · Apoio (se a venda tem testes, parceiros ou equipe para excluir)
| E-mail ou identificador | Tipo (teste, parceiro, equipe) | Excluir de |
|---|---|---|

Os dados pessoais desta aba ficam só na planilha, nunca no cofre.

## O que adaptar
| Situação | O que muda |
|---|---|
| Anuncia em mais de uma plataforma | no Diário, colunas 2 a 4 repetidas por plataforma + total; em Criativos, a coluna "Plataforma" |
| Vários produtos ou funis | uma aba Diário por funil + uma aba "Diário-Geral" somando; Ofertas com todos |
| Sem vídeo de vendas | saem as colunas 6, 7 e 8 |
| Vende por conversa (WhatsApp, Direct, agente) | no lugar de 9 e 10: conversas iniciadas, conversas qualificadas, propostas enviadas |
| Captação (lead) em vez de venda direta | no lugar de 10 a 13: leads, custo por lead, leads qualificados; venda entra depois |
| Lançamento | aba extra "Evento": inscritos, presentes ao vivo, pico, cliques na abertura do carrinho, vendas por dia de carrinho |
| Negócio local ou serviço | no lugar de checkout: agendamentos, comparecimentos, fechamentos |

