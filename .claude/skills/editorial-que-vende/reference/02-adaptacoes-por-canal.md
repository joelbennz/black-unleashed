# 02 · Adaptações por canal

Como a mesma espinha de 7 movimentos vira cada saída. Especificações de plataforma mudam: confira antes de subir (rótulo `[A CONFIRMAR: limite atual da plataforma]`).

## 1. E-mail dedicado (base própria quente)

| Elemento | Regra |
|---|---|
| Remetente | Nome do autor do editorial (pessoa), não "Equipe" |
| Assunto (3 opções) | A = título do editorial em caixa de frase · B = a tensão (movimento 2) · C = a pergunta aberta (movimento 7) |
| Pré-header | Completa o assunto com o fato do movimento 1; nunca repete o assunto |
| Abertura | Primeira frase = o fato concreto. Sem "Olá, tudo bem?" |
| Corpo | Movimentos 1 a 5 inteiros. Parágrafos de 1–3 linhas |
| Dobra | Depois do movimento 5. O "como" fica na página |
| Ponte (2–4 frases) | o que você acabou de entender → o que ainda falta → onde está |
| Botão | Verbo de leitura ou de ver: "continuar lendo", "ver a conta completa", "ler a estratégia" |
| Destino | Página com o restante do texto + oferta no fim, ou página de vendas cuja primeira dobra ecoa a pergunta aberta |
| P.S. | Opcional: reforça o fato do movimento 1 ou o motivo para agora (prazo da oferta; o que o dono não deu fica `[INSERIR …]`) |

**Tamanho:** 350–900 palavras até a dobra. Mais longo só se cada parágrafo passar no Portão 2.

**Base de terceiros (newsletter parceira):** remetente do parceiro + linha de apresentação do parceiro ("pedi para [autor] contar o que viu") → é o território do lift note; gere com `teaser-e-lift-note`.

## 2. Anúncio de lead editorial

Três ângulos fixos, todos tirados do texto:

| Ângulo | Headline nasce de | Lead (60–120 palavras) | Uso típico |
|---|---|---|---|
| A · fato | movimento 1 | fato + tensão + "continue lendo" | público que acompanha o tema |
| B · modelo mental | movimento 5 | imagem errada → imagem certa → pergunta | público saturado de promessa |
| C · pergunta prática | movimento 6/7 | situação do leitor → consequência → pergunta | público morno, retargeting |

Regras:
- Sem preço, sem "compre", sem "link na bio" no lead.
- O anúncio vende o **clique para ler**. A página vende o produto.
- O criativo visual tem cara de matéria: título, imagem de contexto, sem selo de desconto.
- Eco obrigatório: a primeira linha da página repete a promessa do anúncio (Portão 3).
- Plataformas de anúncio têm regras de conteúdo sensível (saúde, finanças, aparência).

## 3. Post longo (LinkedIn, legenda do Instagram, Threads)

- Movimentos 1 e 2 cabem antes do "ver mais": a primeira linha é o fato, a segunda é a tensão.
- Corte no movimento 5; CTA para o link ou para uma palavra-chave nos comentários que dispara o texto completo.
- Para carrossel do mesmo material, use `fci-funil-de-conteudo-invisivel` (Carrossel Pro); esta skill entrega só o texto.

## 4. Artigo no blog ou página do editorial

- Versão integral com os 7 movimentos e o "como" completo do lado de cá ou parcialmente, conforme o produto.
- Se o produto é pago e o artigo é público: entregar o "o quê" e o "por quê" completos, e deixar no produto o "como" passo a passo, as planilhas, o acompanhamento.
- Bloco de oferta no fim com o produto como continuação, nunca no meio do raciocínio.

## 5. Quando o editorial já é a carta de vendas

Se a rubrica dá 19–20 e o produto é de ticket baixo, o próprio editorial pode ir direto ao checkout (o caso Denning: link para o formulário no fim). Adicionar só: bloco curto de oferta (o que recebe, preço, garantia) → `secao-de-preco-e-garantia`; título do checkout "Sim, quero…" → `checkout-e-fechamento`.

## 6. Medição mínima

Uma variável por envio. Registrar: assunto vencedor (A/B/C), cliques no botão, vendas atribuídas (UTM por saída: `utm_content=editorial-email`, `editorial-ad-a`, `-b`, `-c`). Sem rastreio por saída, o teste "isto vende?" vira opinião.
