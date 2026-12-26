# Régua v2 · o nível mínimo de toda página (validado em 30/10/2027)

Nasceu da página v2 do BLACK UNLEASHED, montada a partir do código da página irmã de referência (`exemplos/talk-unleashed/`). O dono da página achou "outro nível" comparada à anterior. **Toda página nova sai deste nível para cima**, inclusive upsell, downsell e obrigado.

## Princípios
1. **Parta do código da melhor referência, não do zero em branco.** Se a referência é sua (ou o cliente tem direito), pegue o HTML, o CSS, o JS, as fontes e os SVGs e troque cor, logo e copy. Copy, depoimento, número e nome de produto de terceiros nunca entram.
2. **Uma linguagem só, de ponta a ponta.** Mesmas fontes, mesmo grid, mesmos cards, mesmo traço de ícone, mesma família de animação, mesmo ritmo de espaço. Se uma dobra parece de outra página, ela está errada.
3. **Cada dobra nasce do conceito que ela traduz, na cor dela.** Nada de caixa escura colada em dobra clara (nem o contrário). Exceção: mockup de tela de verdade, no estilo da página.
4. **Ritmo de fundo:** escuro com grade → dobra clara de cantos redondos dentro de uma moldura escura → escuro. A troca é suave e a página não cansa.
5. **Coluna central no computador**, como o celular, só que maior. Não invente lado a lado só porque a tela é larga.
6. **Botão nas dobras, nunca fixo:** logo abaixo do vídeo (com 2 a 3 selos), depois das dobras claras, na oferta e no fechamento.
7. **Barra do topo não fixa** e sem botão: no máximo uma frase de prova, centralizada, que fica na 1ª dobra.
8. **Mockups vivos do produto** (em etapas, só na tela, estado final sem JS), no lugar de print parado.

## Componentes que fazem a diferença
- **Topo:** selo "assista com o som" · h1 com uma palavra no degradê · subhead grande com negrito e sublinhado em degradê no fim · linha menor de objeção · moldura com estrelinhas nos cantos · vídeo com **ondas de caracteres** (`.:-=+*#%`) dos dois lados, em canvas leve.
- **Grade de fundo** em CSS puro (SVG em `mask`, célula por container query, 5/7/9 colunas, clareira central). **No celular, a clareira fica mais larga que o conteúdo** (célula calculada com meio gutter): nada encosta nem é cortado.
- **Dobra clara emoldurada** (`.moldura-secao`: borda de 4% no celular, 1% no computador).
- **Cards de borda dupla**, tags com brilho, números 01/02/03 em contorno no degradê.
- **Listas "é / não é para você"** com o ícone no degradê da marca e brilho (check e X), nunca cinza.
- **Transição clara entre dobras:** fundo diferente (ex.: areia), linha no degradê ou painel separado. Vão branco sem marca é defeito.
- **Autor:** foto do dono recortada, degradê da marca atrás, texto ao lado, card de chamada para o Instagram. Print de faturamento fica na VSL.
- **Listas de bônus completas** (todos os itens com nome e o que faz), não "4 + outras".

## Desempenho (não negociável)
- Nada antes do player de vídeo e do pixel. Fontes e o resto da página esperam o player e a config do pixel (teto de 4 s).
- CSS da 1ª tela separado; o resto em pedaço à parte; o motor de efeitos no `load` + 0,6 s.
- Sem GSAP, Lenis ou scripts de CDN: refaça em CSS e um script pequeno.
- Meta: Lighthouse celular ≥ 90 (a v2 deu 100), CLS < 0,02, PageView e vídeo no mesmo tempo da versão anterior.
- Todo efeito sai com `prefers-reduced-motion`.
- **Prévia sem autoplay:** em `localhost`, o vídeo não começa sozinho e toca com som no 1º clique (`?medir=1` para medir).

## Anti-padrões (reprova)
- Blocos de outra página colados (caixa escura em dobra clara, organograma de blocos empilhados com texto espremido).
- Texto à esquerda e mockup à direita no computador quando o celular é coluna.
- Botão fixo acompanhando a rolagem; barra do topo fixa.
- Texto ou card encostado ou cortado pela grade no celular.
- Animação que não complementa (ex.: conversa decorativa repetindo o que o texto já diz).
- Ícones de lista cinza numa página colorida.

## Checklist antes do portão
- [ ] Rolei a página inteira em 390 e 1440 px e nada parece de outra página.
- [ ] Toda dobra está na cor dela; as trocas de dobra têm marca.
- [ ] Computador em coluna central; nenhum lado a lado inventado.
- [ ] Botões nas dobras certas; nenhum botão ou barra fixos.
- [ ] Em 320, 375 e 390 px nada é cortado nem encosta na grade (e `scrollWidth` = `clientWidth`).
- [ ] Mockups vivos rodando e parando fora da tela; reduzir movimento ok.
- [ ] Lighthouse celular ≥ 90; player e pixel no mesmo tempo da versão anterior.
- [ ] Prévia não toca vídeo sozinha.
- [ ] Copy palavra por palavra a aprovada.

**Código-exemplo:** a página de referência em `exemplos/talk-unleashed/`.
