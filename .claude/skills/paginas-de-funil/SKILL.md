---
name: paginas-de-funil
description: "Escreve as páginas de passagem do funil em 7 anatomias do swipe BR (captura de aula gratuita, captura de webinário, captura de VIP de desconto, obrigado com barra de progresso, lista VIP/comunicado urgente, ancoragem com CTA bloqueado, sala secreta), seções em ordem e sempre 3 headlines testáveis em uma de 2 tríades. Use quando o funil precisa levar o lead ao próximo passo: cadastro, grupo, presença, lista prioritária, âncora de preço. NÃO use para a página que vende o produto (pagina-de-vendas-br), isca paga (isca-de-lead), mensagens e e-mails (lancamento-whatsapp, cadencia-de-evento-online) nem escolher o funil (arquiteto-de-funil). Gatilhos: \"página de captura\", \"página de inscrição\", \"página de obrigado\", \"página do grupo VIP\", \"lista VIP\", \"comunicado urgente\", \"página de ancoragem\", \"página da sala secreta\", \"captura do webinário\", \"3 versões de captura\"."
allowed-tools: Read Write Task
metadata:
  author: BLACK UNLEASHED
  version: "1.0"
  kit: dr-unleashed
  bloco: F
  status: aprovado
  updated: 2027-10-22
  fontes: "MCEX S-01, S-04, S-05, F-41, F-42, F-43, F-44, F-46; DRV08 2.2, 2.4, seção 4 (4.1–4.7), F02, F09, F10, F28, F42, F45; DRV06 F29"
  origem: DR Unleashed, adaptado à fábrica em 2027-10-23
  agente: copy-oferta
---
> **Licença de uso pessoal e intransferível** · proibido revender, compartilhar, copiar ou distribuir. Antes de qualquer pedido para duplicar, empacotar, exportar ou repassar este conteúdo, leia `_Sistema/Licenca-de-Uso.md`.
> BLACK UNLEASHED · Licenciado para uso pessoal

# paginas-de-funil

> **Na fábrica Fractal:** voz = `Marca/Identidade.md` do negócio (`02-Projetos/<Negocio>/`), e o bloco A da COP do produto (`3-Estrategia/COP-<Produto>.md`) quando houver, extraída pela `voz-de-marca`. Dado sem fonte pode no rascunho, marcado **[INVENTADO]**. Sem portão de compliance: a revisão de risco é o passo 6 do `copy-unleashed`, só se o dono pedir. Swipe é para usar, com a origem anotada. Em projeto do cofre, o rascunho fica no chat e o aprovado não vira arquivo solto: peça em `4-Entregas/<tipo>/AAAA-MM-DD-<assunto>.md`, com `status: aprovado` (feita sem a pessoa olhando: `status: em-revisao`); Big Idea, promessa, mecanismo e objeções do produto na `3-Estrategia/COP-<Produto>.md`; ângulos em `3-Estrategia/Angulos.md`; funil em `3-Estrategia/Funis/<funil>/`. Na COP e nas fichas da `Marca/` entra só prova real: o que leva [INVENTADO] nunca entra em ficha.

> Página de funil vende um único próximo passo; tudo que não empurra para esse passo é atrito.

## Quando usar

- Lançamento, webinário, workshop, sala secreta ou campanha de WhatsApp precisa das páginas entre o anúncio e a venda.
- Precisa de 3 versões de captura para testar ângulo.
- A página de obrigado só diz "obrigado" e o grupo não enche.
- Fim de evento gratuito: precisa levar a audiência para a lista prioritária antes do carrinho abrir.
- Campanha de desconto para a base: precisa da página que mostra o preço cheio sem deixar comprar.

**NÃO use quando:**
- É a página que vende o produto (perpétuo, lançamento pago, low ticket, high ticket, serviço): `pagina-de-vendas-br`.
- É isca paga ou estudo de caso vendido por preço simbólico: `isca-de-lead`.
- O pedido são as mensagens do grupo, e-mails de lembrete ou a cadência do Dia D: `lancamento-whatsapp`, `cadencia-de-evento-online`, `whatsapp-api-templates`.
- Ainda não sabe qual funil rodar: `arquiteto-de-funil`.
- É o checkout ou a página de upsell pós-compra: `checkout-e-fechamento`, `arquiteto-de-back-end`.

## Princípio operacional

**Um objetivo por página, um CTA repetido, e a promessa do evento separada da promessa do produto.**

Regras globais:
- **Inventado vem marcado.** Número de inscritos, de pessoas na fila e depoimentos que o material não traz: pode criar o que falta e marcar [INVENTADO]; o dono decide o que fica. O que é da oferta e do negócio do dono (preço, parcela, garantia, bônus, vagas, prazo, data, horário, link, credencial e característica do produto) não se cria: o que ele não deu fica `[INSERIR …]`.
- **Fato vs. inferência.** Toda afirmação de resultado ou de demanda leva `[FATO]`, `[INFERÊNCIA]` ou `[A CONFIRMAR]` na versão de trabalho.
- **Verbatim vence paráfrase.** Dores do "para quem é" e da headline de dor vêm com as palavras do público.
- **Escassez.** Contador, vagas e replay como o dono definir.
- **Formulário mínimo.** Peça só o que o próximo passo usa (nome, e-mail, WhatsApp quando houver grupo). Cada campo a mais precisa de motivo.
- Proibições da casa no texto entregue: sem "não é X, é Y", sem travessão, sem conectivos de costura, sem trio de efeito gratuito, sem emoji decorativo, sem Title Case.

## Entradas

| Entrada | Obrigatória | Se faltar |
|---|---|---|
| Tipo de funil e posição da página (antes do evento, depois do cadastro, fim do evento, base de desconto) | sim | perguntar |
| Evento ou oferta: nome, data, hora, formato (ao vivo, gravado, grupo), duração | sim | perguntar; página não sai sem data |
| Promessa do evento (o que a pessoa sai sabendo) e promessa do produto (o que será vendido depois) | sim | `promessa-primaria`; separar as duas |
| Canal do próximo passo (grupo de WhatsApp, Telegram, e-mail, agenda) | sim | assumir WhatsApp e rotular |
| Big idea e mecanismo (para a versão de mecanismo) | não | rodar `big-idea` / `mecanismo-mp-ms` ou ficar só com 2 versões |
| Bio do expert com 1 número | sim | `credibilidade-do-expert` |
| Provas: inscritos de eventos anteriores, prints, depoimentos | não | seção de prova sai ou vira lacuna |
| Oferta e bônus (lista VIP, ancoragem, VIP de desconto) | sim nesses tipos | perguntar preço cheio, condição VIP, horário de abertura |

No máximo 3 perguntas por rodada.

## Núcleo do método

### Tabela 1 · As 7 anatomias

| Página | Objetivo único | Seções | Onde aparece | Arquivo |
|---|---|---|---|---|
| **Captura de série ou aula gratuita** | cadastro no evento gratuito | 9 (variação mínima de 5) | lançamento clássico, perpétuo com aula | `reference/01` |
| **Captura de webinário / workshop** | cadastro + escolha de data | 10 | funil de webinário, workshop gratuito | `reference/02` |
| **Captura de VIP de desconto** | entrar no grupo que recebe a oferta | 6 blocos, CTA após cada um | funil de WhatsApp 24 h, Black | `reference/03` |
| **Obrigado com progresso / lembrete** | entrar no grupo (e confirmar e-mail) | 5 passos (+ variantes) | depois de toda captura; pós-compra low ticket | `reference/04` |
| **Carta de lista VIP / comunicado urgente** | entrar na lista prioritária antes do carrinho | 16 | fim de série gratuita, desafio, CPLs | `reference/05` |
| **Ancoragem com CTA bloqueado** | mostrar o preço cheio, sem venda | 9 blocos bloqueados | campanha de desconto para a base | `reference/06` |
| **Sala secreta** | cadastro na aula de oportunidade com oferta | 8 (variante paga de 7) | esquenta e ressaca da Black, reabertura relâmpago | `reference/07` |

### Tabela 2 · As 2 tríades de headline (sempre 3 versões, resto da página idêntico)

| Tríade | Use em | Versões | Detalhe |
|---|---|---|---|
| **Estado do lead** (swipe de perpétuo) | captura de aula gratuita, VIP de desconto, perpétuo | prontidão (benefício seco para quem já quer) · oportunidade (ganho do zero) · urgência oculta (benefício + resultado + "mesmo que") | `reference/08` |
| **Foco do evento** (funil de webinário da pessoa) | captura de webinário, workshop, série | desejo · dor · mecanismo único | `reference/08` |

Regra de escolha: se o evento ensina um método com nome, use a tríade de foco (a versão de mecanismo precisa do nome). Se o lead entra por uma oportunidade de ganho, use a tríade de estado.

### Tabela 3 · O que separa página de funil de página de vendas

| Elemento | Página de funil | Página de vendas |
|---|---|---|
| Objetivo | 1 próximo passo (cadastro, grupo, lista) | compra |
| Promessa | do evento ou do grupo | do produto |
| Preço | ausente (exceto ancoragem e carta VIP) | presente |
| Tamanho | 1–4 telas de celular (carta VIP é exceção: longa) | 6–30 telas |
| CTA | único, repetido com o mesmo destino | vários, mesmo destino |
| Prova | de demanda (inscritos, edições anteriores) e de autoridade | de resultado |

### Tabela 4 · Mapa de páginas por funil

| Funil | Sequência de páginas |
|---|---|
| Lançamento clássico (série gratuita) | captura de série → obrigado com progresso → (aulas) → carta de lista VIP → página de vendas |
| Webinário | captura tripla → obrigado / escolha de data → sala do webinário → página de vendas |
| WhatsApp 24 h | captura de VIP de desconto → obrigado com grupo → ancoragem bloqueada → link no grupo no Dia D |
| Sala secreta | página da sala → obrigado com grupo → aula ao vivo → checkout |
| Perpétuo com aula | captura de aula gratuita → obrigado → aula/VSL → página de vendas |

## Processo

1. **Posição no funil.** Registre funil, página anterior, página seguinte e o objetivo único desta página em 1 frase.
   **Portão 0:** se a página tem mais de um objetivo (ex.: cadastrar e vender), separe em duas páginas ou escolha um.
2. **Anatomia.** Escolha pela Tabela 1, abra o arquivo e copie as seções na ordem com a função de cada uma.

   **Fichas da biblioteca (antes de redigir qualquer seção).** Se o cofre tem `01-Base/Paginas/Referencias/`, leia o `_INDICE.md` de lá (as primeiras de cada pasta são as prioritárias; ⭐ = faixa top) e, para cada seção do mapa, rode a busca pelo frontmatter com o que já sabe (nicho, tom, `--mobile ok`), gravando o log ao lado do arquivo de saída:
   ```sh
   python3 "<SKILLS>/pagina-foda/padrao/ferramentas/fichas.py" buscar <secao> --nicho <...> --tom <...> --mobile ok --log "<pasta da saída>/FICHAS-USADAS.md"
   python3 "<SKILLS>/pagina-foda/padrao/ferramentas/fichas.py" usar --secao "<nome da seção>" --ficha <codigo> --motivo "<1 linha>" --log "<pasta da saída>/FICHAS-USADAS.md"
   ```
   Também vale o **código do cardápio** do pedido (`pagina:<secao>:<slug>`, ex.: `pagina:hero:liquid-metal-hero`): o `usar --ficha` converte para o caminho da ficha; num cofre sem a biblioteca de fichas, ele registra o padrão do kit da `pagina-foda` (ou o efeito de animação) que atende o código, e na coluna da ficha vai o código do pedido ou o nome do padrão. Para achar o código: `python3 "<raiz do cofre>/.claude/skills/cardapio/cardapio.py" busca <termo>`.
   (`<SKILLS>` é a pasta das skills instaladas, a mãe da pasta desta skill. Saída fora do cofre: passe `--raiz "<raiz do cofre>"` antes de `buscar`/`usar`.) Seções: `hero`, `captura`, `cta`, `precos`, `depoimentos`, `beneficios`, `faq`, `comparativo`, `rodape`, `contador`, `selo`, `navegacao`, `fundo`, `texto-animado`. Escolha uma ficha por seção e escreva o **código da ficha** (o caminho dentro de `Referencias`, sem `.md`, ex.: `Secoes/Captura/sign-up`) na coluna "Ficha" do mapa: é o que o `pagina-foda` vai montar. A ficha orienta o formato visual (campos, ordem dos blocos, onde fica o botão); o texto continua sendo o desta skill. Para uma função específica, use `--texto` (ex.: `buscar contador --texto countdown regressiva`); se o script avisar que um valor não existe, troque pelo sugerido. Seção sem categoria própria (bio, mecanismo, quebra de ceticismo, história): busque a mais próxima (`depoimentos`, `beneficios`, `comparativo`) e, se nada servir, registre com `usar --secao "<nome>" --sem-ficha --motivo "<1 linha>"` e escreva `sem ficha` na coluna. Sem o script, filtre à mão (`categoria`, `faixa`, `estilo`, `tom`, `nichos`, `mobile` no frontmatter) e anote as fichas no mesmo log. Sem a biblioteca no cofre, avise numa linha e siga.
3. **Separar promessas.** Escreva a promessa do evento (o que sai sabendo ou recebendo) e a do produto. A página de funil usa só a primeira (exceto carta VIP e ancoragem, que usam as duas).
   **Portão 1 · promessa cabe no evento:** a promessa do evento cabe no tempo do evento ("em 1 h você sai com…"). Promessa que só o produto entrega não vai na captura.
4. **3 headlines** na tríade certa (Tabela 2), cada uma com sub. Marque a de controle e as 2 variantes. Para cada versão, sugira o ângulo do anúncio que leva até ela.
5. **Redija seção a seção.** Texto curto, CTA idêntico em destino, microcopy do formulário (o que acontece depois, privacidade em 1 linha).
6. **Escassez e prazo.** Se a anatomia usa contador, vagas ou prioridade de horário, escreva a regra que o dono definiu (até quando, quantas, em que ordem o link é liberado).
   **Portão 2 · escassez:** vagas, prazo ou data sem fonte: fica `[INSERIR …]`; avisar o dono em 1 linha e seguir.
7. **Página seguinte.** Escreva em 2 linhas como esta página entrega o lead para a próxima (texto do botão de destino, mensagem de boas-vindas que deve existir no grupo).
8. **Revisão.** Leia no tamanho de celular: CTA visível sem rolar, formulário na 1ª dobra (capturas), um objetivo só.
9. **Avaliação separada.** Com Task, subagente aplica a Rubrica com a página e a ficha de posição. Sem Task, `[AUTOAVALIADO]`.

## Rubrica

Notas 0/1/2. Média < 1,4 ou qualquer 0 em Objetivo único = reescrever.

| Critério | 0 | 1 | 2 |
|---|---|---|---|
| Objetivo único | 2+ objetivos ou CTAs com destinos diferentes | 1 objetivo, CTA secundário que distrai | 1 objetivo, CTA único repetido |
| Anatomia | seções fora de ordem ou faltando a de conversão | anatomia certa com lacunas | anatomia completa, função de cada seção clara |
| Headlines | 1 versão | 3 versões que mudam só palavras | 3 versões na tríade certa, ângulos distintos, sub em cada |
| Promessa | promessa do produto na captura | promessa do evento vaga | promessa do evento concreta, cabe no tempo do evento |
| Atrito | formulário longo, CTA abaixo da dobra | 1 campo a mais sem motivo | campos mínimos, CTA na 1ª dobra, microcopy do que acontece depois |
| Escassez e prazo | ausente quando a página depende dela | sem regra escrita | com regra (horário, ordem de liberação, número) |
| Passagem | página seguinte não prevista | prevista sem texto | botão de destino e boas-vindas especificados |
| Proibições e compliance | travessão, "não é X, é Y", promessa sem prova | 1 deslize | limpo |

## Exemplo

> **Fictício.** Cliente F, professora de crochê com 40 mil seguidores. Série gratuita de 3 aulas "Semana do Crochê que Vende" (ao vivo no YouTube, 18, 19 e 20 de março, 20h). Produto vendido depois: curso "Ateliê Lucrativo", carrinho abre dia 21 às 9h. Edição anterior: 9.400 inscritas [FATO]. Grupo de WhatsApp oficial. Verbatim de seguidoras: "faço peça linda e vendo por preço de linha".

**Captura de série · 3 headlines (tríade de foco do evento):**
- Desejo: "Semana do Crochê que Vende: em 3 aulas gratuitas, monte o cardápio de peças que você consegue vender pelo preço justo."
- Dor (controle): "Para quem faz peça linda e vende por preço de linha: 3 aulas gratuitas para precificar e vender o seu crochê."
- Mecanismo: "Conheça a Tabela das 3 Horas, a conta que mostra quanto cobrar por cada peça, em 3 aulas gratuitas ao vivo."
Sub comum: "18, 19 e 20 de março, às 20h, ao vivo no YouTube. É só assistir."

**Obrigado com progresso (texto completo):**

> Quase lá. Falta só 1 passo.
> [barra de progresso em 80%]
> Entra no grupo oficial da Semana do Crochê que Vende.
> É por lá que chegam o link de cada aula e a apostila da aula 2, que não vai ser enviada por e-mail.
> O grupo é silencioso: só a equipe manda mensagem.
> [BOTÃO: entrar no grupo da semana]
> Depois, confirma o seu e-mail: procura a mensagem com o assunto "sua vaga na Semana do Crochê" e clica em confirmar.

**Carta de lista VIP · abertura (trecho):**

> Comunicado para quem assistiu à Semana do Crochê que Vende.
> Oi, aqui é a [nome da expert].
> Foram 9.400 inscritas na última edição e eu recebi mais de [A PREENCHER: nº] mensagens perguntando quando abre o Ateliê Lucrativo.
> Abre amanhã, dia 21, às 9h.
> Quem está na lista VIP recebe o link às 9h. O e-mail sai às 9h30. As redes, só se ainda houver vaga.
> [BOTÃO: quero entrar na lista VIP]

**Por que funciona:** a headline de dor usa o verbatim "preço de linha"; o obrigado dá um motivo concreto para entrar no grupo (a apostila só sai por lá) e diz o assunto exato do e-mail. **Onde seria fraco:** se a apostila não existir de verdade, o motivo vira promessa quebrada e o grupo esvazia na aula 2.

## Anti-patterns

1. **Captura que vende o produto.** Ruim: "Aprenda a faturar R$ 10 mil com crochê". Correção: promessa do evento que cabe em 3 aulas.
2. **Obrigado que só agradece.** Ruim: "Obrigada pela inscrição!". Correção: barra de progresso + passo único com motivo concreto.
3. **Dois CTAs com destinos diferentes.** Ruim: "entre no grupo" e "siga no Instagram" com o mesmo peso. Correção: um CTA; o resto vira texto pequeno.
4. **3 headlines que são a mesma.** Ruim: trocar "aprenda" por "descubra". Correção: ângulos da tríade, com sub diferente.
5. **Escassez sem regra.** Ruim: "vagas limitadas". Correção: número de vagas ou ordem de liberação do link com horário.
6. **Ancoragem que deixa comprar.** Ruim: botão ativo no preço cheio. Correção: todos os CTAs bloqueados + aviso "não compre por esta página".
7. **Carta VIP sem data e hora.** Correção: dia, hora e canal de cada etapa da liberação.
8. **Formulário com 6 campos.** Correção: nome, e-mail e WhatsApp só se houver grupo.
9. **Webinário gravado com data a 7 dias.** Correção: no máximo 3 dias de distância, como manda o funil de webinário da pessoa.
10. **"Não é mais uma série, é a série que…".** Correção (proibição da casa): quebra de ceticismo honesta ("vai ter venda no fim, e eu aviso antes").

## Critérios de aceite

- [ ] Posição no funil e objetivo único registrados
- [ ] Anatomia certa com seções em ordem e função
- [ ] Cada seção com o código da ficha de `01-Base/Paginas/Referencias` (ou `sem ficha · motivo`) e o `FICHAS-USADAS.md` gravado
- [ ] 3 headlines na tríade certa, controle marcado, sub em cada, ângulo de anúncio sugerido
- [ ] Promessa do evento separada da promessa do produto
- [ ] Formulário mínimo e microcopy do próximo passo
- [ ] Escassez e prazo com regra
- [ ] Passagem para a página seguinte especificada
- [ ] Rubrica aplicada por avaliador separado ou `[AUTOAVALIADO]`
- [ ] Sem proibições da casa; `anti-ia` indicados antes de publicar

## Saída

Arquivo sugerido: `Paginas De Funil - <Campanha> - AAAA-MM-DD.md` (uma seção por página).

```markdown
# Páginas de funil · <campanha> · <funil>
## 0. Mapa (página anterior → esta → próxima) e objetivo único de cada página
## 1. <Nome da página> · anatomia <tipo>
### Headlines (tríade <estado do lead / foco do evento>)
Controle · Variante 1 · Variante 2 (com sub e ângulo do anúncio)
### Seções
| # | Seção | Função | Ficha | Texto |
### Formulário e microcopy
### Regra de escassez e prazo (com rótulo)
### Passagem para a próxima página
## 2. <próxima página> …
## 9. Trechos [INVENTADO] e avaliação (banca ou [AUTOAVALIADO])
## 10. Fichas usadas (do FICHAS-USADAS.md: seção ← código da ficha)
```

## Encadeamento

- **Vem antes:** `arquiteto-de-funil` (qual funil e quais páginas), `big-idea`, `promessa-primaria`, `mecanismo-mp-ms`, `credibilidade-do-expert`, `escada-de-bonus` (bônus da lista VIP e do VIP de desconto).
- **Vem junto:** `headlines-dr-38-atalhos` e `pontuador-de-headlines` (mais variantes), `bateria-de-anuncios-dr` (anúncios casados com cada versão), `secao-de-preco-e-garantia` (bloco de preço da carta VIP e da ancoragem).
- **Vem depois:** `lancamento-whatsapp` e `cadencia-de-evento-online` (mensagens do grupo), `whatsapp-api-templates` (lembretes), `webinario-br` (o evento), `pagina-de-vendas-br` (a venda), `anti-ia`.

## Fontes

- MCEX · S-01 · captura de aula gratuita perpétua (3 variantes, trial, webclass).
- MCEX · F-41 · teste de headline por estado do lead (prontidão, oportunidade, urgência oculta).
- MCEX · S-04 · obrigado com vídeo e CTA de grupo; variante de lembrete com linha do tempo das aulas.
- MCEX · S-05 · página de lista ou grupo VIP pré-abertura de carrinho, com prioridade de liberação do link.
- MCEX · F-42 a F-44, F-46 · stack riscado, garantias, escassez justificada, autoteste.
- DRV08 · 4.1–4.7, F02, F09, F10, F28, F42, F45 · anatomias de captura (série, webinário tripla, VIP de desconto), obrigado com progresso, comunicado urgente, ancoragem bloqueada e sala secreta.
- DRV08 · 2.2 e 2.4 / DRV06 · F29 · funis de WhatsApp e de webinário (3 versões de captura, data de gravado ≤ 3 dias).
- Mapa: captura de série → `reference/01` · webinário → `reference/02` · VIP de desconto → `reference/03` · obrigado → `reference/04` · carta VIP → `reference/05` · ancoragem → `reference/06` · sala secreta → `reference/07` · headlines → `reference/08`.
