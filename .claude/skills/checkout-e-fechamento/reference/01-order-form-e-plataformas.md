# 01 · Order form em detalhe: os 7 elementos, mapeamento para plataformas BR e banco de frases

Fontes: TRU T22–T24 (AWAI/Empiricus, p18–20), GLO G22 (p27), MCEX S-09 (checkout Hotmart observado no swipe), auditoria de skills (lacuna: nenhum checkout BR nas skills instaladas). Tudo parafraseado.

## 1. Os 7 elementos, com o que escrever em cada um

| # | Elemento | O que escrever | Erro típico |
|---|---|---|---|
| 1 | Título orientado à promessa | "Sim, quero [benefício principal na voz do comprador]" | nome do produto ou "Finalize sua compra" |
| 2 | Urgência | motivo para hoje: fim de lote com data, bônus que sai em data, vagas de turma ao vivo limitadas por capacidade declarada | contador que reinicia; "últimas vagas" de curso gravado |
| 3 | Aceitação do produto | frase em 1ª pessoa do que ele recebe agora ("Recebo hoje…", "Garanto meu acesso a…") | lista técnica de módulos |
| 4 | Lembrete de bônus | nome + função de cada bônus em 1 linha | bônus esquecidos no checkout |
| 5 | Custo e economia | preço à vista, parcela, valor de referência ou economia, custo por dia quando ajuda | só o número, sem contexto |
| 6 | Formas de pagamento | 1 linha por forma: o que acontece e quando libera | ícones sem explicação |
| 7 | Contato | canal com resposta treinada no nível do copy, ou só e-mail de suporte (decisão por teste) | WhatsApp "por via das dúvidas" |

Reforços de borda: selo e frase da garantia perto do botão; 1–3 depoimentos curtos e reais; resumo do pedido visível no mobile.

## 2. Linguagem menos intimidante (T22)

A decisão de compra deve soar como benefício que funciona, não como compromisso. Equivalentes digitais das fórmulas clássicas ("certificado de teste", "pedido de amostra", "cópia de reserva"):

| Em vez de | Use |
|---|---|
| Comprar agora | Garantir meu acesso |
| Finalizar pedido | Liberar minhas aulas |
| Assinar | Começar meu mês de teste |
| Pagar | Reservar minha vaga na turma de [data] |
| Confirmar compra | Quero começar hoje |

## 3. Banco de 12 frases de aceitação (modelos estruturais)

1. Sim, quero [resultado] em [prazo] sem [esforço que ele teme].
2. Sim, quero começar hoje e ter [primeira vitória] até amanhã.
3. Quero garantir meu acesso a [entregável] e aos [N] bônus.
4. Sim, quero parar de [dor concreta] a partir de [quando].
5. Quero testar por 7 dias com a garantia de devolução integral.
6. Sim, quero o [nome do produto] com o [bônus] incluso.
7. Quero reservar minha vaga na turma de [data].
8. Sim, quero [resultado] mesmo [objeção mais comum].
9. Quero receber agora [entregável] e [bônus de verificação].
10. Sim, quero fazer parte dos [N] alunos que já [resultado real].
11. Quero sair do [estado atual] para o [estado desejado] com [mecanismo].
12. Sim, quero começar pelo passo que dá resultado mais rápido.

Regra: a frase repete o benefício da headline da página, nunca promete mais que ela.

## 4. Mapeamento para plataformas BR

Os nomes e limites de campo mudam por versão do painel: tudo `[A CONFIRMAR no painel da plataforma]`. Estrutura comum aos checkouts de Hotmart, Kiwify e Eduzz:

| Campo comum | Elemento que ocupa | Observação |
|---|---|---|
| Banner/topo ou título personalizado | 1 Título + 2 Urgência | imagem com texto legível no mobile |
| Descrição/nome do produto no resumo | 3 Aceitação | o nome do produto aparece no resumo do pedido; a aceitação vai em texto ou banner |
| Depoimentos laterais | prova curta | máximo 3 |
| Order bump: título e descrição | bump (ver reference/02) | checkbox com frase em 1ª pessoa |
| Cronômetro | 2 Urgência | só com prazo da oferta (`[INSERIR …]` se o dono não deu) |
| Selo de garantia | garantia | prazo mínimo de 7 dias por regra de consumo à distância |
| Formas de pagamento | 6 | Pix, cartão até 12x, boleto (quando habilitado) |
| Link de suporte | 7 | decidir por teste (T24) |

**Pagamento, linhas-modelo:**
- Pix: "Pix: aprovação em minutos e acesso liberado no seu e-mail."
- Cartão: "Cartão: até 12x [com/sem juros, conforme configuração]."
- Boleto: "Boleto: acesso liberado após a compensação, em até 3 dias úteis."

## 5. Compromisso antecipado (T23), equivalentes digitais

A fonte recomenda exigir um ato de compromisso antes (assinar e datar o formulário). Equivalentes `[complemento da extração]`:
- checkbox ativo "Entendi que o acesso é liberado após o pagamento do Pix/boleto";
- cartão de crédito no trial de R$ 1 com aviso claro da cobrança seguinte;
- resumo "o que você recebe" antes do botão, que o comprador lê ao confirmar;
- e-mail/WhatsApp imediato com o Pix copia-e-cola e o prazo, assim que gerado (a sequência de recuperação é desenhada em `arquiteto-de-back-end`).

## 6. Canal de dúvida (T24)

Os testes da fonte mostraram que o número de atendimento, na maioria das vezes, reduziu a resposta: o comprador indeciso conversa, não ouve resposta tão forte quanto o copy e "vai pensar". Regra de decisão:

1. Testar com e sem o botão (mesmo tráfego, 1 variável).
2. Manter só se a conversão das conversas for alta e as respostas seguirem script no nível do copy.
3. Script mínimo: as 5 objeções mais comuns com resposta curta + link direto do checkout.
