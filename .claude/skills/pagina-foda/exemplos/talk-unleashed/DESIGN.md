---
name: Talk Unleashed IA
description: Você fala. O agente nasce. Página de vendas no idioma da apresentação de negócio da marca, preto que vira ameixa, nós de luz e diagramas vivos.
colors:
  bg: "#0b0c12"
  plum: "#3a1636"
  panel: "#14121f"
  panel-2: "#1c1420"
  line: "#2a2133"
  line-2: "#4a2a44"
  ink: "#f4f5fa"
  ink-2: "#d6d3e2"
  dim: "#a9a4bb"
  faint: "#8f88a3"
  orange: "#ffab49"
  coral: "#ff5a3c"
  pink: "#ff1a8c"
  rose: "#ff7ad2"
  blush: "#ffb3d9"
  violet: "#8e3bd8"
  lilac: "#c98bff"
  blue: "#6e87ff"
  indigo: "#4a5be0"
  mint: "#3ddc97"
  cta-ink: "#14050d"
typography:
  display:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "2.25rem"
    fontWeight: 800
    lineHeight: 1.04
    letterSpacing: "-0.035em"
  headline:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "2.1rem"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-0.035em"
  statement:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "2.8rem"
    fontWeight: 800
    lineHeight: 1
    letterSpacing: "-0.035em"
  title:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "1.5rem"
    fontWeight: 800
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  body:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 400
    lineHeight: 1.625
  label:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 800
    lineHeight: 1.3
    letterSpacing: "0.16em"
  numeral:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "3rem"
    fontWeight: 800
    lineHeight: 1
    fontFeature: "tnum"
  button:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 800
    lineHeight: 1.25
    letterSpacing: "0.04em"
rounded:
  full: "9999px"
  lit: "28px"
  card: "24px"
  card-sm: "22px"
  inner: "20px"
  chip: "16px"
spacing:
  gutter-mobile: "16px"
  gutter-tablet: "24px"
  gutter-desktop: "40px"
  section-mobile: "64px"
  section-tablet: "96px"
  section-desktop: "112px"
  section-close: "128px"
  container: "1200px"
components:
  button-primary:
    textColor: "{colors.cta-ink}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: "16px 24px"
    height: "60px"
  button-secondary:
    backgroundColor: "{colors.panel-2}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.lit}"
    padding: "16px 24px"
    height: "60px"
  lit-card:
    backgroundColor: "{colors.panel-2}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lit}"
    padding: "28px"
  quiet-card:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.ink-2}"
    rounded: "{rounded.card}"
    padding: "24px"
  node:
    backgroundColor: "{colors.panel}"
    rounded: "{rounded.full}"
    size: "64px"
  node-ring:
    backgroundColor: "{colors.panel-2}"
    rounded: "{rounded.full}"
    size: "104px"
  pill:
    backgroundColor: "{colors.panel-2}"
    textColor: "{colors.blush}"
    typography: "{typography.label}"
    rounded: "{rounded.full}"
    padding: "8px 16px"
  chip:
    backgroundColor: "{colors.panel-2}"
    textColor: "{colors.ink-2}"
    rounded: "{rounded.full}"
    padding: "8px 16px 8px 10px"
  faq-item:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card-sm}"
    padding: "0 20px"
  faq-item-open:
    backgroundColor: "{colors.panel-2}"
---

# Design System: Talk Unleashed IA

## Overview

**Creative North Star: "O Ecossistema Aceso"**

A página é a apresentação de negócio da marca transposta para a web, a pedido explícito do dono. O chão é um preto azulado (bg) que esquenta para ameixa (plum) em brilhos radiais que mudam de lugar a cada dobra, como os slides do deck. Sobre ele vivem os objetos do deck: nós redondos escuros com um ícone de traço colorido dentro e um halo da mesma cor que respira atrás; cartões com borda acesa que irradiam a sua cor; anéis tracejados em órbita e pontos de luz correndo por linhas tracejadas entre os nós. Em cada título, a palavra-chave ganha o degradê quente do deck (laranja, coral, pink, violeta, índigo).

Essas escolhas são fixadas pela marca: o brilho, o degradê na palavra-chave e o halo colorido são o idioma da apresentação, não excessos a podar. O que as mantém legíveis é a disciplina: um degradê por título, uma cor por nó, texto sempre em tinta clara sobre superfícies escuras.

O celular é o viewport principal. Tudo nasce em coluna única centrada e os diagramas têm versões próprias para o celular (o fluxo "Você fala, o agente nasce" vira vertical, os prints usam recortes legíveis). Densidade de página de oferta longa: dobras altas, títulos enormes em Hanken Grotesk 800, corpo de 18px. O logo da Talk Unleashed é reservado: aparece só no cabeçalho, na dobra de apresentação, no centro do diagrama dos três agentes e no rodapé.

**Key Characteristics:**
- Preto bg que vira ameixa em brilhos radiais, um por dobra, em posições que alternam (centro, topo, direita, esquerda, base).
- Uma família só, Hanken Grotesk, quase tudo em 800; peso e tamanho fazem a hierarquia.
- A palavra-chave de cada título no degradê do deck.
- Nós com ícone de traço (grade 48, traço 2.8) e halo que respira.
- Cartões com borda acesa de 2px e brilho da mesma cor.
- Diagramas SVG vivos: órbitas, linhas tracejadas que andam, pontos de luz; todos param com reduzir movimento.
- Mobile primeiro, com diagramas redesenhados para o celular.

## Colors

Um preto frio com ameixa, tinta levemente lavanda, e uma família de acentos quentes e frios saturados que só aparecem como traço, halo, borda acesa e palavra-chave.

### Primary
- **Pink do Deck** (pink): a cor-mãe do sistema. Borda acesa padrão, halo padrão dos nós, centro dos diagramas, linha do caminho escolhido no fechamento, fim do botão de compra, seleção de texto, estado aberto do FAQ.

### Secondary
- **Laranja Solar** (orange): início do degradê, anel de foco, aviso "assista com o som ligado", nó do áudio (mic) e do Agente Criador, numerais de etapa.
- **Coral** (coral): parada do degradê e o X das listas de dor e de "não é para você".
- **Rosa Claro** (rose): cor padrão dos ícones de canal (Instagram, chat) e anel que pulsa em volta dos centros.
- **Rosa Pó** (blush): texto das etiquetas (pill) e da linha de marca no cabeçalho.

### Tertiary
- **Azul Periwinkle** (blue): o Oráculo, ícones de dado e cérebro, anel externo das órbitas.
- **Índigo** (indigo) e **Violeta** (violet): só como paradas finais do degradê.
- **Lilás** (lilac): o satélite "quem não te conhece".
- **Menta** (mint): o check (subheadline, "é para você se"). Estado, não marca.

### Neutral
- **Preto Noturno** (bg): chão de toda a página e cor de fundo do navegador.
- **Ameixa** (plum): só como centro dos brilhos radiais de fundo, desvanecendo para bg em 62 a 64%.
- **Painel** (panel): miolo dos nós e fundo dos cartões quietos (a 80%).
- **Painel Ameixa** (panel-2): fundo dos cartões acesos, dos nós com anel, das etiquetas e chips.
- **Filete** (line): bordas dos cartões quietos e do rodapé.
- **Filete Ameixa** (line-2): contorno dos nós sem anel, linhas tracejadas dos diagramas, bordas de chips, tabelas e placeholders, barra de rolagem.
- **Tinta** (ink): títulos e texto principal.
- **Tinta Lavanda** (ink-2): corpo de leitura e leads.
- **Lavanda Apagada** (dim): metadados, selos, preço âncora riscado.
- **Lavanda Fundo** (faint): separadores, "OU", texto legal, rótulo do caminho recusado.
- **Tinta do Botão** (cta-ink): texto escuro sobre o degradê do botão de compra.

### Named Rules
**The One Key Word Rule.** Cada título tem no máximo uma palavra-chave (ou um trecho curto) no degradê do deck, e ela é sempre o fecho de sentido ("1%.", "conversa.", "Claude."). O resto do título fica em tinta.

**The Color Per Node Rule.** Cada nó, cartão aceso e agente carrega uma cor só, a mesma no ícone, no halo, na borda e no texto de apoio. Criador é laranja, Vigia é pink, Oráculo é azul, sempre.

**The Plum Moves Rule.** O brilho ameixa de fundo muda de posição de uma dobra para a seguinte; duas dobras vizinhas nunca repetem o mesmo ponto de luz.

## Typography

**Display Font:** Hanken Grotesk (com ui-sans-serif, system-ui), pesos 400 a 800
**Body Font:** Hanken Grotesk
**Label/Mono Font:** não há mono; rótulos são a mesma família em 800 maiúsculo espaçado.

**Character:** Uma grotesca limpa e larga, quase sempre no peso 800, que fala alto como os slides de um deck; o contraste vem de tamanho e de tom, não de troca de família.

### Hierarchy
- **Display** (800, 2.25rem no celular, 3.2rem a partir de 640px, 4rem no desktop, entrelinha 1.04, -0.035em): headline do hero. A variante longa (C) usa 1.95 / 2.9 / 3.4rem com entrelinha 1.08.
- **Headline** (800, 2.1rem / 3rem / 3.75rem, entrelinha 1.05, -0.035em): títulos de seção, com balanceamento de linha.
- **Statement** (800, 2.6 a 2.8rem no celular, até 5 a 5.5rem no desktop; "É o Claude." chega a 4 / 6 / 9rem com entrelinha 1): as teses e a revelação.
- **Title** (800, 1.125 a 2.6rem conforme o peso do bloco, -0.02em): títulos de agente, de item, de cartão.
- **Body** (400, 18px no celular, 20px a partir de 640px, entrelinha 1.625, cor ink-2, até 58 a 60ch): leads, corpo e respostas do FAQ.
- **Label** (800, 11 a 14px, 0.14 a 0.18em, maiúsculas): rótulos de coluna de dor, termos de definição, cabeçalhos de tabela, etiquetas, sempre dentro de um cartão ou tabela e na cor do bloco.
- **Numeral** (800, tabular, 2.25 a 3.75rem): números de etapa na cor do nó, o "7" da garantia, o preço.
- **Button** (800, 15px, 16px a partir de 640px, 0.04em, maiúsculas pela copy).

### Named Rules
**The Weight Is The Voice Rule.** Hanken Grotesk 800 é a voz de tudo que fala alto: títulos, rótulos, botões, números e textos dentro dos diagramas. O corpo fica em 400. Não há segunda família.

**The Label Lives Inside Rule.** Rótulos em maiúsculo espaçado nomeiam colunas, cartões e etiquetas por dentro. Títulos de seção abrem a dobra sozinhos, sem rótulo acima.

## Layout

Container de 1200px centrado, margens laterais de 16px no celular, 24px a partir de 640px e 40px a partir de 1024px. Cada dobra tem 64px de respiro vertical no celular, 96px a partir de 640px e 112px no desktop; o fechamento chega a 128px. Cada dobra recorta o próprio brilho (overflow escondido), então o fundo ameixa nunca vaza para a vizinha.

O celular é o desenho primário: coluna única, títulos e diagramas centrados, botão de compra em largura total com alvo de 60px. Os diagramas têm composição própria no celular: o fluxo "Você fala, o agente nasce" vira coluna vertical de nós com rótulos à direita; a órbita do hero cresce para 200% da VSL; os prints trocam para um recorte vertical com borda direita esmaecida; a tabela de comparação vira cartões empilhados; a encruzilhada do fechamento só aparece no desktop. A VSL é vertical (9:14) no celular e 16:9 a partir de 640px.

A partir de 1024px as dobras abrem em duas colunas (diagrama de um lado, lista ou texto do outro, gap de 48 a 64px) e grades de três; os prints dos agentes ficam fixos ao rolar ao lado da lista. Ritmo interno: título seguido de 40 a 64px antes do conteúdo, cartões unidos por 12 a 16px.

## Elevation & Depth

Profundidade por luz, não por sombra. O fundo cria a primeira camada com o brilho ameixa radial; os objetos se destacam pelo halo da própria cor. Cartões acesos irradiam a cor da borda; nós têm um halo radial que respira entre 35% e 90% de opacidade; centros de diagrama ganham um anel que se expande e some. Cartões quietos não têm sombra: só painel a 80% e filete.

### Shadow Vocabulary
- **Brilho aceso** (`box-shadow: 0 0 48px color-mix(in srgb, <cor> 28%, transparent)`): todo cartão aceso, na cor da sua borda.
- **Halo do nó** (`radial-gradient(circle, <cor a 40%> 0%, transparent 62%)`, estendido 45% além do nó): atrás de todo nó, animado.
- **Brilho do botão** (`box-shadow: 0 12px 40px -8px rgba(255,26,140,0.6)`, no hover `0 18px 50px -8px rgba(255,26,140,0.75)`): só no botão de compra.

### Named Rules
**The Light Has A Source Rule.** Todo brilho pertence a um objeto e tem a cor dele: borda acesa, nó, botão, centro de diagrama. Não há brilho solto nem sombra preta de assento.

## Shapes

A forma-mãe é o círculo: nós, anéis de órbita, ripple, botão de compra em pílula, etiquetas e chips. Os cartões são retângulos de cantos muito generosos (28px nos acesos, 22 a 24px nos quietos, 20px no interior de molduras e prints). Linhas são sempre tracejadas e em movimento (traço 3, tracejado 8/10 entre nós; 6/12 a 14/18 nos anéis). Placeholders de conteúdo pendente usam borda tracejada de 2px em line-2.

Os ícones vêm de um conjunto próprio desenhado no traço do deck: grade de 48, traço 2.8, pontas e junções arredondadas, sem preenchimento salvo pontos sólidos (olhos do robô, ponto do Instagram, dias do calendário). Dentro de um nó, o ícone ocupa 48% do diâmetro.

## Components

### Buttons
O botão de compra é a peça mais quente da página.
- **Shape:** pílula (9999px), altura mínima de 60px.
- **Primary:** degradê horizontal laranja, coral, pink; texto cta-ink em 800, 15 a 16px, 0.04em; largura total no celular, automática a partir de 640px.
- **Hover / Focus:** sobe 2px, o brilho pink cresce e o brilho geral sobe 10% (200ms ease-out); ao pressionar volta ao lugar. Foco global: contorno laranja de 2px com 3px de afastamento.
- **Secondary:** um cartão aceso em forma de botão (panel-2, borda 2px na cor, raio 28px, texto ink); no hover sobe 2px e clareia.

### Chips
- **Style:** pílula panel-2 com borda line-2, texto ink-2 em 15px 600, com um ícone do conjunto próprio à esquerda na cor da capacidade.
- **State:** estáticos.

### Pill (etiqueta)
Pílula panel-2 com borda line-2, texto em 800 maiúsculo de 12 a 13px a 0.18em, na cor blush ou na cor do bloco. Vive dentro de cartões de oferta e bônus para nomear o objeto ("Licença de 1 ano", "BÔNUS 1").

### Cards / Containers
- **Corner Style:** 28px nos acesos, 22 a 24px nos quietos.
- **Background:** panel-2 nos acesos; panel a 80% nos quietos.
- **Shadow Strategy:** acesos irradiam a cor da borda; quietos não têm sombra (ver Elevation & Depth).
- **Border:** 2px na cor do bloco nos acesos; 1px line nos quietos; 2px line-2 no caminho recusado do fechamento.
- **Internal Padding:** 24 a 28px no celular, 36 a 40px a partir de 640px.

### Navigation
Não há menu. O cabeçalho tem o logo horizontal oficial (32px de altura no celular, 40px a partir de 640px) à esquerda e a linha de marca em 800 maiúsculo, blush, à direita. Um link "Pular para o conteúdo" aparece só no foco.

### Node (assinatura)
Círculo panel com contorno line-2 de 2px e ícone do conjunto próprio na cor do nó; a versão com anel usa panel-2 e contorno de 3px na cor (ou no degradê, dentro dos SVG). Atrás, o halo da mesma cor respira em 3s, com atraso escalonado entre nós vizinhos; os nós de destaque ganham um ripple que se expande a 1.6x e some em 2.4s. Tamanhos de 44 a 104px.

### Lit Card (assinatura)
Cartão com borda acesa de 2px e brilho da mesma cor, como os cabeçalhos do deck. Moldura da VSL, dos prints, das colunas de dor, do preço, dos bônus, dos requisitos e do caminho escolhido. A cor vem de uma variável por instância; padrão pink.

### Live Diagrams (assinatura em movimento)
SVG com animação nativa, no idioma do deck: anéis tracejados que giram em direções alternadas (30, 50 e 70s), pontos de luz que correm pelas órbitas e pelas linhas tracejadas (2.4 a 2.6s, entrando e saindo em fade), linhas cujo tracejado anda (1.4s) e nós que respiram. Cinco desenhos: a órbita dos canais em volta da VSL, o hub (a luz sai do áudio para os agentes, ou chega dos momentos à mesma pessoa), o fluxo de quatro etapas (horizontal no desktop, vertical no celular), os três agentes em volta do logo e a encruzilhada dos dois caminhos. Com reduzir movimento, as animações CSS param e um guarda pausa todas as animações SVG.

### FAQ (acordeão)
Cada pergunta é um cartão quieto (22px, panel a 80%, filete line); aberto, a borda vai para pink a 60% e o fundo para panel-2. Pergunta em 800 de 18 a 20px; um botão redondo de 32px com "+" gira 45 graus e se enche de pink. O painel abre por altura em 300ms ease-out.

## Do's and Don'ts

### Do:
- **Do** dar a cada dobra um brilho ameixa radial em posição diferente da dobra anterior (centro, topo, direita, esquerda, base).
- **Do** pôr no degradê do deck só a palavra-chave que fecha o sentido do título, uma por título.
- **Do** tirar todo ícone novo do conjunto próprio (grade 48, traço 2.8, arredondado, uma cor) e apresentá-lo dentro de um nó.
- **Do** manter uma cor por nó, cartão aceso e agente: Criador laranja, Vigia pink, Oráculo azul.
- **Do** desenhar o diagrama do celular como composição própria (vertical, rótulos ao lado) em vez de encolher o do desktop.
- **Do** parar todo movimento com reduzir movimento, tanto CSS quanto SVG, deixando os objetos visíveis no lugar.
- **Do** usar o logo oficial exportado, e só no cabeçalho, na apresentação, no centro do diagrama dos três agentes e no rodapé.

### Don't:
- **Don't** colocar mais de uma palavra-chave em degradê no mesmo título, nem degradê em corpo de texto.
- **Don't** usar sombra preta de assento; a profundidade vem do halo da cor do objeto.
- **Don't** misturar ícones de bibliotecas genéricas com o conjunto próprio.
- **Don't** pôr rótulo em maiúsculo acima dos títulos de seção; o título abre a dobra sozinho.
- **Don't** usar o logo como ícone ou decoração fora dos quatro lugares reservados.
- **Don't** desenhar linhas sólidas entre nós; ligações são tracejadas e têm luz correndo.
