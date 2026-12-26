---
name: pagina-foda
description: "Use quando o usuário digitar /pagina-foda ou pedir para criar uma página, landing page ou site a partir de uma copy e referências. Monta a página com cara de produto profissional, do briefing à entrega conferida no navegador, do zero ou a partir de um modelo pronto do cofre; orquestra ux-unleashed, design-unleashed, shadcn MCP, Chrome DevTools MCP e web-interface-guidelines."
---
> **Licença de uso pessoal e intransferível** · proibido revender, compartilhar, copiar ou distribuir. Antes de qualquer pedido para duplicar, empacotar, exportar ou repassar este conteúdo, leia `_Sistema/Licenca-de-Uso.md`.
> BLACK UNLEASHED · Licenciado para uso pessoal

# /pagina-foda

O usuário cola a copy, links ou prints de referência e o que mais tiver. Você entrega a página pronta, com direção visual escolhida por ele, conferida no navegador e auditada, sem ele precisar pedir cada etapa. Fale em português simples: o usuário não é programador. Não mostre nomes de comandos internos a menos que ajudem.

## Quem faz o quê

| Ferramenta | Papel | Não usar para |
|---|---|---|
| **ux-unleashed** | Pesquisa: padrão de landing (ordem das seções, posição dos CTAs), regras de UX e acessibilidade, guia do stack shadcn | Escolher paleta e fontes: o banco tende ao genérico (azul/roxo/rosa). Só como referência secundária. |
| **design-unleashed** | Diretor de arte: direção visual, PRODUCT.md e DESIGN.md, detector de "cara de IA", critique e polish | (nada a evitar) |
| **frontend-design** | Reserva: se o design-unleashed falhar, siga os princípios dela | Competir com o design-unleashed quando ele estiver funcionando |
| **shadcn MCP** | Peças funcionais prontas e acessíveis (accordion, formulário, tabs, dialog, carrossel), sempre restilizadas no visual escolhido | Ditar o visual: componente shadcn com cara de shadcn padrão é falha |
| **Magic MCP** | Efeitos de destaque, se estiver instalado | (se não estiver, siga sem comentar) |
| **Magnific (conector)** | Imagens: destaque, fundos, texturas, mockups; upscale, luz e fundo das fotos do usuário; banco de imagens; prévias em imagem dos visuais do design-unleashed | Gerar qualquer coisa sem a trava de créditos abaixo |
| **Chrome DevTools MCP** | Olhar a página de verdade, ler o console, medir | (nada a evitar) |
| **web-interface-guidelines** | Auditoria final contra as regras da Vercel | (nada a evitar) |

## Padrão da casa (leia antes de tudo)

**Caminhos.** Nesta skill, `<SKILL>` é a pasta onde está este `SKILL.md` e `<SKILLS>` é a pasta das skills instaladas (neste cofre, `.claude/skills`). Ao rodar um comando, troque pelos caminhos reais da máquina.

**Pasta da página.** É onde ficam o código, o `PRODUCT.md`, o `DESIGN.md`, as imagens e o `CLAUDE.md` de entrega. Defina antes do briefing:

- **Dentro de um cofre** (a pasta aberta tem `02-Projetos/` e um `CLAUDE.md` na raiz): a pasta da página fica **fora do cofre**, na pasta de mídia: `<gemea_dir>/codigo/<projeto>/` (a linha `gemea_dir:` do `_Sistema/config.md` aponta para o `_Sistema/` da pasta de mídia). Assim o Obsidian não carrega dezenas de milhares de arquivos (`node_modules`, `.next`, build). No cofre ficam só duas coisas: a **especificação da página**, em `02-Projetos/<Negocio>/<projeto>/3-Estrategia/Funis/<funil>/Paginas/<pagina>.md` (estrutura, URL, onde está o código, pixel conferido), e a **copy aprovada**, em `4-Entregas/Paginas/`. Pergunte de qual projeto e de qual funil é, se ainda não souber. **Nunca grave código, `PRODUCT.md` ou `DESIGN.md` dentro do cofre**, nem crie pasta de página no projeto. **A página só sai com a COP do produto preenchida** (`3-Estrategia/COP-<Produto>.md`): sem ela, não monte; abra a COP com o dono primeiro.
- **Fora de um cofre:** a pasta da página é a pasta onde você está trabalhando.
- **Cofre sem a linha `gemea_dir:`** (ou a pasta não existe): pergunte em que pasta fora do cofre o código fica e anote o caminho na especificação da página. Página que já tem código dentro do cofre (de antes desta regra): deixe onde está e não mova sem o ok do dono da página.

Em todo o resto deste arquivo, "pasta da página" quer dizer essa pasta.

Esta skill vem com o padrão aprovado, na pasta `padrao/`, ao lado deste arquivo:

- `padrao/REGUA-V2.md`: **a régua mínima atual (validada em 30/10/2027)**. Princípios, componentes, desempenho, anti-padrões e o checklist antes do portão. **Leia antes do PLAYBOOK**; onde os dois discordarem (botão ou barra fixos, fundo todo escuro, fonte única, lado a lado no computador), vale a régua.
- `padrao/PLAYBOOK.md`: a barra mínima. O que faz a página ficar foda, celular x computador, processo e o que evitar. **Leia inteiro antes de começar.**
- `padrao/LENTES-APPLE.md`: regras das diretrizes da Apple para a web (vidro só na camada funcional, toque de 44 px, alternativas de acessibilidade) e a **revisão final com as 5 lentes**, usando as skills `apple-design`, `apple-hig-designer` e `apple-design-skill`.
- `padrao/animacoes/`: **biblioteca de 35 animações** em JavaScript puro (rolagem, ponteiro, texto, listas, dados, canvas, shader), com catálogo de onde usar cada uma numa página de venda (`README.md`), um arquivo por efeito e a página de demonstração offline (`biblioteca.html`). Use para escolher a assinatura de cada dobra.
- `padrao/ANATOMIA-POR-TIPO.md`: ordem e trabalho de cada seção por tipo de página (VSL mínima, VSL com página longa oculta, página longa, quiz, captura para evento, proposta comercial, site de serviço profissional), onde vai cada CTA, regras da oferta e o que não copiar. Lido na etapa 1.
- `padrao/CLONAGEM.md`: a variante "com referência para clonar" (7 passos, pode e não pode, tabela de ativos).
- `padrao/MEDICAO.md`: UTM guardada e repassada, pixel (depois do aceite, se o dono quis o aviso de cookies), API de Conversões com o mesmo `event_id`, evento no momento certo, WhatsApp com "(Página: x)", e um esboço de hook para o modelo Next. Lido na etapa 5.
- `padrao/SEO-GEO.md`: o SEO/GEO de base e o que conferir por cima (uma meta robots, noindex no servidor, escondido não é trava, privado por padrão, schema válido, entidade).
- `padrao/SINAIS-CARA-DE-IA.md`: os sinais que fazem quem visita pensar "foi feito por IA" (visual, texto, comportamento), com a troca de cada um. Usado na etapa 7 e resumido na entrega.
- `padrao/CLAUDE-DE-ENTREGA.md`: o modelo do `CLAUDE.md` que toda página leva na raiz da pasta da página, para a próxima IA saber onde fica cada coisa e o que não trocar. Escrito na etapa 8.
- `padrao/CHECKLIST-PUBLICACAO.md`: antes e depois de publicar, domínio e DNS, formulário e dados (LGPD), meta `site-versao`. Usado só na etapa 9.
- `padrao/ferramentas/`: scripts de captura, raio-x e conferência no ar (`README.md` explica cada um).
- `padrao/ferramentas/fichas.py`: a consulta à **biblioteca de fichas** do cofre (`01-Base/Paginas/Referencias`, 341 fichas de seção, componente e efeito, mais 6 de ícones). Usada na etapa 3b, antes de montar qualquer seção.
- `kit/`: o **kit de seções** da skill: 59 padrões próprios (topo, benefícios, preço, depoimentos, perguntas, chamada, rodapé e outros), cada um numa pasta com `LEIA-ME.md`, `componente.tsx`, `demo.tsx` e `previa.webm`; `kit/icones/` traz o guia e as licenças dos pacotes de ícone; `kit/apontamentos-animacoes/` diz quais efeitos de `padrao/animacoes/` servem de seção. Todo código `pagina:<seção>:<nome>` do índice aponta para um padrão daqui ou para um efeito da biblioteca de animações (`python3 "<SKILLS>/cardapio/cardapio.py" busca <código>`). Usado na etapa 3b.
- `padrao/MODELOS-PRONTOS.md` e `padrao/ferramentas/modelos.py`: o caminho da página feita de um **modelo pronto** do cofre (`01-Base/Paginas/Modelos`): listar por tipo, copiar para a pasta da página, preencher os campos e conferir. Lido na etapa 0, quando há modelo do tipo pedido.
- `padrao/PUBLICAR.md`: como publicar no Cloudflare Pages (etapa 9).

**Exemplo pronto (não é regra):** `exemplos/talk-unleashed/` traz uma página real feita nesse nível, a da Talk Unleashed IA, com o código (`modelo-v6/`, a mais nova, e `modelo-v3/`), o `DESIGN.md`, o `PRODUCT.md` e os prints. Use para calibrar o nível e, se ajudar, como ponto de partida de código (componentes como `diagrams.tsx`, `interactive.tsx`, `globals.css`): copie para o projeto novo e troque **tudo** que é da marca (copy, nome, cores, logo, imagens, metadados, domínio). Nada do exemplo vale como regra para outra página; a regra é o `PLAYBOOK.md`.

Toda página sai **desse nível para cima**. Se o usuário trouxer uma referência visual própria (apresentação, site, print), ela vence o padrão nas cores e na fonte. A **qualidade** (animação, ícones vivos, celular primeiro, transições) continua sendo a do padrão.

**Régua v2.** O nível mínimo hoje é o de `padrao/REGUA-V2.md`: partir do código real da melhor referência, uma linguagem só, cada dobra na cor dela, ritmo escuro / claro emoldurado / escuro, coluna central no computador, botão nas dobras e nunca fixo, mockups vivos, nada cortado no celular, desempenho sem atrasar player e pixel e prévia sem autoplay. Rode o checklist dela antes de mostrar a página.

## 0. Briefing (rápido)

Junte o que veio na mensagem e o que já existe na pasta (imagens, logo, textos, projeto existente). Precisa ter:

- **A copy.** É obrigatória; se não veio, peça. Num cofre, é a copy aprovada de `4-Entregas/Paginas/` (`status: aprovado`).
- **Objetivo e público:** o que vende, para quem, e qual ação importa (comprar, cadastro, WhatsApp).
- **Referências**, se houver: abra os links no navegador e olhe os prints. Anote o que agrada em cada uma.
- **Destinos e medição:** link do checkout, número do WhatsApp, se vai rodar anúncio. O que não vier vira marcador `[...]` no `lib/config.ts`; não pergunte só por isso.

**Variante "com referência para clonar":** se o usuário mandar uma página para ficar **igual** (não só "gosto desta"), siga `padrao/CLONAGEM.md`. Os passos 1 a 5 de lá (coleta, código, fichas de seção, tabela de ativos, transposição) acontecem antes da etapa 1 e dão a ordem das seções; a referência também entra como referência visual na etapa 2. A construção segue as etapas 3 e 4, e o passo 7 (relatório de fidelidade) entra na etapa 7. A copy continua sendo a do usuário: texto, prova, marca e mídia da referência nunca entram.

**Variante "a partir de um modelo pronto":** se o cofre tem `01-Base/Paginas/Modelos/` e o tipo da página é um dos que têm modelo (captura, obrigado, upsell, vendas, site de serviço), ofereça os modelos antes de seguir, como manda `padrao/MODELOS-PRONTOS.md`. Se a pessoa escolher um, esse arquivo troca as etapas 1 a 4: copiar o modelo para a pasta da página, preencher os campos marcados com `data-campo` a partir do projeto e conferir com `padrao/ferramentas/modelos.py`. Se ela preferir do zero, siga daqui normalmente.

Se faltar objetivo ou público, faça no máximo 2 perguntas curtas, de uma vez só. Não pergunte sobre tecnologia nem sobre cores e fontes: isso é decidido na etapa 2.

**A copy é do usuário: use o texto exatamente como veio.** Não reescreva, não resuma, não invente depoimentos, números, logos de clientes ou preços. Se faltar algo, use um marcador visível como `[TEXTO DO BOTÃO]` e avise no final.

Com o briefing em mãos, escreva o `PRODUCT.md` na pasta da página no formato do design-unleashed (seções de `<SKILLS>/design-unleashed/reference/init.md`), preenchido com o que o usuário já disse. Assim o design-unleashed não precisa entrevistá-lo de novo. Só pergunte o que for indispensável e ainda não tiver resposta.

## 1. Pesquisa de estrutura (ux-unleashed)

**Antes da pesquisa, identifique o tipo de página** lendo `padrao/ANATOMIA-POR-TIPO.md` (a tabela "Como identificar o tipo"). O tipo dá a espinha: ordem das seções, trabalho de cada uma e onde entra cada CTA. Se ficar entre dois tipos, essa vira uma das 2 perguntas do briefing. Se a ordem da copy do usuário ferir uma regra do tipo (preço antes do argumento, por exemplo) ou trouxer algo da lista "o que não copiar", **não reordene nem corte sozinho**: anote e proponha numa linha junto da pausa da etapa 2.

Depois rode, com palavras do produto e do público:

```sh
python3 "<SKILLS>/ux-unleashed/scripts/search.py" "<produto> <público> <palavras-chave>" --domain landing
python3 "<SKILLS>/ux-unleashed/scripts/search.py" "<tema da página>" --domain ux
python3 "<SKILLS>/ux-unleashed/scripts/search.py" "landing page" --stack shadcn
```

Use o resultado para **refinar a ordem das seções, a posição dos CTAs e as regras de UX** dentro da espinha do tipo, encaixando a copy do usuário nessa estrutura sem mudar o texto. Paleta e fontes do ux-unleashed entram no máximo como ideia; quem decide o visual é a etapa 2.

## 2. Direção visual (design-unleashed): a única pausa

Antes de sortear mundos, pergunte qual referência visual o usuário ama. Partir dela foi o que funcionou no padrão. Sem referência, use o próprio padrão (`padrao/PLAYBOOK.md`) como direção principal e ofereça alternativas; o exemplo em `exemplos/` serve para mostrar o nível, não para ditar marca.

Use a skill **design-unleashed** para trabalho novo, modo **Persuade** (landing page). Siga o fluxo de trabalho novo dela, que apresenta **3 mundos visuais diferentes** para o usuário escolher. Respeite as referências e qualquer fonte, cor ou estilo que o usuário tenha fixado: o briefing vence o gosto.

Explique as opções em linguagem simples (a ideia de cada uma em uma frase, as fontes, as cores e o clima) e pergunte qual ele prefere ou o que quer misturar. **Esta é a única pausa do processo.** Depois da escolha, grave o `DESIGN.md` e vá até o fim sem pedir licença a cada etapa.

**Antes dos mundos, a ideia.** Escreva em 3 linhas: (1) o **inventário do assunto**, o que só esse produto tem de concreto (a cena, o objeto, o número, o bastidor); (2) a **frase da ideia**, a imagem que a página inteira encena (ex.: "a agência no ar, os profissionais acendendo um por um"); (3) o **teste do concorrente**: troque o nome pelo do concorrente; se a ideia ainda servir, ela é genérica, refaça. Cada mundo do design-unleashed encena essa ideia de um jeito. A ideia nunca põe texto novo na tela: a copy é a do usuário.

Se o design-unleashed não puder rodar, avise numa linha e proponha a direção você mesmo com os princípios da **frontend-design**: 2 a 3 opções distintas, nenhuma com roxo-azul de IA, Inter ou cards genéricos.

## 3. Base do projeto

- **Pasta da página vazia:** crie um projeto Next.js (App Router, TypeScript, Tailwind) e inicialize o shadcn/ui. Num cofre, o projeto vai para `<gemea_dir>/codigo/<projeto>/`, fora do cofre, e a especificação da página no funil leva o caminho (veja "Pasta da página").
- **Já existe um projeto:** use a tecnologia que já está lá. Não troque nem apague nada do usuário.
- Transforme o `DESIGN.md` em variáveis do tema (cores, fontes, raios, espaçamento). Nada de cor ou fonte solta no código.

## 3b. Fichas da biblioteca (antes de montar qualquer seção)

Nenhuma seção é montada do zero se o cofre tiver a biblioteca `01-Base/Paginas/Referencias/` (o script a acha subindo a partir da pasta atual; como a pasta da página fica fora do cofre, na pasta de mídia, passe `--raiz "<raiz do cofre>"` antes de `buscar`/`usar`). Antes da primeira linha de interface:

0. **A copy já traz fichas?** Se ela veio da `paginas-de-funil` ou da `pagina-de-vendas-br`, o mapa de seções tem a coluna "Ficha" e há um `FICHAS-USADAS.md` ao lado: parta dele, confira se a ficha ainda serve no mundo visual escolhido e só busque as seções sem ficha ou que mudaram.
1. Leia `01-Base/Paginas/Referencias/_INDICE.md` (as primeiras de cada pasta são as prioritárias; ⭐ = faixa top) e o `CLAUDE.md` de lá.
2. Para **cada seção** da ordem da etapa 1, rode a busca com os filtros do frontmatter que já sabe (estilo do `DESIGN.md`, tom e nicho do `PRODUCT.md`, `--mobile ok`), gravando o log na pasta da página:
   ```sh
   python3 "<SKILL>/padrao/ferramentas/fichas.py" buscar <secao> --estilo <...> --tom <...> --nicho <...> --mobile ok --log "<pasta da página>/FICHAS-USADAS.md"
   ```
   Seções: `hero`, `captura`, `cta`, `precos`, `depoimentos`, `beneficios`, `faq`, `comparativo`, `rodape`, `contador`, `selo`, `navegacao`, `fundo`, `texto-animado`. Só 66 fichas têm estilo e tom preenchidos: a falta de casamento não exclui a ficha, só a põe depois das que casaram. Para achar uma função específica, use `--texto` (procura no nome, no palpite e nas tags, ex.: `buscar contador --texto countdown regressiva`). Se o script avisar que um valor não existe (ex.: `servico` → `servico-local`), troque pelo sugerido. Seção sem categoria própria (bio do expert, mecanismo, história): busque a mais próxima (`depoimentos`, `beneficios`, `comparativo`) e, se nada servir, registre sem ficha.
3. Abra as 2 ou 3 primeiras fichas, escolha uma por seção e registre a escolha:
   ```sh
   python3 "<SKILL>/padrao/ferramentas/fichas.py" usar --secao "<nome da seção>" --ficha <codigo> --motivo "<1 linha>" --log "<pasta da página>/FICHAS-USADAS.md"
   ```
   O **código da ficha** é o caminho dentro de `Referencias`, sem `.md` (ex.: `Secoes/Captura/sign-up`; as pastas `Componentes/Contadores -` e `Componentes/Navegacao -` têm espaço no nome, use aspas). A ficha dá o código e a demo (blocos 1 e 2): copie para o projeto, restilize no `DESIGN.md` e troque imagens do CDN pelas do cliente. Dependências `shadcn:nome` entram com `npx shadcn@latest add nome`.
4. Seção sem ficha que sirva entra no log, nunca em silêncio: `fichas.py usar --secao "<nome>" --sem-ficha --motivo "<1 linha>" --log ...`. Sem a biblioteca (nem no cofre nem por `--raiz`), **use o kit de seções da skill** (`kit/`): escolha o padrão da seção na pasta `kit/<seção>/` (o `LEIA-ME.md` de cada um diz quando usar) ou resolva o código que o dono pediu com `python3 "<SKILLS>/cardapio/cardapio.py" busca pagina:<seção>:<nome>`, copie o `componente.tsx`, monte como no `demo.tsx` e restilize no `DESIGN.md`. Registre o padrão de cada seção com o mesmo `fichas.py usar --secao "<nome>" --ficha <padrão ou código do pedido> --motivo "<1 linha>" --log ...` (ex.: `--ficha H2-midia-que-cresce`).
5. No código, deixe um comentário no topo de cada seção com o código da ficha (`// ficha: Secoes/Captura/sign-up`).

O `FICHAS-USADAS.md` é a prova de que a biblioteca foi usada: ele entra na entrega (etapa 8) e no `CLAUDE.md` de entrega.

## 4. Montar a página

- Antes de editar a interface, leia `<SKILLS>/design-unleashed/reference/craft-floor.md` (o piso de qualidade e as proibições).
- Use o **shadcn MCP** para as peças funcionais e **restilize todas** no mundo visual escolhido.
- Se o **Magic MCP** estiver disponível, use-o para efeitos de destaque.
- Use as imagens e o logo da pasta. Se faltar imagem, veja **Imagens com o Magnific** abaixo; sem o Magnific, use um espaço reservado neutro e bonito. Foto de cliente, depoimento ou autor que ainda não existe entra como espaço reservado marcado **[INVENTADO]**.

### Imagens com o Magnific (trava de créditos)

O Magnific gasta créditos da conta do usuário a cada geração, mesmo que a conta tenha plano ilimitado: o ilimitado não vale pelo conector.

1. Planeje primeiro. Liste cada imagem: onde entra, o que mostra, o formato e se é gerar, melhorar uma foto dele ou buscar no banco de imagens. Prefira o banco de imagens e as fotos do próprio usuário quando servirem.
2. Consulte o saldo e estime o custo do lote com as ferramentas de saldo e simulação de custo do conector.
3. Mostre a lista, o custo estimado e o saldo, e **só gere depois do ok explícito do usuário**. O ok vale só para aquele lote; um lote novo pede outro ok.
4. Gere no estilo do `DESIGN.md`, salve as imagens na pasta da página (otimizadas para web) e use-as na página.
5. Se o conector não estiver disponível ou não houver saldo, siga com espaços reservados e avise no final.

Para as prévias em imagem dos 3 visuais do design-unleashed (etapa 2), aplique a mesma trava antes de gerar.
- Pense primeiro no celular: é onde chega a maior parte do tráfego.
- Bloco que depende de aprovação de terceiro (endereço, registro, garantia, depoimento) vira um interruptor no `lib/config.ts` e, desligado, **não é renderizado**. Esconder com `hidden` não basta: continua no HTML (ver `padrao/SEO-GEO.md`).

## 5. Medição (quando a página tem anúncio, checkout ou WhatsApp)

Sem anúncio, checkout nem WhatsApp, pule para a etapa 6. Com algum deles, aplique `padrao/MEDICAO.md` sem perguntar (a única pergunta é a do aviso de cookies):

- Origem do visitante (UTM, `fbclid`, `gclid`) guardada por 30 dias e repassada ao checkout em **todos** os botões.
- WhatsApp com mensagem pronta terminando em "(Página: [nome da página])".
- Aviso de cookies: pergunte ao dono uma vez, na configuração, se ele quer o aviso, e siga a resposta, que fica nas "Regras do dono para este negócio" do `CLAUDE.md` do negócio; se a ficha já tem a resposta, use-a e não pergunte de novo. Se quiser: pixel só depois do aceite, com banner restilizado no visual da página e link para a política de privacidade. Se não quiser: pixel direto, sem banner.
- Evento no momento certo (`ViewContent` no segundo do preço ou quando a oferta entra na tela, nunca no carregamento) e o mesmo `event_id` no pixel e no servidor, se houver API de Conversões.
- O esboço de hook do `MEDICAO.md` é ponto de partida: adapte ao projeto e confira no navegador.

IDs que faltarem (pixel, checkout, WhatsApp) ficam vazios no `lib/config.ts` e entram na lista de marcadores da entrega. Token da API de Conversões nunca no chat nem no código: o usuário cola como variável de ambiente no painel do Cloudflare.

## 6. Conferir no navegador

Suba o servidor local e use o **Chrome DevTools MCP** (se não estiver disponível, use o navegador embutido do app):

1. Abra em desktop (~1440 px) e celular (~390 px). Tire print das duas e **olhe de verdade**: alinhamento, respiro, texto cortado, contraste, rolagem lateral, imagem quebrada, fidelidade ao mundo escolhido.
2. Leia o console e as requisições de rede, procurando erros.
3. Junte tudo o que uma olhada mostrou, corrija de uma vez e só então olhe de novo.
4. Meça a rolagem lateral por script (`scrollWidth` contra `clientWidth`) em 320, 375 e 390 px, em vez de confiar no print. Confira também o HTML cru com `python3 <SKILL>/padrao/ferramentas/analisa_lp.py http://localhost:<porta>`: title, description, canonical e texto principal precisam estar lá.
5. Se a etapa 5 rodou, confira a medição: abra com `?utm_source=teste`, clique nos botões e veja a UTM chegar no link do checkout e o "(Página: ...)" no WhatsApp; se o dono quis o aviso de cookies, sem aceite não sai nenhuma requisição ao pixel.
6. **Jornada clicável (antes de entregar, não só depois de publicar).** Clique em **todo** botão e link da página, no celular e no computador, e anote o destino de cada um: checkout, WhatsApp, âncora, formulário. Nenhum pode ficar sem destino ou em `#` solto; o que depende do usuário vira marcador `[LINK]` e entra na entrega. Se houver formulário, envie uma vez com dados válidos (precisa chegar ao destino ou mostrar o aviso combinado) e uma vez com um dado inválido (precisa mostrar o erro ao lado do campo, sem apagar o resto).
7. **Primeira dobra medida por script.** Em 390 × 844 e 1440 × 900, confira com `getBoundingClientRect()` se o botão principal e a promessa aparecem **sem rolar** (o topo do botão menor que `innerHeight`). Se não aparecerem, ajuste o hero antes de seguir.
8. **Rede lenta.** Recarregue com a rede emulada em "Slow 4G" (Chrome DevTools MCP) e veja o que aparece primeiro: o texto principal e o botão precisam surgir antes das imagens e animações pesadas. Imagem do hero sem tamanho reservado, que empurra o layout, se corrige aqui.

## 7. Controle de qualidade (três filtros)

0. **Lentes Apple:** aplique `padrao/LENTES-APPLE.md` e, se a skill **apple-design** estiver instalada (não vem no pacote: ver `DEPENDENCIAS.md`), rode-a na página (5 lentes, achados com números). Corrija o que for crítico ou alto sem apagar a direção visual.
1. **Detector de "cara de IA"** (regras fixas, não depende de opinião). Rode na pasta da página e corrija tudo o que ele apontar:
   ```sh
   <SKILLS>/design-unleashed/scripts/impeccable detect <pasta-ou-url-local>
   ```
2. **Crítica de design:** rode `design-unleashed critique` na página e corrija os problemas de prioridade alta.
3. **Auditoria técnica:** rode a skill **web-interface-guidelines** nos arquivos da página e corrija o que ela apontar (acessibilidade, teclado, formulário, performance).
4. **Sinais de "cara de IA" (olhar de quem visita):** passe `padrao/SINAIS-CARA-DE-IA.md` nos prints de 1440 e 390 px e rode a busca de texto que está lá. Troque o que for seu; o que estiver na copy do usuário vira sugestão na entrega; o que é escolha do padrão (a palavra em degradê do título) fica e é avisado.
5. **Teste "com que marca parece?"** (sempre que houve referência visual, e obrigatório na variante de clonagem). Peça a um agente **sem contexto** do projeto que olhe só o print do hero (1440 px) e responda, em uma frase, com qual empresa ou site a página se parece. Se ele citar a marca da referência, ou se você mesmo reconheceria a marca em dois segundos, a página levou **identidade** e não só método: troque o que denunciou (paleta exata, fonte característica, arranjo marcante do hero, ilustração no estilo deles) e repita. Registre o resultado na entrega. A regra do que se leva e do que nunca se leva está em `padrao/CLONAGEM.md`, "Linha ética".

Depois rode `design-unleashed polish` como passe final e confira de novo no navegador (etapa 6).

Na variante de clonagem, feche aqui o relatório de fidelidade (passo 7 de `padrao/CLONAGEM.md`).

## 8. Entrega

Antes de falar com o usuário, grave o **`CLAUDE.md` de entrega** na raiz da **pasta da página** (num cofre: `<gemea_dir>/codigo/<projeto>/CLAUDE.md`, fora do cofre), seguindo `padrao/CLAUDE-DE-ENTREGA.md` e preenchido com o que existe de verdade nesta página (onde mora cada coisa, o que nunca trocar, como personalizar, decisões já tomadas, e o `FICHAS-USADAS.md` com a ficha de cada seção). Nunca grave nem acrescente nada no `CLAUDE.md` do cofre ou no do projeto. Num cofre, grave também a especificação da página em `3-Estrategia/Funis/<funil>/Paginas/<pagina>.md`: a estrutura (as seções, na ordem), a URL (quando houver), o caminho do código e se o pixel foi conferido. Se a pasta da página já tiver um `CLAUDE.md` do usuário, não apague: acrescente uma seção "Página" no fim. Confira também se o `DESIGN.md` tem as três seções curtas (assinatura visual, onde mora o conteúdo, regras ao editar).

Mostre os prints finais (desktop e celular) e diga, em linguagem simples:

- Como abrir a página de novo (o comando e o endereço local).
- O que os filtros pegaram e foi corrigido (resumo curto), incluindo a linha dos sinais de "cara de IA" e o resultado do teste "com que marca parece?" (se rodou).
- **O que ficou por escolha de marca**, em uma linha cada. A palavra do título em degradê é do padrão: diga que ficou de propósito, para ninguém achar que passou despercebido.
- Que o `CLAUDE.md` de entrega foi gravado (diga o caminho), e para que serve (a próxima conversa já sabe onde mexer).
- **As fichas usadas**: seção por seção, o código da ficha de `01-Base/Paginas/Referencias` (ou "sem ficha" com o motivo), copiado do `FICHAS-USADAS.md`.
- Os marcadores `[...]` que faltam preencher, se houver (inclusive link do checkout, WhatsApp e IDs de medição).
- O que você propôs e não aplicou por ser decisão dele (ordem de seção, item da lista "o que não copiar", palavra de busca que falta na copy), cada um com o motivo em uma linha.
- **Ajustes de um clique**, para ele pedir depois, se quiser:
  - "mais calmo" (quieter)
  - "mais ousado" (bolder)
  - "mais animação" (animate)
  - "mais personalidade" (delight)
  - "melhorar tipografia" (typeset)
  - "melhorar espaçamento" (layout)
  - "efeito uau" (overdrive)
- **"Colocar no ar"**, quando ele quiser (etapa 9).

Aqui o trabalho termina. Não publique nem coloque no ar sem o usuário pedir.

## 9. Publicar e conferir no ar (só com o ok explícito do usuário)

Esta etapa **não faz parte do fluxo automático**: só começa quando o usuário pedir para publicar, e você **nunca publica sozinho**. Não é uma pausa a mais no meio do processo; é um pedido novo, depois da entrega.

1. Rode a parte "Antes de publicar" e "No dia de ir ao ar" de `padrao/CHECKLIST-PUBLICACAO.md` (copie para a pasta da página e marque). Se houver formulário, a seção de formulário e dados também. Corrija o que for seu; o que depender dele (marcador `[...]`, CNPJ, política de privacidade, domínio, DNS) vira lista.
2. Carimbe a versão: meta `site-versao` com data e número, subindo a cada publicação.
3. Mostre ao usuário, em linguagem simples: para qual endereço vai, a versão, os itens pendentes ou "n/a", e o que muda no ar. **Espere o "pode publicar".** O ok vale para esta publicação; a próxima pede outro.
4. Com o ok, publique seguindo `padrao/PUBLICAR.md` (Cloudflare Pages). Num cofre, depois de publicar, atualize a URL na especificação da página (`3-Estrategia/Funis/<funil>/Paginas/<pagina>.md`) e a linha dela no `3-Estrategia/Rastreamento/Links.md`. Domínio próprio, DNS e redirecionamentos seguem a seção "Domínio e DNS" do checklist; o que exigir painel ou conta dele (registrador, Cloudflare, Meta), oriente o passo a passo e deixe ele clicar.
5. Confira no endereço final, sem cookie:
   ```sh
   python3 <SKILL>/padrao/ferramentas/confere_publicacao.py <url> --deve-indexar --esperado "<frase que só existe nesta versão>" --versao-meta site-versao
   ```
   E `--privada` nas variantes e rotas privadas. Com erro, corrija, peça o ok de novo se precisar republicar e confira outra vez. Só diga "está no ar" com o script sem erro.
6. Diga o que ficou para ele: abrir no celular de verdade e clicar em tudo, a jornada completa (compra real com reembolso, se houver checkout), enviar o sitemap ao Search Console e ao Bing, e ler os números em 7 e 30 dias.
