# Janela de 24 h, coringa e respostas de botão

Fonte: DRV 07 (entregas de evento a clientes): F-F10 (fluxo de janela), F-F11 (automação dos botões), F-F16 (véspera), nota de inconsistências. Caso de exemplo FICTÍCIO: "Semana da Marcenaria em Casa".

## 1. Por que o fluxo existe

Fora da janela de atendimento só sai template (pago e sujeito a aprovação). Dentro da janela, que abre quando a pessoa responde, sai mensagem livre `[A CONFIRMAR: regras e cobrança em reference/03]`. O fluxo usa um template de marketing de manhã para provocar um clique, e esse clique libera a mensagem livre da noite. Quem não clica recebe o coringa de utilidade, aprovado uma vez.

## 2. Régua de um evento de 3 dias + repeteco

| Dia | Manhã | ~19h25 | Observação |
|---|---|---|---|
| Véspera (domingo) | Marketing leve "amanhã começa" + replays das lives de aquecimento | — | Sem botão de lembrete; botões suporte e bloquear |
| Dia 1 | Marketing "[Evento] começa hoje!" + botão 🔔 | Livre (clicou) / coringa (não clicou) | |
| Dia 2 | Marketing "Dia 2 do [evento] é hoje!" + botão | Livre / coringa | Coringa com {{3}} e {{6}} trocados |
| Dia 3 | Marketing "Último dia do [evento]!" + botão | Livre / coringa | |
| Repeteco | — | Só livre para janelas abertas nos dias anteriores | Janela pode ter fechado `[A CONFIRMAR]` |

## 3. Template de marketing da manhã (regras)

- Cabeçalho de 1 linha com exclamação: começa hoje · Dia N é hoje · último dia.
- Corpo de 40–60 palavras: hora, evento e nome do dia em negrito; 1 benefício do dia.
- Última frase instrui o botão.
- Rodapé: "Mensagem enviada por sua inscrição no [evento]."
- Botão de resposta rápida: "🔔 Receber o lembrete".

## 4. Mensagem livre (~19h25)

Curta, 1 emoji funcional (🔴), o que o expert está fazendo agora e o link. Pode vender, porque não é template; mesmo assim segue a revisão de risco do `copy-unleashed` (opcional, só se o dono pedir).

## 5. Coringa de utilidade

```
Cabeçalho: Lembrete do seu evento hoje
Corpo: Você confirmou presença no evento {{1}} com {{2}}. O evento {{3}}, às {{4}}, no {{5}}. O tema de hoje será {{6}}. Clique para participar.
Botões: Assistir à live | Falar com o suporte | Bloquear contato
```

Teste de encaixe de {{3}}: "O evento [começa hoje, segunda-feira | continua hoje | termina hoje], às…". Teste de {{6}}: "O tema de hoje será [frase nominal]". Verbo no início de {{6}} reprova.

Documentação obrigatória para o time: legenda (template aprovado em uma cor, mensagem livre em outra; a fonte usa azul e verde) · tabela de variáveis · resultado renderizado por dia.

## 6. Respostas dos botões (F-F11)

| Botão | Fase | Resposta |
|---|---|---|
| Assistir à live | Ao vivo | Variante A: "Já estamos ao vivo no YouTube! Hoje, no Dia N ([nome]), [expert] está [verbo] [tema]. Toque no link." |
| Assistir à live | Depois do dia | Variante B: "Assista à gravação do dia N" + 1 linha + link |
| Assistir à live | Pós-evento | Variante C: "Assista às gravações" + bloco por dia, do último para o primeiro, cada um pela promessa |
| Bloquear contato | Sempre | Tag `bloquear_contato`, remove do fluxo, confirma e deixa porta de volta |
| Falar com o suporte | Sempre | `[A PREENCHER]` (lacuna da fonte): quem, horário, primeira resposta, prazo |
| Receber o lembrete | Manhã | "Combinado. Te aviso alguns minutos antes." + agenda a livre |

Modelo de resposta do bloqueio (reescrito): "Pronto, você não vai mais receber mensagens por aqui. Se clicou sem querer ou mudar de ideia, é só responder esta mensagem pedindo para voltar a receber sobre [tema]."

## 7. Véspera via API (F-F16)

Marketing leve, sem urgência: amanhã começa · dia, data, hora, plataforma · N dias, online e gratuito · "se perdeu alguma live de aquecimento, ainda dá tempo" + até 3 links · "nos vemos amanhã" · assinatura · rodapé · botões suporte e bloquear. Sem botão de lembrete, porque a janela não é necessária no domingo.

## 8. Lições operacionais registradas na fonte

- Coringa nomeado "dia01" foi reutilizado nos dias 2 e 3: renomear para nome neutro.
- Sintaxe de saudação variou entre documentos (`{contactfield=firstname}` × `{{primeiro_nome}}`): fixar uma convenção por projeto.
- Datas e dias da semana divergiram entre peças: a régua (seção 2) é a fonte única de data e hora.

## 9. Uso no funil de WhatsApp (DRV 08 mapa 2.2)

| Momento | Peça |
|---|---|
| Captação | Disparo para grupos antigos e listas de pesquisa (marketing; lead mais barato) |
| D-1 | "É amanhã" (marketing ou utility, se for lembrete de evento em que a pessoa se inscreveu) |
| D0 manhã | "É hoje" |
| Abertura | "Inscrições abertas" (marketing) |
