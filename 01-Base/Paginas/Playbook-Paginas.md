---
tipo: playbook
area: paginas
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Playbook · páginas de venda

> A barra mínima de qualidade para qualquer página do cofre. A skill `pagina-foda` lê isto antes de montar. As regras abaixo não têm marca: cores, fontes e logo vêm do `CLAUDE.md` do projeto e da referência visual que você escolher. Para ver as regras aplicadas numa página real, abra [[Exemplos/Talk-Unleashed]] (é só um exemplo, não é o padrão).

## Como pedir uma página

1. Tenha a **copy aprovada** em `02-Projetos/<Negocio>/<projeto>/4-Entregas/Paginas/`. Se não tiver, faça a copy antes.
2. Coloque em `02-Projetos/<Negocio>/<projeto>/Materiais/` o **logo**, as **fotos** e os **prints do produto** (ou o link de uma tela de demonstração).
3. Escolha **uma referência visual que você ama** (um site, uma apresentação, uma marca) e passe junto. Ela vale mais que qualquer direção sorteada.
4. Peça com suas palavras: *"monta a página no padrão do Playbook de páginas"*.
5. **Celular primeiro:** os ajustes começam pelo celular e só depois vão para o computador.
6. Publicar no ar só com o seu ok.

## O que faz uma página ficar boa

| Elemento | Como fazer |
|---|---|
| **Fundo** | Escuro e quase preto na maior parte, alternando dois tons próximos. Um brilho suave da cor da marca que **muda de posição a cada dobra**, para a página não ficar chapada. Nunca o mesmo fundo em duas dobras seguidas. |
| **Cor forte** | Só em 2 ou 3 seções inteiras (ex.: oferta, garantia, fechamento), com uma onda ou curva na entrada. |
| **Fonte** | Uma família só. Títulos bem grossos (800) e apertados (-0.035em), corpo em 400. |
| **Título** | **Uma palavra-chave em destaque** (degradê ou cor da marca) por título. Só uma. |
| **Hierarquia** | Título → apoio curto → bloco. No celular, títulos e apoios centralizados. |
| **Ícones** | De traço, coloridos por assunto, dentro de círculos escuros com brilho atrás. O ícone ocupa ~60% do círculo: nunca espremido. |
| **Diagramas vivos** | Em SVG animado: anéis girando, pontos de luz correndo pelas linhas, nós pulsando. O formato que mais funciona é **algo no centro e coisas em volta** (hub/órbita). |
| **Cards** | Borda acesa na cor do assunto. Cards de lista acendem ao passar o mouse (no celular, quando passam pelo meio da tela). |
| **Vidro** | Vidro de verdade (desfoque) só na camada funcional: barra do topo, botão fixo e abas. Sempre com manchas de cor atrás, senão não aparece. Ver [[Lentes-Apple]]. |
| **Transição entre dobras** | Um filete aceso com um ponto de luz no meio, para não parecer que há "vãos". |
| **Botão** | Pílula na cor da marca, com brilho e letra de alto contraste. Um botão de destaque por tela. |
| **Prints do produto** | Em moldura acesa, com **recorte próprio para o celular** e qualidade alta (webp q90+). Print grande reduzido fica ilegível. |
| **Prova** | Foto real do dono e prints reais de resultado. Nada inventado. |
| **Logo** | No topo (ou nem isso), na apresentação do produto, no centro de um diagrama e no rodapé. Nunca como ícone repetido. |

### Partes que vendem

- **Topo de vidro fixo** com barra de progresso; **botão fixo no celular**; **faixa que corre** depois do primeiro bloco.
- **Interatividade:** simulador do produto, dor como checklist com contador, calculadora de perda, abas, "é para você / não é", conversa no celular se digitando, anel da garantia.
- **Mouse** (só no computador): brilho que segue o cursor e leve inclinação 3D nos cards.

### Banco de animações

[[Biblioteca-Animacoes]]: 35 efeitos prontos em JavaScript puro, cada um com o que faz e onde usar numa página de venda. Arquivos em `Animacoes/`. Regra: **uma assinatura por dobra**. No celular, prefira efeitos de rolagem, texto e dados, e use no máximo 1 ou 2 efeitos pesados de desenho na tela.

## Celular x computador (mesmo link)

- É uma página só. Ela percebe o tamanho da tela e mostra ou esconde partes.
- Animação grande ao lado de texto: **só no computador**. No celular, o ícone ao lado do título basta.
- Começar direto no conteúdo (ex.: "Assista com o som ligado") ganha espaço no celular.
- Passo a passo no celular: ciclo em volta de um centro, nunca linha vertical com texto ao lado.
- Rótulos de diagrama grandes no celular.
- Valor em dinheiro nunca quebra no meio ("R$" de um lado e o número do outro).
- Conferir em 320, 360 e 390 px de largura, sem rolagem para o lado.

## Busca e IAs (sempre)

Título e descrição, endereço canônico, imagem de compartilhamento 1200×630, dados estruturados (organização, pessoa, produto com oferta, perguntas frequentes), `robots.txt` liberando Google e IAs, `sitemap.xml` e `llms.txt`. Versões de teste ficam fora da busca (`noindex`).

## Processo

1. **Copy literal:** a copy aprovada entra palavra por palavra. Faltou algo? Marcador visível `[...]`.
2. Ler a marca (logo, cores) e navegar no produto para tirar prints reais em alta.
3. **Primeiro esboço:** mostrar a direção numa tela antes de montar tudo. Partir da referência que você ama, não de uma direção inventada.
4. Montar, conferir no navegador no celular e no computador.
5. Revisão independente com as [[Lentes-Apple|5 lentes]]. A sua referência vence o detector: degradê e brilho pedidos são linguagem, não defeito.
6. Rodadas de ajuste, celular primeiro, aplicando tudo de uma vez.

## Evitar

- Página chapada: fundo liso, muitos ícones pequenos iguais, nada se mexendo.
- Repetir o logo como ícone em tudo.
- Ícone apertado dentro do círculo.
- Cards todos iguais em grade como estrutura da página.
- Print de produto inteiro reduzido no celular, ou print solto ao lado do texto no computador.
- Duas dobras seguidas com o mesmo formato (título grande + texto). Diferencie com um card ou um símbolo.
- Mockup vazio. Sem imagem, faça uma arte animada.
- Valor inventado, preço riscado inventado, contador regressivo sem prazo real.
- Visual "neon de IA" sem relação com a marca.

## Regras técnicas

- Use `text-wrap-style: pretty` (e não `text-wrap`, que anula o `nowrap`).
- Seções com onda usam `overflow-x: clip`.
- Todo efeito respeita "reduzir movimento".

## Regras validadas

> As regras que nascem dos seus resultados ficam no seu playbook: `03-Validados/Meu-Playbook-Paginas.md`. O `/guardar-resultado` cria esse arquivo na primeira linha e acrescenta as seguintes, sempre com o seu ok. Quem lê este playbook lê também o seu; onde os dois discordam, vale o seu. Este arquivo é do produto: uma atualização pode trocá-lo, o seu nunca. Formato da linha: `_Sistema/Modelos/Linha-Playbook.md`.

