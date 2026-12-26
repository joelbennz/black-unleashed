---
tipo: proposta-playbook
area: trafego
status: em-revisao
criado: 2027-11-07
origem: chat Funis e Obsidian CP
alvo: 01-Base/Trafego/Playbook-Trafego.md (seção "Regras do playbook")
---

# Propostas de linha para o Playbook de Tráfego (aprendizados do lançamento do BLACK UNLEASHED)

> **O que é.** Aprendizados do lançamento do BLACK UNLEASHED (01 a 07/11/2027) que valem para **qualquer projeto**, escritos como proposta de linha para a seção "Regras do playbook" do `Playbook-Trafego.md`. **O playbook não foi editado.** Cada linha só entra com o ok do dono, pelo `/guardar-resultado` (regra 7: o aprendizado volta ao sistema, sem diretriz paralela).
> **Força da evidência:** "1 projeto" = visto só no BLACK UNLEASHED (precisa repetir para virar regra firme); "operacional" = comportamento da ferramenta, vale já; "trava" = regra de dinheiro ou de medição que o dono já aplica.
> Detalhes e números: [[2027-11-07-regras-de-trafego]], [[2027-11-07-estado-das-campanhas]], [[2027-11-07-estrutura-e-nomenclatura]]. Índice: [[2027-11-07-funis-obsidian-cp-dossie]].

## Medição antes de escalar

**P1 · Venda da plataforma × compra no Meta.** Todo dia, comparar as vendas da plataforma (Hubla etc.) com as compras no Meta. Se divergirem, nada escala até baterem.
- Por quê: diferença grande e repetida é rastreamento quebrado, não criativo nem público. Em 03/11 a Hubla tinha 2 compras e o Meta 1.
- Data: regra da skill de 27/10; aplicada em 03/11. Força: trava.

**P2 · Atribuição do pixel não é venda real.** Antes de creditar uma venda a uma campanha, cruzar com a origem real (UTM, bio, DM, afiliado). Venda de afiliado nunca conta como venda de campanha.
- Por quê: em 04/11 o pixel atribuiu 1 compra à R1 que era, provavelmente, a venda de um afiliado [CONFERIR].
- Data: 04/11. Força: 1 projeto, mas o custo do erro é alto (escalar campanha errada).

**P3 · Origem em todo link próprio.** Todo link que não sai de anúncio também leva UTM de origem: o link do DM da automação com `utm_medium=dm` e o da bio com a marcação de bio. As origens oficiais são bio, dm, pago (meta) e afiliado.
- Por quê: as primeiras vendas vieram da bio e do DM, e sem a marcação não dava para separar do pago.
- Data: 06/11. Força: 1 projeto.

**P4 · Fonte de vendas com valor, produto e origem.** A leitura diária usa uma fonte que já traz a venda pronta (valor bruto e líquido, produto e origem), e não o log cru de eventos da plataforma.
- Data: 06/11. Força: 1 projeto.

**P5 · Diário unificado.** Uma linha por dia somando tudo (investimento, vendas, líquido, ROAS, CAC). Linha incompleta leva "(parcial, HH:MM)". Os checkouts reais excluem testes e franqueados.
- Por quê: o dono corrigiu o formato de uma linha por pessoa para uma linha por dia.
- Data: 04 a 06/11 (). Força: 1 projeto.

## Orçamento e escala

**P6 · Ticket líquido é a unidade.** Teto de CAC = 50% do ticket líquido (o que fica para o dono depois de taxas e afiliado). Antes de propor qualquer número, escrever o ticket e a conta.
- Por quê: é a conta mais conservadora.
- Data: 27/10 (método do Matheus) e 01/11 (ESTRAT). Força: trava.

**P7 · Conta ou pixel novos: comprar dados primeiro.** Com poucas compras no pixel, começar conservador e com uma estrutura só. Prospecção e remarketing juntos ficam para depois, com dados.
- Por quê: em 01/11 a conta era nova, o pixel tinha 1 compra e o rastreamento tinha 3 itens vermelhos.
- Data: 01/11. Força: 1 projeto, alinhado ao método.

**P8 · Escala em degraus com janela e gatilho de recuo.** Cada degrau tem:
- uma janela fixa (por exemplo, 3 dias contados do dia em que o orçamento novo passa a valer);
- um gatilho para avançar (CAC da janela abaixo do teto → propor o próximo degrau, por exemplo +25% a cada 48 h);
- um gatilho para recuar (2 dias seguidos com CAC muito acima do teto → propor voltar um degrau).

Cada degrau é um pedido de ok.
- Data: 06/11 (Fase 1). Força: 1 projeto, resultado a medir em 09/11 [CONFERIR].

## Estrutura e criativo

**P9 · Lançamento com pouca audiência: distribuição antes de conversão.** Quando a conversão fria (VSL fechada, botão só no pitch) gasta sem venda direta e as vendas vêm do orgânico, da bio e do DM, a verba vai para a **distribuição** (ThruPlay, frio e quente), que também funciona como remarketing. A conversão paga fica só no remarketing.
- Por quê: P1 p3x gastou ~R$ 356 a 500 [CONFERIR] sem venda direta (pausada em 05/11), enquanto as vendas vieram da bio e do DM.
- Data: decisão do dono em 04/11; pausa em 05/11. Força: 1 projeto.

**P10 · Todo Reel novo entra no mesmo dia.** Cada Reel novo vai, no dia em que é postado, para:
- uma campanha de post novo, com conjunto próprio de R$ 20/dia por 3 dias que para sozinho;
- a distribuição quente;
- a distribuição fria;
- o remarketing de distribuição.

O criativo é o próprio post, sem botão. Fica como ok de rotina, sem pedir ok a cada Reel.
- Data: 04/11 00:48. Força: 1 projeto.

**P11 · Remarketing de vendas vai para página aberta.** Quem já está quente vai para uma página com botão e preço na primeira dobra, e não para a VSL fechada.
- Data: 06/11 (/574). Força: hipótese, resultado ainda não medido [CONFERIR].

**P12 · Post que não pode ser promovido.** Carrossel não entra em ThruPlay: vai só na campanha de post novo, otimizado para engajamento. Post com música da biblioteca do Instagram ou feito em collab costuma ficar sem acesso para anúncio. Para virar anúncio, postar com áudio original ou da Sound Collection do Meta.
- Data: 04/11 09:26. Força: operacional.

**P13 · Legenda de Reel em distribuição.** Insight e prova, não descrição do vídeo. Fechar com CTA de palavra-chave da automação ("Comenta AM").
- Por quê: um anúncio que chama atenção mas não explica o produto precisa que a legenda "aterrisse" o produto.
- Data: 04/11 06:27 e 06/11 11:04. Força: 1 projeto.

## Operação no Meta (vale já)

**P14 · Depois de mudar orçamento, conferir que ficou ATIVA.** O conector às vezes pausa a campanha sozinho (`status_forced_to_paused`): se pausou, religar na hora. "Em processamento" logo depois da mudança é normal.
- Data: 03 a 06/11 (vários casos). Força: operacional.

**P15 · Link de anúncio no ar não se edita.** Para trocar o destino, criar um anúncio novo por criativo com o link novo (sufixo de destino, por exemplo `-r1`), ativar os novos e pausar os antigos, sem apagar.
- Data: 06/11. Força: operacional.

**P16 · Erro interno ao ligar anúncio recém-criado.** Tentar de novo, um anúncio por vez.
- Data: 03 e 04/11. Força: operacional.

**P17 · Pagamento da conta.** Se a cobrança automática no cartão falha, a conta fica UNSETTLED e nada roda (o diário mostra gasto zero).
- Avisar o dono na hora.
- Para não repetir: cartão principal que não recusa ou saldo pré-pago por Pix que cubra 2 a 3 dias.
- Data: 05 e 06/11. Força: operacional.

## Pedido de ok

**P18 · Pedido de ok, uma ação por vez.** O pedido traz:
- o quê;
- onde;
- o valor antes → depois;
- o número que justifica (compras, CPA, CAC × 50% do líquido);
- o que acontece se não fizer;
- o degrau seguinte e a condição dele.

Depois para até voltar aprovado.
- Data: skill (27/10), usado em todo o lançamento. Força: trava.
