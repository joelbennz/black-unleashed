# Descoberta do zero (missão 0)

Para quem chega só com "vendo isto, para este público" e não sabe quais players, perfis, VSLs ou páginas olhar. Você descobre sozinho, com os motores que tem, e entrega a mesma coisa que entregaria se o dono tivesse trazido os links.

## Entrada

O mínimo:
- **o que vende**: produto ou serviço, em uma frase;
- **para quem**: o público.

Ajuda, mas é opcional: preço ou faixa de ticket, país (padrão Brasil), formato (curso, mentoria, serviço, app, físico), 1 a 3 players que a pessoa já conhece.

Falta o mínimo e é um ticket: escreva a sua melhor leitura no topo do arquivo e siga. Num chat com a pessoa presente, faça no máximo 3 perguntas e só depois comece.

## Passo 1 · Traduzir o produto em buscas (sem gastar nada)

Escreva em `Bruto/00-mapa-de-busca.md` (o `Bruto/` do estudo do nicho):

1. **O problema**, do jeito que o público diria, não do jeito do vendedor. Exemplo: "não consigo editar meus vídeos rápido", e não "solução de edição com IA".
2. **O resultado que ele quer**, nas palavras dele.
3. **Categorias de solução**: o produto dele e as alternativas (curso, serviço, app, ferramenta, profissional).
4. **10 a 20 termos de busca** em quatro grupos:
   - problema ("como editar vídeo rápido");
   - solução ("curso de edição de vídeo");
   - público ("editor de vídeo iniciante");
   - mecanismo ("edição com IA", "CapCut").
5. **Termos de anúncio**: as palavras que um anúncio desse nicho usaria na copy ("aprenda", "método", "do zero", "sem experiência"), combinadas com o nicho.

## Passo 2 · Achar quem já vende (os motores)

Rode as frentes, um arquivo para cada uma em `Bruto/`:

| Frente | Como | O que tira |
|---|---|---|
| **Biblioteca Meta** | `ads_library_search` com cada termo de solução e de anúncio, `countries: ["BR"]`, `ad_active_status: "ACTIVE"`, `limit: 50` | Páginas que anunciam, quantos anúncios ativos cada uma tem, data de início, link de destino |
| **Google e YouTube** | `google-ads-transparency` nos domínios que aparecerem | Quem também compra Google ou YouTube |
| **Checkouts e marketplaces** | Buscas `site:pay.kiwify.com.br`, `site:pay.hotmart.com`, `site:go.hotmart.com` etc. com os termos | Produtos ativos e preço |
| **Páginas com anúncio** | Busca do aviso "não faz parte do Facebook" com os termos | Landing pages ativas |
| **Criadores** | Busca de perfis do Instagram e canais do YouTube do nicho | Quem tem a atenção do público |
| **Volume pelo avesso** | Reclame Aqui com o nome dos produtos achados | Quem vende muito |

A frente que mais rende costuma ser a biblioteca Meta: a página com mais anúncios ativos e mais antigos é, quase sempre, quem está escalado. Se o Meta não estiver disponível, anote e compense com as outras frentes.

## Passo 3 · Ranquear e escolher

1. Junte tudo, deduplique e tire os afiliados (eles apontam para o produtor, que é quem entra na lista).
2. Pontue cada player com `sinais-de-escala.md`.
3. Escolha:
   - **3 a 5 escalados** (maior pontuação): para estudar a fundo;
   - **2 a 3 emergentes** (anúncios novos, muitas variações): para ver para onde o nicho está indo;
   - **1 a 2 indiretos fortes**: quem resolve de outro jeito e rouba a atenção.
4. Grave `Bruto/Concorrentes.md` com o ranking e o porquê de cada escolha.

## Passo 4 · Ir fundo nos escolhidos

Para cada escolhido, rode a missão 3 (player) na medida:

1. Os 5 a 10 anúncios ativos mais antigos, classificados por ângulo, formato e gancho.
2. A página de destino e o funil visível (missão 4).
3. A VSL ou o vídeo principal transcrito com a `video-to-text`, quando tocar sem login.
4. Os 3 conteúdos orgânicos com mais tração, se houver.

Se o nicho tiver muitos escalados, faça o fundo só nos 3 primeiros e deixe os outros com a ficha curta.

## Passo 5 · Ouvir o público

Rode a missão 6 com as fontes que o nicho tem:
- comentários dos anúncios e vídeos dos escolhidos;
- Reclame Aqui dos produtos;
- avaliações de marketplace;
- Reddit, se o tema for universal.

## Passo 6 · Entregar

- Cada estudo (nicho, player, público) fecha na pasta dele, na `2-Inteligencia/` do projeto, com o dossiê, o `Bruto/` e a linha no `Indice.md`.
- Sem projeto, ou quando um segundo projeto usar: `04-Mercado/` (veja "Onde grava" no `SKILL.md`).
- O resumo do ticket diz:
  - os 3 players que mais importam e por quê;
  - os 3 ângulos que dominam o nicho;
  - 1 a 3 lacunas, ou seja, o que ninguém está falando;
  - o que não deu para ver e por quê.

## Quando parar e avisar

- Mais de 10 vídeos para transcrever, ou qualquer custo: estime no ticket e espere o ok.
- Nicho sem nenhum anunciante achado depois de todas as frentes: diga isso. Pode ser oportunidade ou falta de demanda, e a leitura vai para o dossiê.
