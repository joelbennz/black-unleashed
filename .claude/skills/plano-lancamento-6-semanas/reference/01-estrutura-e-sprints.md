# 01 · Estrutura do plano e conteúdo de cada sprint

Fonte principal: DRV 07 F-G20 (plano de implementação HTML entregue a um cliente, anonimizado). Complementos: F-G29 (checklist de pré-lançamento de perfil), DRV 08 F16 (camadas de consciência do FCI).

## 1. Ordem das seções do documento (F-G20)

1. **Hero:** promessa numérica do próprio plano (N semanas, N posts, meta de leads/lista, data do lançamento), tipo de funil, janela de venda, carga horária semanal.
2. **Timeline S0–S6** com o foco de cada semana.
3. **Milestones M0–M4** com critério verificável.
4. **Um card por sprint:** objetivo, horas, checklist ou 3 posts (formato, título, CTA), tag de gargalo ou checkpoint.
5. **Operação semanal fixa:** dia, tarefa, horas.
6. **Métricas-meta por fase.**
7. **Plano de contingência:** situação → resposta.
8. **Mapa de dependências.**
9. **Stack técnica.**

Regras da fonte: o CTA evolui com a consciência (salvar e marcar → comentar → palavra-chave para isca → lista de espera → palavra-chave de oferta); na semana do primeiro sinal, sem CTA, só curiosidade; escassez só se for real; nunca pular post.

## 2. S0 · setup técnico (checklist P0 de F-G29, adaptado)

Objetivo em 3 condições: quem visita entende quem é a expert; todo CTA tem destino; nenhum lead morre.
Corrente que precisa funcionar: **perfil → conteúdo → ação → destino → conversa → medição**.

P0 (bloqueia o primeiro post da S1):
- [ ] segurança e acessos (dupla verificação, quem tem acesso a quê)
- [ ] perfil arrumado: nome pesquisável, bio, foto
- [ ] link da bio como hub "comece aqui" com N portas, cada uma com medição de clique
- [ ] automação comentário → DM com as palavras-chave do plano (GUIA, LISTA, palavra da oferta)
- [ ] regra da automação: o fluxo termina em algum lugar (dispara? resposta pública aparece? DM chega? link abre? tag aplica? follow-up acontece? lead quente chega ao comercial?), testado com conta não-admin
- [ ] operação humana das DMs: 2 triagens por dia, resposta em até 24 h, o lead chega ao comercial com contexto (pessoa + o que pediu + que conteúdo a trouxe + o que já respondeu)
- [ ] destaques e fixados alinhados à big idea
- [ ] baseline registrado (alcance, salvamentos, comentários, DMs dos últimos 3 meses)
- [ ] primeiro post fechado como pacote: função, roteiro, dados validados, capa, legenda, CTA, palavra-chave e automação ativa, comentário fixado, stories de apoio, horário, responsável
- [ ] teste geral D-1 em 4 jornadas (curioso, interessado, lead quente, suporte)

O que **não** precisa estar pronto na S0: página de vendas final, e-mails do carrinho, criativos de anúncio da S6.

## 3. Conteúdo padrão de cada sprint

| Sprint | O que os 3 posts fazem | Tipos de título (molde) | CTA | Peça técnica da semana |
|---|---|---|---|---|
| S1 plantar a dor | cena concreta do problema, sem solução | "[cena do dia a dia] ficou [pior], ou você [mudou]?" · "3 sinais de [problema] que parecem normais" | nenhum | ajustar automação para comentários espontâneos |
| S2 solução existe | mostrar que há saída e por que as tentativas comuns falham | "por que [solução comum] não resolve [dor]" · "o que muda quando [virada]" | salvar e marcar | iniciar coleta de prova |
| S3 sistema | nomear e mostrar o mecanismo | "o [nome do mecanismo] em 3 passos" · "o erro de ordem que trava [resultado]" | comentar | roteiro da isca; página da isca |
| S4 autoridade | prova, caso, bastidor, isca | "o que [aluna] fez nas primeiras [N] semanas" · "baixe o [isca]" | palavra-chave para a isca | isca no ar; e-mails de entrega |
| S5 aquecimento | o que acontece dentro, para quem é, lista de espera | "como funcionam as primeiras 4 semanas do [oferta]" | entrar na lista | página da lista; e-mails para a lista; seeding |
| S6 lançamento | abertura, prova, objeção, fechamento | ver `cadencia-de-carrinho` | palavra-chave de oferta / checkout | checkout testado; closers; página de encerramento |

Ligação com as camadas do FCI (DRV 08 F16): S1 ≈ C0/C1 (atração e problema, sem CTA ou com CTA de seguir), S2–S3 ≈ C1/C2 (cliffhanger, educação), S4 ≈ C3 (prova com CTA sutil), S5–S6 ≈ C4 (venda direta), pós ≈ C5 (nutrição). Para o desenho fino das camadas, `fci-funil-de-conteudo-invisivel`.

## 4. Variações por tipo de funil

| Funil | O que muda nos sprints |
|---|---|
| Perfil + lista de espera (padrão) | como na tabela acima |
| Evento online gratuito | S4 = abertura das inscrições do evento (isca = inscrição); S5 = lives preparatórias; S6 = 3 dias de evento + carrinho. Peças de S5–S6 em `cadencia-de-evento-online` + `cadencia-de-carrinho`; o carrinho pode passar para uma S7 |
| Desafio | S5 = captação do desafio; S6 = desafio + pitch (`desafio-5-dias` (vem no Orquestrador)) |
| Lançamento pago (ingresso) | S3–S4 = venda do ingresso; S5 = aquecimento dos inscritos; S6 = evento + pitch + carrinho. Inventário em `reference/02` |
| WhatsApp 24 h | S5 = captação do grupo VIP + seeding; S6 = revelação D-1 + Dia D (`lancamento-whatsapp`) |

## 5. Operação semanal fixa (molde)

| Dia | Tarefa | Horas |
|---|---|---|
| segunda | planejar a semana, revisar o card, gravar | 1,5 |
| terça | editar e agendar | 1 |
| quarta | publicar post 2, responder DMs e comentários | 0,5 |
| quinta | produzir peça técnica da semana | 1 |
| sexta | ler números da semana, registrar experimento, ajustar card seguinte | 1 |

Ajustar à carga real. Triagem de DMs 2 vezes por dia fora desse orçamento, se houver time.
