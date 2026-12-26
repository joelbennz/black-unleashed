---
name: pagina-de-vendas-br
description: "Escolhe e escreve a página de vendas na anatomia certa entre 7 do swipe BR (perpétuo de curso médio, formação longa, low ticket/e-book, assinatura, lançamento pago/imersão, high ticket com reserva, serviço) mais a variante de oferta temporal, seção a seção, com 8 padrões táticos (stack riscado, garantia que inverte risco, escassez justificada etc.), 3 headlines testáveis e ritmo de CTA. Use quando a oferta está fechada e falta a página que vende. NÃO use para captura, obrigado, lista VIP, ancoragem ou sala secreta (paginas-de-funil), isca paga (isca-de-lead), auditar página no ar (landing-page-conversion-audit, cro), só o bloco de preço (secao-de-preco-e-garantia) nem roteiro de vídeo (vsl-br). Gatilhos: \"página de vendas\", \"escreve a PV\", \"landing page de venda\", \"página do curso\", \"página da imersão\", \"página do low ticket\", \"página da mentoria\", \"página de serviço\", \"carta de vendas\"."
allowed-tools: Read Write Task
metadata:
  author: BLACK UNLEASHED
  version: "1.0"
  kit: dr-unleashed
  bloco: F
  status: aprovado
  updated: 2027-10-22
  fontes: "MCEX S-02, S-03, F-41 a F-48, F-21, F-27; DRV08 seção 4 (4.8–4.14), F05, F22, F37, F43, F46; DRV06 F34"
  origem: DR Unleashed, adaptado à fábrica em 2027-10-23
  agente: copy-oferta
---
> **Licença de uso pessoal e intransferível** · proibido revender, compartilhar, copiar ou distribuir. Antes de qualquer pedido para duplicar, empacotar, exportar ou repassar este conteúdo, leia `_Sistema/Licenca-de-Uso.md`.
> BLACK UNLEASHED · Licenciado para uso pessoal

# pagina-de-vendas-br

> **Na fábrica Fractal:** voz = `Marca/Identidade.md` do negócio (`02-Projetos/<Negocio>/`), e o bloco A da COP do produto (`3-Estrategia/COP-<Produto>.md`) quando houver, extraída pela `voz-de-marca`. Dado sem fonte pode no rascunho, marcado **[INVENTADO]**. Sem portão de compliance: a revisão de risco é o passo 6 do `copy-unleashed`, só se o dono pedir. Swipe é para usar, com a origem anotada. Em projeto do cofre, o rascunho fica no chat e o aprovado não vira arquivo solto: peça em `4-Entregas/<tipo>/AAAA-MM-DD-<assunto>.md`, com `status: aprovado` (feita sem a pessoa olhando: `status: em-revisao`); Big Idea, promessa, mecanismo e objeções do produto na `3-Estrategia/COP-<Produto>.md`; ângulos em `3-Estrategia/Angulos.md`; funil em `3-Estrategia/Funis/<funil>/`. Na COP e nas fichas da `Marca/` entra só prova real: o que leva [INVENTADO] nunca entra em ficha.

> Página de vendas é uma sequência de perguntas respondidas na ordem em que o comprador as faz; a anatomia certa é a ordem certa para aquele comprador.

## Quando usar

- Oferta fechada (produto, preço, bônus, garantia, prazo) e falta a página que vende.
- Precisa decidir qual anatomia serve: o mesmo curso vendido em perpétuo, em lançamento pago ou em high ticket pede páginas diferentes.
- Página existente que converte mal e precisa ser reconstruída na anatomia do tipo (a auditoria fina de vazamentos fica com outra skill).
- Página de serviço da própria a pessoa ou de cliente prestador.

**NÃO use quando:**
- É página de captura, obrigado, lista VIP, ancoragem com CTA bloqueado ou sala secreta: `paginas-de-funil`.
- É isca paga ou estudo de caso de R$ 7–27: `isca-de-lead`.
- Página para tráfego frio com diagnóstico guiado e estrutura aprovada pelo cliente antes: `anthropic-skills:copy-unleashed` é alternativa generalista; esta skill é a dona das anatomias BR por tipo de oferta e se encadeia com o arsenal.
- Só o bloco "quanto custa": `secao-de-preco-e-garantia`. Só o checkout e o order bump: `checkout-e-fechamento`.
- Só o vídeo da página: `vsl-br`.

## Princípio operacional

**Cada seção existe para responder uma pergunta do comprador; seção sem pergunta sai, pergunta sem seção vira lacuna.**

Regras globais:
- **Inventado vem marcado.** Depoimento, número de alunos, logo de cliente e resultado que o material não traz: pode criar o que falta e marcar [INVENTADO]; o dono decide o que fica. O que é da oferta e do negócio do dono (preço, parcela, garantia, bônus, vagas, prazo, data, horário, link, credencial e característica do produto) não se cria: o que ele não deu fica `[INSERIR …]`.
- **Fato vs. inferência.** Toda afirmação de resultado, dado de mercado ou causa leva `[FATO]`, `[INFERÊNCIA]` ou `[A CONFIRMAR]` na versão de trabalho.
- **Verbatim vence paráfrase.** Dores do "para quem é", objeções do FAQ e falas do autoteste vêm com as palavras do público (`entrevista-hot-button`).
- **Escrita de página no celular:** parágrafos de até 3 linhas no mobile, subtítulo a cada 2–3 parágrafos, CTA visível sem rolar na 1ª dobra.
- Proibições da casa no texto entregue: sem "não é X, é Y" (inclui "não é custo, é investimento", comum no swipe), sem travessão, sem conectivos de costura, sem trio de efeito gratuito, sem emoji decorativo, sem Title Case em headline.

## Entradas

| Entrada | Obrigatória | Se faltar |
|---|---|---|
| Tipo de venda: perpétuo, lançamento pago, high ticket por aplicação, serviço, oferta temporal | sim | inferir pelo ticket e pelo funil e rotular |
| Oferta completa: entregáveis, bônus, preço cheio e de venda, parcela exata do checkout, Pix, garantia, prazo de acesso | sim | perguntar; seção de preço fica em lacuna |
| Big idea, promessa primária e mecanismo (MP/MS) com nome | sim | rodar `big-idea`, `promessa-primaria`, `mecanismo-mp-ms` |
| Provas: depoimentos autorizados, prints, números, logos, cases | sim | inventário do que existe; seção sem prova vira lacuna declarada |
| Público, consciência e tráfego (frio, morno, base) | sim | assumir frio e rotular |
| Bio do expert com 1 número objetivo | sim | `credibilidade-do-expert` |
| VSL (existe ou não) | não | a anatomia indica onde entra; sem VSL, a página precisa ser autoportante |
| Logística (lançamento pago): data, hora, plataforma, replay, lotes | sim para 4.8 | perguntar |

No máximo 3 perguntas por rodada; o resto segue com suposição rotulada.

## Núcleo do método

### Tabela 1 · Seletor de anatomia

| Anatomia | Use quando | Ticket típico | Seções | Arquivo |
|---|---|---|---|---|
| **Perpétuo · curso médio** | curso com método próprio vendido o ano todo, com ou sem VSL | R$ 297–2.000 | 12 | `reference/01` |
| **Perpétuo · formação longa** | nova carreira ou categoria que o público ainda não entende | R$ 1.000–5.000 | 22 | `reference/01` |
| **Low ticket / e-book** | micro-solução, tráfego frio, decisão em segundos | até R$ 197 | 15 | `reference/02` |
| **Assinatura / ferramenta** | software, app, clube, recorrência com teste | mensal | 13 | `reference/03` |
| **Lançamento pago / imersão** | evento ao vivo pago (workshop, imersão, masterclass) com lote | R$ 27–497 | 15 | `reference/04` |
| **High ticket com taxa de reserva** | mentoria vendida por aplicação + closer, em perpétuo | acima de R$ 5.000 | 11 | `reference/05` |
| **Serviço** | prestador (copy, estratégia, consultoria) vendendo projeto | variável | 8 (curta) / 11 (longa) + DM | `reference/06` |
| **Variante · oferta temporal** | mês temático (Black November, aniversário) sobre página perpétua | qualquer | 7 | `reference/07` |

Desempate: a anatomia segue o **modo de compra**, não o produto. O mesmo curso em lançamento pago usa 4.8; em perpétuo, 4.10 ou S-03.

### Tabela 2 · As perguntas que toda página responde (e em que seção)

| Pergunta do comprador | Seção que responde | Critério observável |
|---|---|---|
| Isto é para mim? | dobra 1 (rótulo de público) + "para quem é" / autoteste | o leitor se reconhece em 1 de 6–7 itens em 1ª pessoa |
| O que eu ganho? | headline + sub + benefícios-âncora | resultado com número, prazo ou cena |
| Por que até hoje não deu certo? | inimigo / mecanismo do problema | culpa transferida para uma causa nomeada |
| Por que isto funciona? | mecanismo da solução / pilares | nome próprio e ligação lógica com a causa |
| Funciona para gente como eu? | prova por especificidade | nicho + número + prazo, nichos variados |
| Quem é você? | bio | 1 prova objetiva + 1 subjetiva |
| O que eu recebo? | entregáveis em benefício | benefício de uso por item, não grade |
| Quanto custa e por que esse preço? | stack, ancoragem, preço | valor antes do número, motivo do desconto |
| E se não der certo? | garantia | prazo ≥ 7 dias, como pedir, o que fica |
| Por que agora? | escassez justificada | motivo da oferta (lote, turma, limite técnico) |
| Como funciona depois que eu pago? | FAQ operacional / "comprei, e agora?" | acesso, prazo, plataforma, pagamento |

### Tabela 3 · Padrões táticos do swipe (usar 4–6 por página)

Detalhe e moldes em `reference/00-padroes-taticos-do-swipe.md`.

| Padrão | Função | Onde entra |
|---|---|---|
| Headline por estado do lead (prontidão / oportunidade / urgência oculta) | testar o ângulo isolando só a headline | dobra 1 |
| Stack com ancoragem riscada (simples ou dupla) | valor antes do preço | oferta |
| Garantia que inverte o risco | reduzir o medo de errar | após o preço |
| Escassez justificada | urgência crível | após o preço e no fim |
| Autoridade pela vulnerabilidade | credencial que aparece enquanto é negada | bio |
| Autoteste de qualificação | o leitor se diagnostica | para quem é |
| Inimigo metodológico ("o mercado diz × eu acredito") | posicionar contra o jeito comum | antes do método |
| Prova social por especificidade | matar o "não funciona para mim" | depois da promessa e antes da oferta |

### Tabela 4 · Ritmo de CTA

| Comprimento | CTAs | Posições |
|---|---|---|
| Curta (low ticket, serviço curto) | 3–4 | dobra 1 · depois da prova · depois da oferta · fim |
| Média (perpétuo curso) | 4–6 | dobra 1 · depois do mural de prova · depois do método · oferta · garantia · fim |
| Longa (formação, lançamento pago) | 6–8 | a cada 2–3 seções a partir da oferta; nunca antes da 1ª prova, exceto na dobra 1 |

Texto do botão: verbo + benefício ("quero começar a precificar certo"), nunca "clique aqui" ou "comprar".

## Processo

1. **Ficha da oferta.** Tabela com tipo de venda, ticket, tráfego, oferta completa, provas disponíveis e rótulos.
   **Portão 0:** sem a `COP-<Produto>.md` do produto preenchida (oferta fechada, com preço, garantia e entregáveis, e promessa primária), não escreva: leve ao preenchimento da COP (`auditor-de-oferta`, `promessa-primaria`).
2. **Escolha a anatomia** pela Tabela 1 e registre em 2 linhas por que ela e não a vizinha.
3. **Mapa de seções.** Abra o arquivo da anatomia e copie a lista de seções na ordem. Para cada seção preencha: função (a pergunta que responde), material disponível, rótulo.
   **Portão 1 · material por seção:** seção sem material: crie o que falta, marque `[INVENTADO]` e liste no fim; fato da oferta (preço, parcela, garantia) fica `[A PREENCHER]`.

   **Fichas da biblioteca (antes de redigir qualquer seção).** Se o cofre tem `01-Base/Paginas/Referencias/`, leia o `_INDICE.md` de lá (as primeiras de cada pasta são as prioritárias; ⭐ = faixa top) e, para cada seção do mapa, rode a busca pelo frontmatter com o que já sabe (nicho, tom, `--mobile ok`), gravando o log ao lado do arquivo de saída:
   ```sh
   python3 "<SKILLS>/pagina-foda/padrao/ferramentas/fichas.py" buscar <secao> --nicho <...> --tom <...> --mobile ok --log "<pasta da saída>/FICHAS-USADAS.md"
   python3 "<SKILLS>/pagina-foda/padrao/ferramentas/fichas.py" usar --secao "<nome da seção>" --ficha <codigo> --motivo "<1 linha>" --log "<pasta da saída>/FICHAS-USADAS.md"
   ```
   Também vale o **código do cardápio** do pedido (`pagina:<secao>:<slug>`, ex.: `pagina:hero:liquid-metal-hero`): o `usar --ficha` converte para o caminho da ficha; num cofre sem a biblioteca de fichas, ele registra o padrão do kit da `pagina-foda` (ou o efeito de animação) que atende o código, e na coluna da ficha vai o código do pedido ou o nome do padrão. Para achar o código: `python3 "<raiz do cofre>/.claude/skills/cardapio/cardapio.py" busca <termo>`.
   (`<SKILLS>` é a pasta das skills instaladas, a mãe da pasta desta skill. Saída fora do cofre: passe `--raiz "<raiz do cofre>"` antes de `buscar`/`usar`.) Seções: `hero`, `captura`, `cta`, `precos`, `depoimentos`, `beneficios`, `faq`, `comparativo`, `rodape`, `contador`, `selo`, `navegacao`, `fundo`, `texto-animado`. Escolha uma ficha por seção e escreva o **código da ficha** (o caminho dentro de `Referencias`, sem `.md`, ex.: `Secoes/Captura/sign-up`) na coluna "Ficha" do mapa: é o que o `pagina-foda` vai montar. A ficha orienta o formato visual (campos, ordem dos blocos, onde fica o botão); o texto continua sendo o desta skill. Para uma função específica, use `--texto` (ex.: `buscar contador --texto countdown regressiva`); se o script avisar que um valor não existe, troque pelo sugerido. Seção sem categoria própria (bio, mecanismo, quebra de ceticismo, história): busque a mais próxima (`depoimentos`, `beneficios`, `comparativo`) e, se nada servir, registre com `usar --secao "<nome>" --sem-ficha --motivo "<1 linha>"` e escreva `sem ficha` na coluna. Sem o script, filtre à mão (`categoria`, `faixa`, `estilo`, `tom`, `nichos`, `mobile` no frontmatter) e anote as fichas no mesmo log. Sem a biblioteca no cofre, avise numa linha e siga.
4. **Headlines.** Escreva 3 versões da headline da dobra 1 pelo padrão de estado do lead (prontidão, oportunidade, urgência oculta), cada uma com sub. Escolha a de controle e marque as outras 2 como variantes de teste, com o resto da página idêntico.
   **Portão 2 · promessa:** cada headline traz promessa clara e específica (o quê, para quem, em quanto tempo). Se não, reescreva.
5. **Escolha 4–6 padrões táticos** (Tabela 3) e diga em que seção cada um entra.
6. **Redija seção a seção** na ordem do mapa, com subtítulo, texto e, quando houver, indicação visual entre colchetes (`[mockup dos entregáveis]`, `[mural de prints]`). O bloco de preço vem de `secao-de-preco-e-garantia` ou é escrito aqui com as mesmas regras (valor antes do número, motivo do desconto, parcela igual ao checkout).
7. **Ritmo de CTA** pela Tabela 4, com textos de botão diferentes entre si.
8. **FAQ** com 6–10 perguntas reais: acesso e prazo, ao vivo ou gravado, formas de pagamento, garantia, "funciona para quem…?" (qualificação), nota fiscal. Cada resposta em até 3 linhas.
   **Portão 3 · números:** stack, parcela, Pix, preço por dia e vagas conferem com a ficha. Divergência trava a entrega.
9. **Revisão.** Passe a página pela Tabela 2: cada pergunta tem seção. Leia em voz alta a dobra 1 e o bloco de preço.
10. **Avaliação separada.** Com Task, subagente aplica a Rubrica recebendo só a página e a ficha da oferta. Sem Task, `[AUTOAVALIADO]`.

## Rubrica

Notas 0/1/2. Média < 1,4 ou qualquer 0 em Números ou Compliance = reescrever.

| Critério | 0 | 1 | 2 |
|---|---|---|---|
| Anatomia | errada para o modo de compra | certa, sem justificativa | certa e justificada contra a vizinha |
| Dobra 1 | promessa vaga, sem CTA visível | promessa clara, CTA visível | rótulo de público, promessa com número ou prazo, sub, CTA; 3 headlines testáveis |
| Perguntas do comprador | 4+ perguntas sem seção | 1–3 sem seção | as 11 cobertas ou ausência justificada |
| Mecanismo e inimigo | ausentes | nomeados, sem ligação lógica | causa nomeada + solução encaixada |
| Prova | genérica ("mudou minha vida") | específica em parte | nicho + número + prazo, nichos variados, rótulos |
| Oferta e preço | preço antes do valor, desconto sem motivo | valor antes do preço | stack com origem, motivo, Regra do 100, parcela conferida |
| Garantia e escassez | ausente | genérica | garantia com como pedir; escassez com motivo |
| CTA | "clique aqui", poucos ou demais | número certo, textos iguais | número e posição certos, verbo + benefício, variados |
| Leitura no celular | blocos de 6+ linhas | irregular | parágrafos ≤ 3 linhas, subtítulos frequentes |
| Compliance e proibições | "não é custo, é investimento", travessão | 1 deslize | limpo, disclaimer quando cabe |

## Exemplo

> **Fictício.** Cliente E, fisioterapeuta que ensina outros fisioterapeutas autônomos a encher a agenda sem baixar o preço. Produto: "Agenda Particular", curso de 5 módulos + 4 encontros ao vivo + planilha de retorno de pacientes. Perpétuo com VSL de 9 min. R$ 697 no Pix ou 12x de R$ 72,08 [valor fictício, conferir no checkout]. Turma anterior R$ 997 [FATO]. 186 alunos [FATO]. MP: "agenda de convênio" (o profissional aprende a depender de encaminhamento). MS: "Ciclo de Retorno" (reavaliação marcada antes de o paciente ter alta). Verbatim: "eu atendo bem, mas o paciente melhora e some".

**Escolha:** perpétuo · curso médio (S-03 padrão A). A formação longa sobraria: o público já entende a profissão, precisa de um método.

**Mapa (12 seções):** 1 headline de transformação + sub + CTA · 2 VSL · 3 mural de prova · 4 inimigo + história curta da expert · 5 pilares do Ciclo de Retorno · 6 autoteste + antes e depois em 2 colunas · 7 diferencial de entrega · 8 bônus · 9 resumo "você tem acesso a" + preço + CTA · 10 WhatsApp para dúvidas · 11 sobre a expert · 12 FAQ operacional.

**3 headlines (dobra 1):**
- Prontidão: "O método de reavaliação que faz o paciente particular voltar sem você correr atrás."
- Oportunidade: "Saia da dependência do convênio e monte uma agenda particular com os pacientes que você já atendeu."
- Urgência oculta (controle): "Faça seus pacientes particulares voltarem para reavaliação todo mês, mesmo que hoje eles sumam na alta."

**Seção 4 · inimigo (trecho):**

> Quase todo curso de marketing para fisioterapeuta manda postar todo dia, gravar dancinha e fazer promoção de pacote.
> Eu tentei. Ganhei seguidor e continuei com a agenda furada.
> O que mudou minha clínica aconteceu dentro da sala de atendimento, no dia da alta.

**Seção 6 · autoteste (trecho):**

> Marque o que acontece com você:
> ☐ o paciente melhora e some
> ☐ você baixa o preço para fechar pacote
> ☐ metade da semana depende de encaminhamento
> Se marcou uma, essa página foi escrita pra você.

**Por que funciona:** o verbatim "melhora e some" vira item do autoteste e da headline de controle; o inimigo é um jeito de fazer, sem pessoas atacadas. **Onde seria fraco:** sem os 186 alunos com nicho e cidade no mural, a seção 3 vira depoimento genérico; a coleta precisa vir antes do layout.

## Anti-patterns

1. **Anatomia pelo produto.** Ruim: página de lançamento pago para curso perpétuo. Correção: escolher pelo modo de compra.
2. **Grade de módulos no lugar de benefício.** Ruim: "Módulo 3: Gestão de agenda". Correção: "no módulo 3 você monta a régua de retorno que marca a reavaliação antes da alta".
3. **Mural de depoimento genérico.** Ruim: "amei o curso!". Correção: nicho + número + prazo, nichos variados (padrão de especificidade).
4. **Preço solto.** Ruim: "por apenas R$ 697". Correção: stack com origem, motivo do desconto, parcela do checkout.
5. **"Não é custo, é investimento".** Correção: mostrar a conta do retorno, rotulada como estimativa.
6. **Escassez de enfeite.** Ruim: contador que reinicia a cada visita. Correção: motivo da oferta (lote, turma, limite técnico; o que o dono não deu, `[INSERIR …]`) ou nenhum contador.
7. **CTA "clique aqui".** Correção: verbo + benefício, texto diferente em cada botão.
8. **FAQ de marketing.** Ruim: "por que este curso é incrível?". Correção: perguntas reais de acesso, pagamento e qualificação.
9. **Bio no topo.** Ruim: a página abre com a trajetória da expert. Correção: bio depois da prova, com 1 número objetivo.
10. **Headline sem teste.** Correção: 3 versões por estado do lead, resto da página idêntico.

## Critérios de aceite

- [ ] Ficha da oferta preenchida e portão 0 aprovado
- [ ] Anatomia escolhida e justificada contra a vizinha
- [ ] Mapa com função de cada seção, material e rótulo; lacunas listadas
- [ ] Cada seção do mapa com o código da ficha de `01-Base/Paginas/Referencias` (ou `sem ficha · motivo`) e o `FICHAS-USADAS.md` gravado
- [ ] 3 headlines por estado do lead, controle marcado
- [ ] 4–6 padrões táticos aplicados e localizados
- [ ] As 11 perguntas do comprador respondidas ou ausência justificada
- [ ] Bloco de preço com valor antes do número, motivo, parcela e Pix conferidos
- [ ] Garantia ≥ 7 dias com como pedir; escassez como o dono definiu
- [ ] Ritmo de CTA da Tabela 4, botões com verbo + benefício
- [ ] FAQ com 6–10 perguntas reais
- [ ] Rubrica aplicada por avaliador separado ou `[AUTOAVALIADO]`
- [ ] Sem proibições da casa; `anti-ia` indicados antes de publicar

## Saída

Arquivo sugerido: `Pagina De Vendas - <Produto> - <Anatomia> - AAAA-MM-DD.md`

```markdown
# Página de vendas · <produto> · anatomia <nome>
## 0. Ficha da oferta (com rótulos)
## 1. Por que esta anatomia
## 2. Mapa de seções
| # | Seção | Função (pergunta que responde) | Material | Rótulo | CTA? | Ficha |
## 3. Headlines de teste
Controle · Variante prontidão · Variante oportunidade (com sub)
## 4. Padrões táticos aplicados (seção → padrão)
## 5. Página (seção a seção)
### Seção N · <nome>
[visual] texto · [BOTÃO: texto]
## 6. FAQ
## 7. Trechos [INVENTADO] e coleta pendente
## 8. Avaliação (banca ou [AUTOAVALIADO])
## 9. Fichas usadas (do FICHAS-USADAS.md: seção ← código da ficha)
```

## Encadeamento

- **Vem antes:** `briefing-concepcao`, `big-idea`, `promessa-primaria`, `mecanismo-mp-ms`, `auditor-de-oferta`, `credibilidade-do-expert`, `arquiteto-de-provas`, `entrevista-hot-button`, `low-ticket-completo` (quando é LT).
- **Vem junto:** `headlines-dr-38-atalhos` e `pontuador-de-headlines` (mais variantes de headline), `secao-de-preco-e-garantia` (bloco de preço), `escada-de-bonus`, `quebra-de-objecoes` (FAQ), `vsl-br` (vídeo da dobra).
- **Vem depois:** `checkout-e-fechamento` (checkout, bump, P.S.), `qa-final-dr`, `anti-ia`, a revisão de risco do `copy-unleashed` (opcional, só se o dono pedir), `paginas-de-funil` (obrigado pós-compra).

## Fontes

- MCEX · S-02 · anatomia de página de lançamento pago (imersão de R$ 97) em 14 seções + elementos visuais recorrentes.
- MCEX · S-03 · perpétuo padrão A (curso médio), B (e-book/low ticket) e C (assinatura), com a variante de formação longa.
- MCEX · F-41 a F-48 · padrões táticos do swipe: headline por estado do lead, stack riscado, garantias, escassez justificada, autoridade pela vulnerabilidade, autoteste, inimigo metodológico, prova por especificidade.
- MCEX · F-21 (Hormozi) e F-27 (Kennedy) · bônus × objeção, 5 garantias, checklist DR.
- DRV08 · 4.8–4.14, F43, F46, F37, F22, F05 · anatomias de lançamento pago, low ticket, formação longa, high ticket com taxa de reserva, serviço e Black November.
- DRV06 · F34 · PV de low ticket em 3 blocos e regra de comunicar valor em 15 s.
- Mapa: padrões táticos → `reference/00` · perpétuo → `reference/01` · low ticket → `reference/02` · assinatura → `reference/03` · lançamento pago → `reference/04` · high ticket → `reference/05` · serviço → `reference/06` · oferta temporal → `reference/07`.
