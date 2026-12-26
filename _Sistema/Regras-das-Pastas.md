---
type: system
status: active
tags:
  - sistema/regras-das-pastas
---

# Regras das pastas

> As regras de cada pasta de um negócio e de um projeto, juntas. Cada pasta tem o seu `CLAUDE.md`, que nasce do molde na criação do projeto e depois é do dono. **Este arquivo é do produto e chega pelas atualizações:** se ele e o `CLAUDE.md` de uma pasta discordarem, vale este. Gerado por `.release/regras_das_pastas.py` a partir dos moldes de `_Sistema/Modelos/Projetos/`. Onde o `CLAUDE.md` de uma pasta citar `02-Projetos/_Modelos/<molde>` (o lugar dos moldes até a versão 10.2.1), o molde que vale é `_Sistema/Modelos/Projetos/<molde>`.

## Leis de todo projeto

Os moldes do cofre. **Ninguém trabalha aqui.** O `/novo-projeto` copia o molde certo, pergunta o que falta e preenche.

| Molde | Vira | Quando |
|---|---|---|
| `Negocio/` | `02-Projetos/<Negocio>/` | um negócio novo (o seu ou de um cliente) |
| `Oferta/` | `02-Projetos/<Negocio>/P.OF-<projeto>/` | vender algo (produto, serviço, lançamento) |
| `Conteudo/` | `02-Projetos/<Negocio>/P.CT-<voz>/` | uma voz que publica (um perfil, uma marca), em qualquer rede |
| `Produto/` | `02-Projetos/<Negocio>/P.PD-<produto>/` | construir algo aqui dentro (curso, app, e-book, serviço novo) |
| `Funil/` | `P.OF-<projeto>/3-Estrategia/Funis/<funil>/` | cada funil novo de um projeto de oferta |
| `Agente-Conversa/` | `.../Funis/<funil>/Conversa/Agente-<nome>/` | um agente que conversa (WhatsApp, Direct, Talk Unleashed) |
| `Peca.md` | um arquivo em `4-Entregas/<tipo>/` | toda peça |
| `Lote.md` | um arquivo em `4-Entregas/<tipo>/` | várias peças geradas juntas |
| `Identidade-Produto.md` | `<Negocio>/Marca/Identidade-<Produto>.md` | produto com identidade visual própria (logo, cores ou tipografia diferentes do negócio) |
| `Estudo/` | uma pasta em `2-Inteligencia/<categoria>/` ou `04-Mercado/<categoria>/` | todo estudo |

### As leis que valem em todo projeto
1. **Arquivo vivo tem nome fixo** (`Metas.md`, `COP-<produto>.md`). **Arquivo de registro tem data na frente** (`2027-11-15-reel-ambicao.md`). Nunca `v2`, `v3`, `final`, `novo`: a versão anterior vai para `_Arquivo/`.
2. **Nada solto.** Cada pasta tem um `CLAUDE.md` que diz o que entra. Arquivo fora da lista: o Revisor devolve.
3. **Nada se apaga.** O que sai de cena vai para `_Arquivo/`, no mesmo caminho, com `arquivado:` e `motivo:` no cabeçalho.
4. **Uma fonte por informação.** Se a informação já mora em outro arquivo, aponte com link; não copie.
5. **Mídia pesada mora na pasta de mídia ao lado do cofre**, no mesmo caminho do arquivo da peça (ver `05-Midia/CLAUDE.md`).
6. **Nome das pastas:** negócio só com o nome; projeto com a etiqueta na frente: `P.OF-` (vender), `P.CT-` (publicar), `P.PD-` (construir). Sem espaço, sem colchete, sem `< >`.
7. **Pedido, briefing e relatório de execução de agente não viram arquivo no projeto.** Ficam no chat (ou no card, para quem usa o Orquestrador). O que importa vira linha em `Decisoes.md` ou item do `Sprint-Atual.md`.

## Negócio · `Marca/`

Quem o negócio é, para todos os projetos dele. **Quem grava:** o agente Marca (Ficha-DNA e Identidade) e o Copy de Oferta (Catálogo e Provas), sempre com o ok do dono. **Nenhum projeto escreve aqui;** projeto lê.

| Arquivo | O que tem | Quem faz |
|---|---|---|
| `Ficha-DNA.md` | A marca inteira: o porquê, o público em 2 camadas, o inimigo, a promessa (tese-mãe), o atributo valioso, o universo, os atributos por contraste, as linhas editoriais, os canais e os indicadores | Marca (skill `plataforma-de-marca`) |
| `Identidade.md` | Tom de voz, brand book (cores, tipografia, uso do logo), glossário e disclaimers | Marca |
| `Identidade-<Produto>.md` | Só para produto com identidade visual própria: o que muda em relação à `Identidade.md` (logo, cores, tipografia, ajustes de tom). Molde: `_Sistema/Modelos/Projetos/Identidade-Produto.md` | Marca |
| `Catalogo.md` | Os produtos, o preço de cada um e a escada de valor | Copy de Oferta |
| `Provas-e-Objecoes.md` | História, provas reais, depoimentos, FAQ e objeções que valem para todos os produtos | Copy de Oferta |
| `Logo/` | Os arquivos do logo (o pesado fica na pasta de mídia) | Marca / Imagem |
| `Logo/<Produto>/` | Os arquivos do logo de um produto com identidade própria: no cofre, o SVG e o PNG leve; o pesado fica na pasta de mídia, no mesmo caminho | Marca / Imagem |

### Regras
- **Uma Ficha-DNA por negócio.** Não existe DNA por produto: o pedaço de marca de cada produto é o bloco A da COP dele, que herda daqui e não pode contradizer.
- Mudança na DNA passa pelo ok do dono antes de valer. Nada vira padrão antes disso.
- **Só estes 4 arquivos e a pasta `Logo/`, mais uma `Identidade-<Produto>.md` e uma `Logo/<Produto>/` para cada produto com identidade visual própria.** A ficha do produto herda da `Identidade.md` e só traz o que muda (logo, cores, tipografia, ajustes de tom). Versão anterior vai para `../_Arquivo/Marca/`.
- A ficha do produto só nasce quando o produto tem identidade visual própria. Produto sem logo próprio usa a do negócio e não ganha ficha.
- O que vale só para um produto fica na COP do produto, não aqui. A única exceção é a identidade visual dele (a `Identidade-<Produto>.md` e a `Logo/<Produto>/`): o texto de marca do produto continua no bloco A da COP.

## Projeto · `1-Direcao/`

**Só três arquivos.** Nada de subpasta, pedido, relatório ou arquivo datado aqui.

| Arquivo | O que tem | Quem atualiza |
|---|---|---|
| `Metas.md` | A meta do período: o número, o prazo e como medir | O dono (o agente propõe) |
| `Decisoes.md` | Uma linha por decisão: data · decisão · por quê · quem decidiu. A mais nova no topo. **Nada sai daqui** | O agente que recebeu a decisão |
| `Sprint-Atual.md` | O que está sendo feito agora: tarefa, quem faz, status | O Arquiteto (ou o Maestro) |

### Quando o sprint fecha
1. Escreva no fim do `Sprint-Atual.md` um resumo de 5 linhas: o que saiu, o que travou, o que aprendemos.
2. Mova o arquivo para `../_Arquivo/1-Direcao/Sprints/AAAA-MM-DD-sprint-NN.md`.
3. Crie um `Sprint-Atual.md` novo a partir do modelo.

O estado do projeto (fase, próximo marco) mora na seção **Status** do `CLAUDE.md` do projeto, atualizada no lugar.

## Projeto · `2-Inteligencia/`

A pesquisa **deste projeto**. Na raiz desta pasta ficam só o `Indice.md` e as quatro pastas abaixo. Nada solto.

| Pasta | A pergunta que responde | Exemplos |
|---|---|---|
| `Publico/` | Quem compra e o que sente? | entrevistas, questionário, comentários e DMs, tickets, reviews |
| `Concorrentes/` | Quem disputa o mesmo cliente? | concorrente direto, competidor (solução parecida), substituto |
| `Referencias/` | Quem estudamos para aprender a fazer, mesmo de outro mercado? | um especialista, um curso, um podcast, uma página admirada |
| `Tendencias/` | O que está mudando no mercado? | formato que cresce, ferramenta nova, regra nova de plataforma |

**Na dúvida, nesta ordem:** é sobre o cliente → `Publico`. Disputa o mesmo cliente → `Concorrentes`. É algo mudando → `Tendencias`. Senão → `Referencias`.

### Um estudo = uma pasta
```
Referencias/<Assunto>/
├── Dossie-<Assunto>.md   ← o creme: o que importa e o que fazer com isso
└── Bruto/                ← transcrições, CSVs, fichas, prints de onde o dossiê saiu
```
- O nome da pasta é o assunto (`Tay-Dantas-Branding`). O dossiê leva o mesmo nome; nunca só `Dossie.md`.
- Quem grava: o Espião. Todo estudo fecha com o dossiê e uma linha no `Indice.md`.
- **Ordem de leitura de qualquer agente:** `Indice.md` → o dossiê que interessa → o `Bruto/` só para conferir.

### Serve a mais de um projeto?
Então o estudo inteiro vai para `04-Mercado/` e aqui fica só a linha no `Indice.md` com o link. Um estudo existe uma vez só.

## Oferta · `3-Estrategia/`

O coração do projeto. Todo agente lê antes de criar.

```
3-Estrategia/
├── COP-<Produto>.md      ← uma por produto da escada (principal, upsell, downsell)
├── Angulos.md            ← os ângulos de venda tirados das COPs; alimenta os criativos
├── Rastreamento/         ← vale para TODOS os funis do projeto
│   ├── Pixel-e-Eventos.md
│   ├── Padrao-de-UTM.md
│   └── Links.md
└── Funis/<funil>/        ← um por funil (molde em _Sistema/Modelos/Projetos/Funil/)
```

### Regras
- **Uma COP por produto.** Bloco A = a marca do produto (herda da `Marca/Ficha-DNA.md` do negócio, não contradiz). Bloco B = a oferta. Quem faz: Copy de Oferta. Não existe outro arquivo de "oferta e copy": tudo o que é do produto mora na COP.
- **Rastreamento é do projeto, não do funil.** Pixel, eventos e padrão de UTM valem para todos os funis.
- **Links:** até ~100 linhas e sem conta, tudo em `Rastreamento/Links.md`. Passou disso, ou o tráfego roda com número diário: a planilha completa (modelo na skill do Tráfego) e o `Links.md` aponta para ela. **Todo arquivo de fora do cofre tem ponteiro aqui.**
- **Vivo × peça:** o que roda e é ajustado (agente, régua de recuperação, página no ar) mora no funil. A peça que vai ao ar e termina (um anúncio, um e-mail avulso) mora em `4-Entregas/`.
- Funil que mudou de desenho: o antigo vai para `_Arquivo/3-Estrategia/Funis/<funil>-AAAA-MM/`.

## Oferta · `3-Estrategia/Funis/<funil>/`

`Funil.md` existe sempre. As outras pastas **só existem se o funil usa** aquele módulo.

| Módulo | Quando existe | O que tem |
|---|---|---|
| `Funil.md` | sempre | A planta: tipo, etapas, produtos (COPs), checkout, metas e os links deste funil |
| `Testes.md` | sempre | hipótese → teste → resultado (link para 5-Resultados) |
| `Trafego/` | tem tráfego pago | `Estrategia.md` · `Publicos.md` · `Decisoes.md` |
| `Paginas/` | tem página | um `.md` por página: estrutura, URL, onde está o código, pixel conferido |
| `Conversa/` | tem WhatsApp, Direct, ManyChat ou agente | `Fluxo.md` e uma pasta por agente (molde `_Sistema/Modelos/Projetos/Agente-Conversa/`) |
| `Sequencias/` | tem e-mail ou mensagem automática | um `.md` por sequência (recuperação, boas-vindas, ascensão) |
| `Evento/` | lançamento, webinar, aula ao vivo | `Evento.md`: datas, CPLs, grupo, abertura e fechamento de carrinho |

| Tipo de funil | Módulos |
|---|---|
| Anúncio → página → checkout | Trafego · Paginas · Sequencias |
| Lançamento | Trafego · Paginas · Evento · Sequencias |
| Anúncio → WhatsApp direto | Trafego · Conversa |
| Anúncio ou orgânico → Direct/ManyChat | Trafego · Conversa |
| Agente de IA vendendo | Trafego · Conversa |
| Bio → página | Paginas |
| Quiz ou aplicação + call | Paginas · Conversa |
| Pós-venda, upsell, ascensão | Sequencias · Conversa |
| Parceiro/afiliado | um funil por parceiro, com os links dele no `Funil.md` |

## Oferta · agente de conversa

**O cofre é a fonte do texto; a plataforma (Talk Unleashed, ManyChat…) executa.** Mudou aqui, sincroniza lá. Nunca o contrário.

| Arquivo | O que tem |
|---|---|
| `Instrucoes.md` | O prompt: papel, tom, objetivo da conversa, regras, o que nunca dizer, quando passar para humano |
| `Conhecimento.md` | O que ele precisa saber. **Aponta para a COP com link; não copia** |
| `Exemplos/` | Conversas boas e ruins, uma por arquivo (`AAAA-MM-DD-<assunto>.md`) |
| `Ajustes.md` | Diário datado: o que mudou, por quê, qual resultado |

O resultado (conversas, conversão) mora em `5-Resultados/<funil>/`.

## Oferta · `4-Entregas/`

As peças. **Cada peça é um arquivo** com tudo dela dentro: a copy ou o roteiro, o link da mídia, o status e, depois, o resultado. Molde: `_Sistema/Modelos/Projetos/Peca.md`.

### Pastas por tipo (nascem quando usadas)
`Anuncios/` · `VSL/` · `Paginas/` (a copy da página; a especificação e a URL ficam no funil) · `Email/` · `WhatsApp/` · `Conteudo/` (orgânico de apoio a esta oferta)

### Status (no cabeçalho, nunca pela pasta)
`rascunho` → `em-revisao` (esperando o dono) → `aprovado` → `no-ar` → `pausado` · e `validado` quando o número provou.
A peça nasce no lugar certo e não muda de pasta. O Painel mostra "Esperando você" com tudo em `em-revisao`.

### Nome
`AAAA-MM-DD-<assunto>.md`. Peça alterada continua no mesmo arquivo, com uma linha datada em "Ajustes". Mudou de ângulo: é peça nova.

### Lote
Várias peças geradas juntas (10 roteiros, 20 ganchos) = **um arquivo** de lote (molde `Lote.md`), com uma tabela de status por peça. Quando o dono escolhe as que vão para produção, cada escolhida ganha o próprio arquivo e o lote vira o índice. Lote com peças em produção vira pasta: `AAAA-MM-DD-lote-<assunto>/` com `Lote.md` dentro.

### Mídia
Fica na pasta de mídia ao lado do cofre, no **mesmo caminho** deste arquivo (sem o `.md`), com `bruto/`, `trabalho/` e `final/`. O campo `midia:` aponta para lá.

### Peça grande só com a COP
**Página, VSL e sequência só saem com a COP do produto preenchida.** Sem ela, o agente não cria: abre a COP com o dono primeiro. Preenchida quer dizer com texto em A3, B1, B3, B5, B7, B9 e o preço em B10; só o arquivo criado não conta. Peça pequena (anúncio, mensagem, headline) sai com o mínimo dela e a marca "base provisória".

### Nunca entra
Relatório de agente sobre o que fez, registro de desenvolvimento, rascunho de ideia (vai para `3-Estrategia/Angulos.md` ou para o banco de pautas).

## Projeto · `5-Resultados/`

**Dois tipos de resultado, cada um num lugar:**

| Resultado de… | Onde mora | Quem escreve |
|---|---|---|
| Uma peça (aquele Reel, aquele anúncio) | No **cabeçalho da própria peça** (`views_7d`, `salvamentos`, `cliques`, `vendas`…) e numa seção "Resultado" dela | Social Media, Tráfego |
| Um funil, um canal ou um período | Aqui: `<funil-ou-canal>/AAAA-MM-semana-NN.md` e `AAAA-MM-mes.md` | Tráfego, Social Media, Oráculo |

A tabela com todas as peças juntas é a aba **Resultados** do `Painel.base` do projeto: ela lê os cabeçalhos sozinha. Ninguém copia número para uma tabela à parte.

### Regras
1. **No cofre entram só o semanal e o mensal.** O número diário fica na planilha ou no painel de origem (o `Links.md`/`Fontes-de-Dados.md` diz onde).
2. **Todo relatório termina em "o que muda".** Se nada muda, o relatório é uma linha.
3. O que os números provaram vai para `Aprendizados.md`. Com o ok do dono, vira linha em `03-Validados/`.
4. Venda (Hubla, Hotmart…) fica no painel de origem; o relatório cita o número e o link.

## Conteúdo · `3-Estrategia/`

| Arquivo | O que tem | Quem faz |
|---|---|---|
| `Playbook-de-Conteudo.md` | As linhas editoriais (cada uma prova um atributo da Ficha-DNA), os formatos, os ganchos e a grade | Copy de Conteúdo, a partir da DNA |
| `Banco-de-Pautas.md` | As ideias antes de virar roteiro, com a linha de cada uma | Copy de Conteúdo, Social Media, o dono |
| `Calendario/AAAA-MM.md` | Um arquivo por mês: o que sai em cada dia e em qual canal | Social Media |

As linhas editoriais **nascem na Ficha-DNA** (atributos por contraste) e aqui ganham formato e grade. Mês fechado continua aqui; ano fechado vai para `_Arquivo/`.

## Conteúdo · `4-Entregas/`

**A pasta é o formato; a rede vai no cabeçalho.** Um vídeo publicado em três redes é um arquivo só, com o resultado de cada rede dentro dele. Molde: `_Sistema/Modelos/Projetos/Peca.md`.

| Pasta (nasce quando usada) | O que entra |
|---|---|
| `Video-Curto/` | Reels, TikTok, Shorts, Kwai |
| `Video-Longo/` | YouTube, aula, vídeo para comunidade, live, podcast em vídeo |
| `Carrossel/` | Instagram, LinkedIn (documento), TikTok foto |
| `Imagem/` | post estático, card, thumbnail |
| `Texto/` | LinkedIn, thread no X, blog, newsletter, post de comunidade |
| `Stories/` | o que some em 24 horas (Instagram, status do WhatsApp) |

- **O roteiro mora dentro do arquivo da peça.** Não existe pasta de roteiros.
- Status, nome, lote e mídia: as mesmas regras de `_Sistema/Modelos/Projetos/CLAUDE.md` e `Peca.md` (status no cabeçalho, `AAAA-MM-DD-<assunto>.md`, mídia no mesmo caminho na pasta de mídia).
- Resultado de 24 horas e 7 dias: no cabeçalho da peça (Social Media).

## Produto · `3-Estrategia/`

| Arquivo | O que tem |
|---|---|
| `Ficha-do-Produto.md` | Para quem, a transformação, o que tem dentro (módulos, telas, capítulos), o que fica de fora e o formato de entrega |
| `Roteiro-de-Versoes.md` | O que entra em cada versão: a primeira que dá para vender e as seguintes |

- **Este projeto constrói; quem vende é um `P.OF-`.** Quando o produto estiver pronto para vender, ele entra em `../Marca/Catalogo.md` e ganha a COP dele no projeto de oferta, que aponta para a Ficha do Produto (não copia).
- Produto simples que já existe (um PDF pronto, um serviço) não precisa de `P.PD-`: basta a linha no Catálogo e a COP.

## Produto · `4-Entregas/`

**O produto em si.** Cada parte é um arquivo (molde `_Sistema/Modelos/Projetos/Peca.md`), com `status:` no cabeçalho.

| Pasta (nasce quando usada) | O que entra |
|---|---|
| `Aulas/` | roteiro e material de cada aula (o vídeo fica na pasta de mídia, no mesmo caminho) |
| `Capitulos/` | o texto de e-book, guia ou apostila |
| `Telas/` | a especificação de cada tela ou fluxo de um app (o código fica no repositório) |
| `Materiais-do-Aluno/` | PDFs, planilhas, modelos e bônus entregues junto |

- **Código não mora no cofre:** fica no repositório ou na plataforma, e o `CLAUDE.md` do projeto aponta para lá.
- Registro de desenvolvimento (o que o Dev fez, logs, builds) não vira arquivo aqui.
- Anúncio, página de vendas e e-mail de venda **não** são daqui: são do projeto de oferta.

## Projeto · `Materiais/`

Só o que **veio de fora**: briefing, documento ou planilha do cliente, contrato, print, gravação recebida. Os agentes leem; **nunca escrevem aqui**. Material pesado vai para o mesmo caminho na pasta de mídia, e aqui fica uma nota com o link.

## Projeto · `_Arquivo/`

O que saiu de cena: versão anterior, sprint fechado, funil que mudou de desenho, ideia que não foi. **Nada é apagado; nada daqui está valendo.**

- Repete a estrutura do projeto: o que saiu de `3-Estrategia/Funis/X/` vem para `_Arquivo/3-Estrategia/Funis/X/`.
- Todo arquivo que entra ganha no cabeçalho: `arquivado: AAAA-MM-DD` e `motivo: <uma linha>`.
- Agente não lê daqui para criar peça nova, a não ser que o dono peça.

## `04-Mercado/`

A inteligência que serve a **mais de um projeto**. As mesmas quatro pastas da `2-Inteligencia` dos projetos, com o mesmo formato de estudo (molde `_Sistema/Modelos/Projetos/Estudo/`). Na raiz: só o `Indice.md` e as quatro pastas.

| Pasta | A pergunta |
|---|---|
| `Publico/` | Quem é o público de um nicho inteiro e o que sente? |
| `Concorrentes/` | Quem disputa clientes de vários projetos? |
| `Referencias/` | Quem estudamos para aprender a fazer (especialistas, cursos, podcasts)? |
| `Tendencias/` | O que está mudando no mercado como um todo? |

### Como um estudo chega aqui
Nasce no projeto. No dia em que um segundo projeto precisa dele, o Espião move a pasta inteira para cá e deixa a linha com o link no `Indice.md` dos dois projetos. Um estudo existe uma vez só.

Skills, plugins e repositórios achados **não** são mercado: são do arsenal do produto.

## `05-Midia/` e a pasta de mídia

Os arquivos pesados não ficam no cofre: ficam na **pasta de mídia ao lado do cofre** (`<cofre>-Midia/`). Ela **espelha o cofre**: a mídia de uma peça mora no mesmo caminho do arquivo da peça, sem o `.md`.

```
<cofre>-Midia/
├── 00-Entrada/       ← o dono joga aqui de qualquer jeito; o agente arruma
├── 02-Projetos/
│   └── <Negocio>/
│       ├── Marca/    ← logo, fontes, arquivos de marca
│       │   └── Logo/<Produto>/   ← o logo de um produto com identidade própria
│       └── <projeto>/4-Entregas/<tipo>/<AAAA-MM-DD-assunto>/
│           ├── bruto/      ← a gravação original
│           ├── trabalho/   ← projeto de edição, cortes, versões intermediárias
│           └── final/      ← só o que vai ao ar: <assunto>-9x16.mp4, <assunto>-16x9.mp4
├── Bancos/           ← o que se reutiliza: trilhas, efeitos, b-roll, molduras
└── _Arquivo/
```

### Regras
1. **O dono só joga na `00-Entrada`.** Organizar é trabalho do agente (Vídeo, Imagem ou o `/arrumar-cofre`). Não sabe de qual peça é: pergunta.
2. **Pasta da peça = nome do arquivo `.md` da peça.** Achou um, achou o outro. O campo `midia:` da peça aponta para lá.
3. **Em `final/` só a versão que vai ao ar**, com o formato no nome. As anteriores ficam em `trabalho/`.
4. **Nada de número de card ou de versão no nome.** O nome é o assunto.
5. **`Bancos/` só tem o que se reutiliza.** Gravação de uma peça nunca vai para lá.

## `06-Dados/`

A visão do Oráculo sobre **todos os projetos juntos**. Número de um projeto só fica no `5-Resultados` dele; aqui entra só o que **cruza** projetos (o conteúdo de um projeto vendendo em outro, o custo de um funil contra outro).

| Arquivo | O que tem |
|---|---|
| `Fontes-de-Dados.md` | Onde mora cada número (painel, planilha, Meta, plataforma de venda, plataforma de conversa) e quem atualiza. Nenhum número é copiado: o Oráculo vai buscar |
| `Relatorios/AAAA-MM-mes.md` | A leitura cruzada do mês |
| `Insights.md` | O que o Oráculo propõe mudar · status: proposto, aceito ou recusado |

Insight aceito tem destino: uma linha em `03-Validados/` ou uma decisão no `Decisoes.md` do projeto.
