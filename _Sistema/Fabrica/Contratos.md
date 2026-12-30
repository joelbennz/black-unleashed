---
tipo: sistema
status: aprovado
criado: 2027-10-23
atualizado: 2027-11-16
---

# Contratos dos agentes (modo solo)

> No modo solo, quem pede é você, direto no chat, e o portão é o seu ok.

> Quem recebe o quê, entrega o quê e grava onde. `<p>` = `02-Projetos/<Negocio>/<projeto>` (sempre dois níveis: o negócio e, dentro dele, o projeto, com a etiqueta na frente: `P.OF-` Oferta, `P.CT-` Conteúdo, `P.PD-` Produto). Só o dono grava na pasta; os outros leem.
>
> **Herança:** todo agente lê nesta ordem: `CLAUDE.md` da raiz → `02-Projetos/<Negocio>/CLAUDE.md` → `Marca/` do negócio (Ficha-DNA, Identidade, Catálogo, Provas e Objeções) → `CLAUDE.md` do projeto e as pastas dele. O mais específico vence. Não existe Ficha-DNA nem pasta `Marca/` por produto: o pedaço de marca do produto é o bloco A da COP dele, e a identidade visual de um produto que tem logo ou cores próprios mora dentro da `Marca/` do negócio (`Identidade-<Produto>.md` e `Logo/<Produto>/`). A pasta do negócio não recebe entrega; na `Marca/` só gravam a Marca (Ficha-DNA, Identidade e as `Identidade-<Produto>.md`) e a Copy de Oferta (Catálogo e Provas), com o ok do dono.
>
> **Portão 1.** Sem nenhum negócio em `02-Projetos/` (as pastas `_Modelos` e `Exemplo-...` não contam), nenhum agente cria nada: diz que antes é preciso conhecer o negócio (uns 5 minutos) e devolve ao Arquiteto.
>
> **Peça ou ficha.** Peça (o que vai ao ar) feita sem a pessoa olhando nasce já na pasta do tipo da coluna "Grava em" (`<p>/4-Entregas/<tipo>/AAAA-MM-DD-<assunto>.md`, molde `_Sistema/Modelos/Projetos/Peca.md`), com `status: em-revisao`; aprovada, muda para `status: aprovado` no mesmo arquivo, sem mover. Ficha (a COP do produto, Ângulos, Funil, Dossiê, Metas, Playbook de Conteúdo, Ficha-DNA, Identidade, Catálogo) nasce e fica no lugar dela; só o status muda. Página, VSL e sequência só saem com a COP do produto preenchida. Regra completa: `_Sistema/Protocolo.md`, item 1.
>
> `<midia>` nesta tabela é a pasta de mídia ao lado do cofre, a da linha `midia_dir:` do `_Sistema/config.md`. Ela espelha o cofre: a pasta de mídia de uma peça é `<midia>/<p>/4-Entregas/<tipo>/<AAAA-MM-DD-assunto>/` (o nome do `.md` da peça), com `bruto/`, `trabalho/` e `final/`; o dono joga os arquivos em `<midia>/00-Entrada/` e o Vídeo ou a Imagem arrumam. Código, zips e coletas em massa vão para `<midia>/_Sistema/` (`gemea_dir:`). Regra completa no `05-Midia/CLAUDE.md` e no `CLAUDE.md` da raiz, seção "Cofre leve".

## Regra de velocidade (o dono, 25/10/2027, vale para todo agente)

Isto não é um time de humanos. **O único que traz lentidão para o processo é o dono.**

- **Prazo é contado no tempo do agente, não no calendário.** Ler, avaliar, planejar, escrever ou revisar: minutos. Executar, testar, montar, renderizar: horas. Nunca "segunda", "quarta", "fim de semana" para trabalho do time.
- **Começa na hora em que o pedido chega.** Nada de fila esperando o dia seguinte. Tudo o que não depende de outro pedido roda em paralelo, ao mesmo tempo.
- **Só tem data futura o que depende de alguém de fora do time:** o dono (gravação, aprovação, comando que só ele roda), um terceiro, ou uma janela real (aprovação do Meta, DNS, pagamento). Escreva no chat de quem é a espera.
- **Travou?** Diga em uma linha o que falta e de quem, e siga com o que dá para adiantar. Não espere parado.
- **Prazo errado é erro:** quem receber pedido com prazo espaçado corrige para o tempo real e avisa no chat.

| Agente | Fase | Recebe | Entrega | Grava em | Portão do dono |
|---|---|---|---|---|---|
| Espião de Mercado | 1 | Pedido com produto, público ou player | Estudos (dossiê + bruto), referências classificadas, transcrições | `<p>/2-Inteligencia/<categoria>/<Assunto>/` (`Dossie-<Assunto>.md` + `Bruto/`) e a linha no `Indice.md` · `04-Mercado/<categoria>/<Assunto>/` (quando um segundo projeto usa) | Não |
| Copy de Oferta | 1 | Dossiê + Ficha-DNA + briefing | Uma COP por produto, ângulos, funis; Catálogo e Provas do negócio; VSL, página, anúncios, e-mail e mensagem pontual de venda | Fichas: `<p>/3-Estrategia/` (`COP-<Produto>.md`, `Angulos.md`, `Funis/<funil>/`) e `02-Projetos/<Negocio>/Marca/` (`Catalogo.md`, `Provas-e-Objecoes.md`) · peças: `<p>/4-Entregas/<tipo>/` (`em-revisao` antes do ok, `aprovado` depois) | A COP de cada produto e cada copy final |
| Vídeo | 1 | Roteiro aprovado + gravação, áudio, vídeo longo, pasta de brutos ou criativo decomposto para clonar · folha de quadros da Página | Plano de cenas + pedido de peças à Página · vídeo que passou no portão de qualidade | Mídia na pasta da peça, em `<midia>` (`bruto/`, `trabalho/`, `final/`) · a peça em `<p>/4-Entregas/<tipo>/` (`em-revisao` antes do ok, `aprovado` depois) · arruma a `<midia>/00-Entrada/` | Storyboard antes do render (salvo "automático") · gasto com geração (gerar-video) |
| Página | 1 | Copy da página aprovada + marca · pedido de peças do Vídeo (plano de cenas + `marca.json`) | Peças de vídeo em HyperFrames + folha de quadros + render · página no ar, rápida (Lighthouse ≥ 90 no celular) e conferida no navegador; Super Pixel da Pixel X instalado conforme o padrão | Especificação e URL: `<p>/3-Estrategia/Funis/<funil>/Paginas/<pagina>.md` · código fora do cofre: `<midia>/_Sistema/codigo/<projeto>/` · a copy fica em `<p>/4-Entregas/Paginas/` (da Copy de Oferta) · peças de vídeo em `trabalho/pecas/` da pasta da peça do vídeo, em `<midia>` | Publicar e imagem paga |
| Tráfego | 1 | Criativos aprovados + página · Mandato de Tráfego (se houver) | Campanha PAUSADA com orçamento proposto; relatório; inventário de criativos; Pedido de criativo à Copy | `<p>/3-Estrategia/Funis/<funil>/` (`Funil.md`, `Testes.md`, `Trafego/` e os módulos que o funil usa) · `<p>/3-Estrategia/Rastreamento/` (`Pixel-e-Eventos.md`, `Padrao-de-UTM.md`, `Links.md`) · relatórios em `<p>/5-Resultados/<funil>/` · resultado de anúncio no cabeçalho da peça | Criar, ativar, escalar, mudar orçamento (no modo Automático, só o que o Mandato aprovado não cobre) |
| Revisor | 1 | Qualquer entrega antes do portão | Aprovado ou devolvido com o motivo | Resposta no chat | Não (ele prepara o portão) |
| Marca | 2 | Pedido de marca + material do negócio + dossiê, quando existir | Ficha-DNA (uma por negócio), tom de voz, brand book, identidade | `02-Projetos/<Negocio>/Marca/Ficha-DNA.md` e `Marca/Identidade.md` · `Marca/Logo/` | A Ficha-DNA e a Identidade |
| Imagem | 2 | Copy + marca | Capas, thumbs, logo, carrosséis, estáticos (Magnific e Higgsfield) | Mídia na pasta da peça, em `<midia>` (`trabalho/`, `final/`) · a peça em `<p>/4-Entregas/<tipo>/` (`em-revisao` antes do ok, `aprovado` depois) · arruma a `<midia>/00-Entrada/` | Gasto com geração |
| Copy de Conteúdo | 2 | Dossiê + marca + calendário | Playbook de conteúdo, pautas, roteiros, legendas | Projeto Conteúdo: `<p>/3-Estrategia/Playbook-de-Conteudo.md` e `Banco-de-Pautas.md`; as peças, por formato, em `<p>/4-Entregas/<Video-Curto, Video-Longo, Carrossel, Imagem, Texto ou Stories>/` (a rede vai em `canais:`; um vídeo para 3 redes é um arquivo) · conteúdo de uma Oferta: `<p>/4-Entregas/Conteudo/` · sempre `em-revisao` antes do ok, `aprovado` depois | Roteiros da semana |
| Redes Sociais | 2 | Conteúdo aprovado e editado | Calendário, postagem, resultado de 24 h e 7 dias, relatório semanal e mensal | Projeto Conteúdo: `<p>/3-Estrategia/Calendario/AAAA-MM.md` · resultado de 24 h e 7 dias no cabeçalho e na seção "Resultado" da peça · semanal e mensal em `<p>/5-Resultados/<canal>/` (conteúdo de uma Oferta: no `5-Resultados/` do projeto de Oferta) | Publicar |
| Oráculo | 3 | Dados de tudo | Relatório cruzado e insights | `06-Dados/Fontes-de-Dados.md`, `06-Dados/Relatorios/AAAA-MM-mes.md` e `06-Dados/Insights.md` · `<p>/5-Resultados/` (leitura de um projeto; `Aprendizados.md`) · `03-Validados/` (com ok) | Insight que muda playbook (o do dono, em `03-Validados/Meu-Playbook-<Área>.md`) |
| Copy de Conversa | 3 | Estrutura do fluxo | Copy de todo fluxo de WhatsApp e Direct e dos agentes conversacionais (lê a COP do produto) | Agente e fluxo que roda: `<p>/3-Estrategia/Funis/<funil>/Conversa/` (`Fluxo.md` e `Agente-<nome>/`: Instruções, Conhecimento, Exemplos, Ajustes) · sequência automática: `<p>/3-Estrategia/Funis/<funil>/Sequencias/` · mensagem que vai ao ar e termina: `<p>/4-Entregas/WhatsApp/` (`em-revisao` antes do ok, `aprovado` depois) | Cada fluxo |
| Dev | 3 | Especificação aprovada | Automação, integração, dashboard; integração de checkout e funil (investiga o checkout e a ação e propõe a estratégia, caso a caso) | Repositório do projeto (código fora do cofre: `<midia>/_Sistema/codigo/<projeto>/`) · como usar: `<p>/3-Estrategia/Funis/<funil>/Funil.md` · pixel e eventos: `<p>/3-Estrategia/Rastreamento/Pixel-e-Eventos.md` | Colocar no ar |
| Gestão de Skills | 3 | O que o dono achou; pedido de cofre novo | Avaliação, skill integrada e testada, cofre produtizado | `03-Validados/Skills/` (avaliações) · `.claude/skills/` e `_Sistema/` (com ok) | Toda mudança em skill, `_Sistema` ou `01-Base` |

## Trabalho no chat e na fila (só com o Orquestrador instalado)

A fila tem que bater com a realidade. Trabalho de **uma área, uma entrega, sem dinheiro e reversível** pode ser resolvido no chat (Via Rápida), mas fica registrado na fila e fecha com o que foi feito e onde está. O resto vai para o Maestro (Via Fábrica). Antes de registrar, procure se já existe. As regras estão em `_Sistema/Fabrica/Orquestrador/Regra-Duas-Vias.md`, que chega com o Orquestrador.

## Tráfego ↔ Copy ↔ Criação

> Ordem do dono (27/10): o Tráfego não espera faltar criativo. Ele mantém o inventário e pede; a Copy escreve; a Criação produz; o criativo volta ao Tráfego como teste PAUSADO. Formato do pedido, estados e gatilhos: `.claude/skills/gestor-trafego-unleashed/referencias/inventario-e-pedidos.md`.

| Passo | Quem | Recebe | Entrega | Grava em |
|---|---|---|---|---|
| 1. Inventário | Tráfego | Leitura da rotina | Cada criativo com camada (topo, meio, fundo), ângulo, números reais e estado (`aguardando`, `testando`, `campeao`, `fadiga`, `perdedor-bussola`, `pausado`) | O cabeçalho de cada peça em `<p>/4-Entregas/Anuncios/` (`camada:`, `angulo:`, `estado_anuncio:` e os números); o formato, na seção "Resultado" |
| 2. Gatilho | Tráfego | Inventário | Pedido de criativo quando: camada com menos de N ativos (topo 3, meio 2, fundo 2) · fadiga (freq. 7d ≥ 3 na prospecção ou ≥ 3,5 no remarketing, CTR do link 30% abaixo do pico, CPA +40%) · **campeão novo = "escreva 3 a 5 variações disto", automático** | "Pedidos abertos" no `<p>/3-Estrategia/Funis/<funil>/Trafego/Decisoes.md` + ticket |
| 3. Pedido | Tráfego → Copy de Oferta (anúncio pago, padrão) ou Copy de Conteúdo (campeão orgânico, topo com cara de Reels) | — | **Pedido de criativo:** gatilho, camada, ângulo, público, gancho e números reais do campeão, o que mudar, quantas variações, formato, produção (gravação do dono ou IA), prazo, para onde volta | Ticket para a Copy, filho do pedido da rotina, Diretor de Copy em cópia |
| 4. Copy | Copy de Oferta ou de Conteúdo | Pedido de criativo | As variações pedidas, que passam pelo Revisor e pelo portão da copy como qualquer copy | `<p>/4-Entregas/Anuncios/` ou `<p>/4-Entregas/Conteudo/` + ticket para a Criação, com o pedido original junto |
| 5. Produção | Diretor de Criação → Vídeo ou Imagem | Copy aprovada + pedido | O criativo nos formatos do pedido. **Gravação do dono** (roteiro + espera do dono, escrita no chat) ou **IA**, só dentro do teto de crédito do Mandato de Tráfego; sem teto, o gasto vai ao portão do dono | `final/` da pasta da peça, em `<midia>` + a peça em `<p>/4-Entregas/Anuncios/` · devolve o ticket ao Tráfego |
| 6. Volta | Tráfego | Criativo aprovado | Criativo no inventário como `aguardando`, anúncio criado **PAUSADO**; ligar pede ok (ou a regra R6 do Mandato, se o dono ligou) | Inventário + ticket |

- **No Orquestrador:** cada passo é uma tarefa da fila, criada pelo Arquiteto na ordem combinada com o dono. Os portões não mudam: copy final, gasto e ligar campanha continuam com o dono, salvo o que o Mandato de Tráfego cobre.
- **No front (um Claude só):** o Tráfego mostra o pedido ao aluno e chama a skill de copy na mesma conversa, com o pedido como briefing; depois a edição (`estudio-video`) ou a geração com IA (só dentro do teto ou com ok); e volta ao tráfego para criar o anúncio PAUSADO.
- **Mandato de Tráfego** (o bloco `## Mandato de Tráfego` de `<p>/3-Estrategia/Funis/<funil>/Trafego/Estrategia.md`, aprovado pelo dono): define o que o Tráfego faz sozinho no modo Automático, os mínimos por camada e o teto de crédito de IA. Sem Mandato aprovado, o Tráfego é Copiloto. Modelo: `.claude/skills/gestor-trafego-unleashed/referencias/modelo-mandato-trafego.md`.


## Ciclo de criativos: Tráfego ↔ Copy ↔ Criação ↔ Social (27/10/2027)

> `status: em-revisao` até o ok do dono. Vale para todo projeto com campanha no ar. O Tráfego é o dono do ciclo: ele mede, ele pede, ele sobe. Ninguém produz criativo de anúncio sem um **Pedido de criativo** (salvo pedido direto do dono).

### 1. Inventário de criativos (dono: Tráfego)
O inventário mora nas próprias peças: cada criativo é a peça dele em `<p>/4-Entregas/Anuncios/`, com os números reais, a camada (`camada:`), o ângulo (`angulo:`) e o estado (`estado_anuncio:`) no cabeçalho, e o formato na seção "Resultado". Os outros leem; só o Tráfego edita esses campos. A visão de todos juntos, um anúncio por linha:

| id | camada | ângulo | gancho (3 s) | formato | estado | desde | gasto | CPA | CTR | hook rate | freq. | origem (copy · criativo) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

- **Camada:** topo (público aberto, quem não conhece), meio (engajou, visitou, assistiu), fundo (iniciou checkout, lead quente).
- **Estado:**
  - `testando`: no ar, ainda sem amostra para decidir (régua da `gestor-trafego-unleashed`, seção 7);
  - `campeao`: bate a régua da camada e entra na escala;
  - `fadiga`: campeão caindo. Sinal (`meta-ads-referencias`, `meta-decision-system.md`): frequência 3,0 a 3,5 **ou** custo +20% sobre a linha de base dele. Troca quando passa de 3,5 ou +40%;
  - `perdedor-bussola`: perdeu, mas **fica ligado** no CBO como bússola do algoritmo (método da casa);
  - `pausado`: desligado e registrado (nunca apagado).
- Número só vem do Meta. Campo sem dado fica em branco.
- O Tráfego atualiza as peças na rotina e sempre que um estado muda.

### 2. Gatilhos de pedido (o Tráfego abre o Pedido quando…)
1. **Camada magra:** uma camada tem menos de 3 criativos vivos (`testando` + `campeao`). *Proposta da casa: 3 é o mínimo do teste 1-1-3.*
2. **Fadiga:** um campeão entrou em `fadiga`. Peça na hora (a variação leva tempo) e não pause o campeão sem substituto pronto.
3. **Campeão novo:** um criativo virou `campeao`. Peça de 3 a 5 variações do mesmo conceito (gancho, primeira cena, formato) antes que ele canse.
4. **Orgânico que bombou:** o Social mandou um post na seção `## Para o Tráfego`. O Tráfego decide: sobe o próprio post como criativo `testando` no topo (PAUSADO, com ok) ou pede uma versão de anúncio.

### 3. O Pedido de criativo (formato padrão)
Vai como comentário no chat. Sem todos os campos, não sai.

```
PEDIDO DE CRIATIVO · <projeto> · <gatilho 1-4>
Camada: topo | meio | fundo
Ângulo: <o que o anúncio defende>
Público: <quem vê; exclusões>
Referência: <id do campeão> · gancho: "<texto>" · CPA <x> · CTR <x> · hook rate <x> · freq. <x> · gasto <x>
Variações: <3 a 5> · o que muda em cada uma: <gancho | primeira cena | formato | prova>
Formato: <vídeo falado 9:16 | estático 4:5 | carrossel | UGC>  · duração: <s>
Produção: gravação do dono | IA (teto: R$ <x>, pede ok antes de gastar)
Prazo: <tempo de agente; data só se depender do dono>
Volta para: Tráfego, PAUSADO
```

### 4. O caminho do pedido
| # | Quem | Faz | Portão |
|---|---|---|---|
| 1 | Tráfego | Abre o Pedido para o Diretor de Distribuição | — |
| 2 | Diretor de Distribuição | Confere os campos e sobe ao Maestro | — |
| 3 | Maestro | Repassa ao Diretor de Copy **sem estratégia nova** (este contrato já é a estratégia) | — |
| 4 | Copy de Oferta | Escreve as 3 a 5 variações a partir do campeão (`bateria-de-anuncios-dr`, `refresh-de-controle` (vem no Orquestrador) na fadiga) | Revisor → **O dono** (copy final) |
| 5 | Diretor de Criação | Distribui: vídeo falado → Vídeo (gravação do dono) ou IA; estático e carrossel → Imagem | **O dono** para gasto com IA |
| 6 | Vídeo / Imagem | Produz e grava a peça em `<p>/4-Entregas/Anuncios/` com `pedido:` apontando para o ticket | Portão automático da skill |
| 7 | Tráfego | Sobe os criativos **PAUSADOS** no conjunto certo, como `testando`, e atualiza o Inventário | **O dono** para ativar |

Pedido que nasce de gatilho 2 (fadiga) tem prioridade sobre os outros.

### 5. Social ↔ Tráfego (orgânico e pago se alimentam)
- **Pago → orgânico:** todo relatório do Tráfego termina com `## Para o Conteúdo` (ganchos e ângulos campeões, com números). A Copy de Conteúdo adapta para Reels e carrossel; o Social põe no calendário.
- **Orgânico → pago:** todo relatório semanal do Social termina com `## Para o Tráfego` (os 3 posts que mais performaram e o porquê). O Tráfego trata como gatilho 4.
- **Instagram hoje:** o conector do Meta **lê** contas e mídia, mas **não publica**. Até o dono escolher um conector de publicação, o Social entrega calendário e posts prontos, e o dono sobe.

### 6. No front (um Claude só)
No pacote do aluno não há fábrica: o mesmo Claude é o Tráfego e a Copy. O ciclo é igual, na mesma conversa: o Tráfego monta o Pedido de criativo e chama a skill de copy do pacote para escrever as variações; criativo pronto volta para a campanha PAUSADO, com o ok do dono.

### 7. Fluxo de produção de criativos (método do Matheus, 27/10)
A rotina de Análise (copy, formato, 80/20; 3 perguntas; feedback loop) é do Copy de Conteúdo (topo) e do Copy de Oferta (meio/fundo). O Tráfego diz o momento da operação e a divisão do lote (padrão 50/30/20, mal 30/30/40, escalando 60/30/10 em replicação/modelagem/exploração) e o desfecho de cada criativo (virou padrão, modelagem, aguardando dados, morreu). Registro em `<p>/5-Resultados/Aprendizados.md` (os padrões e a biblioteca de formatos). Passo a passo: `.claude/skills/gestor-trafego-unleashed/referencias/fluxo-producao-criativos.md`.

### 8. Tráfego ↔ Dev: rastreamento da venda (27/10)
O Tráfego não cria campanha de vendas sem o checklist de `gestor-trafego-unleashed/referencias/rastreamento-venda.md` verde. O Dev instala e testa pixel e eventos na página e guia o dono na plataforma de venda (pixel + API de Conversões). O Tráfego confere pelo conector do Meta e, todo dia, vendas da plataforma x compras no Meta.

## Editor ↔ Designer de Página (vídeo) · v2, 27/10
O Editor **dirige** (plano de cenas com gatilho, até, layout, peça, texto literal, posição, cor, som, entrada/saída, prova; legenda; som; montagem). O Designer de Página **faz as peças** em HyperFrames, um projeto por bloco de ~1 min, com a folha de quadros sobre o bruto e o render em WebM VP9 alfa. Crítica pelos 6 critérios, no máximo 2 voltas; na 3ª sobe ao dono. Uma parte por vez com aprovação do dono. Contrato completo: `.claude/skills/estudio-video/reference/direcao-de-arte.md` (D1–D8 + v2). Formato: `formatos/vsl-venda.md`. Peças: `efeitos/CATALOGO.md`.
No Orquestrador, o Editor abre um ticket filho para a Página com o plano; no front (um Claude só), o mesmo Claude faz os dois papéis **em etapas separadas**, entregando primeiro o plano, depois a folha, depois a crítica, nunca tudo de uma vez.
