# 05 · Auditoria de consistência e doc de entrega

Fonte: DRV 07, F-F19 (padrão de entrega) e apêndice F, "o que poderia ser melhorado" (10 lacunas da campanha real). A auditoria abaixo transforma cada lacuna em checagem.

## 1. Doc de entrega no padrão a pessoa (F-F19)

1. **Cabeçalho:** "[EVENTO]: [FASE/DIA]: [NOME]" + tipo ("Mensagens WhatsApp, cadência completa") + "[N] mensagens \| D? até D?" + copywriter/projeto + data/tema.
2. **Legenda:** WhatsApp (`*negrito*`, `_itálico_`, `{{PLACEHOLDER}}`, `[LINK_...]`); e-mail (assuntos A/B/C, `[ BOTÃO ]`); API (`{{variável}}`, borda azul = template aprovado, verde = mensagem livre).
3. **Tabela de cadência:** Nº · Timing · Canal/Tipo · Objetivo (≤ 8 palavras) · coluna de checkbox "Envio".
4. **Por mensagem:** "MSG N · [rótulo] · [timing] │ [canal]" → bloco CANAL / TIMING / OBJETIVO (+ Obs., Condição, Mecânica quando houver) → (e-mail) "ASSUNTO, 3 OPÇÕES PARA TESTE A/B" → TEXTO/CORPO.
5. **Rodapé:** "Uso interno · [evento], [mês/ano]".

Formatação de WhatsApp já em sintaxe nativa para copiar e colar; links reais no doc final.

## 2. Checklist de auditoria (rodar antes de entregar)

### Datas e números
- [ ] Toda data bate com o dia da semana citado (lacuna da fonte: live 1 com dia divergente entre descrição e mensagens).
- [ ] O intervalo do evento é idêntico em todas as peças (lacuna: "25 a 27" × "25 a 28").
- [ ] Horário e fuso iguais em descrição, grupo, e-mail, API e banner.
- [ ] Numeração de mensagens contínua por unidade, sem decimais (lacuna: 1, 2, 3, 2.5, 2.6).
- [ ] Nº de mensagens anunciado no cabeçalho = nº escrito (lacunas: repeteco anunciava 8 e entregava 6; tira-dúvidas 6 e 5).

### Variáveis e operação
- [ ] Uma variável de nome na campanha inteira (lacuna: `{contactfield=firstname}` × `{{primeiro_nome}}`).
- [ ] Templates nomeados pela função, não pelo dia (lacuna: "dia01" reutilizado nos Dias 2–3).
- [ ] Todo botão tem fluxo de resposta definido, inclusive "Falar com o suporte" (lacuna: "a definir").
- [ ] Links por peça com UTM (`utm_content=live2-msg6`), para ler presença por canal.

### Peças obrigatórias
- [ ] E-mail de gravação do Dia 1 (lacuna).
- [ ] Descrição e roteiro de apoio do repeteco; descrição do tira-dúvidas (4 docs vazios na fonte).
- [ ] Cadência do sorteio: anúncio, regra, lembrete, resultado, contato do ganhador (lacuna: a mecânica central não tinha cadência).
- [ ] Roteiro do vídeo-convite do expert e das 3 versões de gancho do vídeo das 16h do repeteco (lacuna 9).
- [ ] Peças de venda: se a oferta abre no Dia 3, existe `cadencia-de-carrinho` planejada (lacuna 1: evento sem peças de carrinho).

### Qualidade
- [ ] Aberturas variam entre as 3 lives (lacuna 6: frases-base repetidas nas três).
- [ ] Prova ao vivo nas mensagens de +15 min e D+1 quando houver dado real (lacuna 7).
- [ ] Segmentação por presença aplicada (lacunas 8 e 11).
- [ ] Urgência sem fato e data: data ou prazo como `[INSERIR …]`.
- [ ] Zero travessão, "não é X, é Y", conectivo de costura, emoji decorativo, Title Case.

## 3. Registro de urgência (anexo opcional do doc)

| Frase usada | Peça | Fato que sustenta | Data/hora | Fonte do fato |
|---|---|---|---|---|
| "último dia do evento" | Dia 3 MSG 2 | Dia 3 é o último dia | [data] | programação |
| "ficam no ar até domingo, 23h59" | compilação | política de replay | [data] | cliente, [data da decisão] |
| "última chance: sorteio" | Dia 3 | inscrição no sorteio encerra | [data/hora] | regulamento |

Frase sem linha nesse registro leva `[INSERIR …]` na data ou no prazo.

## 4. Prova durante o evento (lacuna recorrente: prova social é o gargalo)

Plano mínimo para não depender de prova que "ainda não existe":
- Print de comentários do chat (nome visível ou removido: pergunte ao dono uma vez se ele tem autorização e anote a resposta) para a MSG de +15 min e o D+1.
- Contagem real de pessoas ao vivo, se a plataforma mostra.
- Pergunta coletada no tira-dúvidas como prova de identificação ("a dúvida mais enviada foi…").
