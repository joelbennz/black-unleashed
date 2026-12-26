> **Régua v2 (30/10/2027):** o nível mínimo atual está em `REGUA-V2.md`, nesta pasta. Onde ele discordar deste Playbook, vale ele.

# Padrão da casa · páginas de venda (a barra mínima)

> Toda página nova sai **deste nível para cima**. As regras abaixo são o padrão. Os valores exatos (cores, fonte, nomes de componentes) vêm de uma página real feita nesse nível e aparecem marcados como **exemplo**: troque pelos da marca de cada projeto.
>
> - Exemplo pronto: `../exemplos/talk-unleashed/` (código em `modelo-v6/` e `modelo-v3/`, sistema visual em `DESIGN.md`, prints em `prints/`)

## Antes de começar

1. Peça **a referência visual que o cliente ama**: uma apresentação, um site, um print. Isso vale mais do que qualquer direção inventada. Exemplo: na página da Talk Unleashed, as duas primeiras versões foram rejeitadas, e a terceira, espelhando a apresentação de negócio da empresa, foi aprovada.
2. Junte a **copy final**, que entra literal, a **identidade** (logo exportado) e **prints ou demo** do produto em alta resolução.
3. **Celular primeiro.** A pessoa revisa no celular (no Chrome: `⌘⌥I`, depois `⌘⇧M`, iPhone 12 Pro) e só depois no computador.

## O que faz a página ficar foda

| Elemento | Como fazer |
|---|---|
| **Fundo** | Escuro com brilho de cor (no exemplo: preto `#0b0c12` → ameixa `#3a1636`). O brilho **muda de posição a cada dobra** (centro, topo, direita, esquerda, base). Nada de fundo chapado. |
| **Fonte** | Uma família só, com personalidade. Títulos em 800, apertados (-0.035em), e corpo em 400. No exemplo: Hanken Grotesk. |
| **Título** | **Uma palavra-chave em degradê** por título. Só uma. |
| **Ícones** | Coloridos, de traço, dentro de **círculos escuros com brilho que respira**. Cada assunto tem sua cor, e as marcas usam a cor oficial (WhatsApp verde). O ícone ocupa ~60% do círculo e **nunca fica espremido**. |
| **Animação** | Diagramas vivos em SVG: anéis tracejados girando, **pontos de luz correndo pelas linhas**, nós pulsando. O formato que mais agrada é **algo no centro e coisas em volta** (hub ou órbita). |
| **Cards** | Borda acesa na cor do assunto, com brilho. Cards de lista **acendem ao passar o mouse**; no celular, quando passam pelo meio da tela. |
| **Transição entre dobras** | Um filete aceso com um ponto de luz no meio. Sem isso, a página parece ter "vãos". |
| **Botão** | Pílula em degradê quente, com brilho e texto de bom contraste. |
| **Prints do produto** | Em **moldura acesa**, com **recorte próprio para o celular** e alta qualidade (webp q90+). Print grande reduzido fica ilegível no celular. |
| **Prova** | Foto real do dono (fundo escuro combina) e prova numérica real em moldura. |
| **Logo** | Pouco: topo (ou nem isso), apresentação do produto, centro de um diagrama e rodapé. **Nunca como ícone repetido.** |
| **Mockup que falta** | Vira uma arte animada no mesmo idioma. Nunca um quadrado vazio. |

### Diagramas prontos no exemplo (`../exemplos/talk-unleashed/modelo-v3/components/landing/diagrams.tsx`)

São do exemplo e servem de ponto de partida; troque rótulos, cores e marca.

- **HeroOrbit:** anéis girando atrás do vídeo, com os canais em órbita.
- **Hub:** um centro e satélites ligados por luz (a luz sai, "um vira vários", ou chega, "todos falam com a mesma pessoa").
- **Trio:** três elementos em volta do logo. Boa referência de "símbolo + interação".
- **HowCycle / HowFlow:** o passo a passo. No celular vira um ciclo em volta do logo, **nunca uma linha vertical**.
- **CreatorAnim, WatcherAnim (radar), OracleAnim (cérebro que cruza tudo):** uma animação por "agente", **só no computador**, centrada ao lado do texto.
- **FractalArt / NewsArt:** artes animadas no lugar de mockups.
- **Crossroads:** "dois caminhos" no fechamento.

Todas pausam quando o aparelho pede "reduzir movimento" (`motion-guard.tsx`).

## Nível 2 · feedback do designer

No exemplo, este nível está em `../exemplos/talk-unleashed/modelo-v6/` (o `modelo-v3/` fica para comparação).

- **Fundo quase sempre preto** (no exemplo, `#050508` / `#0f1017` alternando). **Cor forte só em 3 seções** (no exemplo: coral, violeta, degradê da marca) com **onda** na entrada. Nunca o mesmo fundo duas dobras seguidas.
- **Liquid glass** nos cards (`.glass` em `globals.css`), sempre com **aurora** (manchas de cor desfocadas) atrás, senão o vidro não aparece.
- **Hierarquia**: título → apoio curto → bloco. No celular, títulos e apoios **centralizados**.
- **Topo de vidro fixo** com barra de progresso; **botão fixo no celular**; **faixa que corre** depois do hero.
- **Interatividade que vende** (no exemplo, `interactive.tsx`): simulador do produto funcionando, dor como **checklist com contador**, **calculadora** de perda, **abas** por recurso, alternância "é para você / não é", **conversa no celular** se digitando, anel da garantia.
- **Mouse** (só computador): brilho que segue o cursor e leve inclinação 3D; reflexo passando no botão.
- **SEO + GEO sempre**: metadados, canônico, Open Graph 1200×630, JSON-LD (Organization, Person, SoftwareApplication+Offer, FAQPage, WebPage), `robots.txt` liberando Google e IAs (GPTBot, ClaudeBot, PerplexityBot…), `sitemap.xml`, `llms.txt`; variações de teste com `noindex`.
- Pegadinhas: `text-wrap-style: pretty` (não `text-wrap`, que anula o `nowrap`); seções com onda usam `overflow-x: clip`.

## Banco de animações

`animacoes/` traz 35 efeitos prontos (biblioteca do designer do time), com o catálogo de onde usar cada um. Escolha **uma assinatura por dobra**. No celular, prefira rolagem, texto e dados. Use no máximo 1 ou 2 canvas pesados por página.

## Celular x computador (mesmo link)

- É uma página só. O site percebe o tamanho da tela e mostra ou esconde as partes.
- Animação grande ao lado de texto fica **só no computador**. No celular, basta o ícone ao lado do título.
- Topo enxuto: sem barra de logo e texto, começando direto no conteúdo, para o botão ficar mais perto.
- Sub-headline centralizada quando a headline é centralizada.
- Rótulos de diagrama grandes no celular.
- Valor em dinheiro nunca quebra no meio da linha.
- Confira em 320, 360 e 390 px, sem rolagem lateral.

## Processo

1. Copy literal. Se falta algo, use um marcador visível `[...]`.
2. Leia a marca e o demo do produto, e tire prints reais em 2× ou 3×.
3. Mostre um primeiro esboço da direção, **partindo da referência do cliente**.
4. Monte tudo, confira no navegador (celular e computador), rode o detector e o revisor do design-unleashed. **A referência do cliente vence o detector**: degradê e brilho pedidos são linguagem, não defeito.
5. Rodadas de apontamentos do cliente, celular primeiro, aplicando tudo de uma vez.
6. Para demonstrar, publique no Cloudflare Pages (`PUBLICAR.md`).

## Evitar (aprendido na marra)

- Página "chapada": fundo liso, muitos iconezinhos iguais e nada se mexendo.
- Neon rosa genérico e "cara de site feito por IA" **sem** uma referência que peça isso.
- Logo repetido como ícone.
- Ícone apertado dentro do círculo.
- Cards todos iguais em grade como estrutura da página.
- Linha vertical de passos com texto ao lado no celular.
- Print inteiro reduzido no celular, ou print solto ao lado do texto no computador (deixa um buraco).
- Duas dobras seguidas no mesmo formato (título grande colorido + texto). Diferencie com um card ou um símbolo.
- Mockup vazio ou valor inventado.

### CSS e captura (pegadinhas que falham em silêncio)

- **`hidden` perde para o CSS do componente.** Bloco com `display: grid` ignora o atributo. Ponha `[hidden] { display: none !important; }` no `globals.css` e lembre que escondido continua no HTML (ver `SEO-GEO.md`).
- **Animação de entrada com opacidade zero deixa a página em branco se o script falhar.** O estado inicial invisível só vale debaixo de uma classe posta por script, com rede de segurança que revela tudo em cerca de 2,5 s. Título animado tem estado de repouso visível.
- **Cor de marca clara reprova como texto pequeno** (dourado, coral, amarelo sobre fundo claro). Crie um token mais escuro só para texto pequeno e deixe a cor original para fio, ícone e título grande. Meça o contraste por script.
- **Degradê de botão não se anima por `background-position`** (fica torto no repouso). Use `filter: brightness()`, como o `Cta` do modelo.
- **Classe usada e não definida falha calada** (inclusive token do Tailwind com nome que não existe). Depois de editar, confira no navegador que o layout computado bate com o esperado.
- **Ícone mais texto em grade ou flex colapsa o texto.** Use `grid-template-columns: 19px minmax(0, 1fr)` ou `flex: 0 0 19px` no ícone e `min-width: 0` no texto. Item de grade leva `min-width: 0`.
- **Rolagem lateral vem de onde menos se espera:** texto de leitor de tela em tabela rolável sem ancestral posicionado, `100vw` (conta a barra de rolagem), `overflow-x: hidden` que mata o `sticky`. Use `overflow-x: clip`, `position: relative` no contêiner rolável e meça `scrollWidth` contra `clientWidth`.
- **Menu de tela cheia dentro de cabeçalho com `backdrop-filter` fica preso ao cabeçalho** (o desfoque cria novo bloco de contenção). O menu fica fora do `<header>`.
- **Diagrama SVG com texto encolhe no celular** (960 px numa tela de 390 vira texto de 5 px). Duas versões: SVG no computador, HTML real no celular. É a mesma regra dos diagramas do padrão.
- **Print de celular no Chrome headless do Mac sai cortado abaixo de uns 500 px** e parece estouro. Use emulação de aparelho (Chrome DevTools MCP ou `ferramentas/captura_pagina.js`) e confirme estouro por script, nunca pelo print.
- **`min-height: 100vh` e animação de entrada estragam o print de página inteira** (hero gigante, seções em branco). Para captura, desligue a animação e role a página antes do print.
- **Painel de navegador oculto não desenha** (print em branco, transição parada no valor inicial). Para medir algo animado, desligue a transição antes; para visual, confie no headless limpo.
