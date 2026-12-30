# Dia a dia: negócio, projeto e como pedir

> **Resumo:** Todo trabalho mora em um negócio e, dentro dele, em um projeto. Você pede com as suas palavras, o rascunho sai no chat e só o que você aprova é gravado. Dá para trabalhar em um chat só ou com um chat para cada time em cada projeto.
> Este arquivo responde "como organizo meus clientes?", "o que são P.OF, P.CT e P.PD?", "como eu peço uma peça?", "onde fica o que eu aprovei?", "como uso /copy, /criacao e /trafego?" e "o sistema tem regras prontas sobre o que posso ou não dizer?".

## Onde se trabalha

No aplicativo do Claude, aba **Code**, com a pasta do BLACK UNLEASHED escolhida (a pasta inteira). Como abrir: `06-first-day.md`.

## Negócio e projeto

Tudo fica em dois níveis: `02-Projetos/<Negocio>/<projeto>/`.

- **Negócio:** você, a sua empresa ou um cliente seu. Guarda quem é, as suas regras e a marca. O negócio nunca recebe peça.
- **Projeto:** uma frente de trabalho dentro do negócio. Toda peça fica dentro de um projeto.

Exemplos:

- Você vende um curso: um negócio (você), com um projeto para vender o curso e outro para o seu conteúdo.
- Você tem agência: um negócio por cliente, mais o negócio da própria agência.
- Você é afiliado: o seu negócio, com um projeto por produto que promove.

Quem tem um negócio só também tem a pasta do negócio.

### O que há dentro do negócio

| No negócio | O que guarda |
|---|---|
| `CLAUDE.md` | quem é, de quem é, o estágio (ideia ou rodando), o Estado da base, as regras do dono e a lista de projetos |
| `Marca/` | quatro arquivos fixos e a pasta `Logo/`, mais a identidade de cada produto que tem visual próprio (abaixo) |
| `Painel.base` | o painel do negócio inteiro |
| uma pasta por projeto | com a etiqueta do tipo na frente do nome |

A pasta `Marca/` vale para todos os projetos do negócio:

| Arquivo | O que guarda |
|---|---|
| `Ficha-DNA.md` | a marca inteira, uma por negócio. Fecha na entrevista de marca |
| `Identidade.md` | tom de voz, cores, glossário e o que nunca dizer |
| `Catalogo.md` | os produtos e os preços |
| `Provas-e-Objecoes.md` | história, provas, depoimentos e objeções |
| `Logo/` | os arquivos do logo do negócio |
| `Identidade-<Produto>.md` | só para produto com identidade visual própria (logo, cores ou tipografia diferentes do negócio). Traz só o que muda em relação à `Identidade.md` |
| `Logo/<Produto>/` | os arquivos do logo desse produto |

Continua uma `Ficha-DNA.md` por negócio. Quando um produto tiver identidade visual própria, peça ao profissional de Marca: ele cria a ficha do produto.

### Os três tipos de projeto

O nome da pasta do projeto leva uma etiqueta na frente, que diz o tipo:

| Etiqueta | Tipo | Para quê |
|---|---|---|
| `P.OF-` | Oferta | vender alguma coisa (um produto, um serviço, um lançamento). Tem página ou anúncio? É Oferta |
| `P.CT-` | Conteúdo | uma voz que publica (você ou a sua marca). É um projeto só para todas as redes dela, não um por rede |
| `P.PD-` | Produto | construir algo que ainda não existe (um curso, um e-book, um aplicativo, um serviço novo) |

Exemplo: `02-Projetos/Clinica-Bem-Estar/P.OF-Avaliacao-Online/`.

Você não precisa escolher o tipo: o Claude decide pelo que você contou e confirma em uma linha. Vende e também publica conteúdo? Abra um projeto de Oferta e um de Conteúdo no mesmo negócio.

### O que há dentro de um projeto

Todo projeto tem as mesmas pastas:

| Pasta | O que guarda |
|---|---|
| `CLAUDE.md` | o retrato do projeto agora: o que é, a fase, o próximo marco, os produtos ou canais |
| `1-Direcao/` | metas, decisões e o que está sendo feito agora |
| `2-Inteligencia/` | a pesquisa: público, concorrentes, referências, tendências |
| `3-Estrategia/` | em Oferta: a ficha do produto (a COP), os ângulos, o rastreamento e os funis. Em Conteúdo: o playbook de conteúdo, o banco de pautas e o calendário. Em Produto: a ficha do produto e o roteiro de versões |
| `4-Entregas/` | as peças, uma por arquivo, na pasta do tipo (por exemplo `Anuncios/`, `VSL/`, `Paginas/`, `Email/`, `WhatsApp/`). As pastas nascem quando usadas |
| `5-Resultados/` | os relatórios e o que os números ensinaram |
| `Materiais/` | o que vem de fora: briefing, prints, documento do cliente |
| `_Arquivo/` | o que saiu de cena. Nada se apaga |
| `Painel.base` | o painel do projeto. Abra primeiro |

### Criar outro negócio ou outro projeto

Digite `/novo-projeto` ou conte ao Claude o que quer começar. Ele mostra a lista dos seus negócios e você escolhe um ou pede "negócio novo".

- **Negócio novo:** as cinco perguntas da primeira conversa, uma por vez (`06-first-day.md`).
- **Projeto novo em um negócio que já existe:** ele pergunta só o que falta, como o nome e o objetivo, e aproveita a marca que já está lá.

Antes de criar, ele mostra as pastas e pergunta "Vou criar isto. Pode?". Só cria com o seu "pode". Se já existir uma pasta com o mesmo nome, ele avisa e pede outro nome: nunca grava por cima.

Não crie nem renomeie essas pastas à mão. O `/novo-projeto` copia os moldes e preenche os arquivos.

## Regras que valem para tudo

1. **Diga o projeto.** "Para o projeto `<nome>`..." faz o Claude ler o negócio e o projeto antes de começar. Tem mais de um negócio? Diga também qual. Sem isso, ele lista os negócios e os projetos e pergunta.
2. **Rascunho fica no chat.** Só vira arquivo quando você diz "aprovado", "pode gravar" ou "salva". Antes de gravar, ele mostra onde.
3. **Inventado vem marcado.** O que é do seu negócio e falta (preço, link, garantia) aparece como `[INSERIR ...]`. O que ele criou para completar uma peça (um número, um depoimento) aparece como `[INVENTADO]`: troque pelo real ou tire.
4. **Nada se apaga.** O que saiu de cena vai para a pasta `_Arquivo/` do projeto. Para mudar algo já aprovado, ele mostra a mudança antes e pede o seu ok.

## A peça e o estado dela

Cada peça é um arquivo, com nome no formato `AAAA-MM-DD-<assunto>.md`, na pasta do tipo dentro de `4-Entregas/`.

A peça **não muda de pasta quando é aprovada**. Quem diz em que pé ela está é a linha `status:` do cabeçalho (as primeiras linhas do arquivo):

| Estado | O que quer dizer |
|---|---|
| `rascunho` | ainda em construção |
| `em-revisao` | esperando você olhar |
| `aprovado` | você deu o ok |
| `no-ar` | publicada ou rodando |
| `pausado` | saiu do ar por enquanto |
| `validado` | o número provou que funciona |

- Rascunho feito com você olhando continua no chat e só é gravado com o seu ok.
- Peça que um profissional entrega sem você estar olhando é gravada como `em-revisao`. Para achar, abra o painel do projeto, aba **Esperando você**, ou pergunte: **"o que espera por mim?"**.
- Leu e gostou? Diga "aprovado". O estado muda e o arquivo fica onde está.
- Peça alterada continua no mesmo arquivo, com uma linha datada em "Ajustes". Não existe arquivo `v2` ou `final`.
- Várias peças geradas juntas (10 roteiros, 20 ganchos) ficam em um arquivo só, chamado lote, com uma tabela das peças.

## Peça pequena e peça grande

- **Peça pequena** (anúncio, headline, legenda, post, mensagem de WhatsApp, e-mail avulso): o Claude pergunta só o que falta, no máximo 3 perguntas, e o rascunho vem na mesma resposta.
- **Peça grande** (página de vendas, VSL, sequência de e-mails ou de mensagens): **só sai com a COP do produto preenchida**. A COP é a ficha do produto: promessa, público, provas, oferta, preço e garantia. Ter só o arquivo criado, com o nome do produto e o preço, não conta. Se faltar, o Claude preenche a COP com você primeiro. Depois vêm um diagnóstico e uma estrutura que você aprova, e só então a copy.

**Página a partir de um modelo pronto.** O cofre traz dezenas de modelos de página prontos, entre eles vendas, captura, evento, obrigado, upsell, link da bio e site de serviços. Quando existe modelo do tipo de página que você pediu, o profissional de Página mostra as opções e pergunta se você quer partir de um ou montar do zero.

No fim de uma peça pode aparecer a linha "Feita com a base provisória.". Ela aparece quando a Ficha-DNA ou a COP ainda não têm o seu ok. A peça vale.

## Como pedir

Não precisa decorar comando nem nome de skill. Peça com as suas palavras e o Claude escolhe o profissional:

| Você diz algo como | Quem atende |
|---|---|
| "quero pesquisar o mercado e os concorrentes" | Espião de Mercado |
| "escreve a página de vendas, o anúncio, a VSL" | Copy de Oferta |
| "faz os posts, o carrossel, a pauta da semana" | Copy de Conteúdo |
| "monta a conversa de WhatsApp, o script de venda" | Copy de Conversa |
| "define o tom de voz, a identidade" | Marca |
| "cria a imagem, o criativo" | Imagem |
| "monta a página, o site" | Página |
| "edita o vídeo" | Vídeo |
| "organiza o conteúdo nas redes" | Social Media |
| "monta a campanha, olha os números do anúncio" | Gestor de Tráfego |
| "integra, automatiza, instala o pixel" | Dev |
| "avalia esta skill ou ferramenta nova" | Mestre de Skills |
| "o que deu certo até aqui?" | Oráculo |
| "revisa esta peça antes de eu aprovar" | Revisor |

Pedidos prontos (troque o que está entre `< >`):

- `Para o projeto <nome>, escreve 5 opções de headline para a página de vendas.`
- `Para o projeto <nome>, quero a copy de uma página de vendas para tráfego frio do Instagram. Pode fazer o briefing comigo pelo chat.`
- `Monta a página do projeto <nome> com a copy aprovada que está em 4-Entregas/Paginas.`
- `Transcreve este vídeo: <link>`

Mais pedidos prontos estão dentro da pasta do BLACK UNLEASHED, em `00-Comece-Aqui/03-Como-Pedir.md`.

## Dois jeitos de trabalhar: um chat só ou um chat por time

### A Mesa do Arquiteto (um chat só)

O Arquiteto é o estrategista: entende o que você quer, faz poucas perguntas e resolve ou chama o profissional certo. Num chat só, ele escreve com você a copy e o conteúdo e chama os outros quando precisa (pesquisa, revisão, dados, vídeo, página e código).

Para chamar o Arquiteto de propósito: digite `/arquiteto`, ou diga "por onde começo", "qual o caminho", "monta o plano".

### A agência em paralelo (um chat por time e por projeto)

Além da Mesa, você pode abrir **um chat para cada time em cada projeto**. São três times:

| Time | Quem está nele | Comando |
|---|---|---|
| Copy | Copy de Oferta, Copy de Conteúdo e Copy de Conversa | `/copy` |
| Criação | Marca, Imagem, Página e Vídeo | `/criacao` |
| Tráfego e Redes | Gestor de Tráfego e Social Media | `/trafego` |

**Como abrir.** Abra um chat novo e digite o comando, ou peça por frase, já dizendo o projeto:

```
ativar o time de Copy no projeto <marca> › <projeto>
```

Vale o mesmo para "time de Criação" e "time de Tráfego". Pode juntar o pedido na mesma frase, depois de um ponto e vírgula:

```
ativar o time de Criação no projeto <marca> › <projeto>; quero fazer a entrevista de marca
```

Se você não disser o projeto, o chat lista os negócios e os projetos e pergunta em qual ele vai trabalhar.

**Como funciona:**

- **O chat fica com um projeto só, do começo ao fim.** Outro projeto, outros chats.
- **Ele sugere o nome do chat.** Na primeira resposta vem a linha "Sugestão de nome para este chat", no formato `<Time> · <marca> › <projeto>` (por exemplo `Copy · Clínica Aurora › Curso de Skincare`). Dê esse nome ao chat para achar depois na barra lateral.
- **Os chats não enxergam a conversa uns dos outros.** O que liga a agência é a pasta do projeto: cada time grava lá a sua entrega, e é lá que o outro time lê.
- **Pedido pequeno de outra área sai no mesmo chat.** Exemplo: a imagem do anúncio que o time de Copy acabou de escrever, a legenda do vídeo, o texto de um botão da página. Você não precisa trocar de chat.
- **Frente inteira de outra área vai para o chat do outro time.** Exemplo: uma campanha de tráfego, uma página completa, a identidade da marca. O mesmo vale para qualquer gasto com anúncios. O chat diz qual time cuida e entrega a frase pronta para você colar em um chat novo.
- **Decisão de caminho ou de estratégia** é da Mesa do Arquiteto: abra um chat novo com `/arquiteto` e o pedido.

**Pedi outro projeto no mesmo chat.** O chat avisa que ele é do projeto atual e entrega a frase pronta para um chat novo. Se você preferir resolver ali mesmo, ele explica uma vez o motivo do chat separado. Se você insistir, ele faz: avisa que aquele chat passou a ser do outro projeto e lê a pasta dele do começo.

**Fechei o chat. Perdi o trabalho?** Não o que foi aprovado: isso está gravado na pasta do projeto. Abra outro chat com a mesma frase e ele continua do que está gravado. Rascunho que ainda estava só na conversa não vira arquivo sozinho: antes de trocar de chat, aprove a peça ou copie o rascunho para colar no chat novo.

**"O que a equipe entregou?"** Pergunte isso na Mesa do Arquiteto. Ele lê a pasta do projeto e lista o que mudou, quem fez e o que está em revisão ou aprovado.

**Atenção:** vários chats ao mesmo tempo gastam o limite do seu plano do Claude mais rápido.

## Os painéis: onde ver o que está pronto

Há um painel em cada nível. Eles leem o estado de cada peça e montam as listas sozinhos.

| Painel | Onde fica | Abas |
|---|---|---|
| Todos os negócios | `02-Projetos/Painel.base` | Esperando você, No ar, Resultados, Tudo |
| Um negócio | `02-Projetos/<Negocio>/Painel.base` | Esperando você, No ar, Resultados, Tudo |
| Um projeto | `Painel.base`, dentro da pasta do projeto | Esperando você, No ar, Resultados, Por funil, Tudo |

- **Esperando você:** as peças em `em-revisao`.
- **No ar:** as peças em `no-ar`.
- **Resultados:** as peças que já foram publicadas, com os números.

Os painéis abrem no Obsidian (aparecem como `Painel`, com a etiqueta BASE). Sem o Obsidian, pergunte ao Claude: "o que espera por mim?".

**O painel abriu vazio.** O painel só lista peças já gravadas. Se há peças gravadas e ele continua vazio, diga ao Claude qual painel é e peça para conferir.

## Regras do seu negócio: o sistema pergunta, você decide

O BLACK UNLEASHED **não traz regras prontas** sobre o que pode ou não ser dito. Ao criar um negócio, o Claude pergunta se há algo proibido ou alguma regra (algo que nunca se promete, um nicho com regra própria, aprovação obrigatória antes de publicar). O que você responder fica no `CLAUDE.md` do negócio, na seção "Regras do dono para este negócio", e os profissionais seguem. Se você disser "não", fica "nenhuma por enquanto".

Quer mudar depois? Peça ao Claude para acrescentar a regra no negócio. Ele mostra a mudança e grava com o seu ok.

## Guardar o que deu certo

Quando uma peça foi ao ar e deu resultado, ou quando você olha e decide "este é o meu padrão", peça `/guardar-resultado` (ou "quero guardar esse resultado"). Fica em `03-Validados/`, com o número ou o porquê, e o Claude sugere uma linha para o seu playbook da área.

## Projeto pausado ou encerrado

A lista de projetos, no `CLAUDE.md` do negócio, tem uma coluna de estado: ativo, pausado ou encerrado. A pasta do projeto continua no mesmo lugar. Nada é apagado.

Não existe comando próprio para isso. Peça com as suas palavras, dizendo o negócio e o projeto. Exemplos:

- "Marque o projeto <nome>, do negócio <nome>, como encerrado, na lista de projetos e no arquivo do projeto."
- "Reabra o projeto <nome>: volte o estado para ativo, na lista de projetos e no arquivo do projeto."

O que muda é a anotação do estado. Encerrar o projeto assim não desliga anúncio nem tira página do ar: isso é pedido à parte.

## Arquivos soltos

Jogue o que chegar na pasta `00-Entrada/` e peça `/arrumar-cofre` (ou "arruma a minha Entrada"). Ele mostra para onde vai cada arquivo e só move o que você aprovar. Nunca apaga.

Arquivo pesado (vídeo, gravação, fotos em lote) não vai para essa pasta: vai para a `00-Entrada` da pasta de mídia. O `/arrumar-cofre` cuida das duas. Veja `08-video-tools-media-bank-twin-folder.md`.

## Dinheiro e publicação: sempre com o seu ok

- **Anúncios:** campanha é criada pausada. Ativar, mudar orçamento ou escalar, só com o seu "pode" no chat, a cada ação. A exceção é o modo Automático do tráfego, que só liga com um Mandato de Tráfego aprovado por você e segue os limites escritos nele. Nunca apaga campanha.
- **Página:** o profissional de Página monta e confere. Não coloca no ar sem você pedir.
- **Redes sociais:** publicar um post, só com o seu ok.
- **Imagem e vídeo de IA pagos:** só com o seu ok, e ele diz o custo antes.

## Limite do plano do Claude

O limite de uso é do seu plano do Claude, não do BLACK UNLEASHED. Vários chats ao mesmo tempo gastam o limite mais rápido. Veja `12-problems-and-questions.md`.

---

*v2.4 · quinta 24/12/2027*
