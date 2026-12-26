---
tipo: entrega
ticket: <id do ticket> +
pai:
status: para-aprovacao-do-JP
---

# Cardápio v2 · mapeamento dos itens

**4013 itens do `catalogo.json` → 2729 cards**, cada item com um destino só.

- 2378 itens viram 1 card cada.
- 1404 itens são variações de estilo de ícone 3D: 1.404 arquivos viram **351 cards** com seletor de 4 estilos (argila, colorido, degradê, escuro); o emoji 3D (60) segue como card próprio.
- 231 sons casados **não viram categoria**: cada um está ligado ao efeito dono (campo `ligado_a`).
- Sem destino: **0**.

## Contagem por macro e subcategoria (cards)

| Macro | Subcategoria | Cards | Subgrupos |
|---|---|--:|---|
| Vídeo | Cor e luz | 187 | Cor e tela 2, Espectro 4, LUTs · filme 42, LUTs · log 3, LUTs · look 4, LUTs · pro 34, Lens flare 76, Luz vazada 22 |
| Vídeo | Câmera e movimento | 12 | Cenas de motion 7, Movimentos de câmera 4 (+1 sem subgrupo, tag b-roll) |
| Vídeo | Efeitos de edição | 46 | Câmera e corte 5, Números e prova 8, Telas e IA 3, Texto e cartões na cena 18, Você e o fundo 12 |
| Vídeo | Motion graphics | 31 | Números e prova 6, Oferta e preço 5, Telas e IA 13, Texto animado 7 |
| Vídeo | Filme e textura | 309 | 8 mm 6, Grão 20, Molduras de filme 72, Partículas 4, Poeira e risco 7, Queima de filme (deitado) 32, Queima de filme (vertical) 111, Textura em imagem 13, Trash e glitch 44 |
| Vídeo | Textos e legendas | 25 | Entradas de texto 5, Legendas 20 |
| Vídeo | Transições | 135 | Contagem 3, Cortes 4, Cortina 28, Flash 11, Movimentos de transição 7, Papel de jornal 31, Papel queimando 6, Punch 45 |
| **Vídeo** | **total** | **745** | |
| Som | Efeitos sonoros | 959 | Ambiente e natureza 156, Dia a dia 184, Emoção e épico 83, Impacto 103, Interface 204, Passagem 229 |
| Som | Trilhas por clima | 43 | alegre 6, balanço 4, calma 12, corporativa 2, emoção 4, hip-hop 3, lo-fi 11, tensão 1 |
| **Som** | **total** | **1002** | |
| Página | Animações | 114 | Contadores e dados 13, Fundos animados 47, Listas e layout 5, Ponteiro 6, Rolagem 8, Textos animados 34, Troca de tela 1 |
| Página | Seções | 259 | Benefícios 30, Captura 19, Chamada para ação 29, Comparativo 14, Depoimentos 30, Menu 10, Perguntas 20, Preço e oferta 30, Rodapé 10, Selos e faixas 7, Topo 60 |
| **Página** | **total** | **373** | |
| Elementos | Carrossel | 8 | — 8 |
| Elementos | Fontes | 26 | — 26 |
| Elementos | Objetos 3D | 8 | — 8 |
| Elementos | Ícones 3D | 411 | Emoji 3D 60, — 351 |
| Elementos | Ícones de traço | 156 | Bibliotecas para página 6, — 150 |
| **Elementos** | **total** | **609** | |

**Total de cards: 2729**

## Regras aplicadas e decisões a confirmar

1. **Nomes pelo que a coisa é (ajuste do dono 08/11).** Somem "Efeitos com você", "Studio" e "Peças Unleashed". Os 46 efeitos do Studio = **Efeitos de edição** (46) e as 31 Peças Unleashed = **Motion graphics** (31). Cada item vai para o subgrupo pelo que faz; as prévias podem usar o exemplo do Unleashed, os nomes são genéricos (o aluno põe o conteúdo dele).
   - Efeitos de edição: Você e o fundo (você recortado, clone, tela verde, luz), Texto e cartões na cena (texto atrás de você, palavra na parede, cartões e listas), Câmera e corte, Números e prova, Telas e IA.
   - Motion graphics: Texto animado, Telas e IA, Números e prova, Oferta e preço. Três peças de câmera (Zoom na fala → Texto animado; Recuo para a janela e Trecho refeito por IA → Telas e IA) e a Vinheta de fim (→ Texto animado) não tinham subgrupo próprio: **O dono, confirmar**.
   - O subgrupo "Motion Studio" (Câmera e movimento) virou **Cenas de motion**; o campo `origem` do mapeamento usa os mesmos nomes novos.
2. **B-roll não é categoria.** Vira a **tag `b-roll`** (campo `tags`) no item dentro de Vídeo › Câmera e movimento. A categoria B-roll (1 item) saiu da lista. O banco cresce; **sem o banco (menos de 5 itens com a tag), o filtro/tag fica escondido** na UI.
3. **Banco** (simples / intermediário / completo) é **heurística**, porque não existe manifesto por item das versões Intermediária e Completa: *simples* = Banco-Estudio (Básica) e código/skill nosso; *intermediário* = Premium de LUTs, transições, molduras e sons de até 5 s (descrição de `intermediaria.versao.json`: "sons curtos, LUTs, transições, molduras"); *completo* = Premium de overlays, texturas e sons longos. **O dono confirma a regra** antes de ela virar filtro.
4. **Formato**: *copia-e-cola* = peça, efeito, legenda, página, movimento, fonte, ícone de traço, carrossel, Cenas de motion (o código/ficha já está no cofre do aluno); *pack* = arquivo de mídia para baixar (sons, trilhas, LUTs, overlays, molduras, texturas, ícones 3D, objetos, b-roll).
5. Sons: Dinheiro e Tempo e contagem → Dia a dia; Reação e público → Emoção e épico; Cauda e reverberação e Riser → Passagem. `clima` só existe nas trilhas; `estilo` nas legendas, LUTs, carrossel e ícones 3D.
6. Movimentos: os de vídeo foram para Textos e legendas / Transições / Cor e luz / Câmera e movimento; os de página para Animações. A aba Movimentos e a aba Bancos de mídia deixam de existir.
7. Ícones de página (6 bibliotecas) → Elementos / Ícones de traço. Contadores (10) + movimentos "Dados" (3) → Animações / Contadores e dados.

## Itens sem destino

Nenhum.

## Tabela legível (cards)

Todos os itens, um por linha, estão em `mapeamento.json`. Abaixo, uma linha por card.

| Código | Nome | Macro › Sub › Subgrupo | Clima/Estilo | Banco | Formato |
|---|---|---|---|---|---|
| `video:broll:maos-digitando-notebook` | Mãos digitando no notebook | Vídeo › Câmera e movimento |  | simples | pack |
| `video:movimento:pb-para-cor` | P&B que volta a cor | Vídeo › Cor e luz › Cor e tela |  | simples | copia-e-cola |
| `video:movimento:split` | Tela dividida | Vídeo › Cor e luz › Cor e tela |  | simples | copia-e-cola |
| `video:overlay:espectro-00` | Espectro de cor (arco-íris de lente) (espectro 00) | Vídeo › Cor e luz › Espectro |  | completo | pack |
| `video:overlay:espectro-01` | Espectro de cor (arco-íris de lente) (espectro 01) | Vídeo › Cor e luz › Espectro |  | completo | pack |
| `video:overlay:espectro-03` | Espectro de cor (arco-íris de lente) (espectro 03) | Vídeo › Cor e luz › Espectro |  | completo | pack |
| `video:overlay:espectro-06` | Espectro de cor (arco-íris de lente) (espectro 06) | Vídeo › Cor e luz › Espectro |  | completo | pack |
| `video:lut:avatar-cinematic` | Avatar-cinematic · esfria | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:avatar-estilizado` | Avatar-estilizado · esfria | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:avatar-suave` | Avatar-suave · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:batman-cinematic` | Batman-cinematic · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:batman-estilizado` | Batman-estilizado · esquenta | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:batman-suave` | Batman-suave · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:dune-cinematic` | Dune-cinematic · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:dune-estilizado` | Dune-estilizado · esquenta | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:dune-suave` | Dune-suave · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:hugocabret-cinematic` | Hugocabret-cinematic · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:hugocabret-estilizado` | Hugocabret-estilizado · esquenta | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:hugocabret-suave` | Hugocabret-suave · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:interestelar-cinematic` | Interestelar-cinematic · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:interestelar-estilizado` | Interestelar-estilizado · esfria | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:interestelar-suave` | Interestelar-suave · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:johnwick-cinematic` | Johnwick-cinematic · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:johnwick-estilizado` | Johnwick-estilizado · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:johnwick-suave` | Johnwick-suave · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:joker-cinematic` | Joker-cinematic · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:joker-estilizado` | Joker-estilizado · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:joker-suave` | Joker-suave · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:lalaland-cinematic` | Lalaland-cinematic · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:lalaland-estilizado` | Lalaland-estilizado · mais contraste | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:lalaland-suave` | Lalaland-suave · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:lifeofpi-cinematic` | Lifeofpi-cinematic · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:lifeofpi-estilizado` | Lifeofpi-estilizado · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:lifeofpi-suave` | Lifeofpi-suave · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:madmax-cinematic` | Madmax-cinematic · esquenta | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:madmax-estilizado` | Madmax-estilizado · esquenta | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:madmax-suave` | Madmax-suave · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:nadadenovonofront-cinematic` | Nadadenovonofront-cinematic · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:nadadenovonofront-estilizado` | Nadadenovonofront-estilizado · esfria | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:nadadenovonofront-suave` | Nadadenovonofront-suave · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:oppenheimer-cinematic` | Oppenheimer-cinematic · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:oppenheimer-estilizado` | Oppenheimer-estilizado · esquenta | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:oppenheimer-suave` | Oppenheimer-suave · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:parasita-cinematic` | Parasita-cinematic · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:parasita-estilizado` | Parasita-estilizado · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:parasita-suave` | Parasita-suave · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:peakyblinders-cinematic` | Peakyblinders-cinematic · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:peakyblinders-estilizado` | Peakyblinders-estilizado · esfria | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:peakyblinders-suave` | Peakyblinders-suave · muda pouco | Vídeo › Cor e luz › LUTs · filme | Filme (look de cinema) | intermediário | pack |
| `video:lut:bmp-4k-graded` | Bmp-4k-graded · conversão técnica de log de câmera | Vídeo › Cor e luz › LUTs · log | Conversão de câmera (log) | intermediário | pack |
| `video:lut:gamut-3cineslog-03-to-slog-02-709` | Gamut-3cineslog-03-to-slog-02-709 · conversão técnica de log de câmera | Vídeo › Cor e luz › LUTs · log | Conversão de câmera (log) | intermediário | pack |
| `video:lut:slog-2sgumut-to-slog-02-709` | Slog-2sgumut-to-slog-02-709 · conversão técnica de log de câmera | Vídeo › Cor e luz › LUTs · log | Conversão de câmera (log) | intermediário | pack |
| `video:lut:aspnpro` | Aspnpro · muda pouco | Vídeo › Cor e luz › LUTs · look | Look | intermediário | pack |
| `video:lut:astpro` | Astpro · esfria | Vídeo › Cor e luz › LUTs · look | Look | intermediário | pack |
| `video:lut:c-3greenpro` | C-3greenpro · mais contraste | Vídeo › Cor e luz › LUTs · look | Look | intermediário | pack |
| `video:lut:cinematicpro` | Cinematicpro · esfria | Vídeo › Cor e luz › LUTs · look | Look | intermediário | pack |
| `video:lut:luts-pro-01` | Luts-pro-01 · lava o contraste, dessatura | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-02` | Luts-pro-02 · esfria, dessatura | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-03` | Luts-pro-03 · esfria, lava o contraste, dessatura | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-04` | Luts-pro-04 · esfria, dessatura | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-05` | Luts-pro-05 · esfria | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-06` | Luts-pro-06 · esfria, dessatura | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-07` | Luts-pro-07 · esfria, lava o contraste, dessatura | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-09` | Luts-pro-09 · esfria | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-10` | Luts-pro-10 · esfria, lava o contraste, dessatura | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-11` | Luts-pro-11 · esfria | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-12` | Luts-pro-12 · muda pouco | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-13` | Luts-pro-13 · muda pouco | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-14` | Luts-pro-14 · muda pouco | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-15` | Luts-pro-15 · muda pouco | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-16` | Luts-pro-16 · muda pouco | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-17` | Luts-pro-17 · muda pouco | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-18` | Luts-pro-18 · muda pouco | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-19` | Luts-pro-19 · muda pouco | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-20` | Luts-pro-20 · muda pouco | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-21` | Luts-pro-21 · mais contraste | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-22` | Luts-pro-22 · muda pouco | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-23` | Luts-pro-23 · esfria, dessatura | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-24` | Luts-pro-24 · esfria, lava o contraste, dessatura | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-25` | Luts-pro-25 · lava o contraste, dessatura, escurece | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-26` | Luts-pro-26 · lava o contraste, dessatura | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-27` | Luts-pro-27 · esfria, lava o contraste, dessatura | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-28` | Luts-pro-28 · lava o contraste, clareia | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-29` | Luts-pro-29 · muda pouco | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-30` | Luts-pro-30 · lava o contraste, dessatura | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-31` | Luts-pro-31 · esfria, dessatura | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-32` | Luts-pro-32 · esfria | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-33` | Luts-pro-33 · esfria, lava o contraste, dessatura | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-34` | Luts-pro-34 · dessatura | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:lut:luts-pro-35` | Luts-pro-35 · dessatura | Vídeo › Cor e luz › LUTs · pro | Pro (correção e estilo) | intermediário | pack |
| `video:overlay:flare-00` | Reflexo de lente (flare) (flare 00) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-01` | Reflexo de lente (flare) (flare 01) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-02` | Reflexo de lente (flare) (flare 02) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-03` | Reflexo de lente (flare) (flare 03) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-04` | Reflexo de lente (flare) (flare 04) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-05` | Reflexo de lente (flare) (flare 05) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-06` | Reflexo de lente (flare) (flare 06) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-07` | Reflexo de lente (flare) (flare 07) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-08` | Reflexo de lente (flare) (flare 08) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-09` | Reflexo de lente (flare) (flare 09) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-10` | Reflexo de lente (flare) (flare 10) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-11` | Reflexo de lente (flare) (flare 11) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-12` | Reflexo de lente (flare) (flare 12) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-13` | Reflexo de lente (flare) (flare 13) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-14` | Reflexo de lente (flare) (flare 14) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-15` | Reflexo de lente (flare) (flare 15) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-16` | Reflexo de lente (flare) (flare 16) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-17` | Reflexo de lente (flare) (flare 17) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-18` | Reflexo de lente (flare) (flare 18) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-19` | Reflexo de lente (flare) (flare 19) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-20` | Reflexo de lente (flare) (flare 20) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-21` | Reflexo de lente (flare) (flare 21) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-22` | Reflexo de lente (flare) (flare 22) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-23` | Reflexo de lente (flare) (flare 23) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-24` | Reflexo de lente (flare) (flare 24) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-25` | Reflexo de lente (flare) (flare 25) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-26` | Reflexo de lente (flare) (flare 26) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-27` | Reflexo de lente (flare) (flare 27) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-28` | Reflexo de lente (flare) (flare 28) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-29` | Reflexo de lente (flare) (flare 29) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-30` | Reflexo de lente (flare) (flare 30) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-31` | Reflexo de lente (flare) (flare 31) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-32` | Reflexo de lente (flare) (flare 32) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-33` | Reflexo de lente (flare) (flare 33) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-34` | Reflexo de lente (flare) (flare 34) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-35` | Reflexo de lente (flare) (flare 35) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-36` | Reflexo de lente (flare) (flare 36) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-37` | Reflexo de lente (flare) (flare 37) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-38` | Reflexo de lente (flare) (flare 38) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-39` | Reflexo de lente (flare) (flare 39) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-40` | Reflexo de lente (flare) (flare 40) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-41` | Reflexo de lente (flare) (flare 41) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-42` | Reflexo de lente (flare) (flare 42) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-43` | Reflexo de lente (flare) (flare 43) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-44` | Reflexo de lente (flare) (flare 44) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-45` | Reflexo de lente (flare) (flare 45) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-46` | Reflexo de lente (flare) (flare 46) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-47` | Reflexo de lente (flare) (flare 47) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-48` | Reflexo de lente (flare) (flare 48) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-49` | Reflexo de lente (flare) (flare 49) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-50` | Reflexo de lente (flare) (flare 50) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-51` | Reflexo de lente (flare) (flare 51) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-52` | Reflexo de lente (flare) (flare 52) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-53` | Reflexo de lente (flare) (flare 53) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-54` | Reflexo de lente (flare) (flare 54) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-55` | Reflexo de lente (flare) (flare 55) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-56` | Reflexo de lente (flare) (flare 56) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-57` | Reflexo de lente (flare) (flare 57) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-58` | Reflexo de lente (flare) (flare 58) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-59` | Reflexo de lente (flare) (flare 59) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-60` | Reflexo de lente (flare) (flare 60) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-61` | Reflexo de lente (flare) (flare 61) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-62` | Reflexo de lente (flare) (flare 62) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-63` | Reflexo de lente (flare) (flare 63) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-64` | Reflexo de lente (flare) (flare 64) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-65` | Reflexo de lente (flare) (flare 65) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-66` | Reflexo de lente (flare) (flare 66) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-67` | Reflexo de lente (flare) (flare 67) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-68` | Reflexo de lente (flare) (flare 68) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-69` | Reflexo de lente (flare) (flare 69) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-70` | Reflexo de lente (flare) (flare 70) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-71` | Reflexo de lente (flare) (flare 71) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-72` | Reflexo de lente (flare) (flare 72) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-73` | Reflexo de lente (flare) (flare 73) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-74` | Reflexo de lente (flare) (flare 74) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:flare-75` | Reflexo de lente (flare) (flare 75) | Vídeo › Cor e luz › Lens flare |  | completo | pack |
| `video:overlay:luz-vazada-059` | Luz vazada de filme (light leak) (luz vazada 059) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-060` | Luz vazada de filme (light leak) (luz vazada 060) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-074` | Luz vazada de filme (light leak) (luz vazada 074) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-076` | Luz vazada de filme (light leak) (luz vazada 076) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-098` | Luz vazada de filme (light leak) (luz vazada 098) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-100` | Luz vazada de filme (light leak) (luz vazada 100) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-142` | Luz vazada de filme (light leak) (luz vazada 142) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-143` | Luz vazada de filme (light leak) (luz vazada 143) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-145` | Luz vazada de filme (light leak) (luz vazada 145) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-146` | Luz vazada de filme (light leak) (luz vazada 146) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-151` | Luz vazada de filme (light leak) (luz vazada 151) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-157` | Luz vazada de filme (light leak) (luz vazada 157) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-162` | Luz vazada de filme (light leak) (luz vazada 162) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-163` | Luz vazada de filme (light leak) (luz vazada 163) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-164` | Luz vazada de filme (light leak) (luz vazada 164) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-165` | Luz vazada de filme (light leak) (luz vazada 165) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-229` | Luz vazada de filme (light leak) (luz vazada 229) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-238` | Luz vazada de filme (light leak) (luz vazada 238) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-249` | Luz vazada de filme (light leak) (luz vazada 249) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-250` | Luz vazada de filme (light leak) (luz vazada 250) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-253` | Luz vazada de filme (light leak) (luz vazada 253) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:overlay:luz-vazada-255` | Luz vazada de filme (light leak) (luz vazada 255) | Vídeo › Cor e luz › Luz vazada |  | completo | pack |
| `video:motion:demo-abertura` | Abertura em tipografia cinética | Vídeo › Câmera e movimento › Cenas de motion |  | simples | copia-e-cola |
| `video:motion:demo-dados` | Gráfico que cresce | Vídeo › Câmera e movimento › Cenas de motion |  | simples | copia-e-cola |
| `video:motion:demo-fim` | Fechamento com whip pan | Vídeo › Câmera e movimento › Cenas de motion |  | simples | copia-e-cola |
| `video:motion:demo-logo` | Logo por partículas | Vídeo › Câmera e movimento › Cenas de motion |  | simples | copia-e-cola |
| `video:motion:demo-reel` | Showreel de exemplo (13 s) | Vídeo › Câmera e movimento › Cenas de motion |  | simples | copia-e-cola |
| `video:motion:demo-ui` | Fluxo de UI (produto na tela) | Vídeo › Câmera e movimento › Cenas de motion |  | simples | copia-e-cola |
| `video:motion:kit-cena-base` | Cena-base do kit (título + assinatura) | Vídeo › Câmera e movimento › Cenas de motion |  | simples | copia-e-cola |
| `video:movimento:aproximacao-lenta` | Aproximação lenta | Vídeo › Câmera e movimento › Movimentos de câmera |  | simples | copia-e-cola |
| `video:movimento:camera-viva` | Troca de zoom no corte | Vídeo › Câmera e movimento › Movimentos de câmera |  | simples | copia-e-cola |
| `video:movimento:punch-in` | Zoom punch | Vídeo › Câmera e movimento › Movimentos de câmera |  | simples | copia-e-cola |
| `video:movimento:punch-tranco` | Punch com tranco | Vídeo › Câmera e movimento › Movimentos de câmera |  | simples | copia-e-cola |
| `video:efeito:digital-zoom` | Zoom digital | Vídeo › Efeitos de edição › Câmera e corte |  | simples | copia-e-cola |
| `video:efeito:rack-focus` | Troca de foco | Vídeo › Efeitos de edição › Câmera e corte |  | simples | copia-e-cola |
| `video:efeito:shatter-3d` | Vidro estilhaçado 3D | Vídeo › Efeitos de edição › Câmera e corte |  | simples | copia-e-cola |
| `video:efeito:vertigo` | Vertigem (dolly zoom) | Vídeo › Efeitos de edição › Câmera e corte |  | simples | copia-e-cola |
| `video:efeito:zoom-through-cut` | Mergulho no corte | Vídeo › Efeitos de edição › Câmera e corte |  | simples | copia-e-cola |
| `video:peca:pull-back-reveal` | Recuo para a janela | Vídeo › Motion graphics › Telas e IA |  | simples | copia-e-cola |
| `video:peca:transformacao` | Trecho refeito por IA | Vídeo › Motion graphics › Telas e IA |  | simples | copia-e-cola |
| `video:peca:zoom-fala` | Zoom na fala | Vídeo › Motion graphics › Texto animado |  | simples | copia-e-cola |
| `video:peca:vinheta-final` | Vinheta de fim | Vídeo › Motion graphics › Texto animado |  | simples | copia-e-cola |
| `video:peca:cards-caindo` | Entregas que caem com visto | Vídeo › Motion graphics › Oferta e preço |  | simples | copia-e-cola |
| `video:peca:cards-categoria` | Categorias com contagem e chips | Vídeo › Motion graphics › Oferta e preço |  | simples | copia-e-cola |
| `video:peca:pilha-de-valor` | Pilha do que a pessoa leva | Vídeo › Motion graphics › Oferta e preço |  | simples | copia-e-cola |
| `video:peca:preco-cta` | Preço parcelado e botão | Vídeo › Motion graphics › Oferta e preço |  | simples | copia-e-cola |
| `video:peca:selo-garantia` | Selo de garantia girando | Vídeo › Motion graphics › Oferta e preço |  | simples | copia-e-cola |
| `video:efeito:chart-grow` | Gráfico que cresce | Vídeo › Efeitos de edição › Números e prova |  | simples | copia-e-cola |
| `video:efeito:dot-counter` | Contador de pontos | Vídeo › Efeitos de edição › Números e prova |  | simples | copia-e-cola |
| `video:efeito:knockout-tiles` | Placas derrubadas | Vídeo › Efeitos de edição › Números e prova |  | simples | copia-e-cola |
| `video:efeito:odometer` | Contador de quilometragem | Vídeo › Efeitos de edição › Números e prova |  | simples | copia-e-cola |
| `video:efeito:pull-back-reveal` | Recuo que revela a edição | Vídeo › Efeitos de edição › Números e prova |  | simples | copia-e-cola |
| `video:efeito:stat-stack` | Número gigante | Vídeo › Efeitos de edição › Números e prova |  | simples | copia-e-cola |
| `video:efeito:the-stack` | Pilha de dados | Vídeo › Efeitos de edição › Números e prova |  | simples | copia-e-cola |
| `video:efeito:timeline-burn` | Linha do tempo em chamas | Vídeo › Efeitos de edição › Números e prova |  | simples | copia-e-cola |
| `video:peca:antes-depois` | Cartão que vira | Vídeo › Motion graphics › Números e prova |  | simples | copia-e-cola |
| `video:peca:comparacao-riscada` | Custos riscados + carimbo | Vídeo › Motion graphics › Números e prova |  | simples | copia-e-cola |
| `video:peca:lista-x-check` | Lista dor ✕ / alívio ✓ | Vídeo › Motion graphics › Números e prova |  | simples | copia-e-cola |
| `video:peca:medidor` | Barra de uso / barras comparativas | Vídeo › Motion graphics › Números e prova |  | simples | copia-e-cola |
| `video:peca:print-real` | Print de verdade em destaque | Vídeo › Motion graphics › Números e prova |  | simples | copia-e-cola |
| `video:peca:recibo` | Recibo que imprime | Vídeo › Motion graphics › Números e prova |  | simples | copia-e-cola |
| `video:efeito:code-scan` | Varredura de código | Vídeo › Efeitos de edição › Telas e IA |  | simples | copia-e-cola |
| `video:efeito:phone-mockup` | Celular 3D | Vídeo › Efeitos de edição › Telas e IA |  | simples | copia-e-cola |
| `video:efeito:prompt-box` | Caixa de prompt | Vídeo › Efeitos de edição › Telas e IA |  | simples | copia-e-cola |
| `video:peca:documento-campos` | Documento campo a campo | Vídeo › Motion graphics › Telas e IA |  | simples | copia-e-cola |
| `video:peca:frutos-icone` | Ícones nascendo como frutos no b-roll | Vídeo › Motion graphics › Telas e IA |  | simples | copia-e-cola |
| `video:peca:grade-time` | Líder em cima, time nascendo em grade | Vídeo › Motion graphics › Telas e IA |  | simples | copia-e-cola |
| `video:peca:ilha-de-edicao` | Mesa de edição | Vídeo › Motion graphics › Telas e IA |  | simples | copia-e-cola |
| `video:peca:instalar` | Instalação em 1 clique | Vídeo › Motion graphics › Telas e IA |  | simples | copia-e-cola |
| `video:peca:janela-chat` | Conversa numa janela | Vídeo › Motion graphics › Telas e IA |  | simples | copia-e-cola |
| `video:peca:navegador-espiao` | Navegador de pesquisa | Vídeo › Motion graphics › Telas e IA |  | simples | copia-e-cola |
| `video:peca:orbita` | Roda de ícones em volta de um centro | Vídeo › Motion graphics › Telas e IA |  | simples | copia-e-cola |
| `video:peca:pagina-celular` | A página rolando no celular | Vídeo › Motion graphics › Telas e IA |  | simples | copia-e-cola |
| `video:peca:pastas` | Da bagunça às pastas | Vídeo › Motion graphics › Telas e IA |  | simples | copia-e-cola |
| `video:peca:super-cerebro` | Centro que aprende e espalha | Vídeo › Motion graphics › Telas e IA |  | simples | copia-e-cola |
| `video:efeito:checklist` | Checklist na parede | Vídeo › Efeitos de edição › Texto e cartões na cena |  | simples | copia-e-cola |
| `video:efeito:chip-row` | Fila de pílulas | Vídeo › Efeitos de edição › Texto e cartões na cena |  | simples | copia-e-cola |
| `video:efeito:comment-bubble` | Balão de comentário | Vídeo › Efeitos de edição › Texto e cartões na cena |  | simples | copia-e-cola |
| `video:efeito:cover-story` | Capa de revista | Vídeo › Efeitos de edição › Texto e cartões na cena |  | simples | copia-e-cola |
| `video:efeito:depth-scatter` | Palavras em profundidade | Vídeo › Efeitos de edição › Texto e cartões na cena |  | simples | copia-e-cola |
| `video:efeito:doodle-boil` | Rabisco de giz | Vídeo › Efeitos de edição › Texto e cartões na cena |  | simples | copia-e-cola |
| `video:efeito:freeze-and-label` | Congela e rotula | Vídeo › Efeitos de edição › Texto e cartões na cena |  | simples | copia-e-cola |
| `video:efeito:freeze-sticker` | Adesivo congelado | Vídeo › Efeitos de edição › Texto e cartões na cena |  | simples | copia-e-cola |
| `video:efeito:glass-type` | Letras de vidro | Vídeo › Efeitos de edição › Texto e cartões na cena |  | simples | copia-e-cola |
| `video:efeito:god-rays` | Raios de luz | Vídeo › Efeitos de edição › Texto e cartões na cena |  | simples | copia-e-cola |
| `video:efeito:neon-sign` | Letreiro neon | Vídeo › Efeitos de edição › Texto e cartões na cena |  | simples | copia-e-cola |
| `video:efeito:paper-cut` | Recorte de papel | Vídeo › Efeitos de edição › Texto e cartões na cena |  | simples | copia-e-cola |
| `video:efeito:pointer-callout` | Cartões presos por fio | Vídeo › Efeitos de edição › Texto e cartões na cena |  | simples | copia-e-cola |
| `video:efeito:scene-text` | Texto na parede real | Vídeo › Efeitos de edição › Texto e cartões na cena |  | simples | copia-e-cola |
| `video:efeito:serif-flow` | Fluxo serifado | Vídeo › Efeitos de edição › Texto e cartões na cena |  | simples | copia-e-cola |
| `video:efeito:sticky-text` | Etiqueta grudada | Vídeo › Efeitos de edição › Texto e cartões na cena |  | simples | copia-e-cola |
| `video:efeito:type-wall` | Parede de palavras | Vídeo › Efeitos de edição › Texto e cartões na cena |  | simples | copia-e-cola |
| `video:efeito:word-pile` | Palavras que caem | Vídeo › Efeitos de edição › Texto e cartões na cena |  | simples | copia-e-cola |
| `video:peca:emo` | Frase calma sobre b-roll quente | Vídeo › Motion graphics › Texto animado |  | simples | copia-e-cola |
| `video:peca:frase-sobre-broll` | Frase sobre b-roll | Vídeo › Motion graphics › Texto animado |  | simples | copia-e-cola |
| `video:peca:legenda` | Legenda de uma linha | Vídeo › Motion graphics › Texto animado |  | simples | copia-e-cola |
| `video:peca:perguntas` | Pergunta e resposta | Vídeo › Motion graphics › Texto animado |  | simples | copia-e-cola |
| `video:peca:two` | Frase em dois tamanhos | Vídeo › Motion graphics › Texto animado |  | simples | copia-e-cola |
| `video:efeito:before-and-after` | Antes e depois (cortina) | Vídeo › Efeitos de edição › Você e o fundo |  | simples | copia-e-cola |
| `video:efeito:blackout` | Apagão | Vídeo › Efeitos de edição › Você e o fundo |  | simples | copia-e-cola |
| `video:efeito:clone` | Clones | Vídeo › Efeitos de edição › Você e o fundo |  | simples | copia-e-cola |
| `video:efeito:couch-wall` | Parede de reels | Vídeo › Efeitos de edição › Você e o fundo |  | simples | copia-e-cola |
| `video:efeito:frame-break` | Sai do quadro | Vídeo › Efeitos de edição › Você e o fundo |  | simples | copia-e-cola |
| `video:efeito:green-screen` | Tela verde | Vídeo › Efeitos de edição › Você e o fundo |  | simples | copia-e-cola |
| `video:efeito:headline-wall` | Parede de manchetes | Vídeo › Efeitos de edição › Você e o fundo |  | simples | copia-e-cola |
| `video:efeito:inside-out` | Avesso | Vídeo › Efeitos de edição › Você e o fundo |  | simples | copia-e-cola |
| `video:efeito:orbit` | Órbita de reels | Vídeo › Efeitos de edição › Você e o fundo |  | simples | copia-e-cola |
| `video:efeito:spatial-glass` | Vidros flutuantes | Vídeo › Efeitos de edição › Você e o fundo |  | simples | copia-e-cola |
| `video:efeito:spotlight` | Holofote | Vídeo › Efeitos de edição › Você e o fundo |  | simples | copia-e-cola |
| `video:efeito:ui-world` | Mundo de app | Vídeo › Efeitos de edição › Você e o fundo |  | simples | copia-e-cola |
| `video:overlay:moldura-8mm-8mm-overlayframe` | Moldura de película 8 mm rodando (8mm overlayframe) | Vídeo › Filme e textura › 8 mm |  | completo | pack |
| `video:overlay:moldura-8mm-8mm-vintage-film-frame-loop-overlay-1370147` | Moldura de película 8 mm rodando (8mm vintage film frame loop overlay 1370147) | Vídeo › Filme e textura › 8 mm |  | completo | pack |
| `video:overlay:moldura-8mm-frame-8mm-01` | Moldura de película 8 mm rodando (frame 8mm 01) | Vídeo › Filme e textura › 8 mm |  | completo | pack |
| `video:overlay:moldura-8mm-frame-8mm-04` | Moldura de película 8 mm rodando (frame 8mm 04) | Vídeo › Filme e textura › 8 mm |  | completo | pack |
| `video:overlay:moldura-8mm-frame-8mm-05` | Moldura de película 8 mm rodando (frame 8mm 05) | Vídeo › Filme e textura › 8 mm |  | completo | pack |
| `video:overlay:moldura-8mm-s-8frame` | Moldura de película 8 mm rodando (s 8frame) | Vídeo › Filme e textura › 8 mm |  | completo | pack |
| `video:textura:grao-16mm-01` | Grão de filme real (8, 16 ou 35 mm) (grao 16mm 01) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-16mm-02` | Grão de filme real (8, 16 ou 35 mm) (grao 16mm 02) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-16mm-03` | Grão de filme real (8, 16 ou 35 mm) (grao 16mm 03) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-16mm-05` | Grão de filme real (8, 16 ou 35 mm) (grao 16mm 05) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-16mm-07` | Grão de filme real (8, 16 ou 35 mm) (grao 16mm 07) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-16mm-12` | Grão de filme real (8, 16 ou 35 mm) (grao 16mm 12) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-16mm-14` | Grão de filme real (8, 16 ou 35 mm) (grao 16mm 14) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-16mm-16` | Grão de filme real (8, 16 ou 35 mm) (grao 16mm 16) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-16mm-23` | Grão de filme real (8, 16 ou 35 mm) (grao 16mm 23) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-35mm-v-01` | Grão de filme real (8, 16 ou 35 mm) (grao 35mm v 01) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-35mm-v-02` | Grão de filme real (8, 16 ou 35 mm) (grao 35mm v 02) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-35mm-v-04medium` | Grão de filme real (8, 16 ou 35 mm) (grao 35mm v 04medium) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-35mm-v-3high` | Grão de filme real (8, 16 ou 35 mm) (grao 35mm v 3high) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-8mm-01` | Grão de filme real (8, 16 ou 35 mm) (grao 8mm 01) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-8mm-07` | Grão de filme real (8, 16 ou 35 mm) (grao 8mm 07) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-8mm-09` | Grão de filme real (8, 16 ou 35 mm) (grao 8mm 09) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-8mm-13` | Grão de filme real (8, 16 ou 35 mm) (grao 8mm 13) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-8mm-16` | Grão de filme real (8, 16 ou 35 mm) (grao 8mm 16) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-8mm-18` | Grão de filme real (8, 16 ou 35 mm) (grao 8mm 18) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:textura:grao-8mm-19` | Grão de filme real (8, 16 ou 35 mm) (grao 8mm 19) | Vídeo › Filme e textura › Grão |  | completo | pack |
| `video:moldura:moldura-1-frame-cinestill-50d` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (1 frame cinestill 50d) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-1-frame-cinestill-50d-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (1 frame cinestill 50d b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-1-frame-cinestill-800t` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (1 frame cinestill 800t) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-1-frame-cinestill-800t-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (1 frame cinestill 800t b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-1-frame-fuji-400-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (1 frame fuji 400 b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-1-frame-fuji-pro-400` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (1 frame fuji pro 400) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-1-frame-kodak-160` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (1 frame kodak 160) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-1-frame-kodak-160-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (1 frame kodak 160 b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-1-frame-kodak-200-flashed` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (1 frame kodak 200 flashed) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-1-frame-kodak-200-flashed-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (1 frame kodak 200 flashed b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-1-frame-kodak-400` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (1 frame kodak 400) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-1-frame-kodak-400-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (1 frame kodak 400 b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-1-frame-kodak-400-flashed` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (1 frame kodak 400 flashed) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-1-frame-kodak-400-flashed-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (1 frame kodak 400 flashed b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-1-frame-kodak-800` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (1 frame kodak 800) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-1-frame-kodak-800-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (1 frame kodak 800 b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-4-strip-cinestill-50` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (4 strip cinestill 50) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-4-strip-cinestill-50-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (4 strip cinestill 50 b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-4-strip-fuji-400` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (4 strip fuji 400) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-4-strip-fuji-400-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (4 strip fuji 400 b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-4-strip-kodak-160` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (4 strip kodak 160) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-4-strip-kodak-160-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (4 strip kodak 160 b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-4-strip-kodak-200-flashed` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (4 strip kodak 200 flashed) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-4-strip-kodak-200-flashed-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (4 strip kodak 200 flashed b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-4-strip-kodak-400` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (4 strip kodak 400) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-4-strip-kodak-400-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (4 strip kodak 400 b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-4-strip-kodak-800` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (4 strip kodak 800) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-4-strip-kodak-800-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (4 strip kodak 800 b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-cinestill-50d` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (cinestill 50d) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-cinestill-50d-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (cinestill 50d b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-fuji-400` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (fuji 400) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-fuji-400-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (fuji 400 b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-kodak-160` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (kodak 160) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-kodak-160-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (kodak 160 b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-kodak-3200` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (kodak 3200) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-kodak-3200-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (kodak 3200 b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-kodak-400` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (kodak 400) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-kodak-400-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (kodak 400 b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-kodak-800` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (kodak 800) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-kodak-800-b-w` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (kodak 800 b w) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vertical-matte-box-01` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vertical matte box 01) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vertical-matte-box-02` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vertical matte box 02) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vertical-matte-box-03` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vertical matte box 03) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vertical-matte-box-04` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vertical matte box 04) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vertical-matte-box-05` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vertical matte box 05) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vertical-matte-box-06` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vertical matte box 06) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-01` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 01) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-02` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 02) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-03` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 03) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-04` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 04) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-05` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 05) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-06` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 06) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-07` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 07) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-08` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 08) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-09` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 09) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-10` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 10) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-11` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 11) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-12` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 12) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-13` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 13) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-14` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 14) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-15` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 15) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-16` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 16) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-17` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 17) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-18` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 18) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-19` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 19) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-20` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 20) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-21` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 21) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-22` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 22) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-23` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 23) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-24` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 24) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-25` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 25) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:moldura:moldura-vintage-aspect-26` | Moldura de filme (Kodak, Fuji, Cinestill) com a janela transparente (vintage aspect 26) | Vídeo › Filme e textura › Molduras de filme |  | intermediário | pack |
| `video:overlay:particulas-dust-00` | Partículas, brasas, poeira no ar (dust 00) | Vídeo › Filme e textura › Partículas |  | completo | pack |
| `video:overlay:particulas-dust-particles-03` | Partículas, brasas, poeira no ar (dust particles 03) | Vídeo › Filme e textura › Partículas |  | completo | pack |
| `video:overlay:particulas-hot-embers-swirl-original-764531` | Partículas, brasas, poeira no ar (hot embers swirl original 764531) | Vídeo › Filme e textura › Partículas |  | completo | pack |
| `video:overlay:particulas-particles-01` | Partículas, brasas, poeira no ar (particles 01) | Vídeo › Filme e textura › Partículas |  | completo | pack |
| `video:textura:poeira-01` | Poeira e riscos de película (poeira 01) | Vídeo › Filme e textura › Poeira e risco |  | completo | pack |
| `video:textura:poeira-05` | Poeira e riscos de película (poeira 05) | Vídeo › Filme e textura › Poeira e risco |  | completo | pack |
| `video:textura:poeira-05-b1` | Poeira e riscos de película (poeira 05 b1) | Vídeo › Filme e textura › Poeira e risco |  | completo | pack |
| `video:textura:poeira-06` | Poeira e riscos de película (poeira 06) | Vídeo › Filme e textura › Poeira e risco |  | completo | pack |
| `video:textura:poeira-07` | Poeira e riscos de película (poeira 07) | Vídeo › Filme e textura › Poeira e risco |  | completo | pack |
| `video:textura:poeira-08` | Poeira e riscos de película (poeira 08) | Vídeo › Filme e textura › Poeira e risco |  | completo | pack |
| `video:textura:poeira-09` | Poeira e riscos de película (poeira 09) | Vídeo › Filme e textura › Poeira e risco |  | completo | pack |
| `video:overlay:queima-filme-01` | Queima colorida de filme antigo (queima filme 01) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-02` | Queima colorida de filme antigo (queima filme 02) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-03` | Queima colorida de filme antigo (queima filme 03) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-03-b1` | Queima colorida de filme antigo (queima filme 03 b1) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-04` | Queima colorida de filme antigo (queima filme 04) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-06` | Queima colorida de filme antigo (queima filme 06) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-07` | Queima colorida de filme antigo (queima filme 07) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-11` | Queima colorida de filme antigo (queima filme 11) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-11-b1` | Queima colorida de filme antigo (queima filme 11 b1) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-12` | Queima colorida de filme antigo (queima filme 12) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-13` | Queima colorida de filme antigo (queima filme 13) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-1x-01` | Queima colorida de filme antigo (queima filme 1x 01) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-2153881` | Queima colorida de filme antigo (queima filme 2153881) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-dirty-old-film-1205305` | Queima colorida de filme antigo (dirty old film 1205305) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-grunge-film-overlay-effect-1603306` | Queima colorida de filme antigo (grunge film overlay effect 1603306) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-orange-film-reel-with-grunge-1619087` | Queima colorida de filme antigo (orange film reel with grunge 1619087) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-queima-cor-01` | Queima colorida de filme antigo (queima cor 01) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-queima-cor-02` | Queima colorida de filme antigo (queima cor 02) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-queima-cor-03` | Queima colorida de filme antigo (queima cor 03) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-queima-cor-04` | Queima colorida de filme antigo (queima cor 04) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-queima-laranja-133` | Queima colorida de filme antigo (queima laranja 133) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-queima-laranja-142` | Queima colorida de filme antigo (queima laranja 142) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-queima-laranja-145` | Queima colorida de filme antigo (queima laranja 145) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-queima-laranja-148` | Queima colorida de filme antigo (queima laranja 148) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-queima-laranja-172` | Queima colorida de filme antigo (queima laranja 172) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-queima-laranja-18` | Queima colorida de filme antigo (queima laranja 18) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-queima-tv-01` | Queima colorida de filme antigo (queima tv 01) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-queima-tv-14` | Queima colorida de filme antigo (queima tv 14) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-queima-tv-20` | Queima colorida de filme antigo (queima tv 20) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-super-8mm-dirty-film-burn-1299611` | Queima colorida de filme antigo (super 8mm dirty film burn 1299611) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-super-8mm-film-muito-boa` | Queima colorida de filme antigo (super 8mm film muito boa) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-filme-vibrant-film-burn-overlay-transitions-with-sound-effects` | Queima colorida de filme antigo (vibrant film burn overlay transitions with sound effects) | Vídeo › Filme e textura › Queima de filme (deitado) |  | completo | pack |
| `video:overlay:queima-vertical-01-01` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 01 01) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-01-02` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 01 02) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-01-03` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 01 03) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-01-04` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 01 04) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-01-05` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 01 05) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-01-06` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 01 06) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-01-07` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 01 07) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-01-08` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 01 08) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-01-09` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 01 09) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-01-10` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 01 10) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-01-11` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 01 11) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-01-12` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 01 12) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-01-13` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 01 13) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-03-12` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 03 12) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-03-15` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 03 15) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-03-16` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 03 16) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-04-01` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 04 01) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-04-02` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 04 02) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-04-03` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 04 03) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-04-04` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 04 04) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-04-05` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 04 05) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-04-06` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 04 06) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-04-07` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 04 07) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-04-08` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 04 08) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-04-09` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 04 09) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-06-01` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 06 01) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-06-02` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 06 02) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-06-03` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 06 03) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-06-04` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 06 04) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-06-05` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 06 05) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-06-06` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 06 06) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-06-07` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 06 07) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-06-08` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 06 08) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-06-09` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 06 09) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-07-01` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 07 01) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-07-02` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 07 02) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-07-03` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 07 03) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-07-04` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 07 04) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-07-05` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 07 05) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-07-06` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 07 06) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-07-07` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 07 07) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-10-01` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 10 01) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-10-02` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 10 02) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-10-03` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 10 03) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-10-04` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 10 04) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-10-05` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 10 05) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-10-06` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 10 06) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-10-07` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 10 07) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-11-01` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 11 01) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-11-02` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 11 02) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-11-03` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 11 03) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-11-04` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 11 04) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-11-05` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 11 05) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-11-06` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 11 06) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-11-07` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 11 07) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-12-01` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 12 01) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-12-02` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 12 02) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-12-03` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 12 03) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-12-04` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 12 04) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-12-05` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 12 05) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-12-06` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 12 06) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-12-07` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 12 07) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-12-08` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 12 08) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-12-09` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 12 09) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-12-10` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 12 10) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-12-11` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 12 11) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-12-12` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 12 12) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-12-13` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 12 13) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-12-14` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 12 14) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-12-15` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 12 15) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-12-16` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 12 16) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-13-01` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 13 01) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-13-02` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 13 02) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-13-03` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 13 03) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-13-04` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 13 04) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-13-05` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 13 05) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-14-01` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 14 01) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-14-02` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 14 02) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-14-03` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 14 03) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-14-04` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 14 04) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-14-05` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 14 05) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-14-06` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 14 06) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-14-07` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 14 07) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-14-08` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 14 08) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-14-09` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 14 09) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-14-10` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 14 10) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-14-11` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 14 11) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-14-12` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 14 12) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-14-13` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 14 13) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-15-01` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 15 01) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-15-02` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 15 02) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-15-03` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 15 03) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-15-04` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 15 04) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-15-05` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 15 05) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-15-06` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 15 06) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-15-07` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 15 07) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-15-08` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 15 08) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-15-09` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 15 09) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-15-10` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 15 10) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-15-11` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 15 11) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-18-01` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 18 01) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-18-02` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 18 02) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-18-03` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 18 03) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-18-04` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 18 04) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-18-05` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 18 05) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-18-06` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 18 06) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-18-07` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 18 07) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-18-08` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 18 08) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-18-09` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 18 09) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-18-10` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 18 10) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:overlay:queima-vertical-18-11` | Efeito curto de filme já em pé (queima, X riscado, letra, flash), com som (queima vertical 18 11) | Vídeo › Filme e textura › Queima de filme (vertical) |  | completo | pack |
| `video:textura:textura-grunge-texture-24` | Textura em imagem (fita, papel, grunge) (grunge texture 24) | Vídeo › Filme e textura › Textura em imagem |  | completo | pack |
| `video:textura:textura-grunge-texture-25` | Textura em imagem (fita, papel, grunge) (grunge texture 25) | Vídeo › Filme e textura › Textura em imagem |  | completo | pack |
| `video:textura:textura-grunge-texture-30` | Textura em imagem (fita, papel, grunge) (grunge texture 30) | Vídeo › Filme e textura › Textura em imagem |  | completo | pack |
| `video:textura:textura-grunge-texture-31` | Textura em imagem (fita, papel, grunge) (grunge texture 31) | Vídeo › Filme e textura › Textura em imagem |  | completo | pack |
| `video:textura:textura-tapes-fitas-01` | Textura em imagem (fita, papel, grunge) (tapes fitas 01) | Vídeo › Filme e textura › Textura em imagem |  | completo | pack |
| `video:textura:textura-tapes-fitas-02` | Textura em imagem (fita, papel, grunge) (tapes fitas 02) | Vídeo › Filme e textura › Textura em imagem |  | completo | pack |
| `video:textura:textura-tapes-fitas-03` | Textura em imagem (fita, papel, grunge) (tapes fitas 03) | Vídeo › Filme e textura › Textura em imagem |  | completo | pack |
| `video:textura:textura-tapes-fitas-04` | Textura em imagem (fita, papel, grunge) (tapes fitas 04) | Vídeo › Filme e textura › Textura em imagem |  | completo | pack |
| `video:textura:textura-tapes-fitas-05` | Textura em imagem (fita, papel, grunge) (tapes fitas 05) | Vídeo › Filme e textura › Textura em imagem |  | completo | pack |
| `video:textura:textura-tapes-fitas-06` | Textura em imagem (fita, papel, grunge) (tapes fitas 06) | Vídeo › Filme e textura › Textura em imagem |  | completo | pack |
| `video:textura:textura-tapes-fitas-07` | Textura em imagem (fita, papel, grunge) (tapes fitas 07) | Vídeo › Filme e textura › Textura em imagem |  | completo | pack |
| `video:textura:textura-tapes-fitas-08` | Textura em imagem (fita, papel, grunge) (tapes fitas 08) | Vídeo › Filme e textura › Textura em imagem |  | completo | pack |
| `video:textura:textura-tapes-fitas-09` | Textura em imagem (fita, papel, grunge) (tapes fitas 09) | Vídeo › Filme e textura › Textura em imagem |  | completo | pack |
| `video:overlay:trash-01` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 01) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-01-b1` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 01 b1) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-02` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 02) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-02-b1` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 02 b1) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-03` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 03) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-04` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 04) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-05` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 05) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-06` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 06) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-07` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 07) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-08` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 08) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-09` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 09) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-10` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 10) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-11` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 11) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-12` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 12) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-13` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 13) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-14` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 14) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-15` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 15) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-16` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 16) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-17` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 17) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-18` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 18) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-19` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 19) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-20` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 20) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-21` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 21) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-22` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 22) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-23` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 23) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-24` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 24) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-25` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 25) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-26` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 26) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-27` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 27) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-28` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 28) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-29` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 29) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-30` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 30) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-31` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 31) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-32` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 32) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-33` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 33) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-34` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 34) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-35` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 35) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-36` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 36) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-37` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 37) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-38` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 38) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-39` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 39) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-40` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 40) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-41` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 41) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:overlay:trash-42` | Rabisco de filme feito à mão (seta, coração, número, risco) (trash 42) | Vídeo › Filme e textura › Trash e glitch |  | completo | pack |
| `video:movimento:entrada-cards` | Cards que caem e quicam | Vídeo › Textos e legendas › Entradas de texto |  | simples | copia-e-cola |
| `video:movimento:entrada-emocao` | Frase de emoção (só fade) | Vídeo › Textos e legendas › Entradas de texto |  | simples | copia-e-cola |
| `video:movimento:entrada-lista` | Lista que entra de lado (pop) | Vídeo › Textos e legendas › Entradas de texto |  | simples | copia-e-cola |
| `video:movimento:entrada-preco` | Preço que bate e brilha | Vídeo › Textos e legendas › Entradas de texto |  | simples | copia-e-cola |
| `video:movimento:entrada-titulo` | Título que bate (escala 1,35→1) | Vídeo › Textos e legendas › Entradas de texto |  | simples | copia-e-cola |
| `video:legenda:anchor` | Âncora de jornal | Vídeo › Textos e legendas › Legendas | Negócio e tech | simples | copia-e-cola |
| `video:legenda:arcade` | Fliperama | Vídeo › Textos e legendas › Legendas | Negócio e tech | simples | copia-e-cola |
| `video:legenda:bold` | Negrito | Vídeo › Textos e legendas › Legendas | Energia e gancho | simples | copia-e-cola |
| `video:legenda:bubblegum` | Chiclete | Vídeo › Textos e legendas › Legendas | Estética e lifestyle | simples | copia-e-cola |
| `video:legenda:cool-dude` | Sóbria premium | Vídeo › Textos e legendas › Legendas | Calma e conversa | simples | copia-e-cola |
| `video:legenda:cool-girl` | Leve e solar | Vídeo › Textos e legendas › Legendas | Estética e lifestyle | simples | copia-e-cola |
| `video:legenda:field-notes` | Caderno de campo | Vídeo › Textos e legendas › Legendas | Calma e conversa | simples | copia-e-cola |
| `video:legenda:golden-hour` | Hora dourada | Vídeo › Textos e legendas › Legendas | Estética e lifestyle | simples | copia-e-cola |
| `video:legenda:karaoke` | Karaokê | Vídeo › Textos e legendas › Legendas | Energia e gancho | simples | copia-e-cola |
| `video:legenda:keyword` | Palavra-chave | Vídeo › Textos e legendas › Legendas | Calma e conversa | simples | copia-e-cola |
| `video:legenda:loud-lowercase` | Minúscula gritada | Vídeo › Textos e legendas › Legendas | Energia e gancho | simples | copia-e-cola |
| `video:legenda:low-key` | Discreta com título | Vídeo › Textos e legendas › Legendas | Calma e conversa | simples | copia-e-cola |
| `video:legenda:moodboard` | Moodboard | Vídeo › Textos e legendas › Legendas | Estética e lifestyle | simples | copia-e-cola |
| `video:legenda:outline` | Contorno | Vídeo › Textos e legendas › Legendas | Energia e gancho | simples | copia-e-cola |
| `video:legenda:signature` | Assinatura | Vídeo › Textos e legendas › Legendas | Negócio e tech | simples | copia-e-cola |
| `video:legenda:spec-sheet` | Ficha técnica | Vídeo › Textos e legendas › Legendas | Negócio e tech | simples | copia-e-cola |
| `video:legenda:terminal` | Terminal | Vídeo › Textos e legendas › Legendas | Negócio e tech | simples | copia-e-cola |
| `video:legenda:vanity` | Penteadeira | Vídeo › Textos e legendas › Legendas | Estética e lifestyle | simples | copia-e-cola |
| `video:legenda:viral-guy` | Uma palavra por vez | Vídeo › Textos e legendas › Legendas | Calma e conversa | simples | copia-e-cola |
| `video:legenda:weight-shift` | Troca de peso | Vídeo › Textos e legendas › Legendas | Negócio e tech | simples | copia-e-cola |
| `video:transicao:leader-01` | Contagem de filme (leader 3, 2, 1) (leader 01) | Vídeo › Transições › Contagem |  | intermediário | pack |
| `video:transicao:leader-02` | Contagem de filme (leader 3, 2, 1) (leader 02) | Vídeo › Transições › Contagem |  | intermediário | pack |
| `video:transicao:leader-03` | Contagem de filme (leader 3, 2, 1) (leader 03) | Vídeo › Transições › Contagem |  | intermediário | pack |
| `video:movimento:corte-seco` | Corte seco | Vídeo › Transições › Cortes |  | simples | copia-e-cola |
| `video:movimento:jump-cut` | Jump cut (pausa tirada) | Vídeo › Transições › Cortes |  | simples | copia-e-cola |
| `video:movimento:quem-fala` | Corte para quem fala | Vídeo › Transições › Cortes |  | simples | copia-e-cola |
| `video:movimento:troca-de-tela` | Troca seca de tela | Vídeo › Transições › Cortes |  | simples | copia-e-cola |
| `video:transicao:wipe-01` | Chicote de câmera real (passagem borrada) (wipe 01) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-02` | Chicote de câmera real (passagem borrada) (wipe 02) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-03` | Chicote de câmera real (passagem borrada) (wipe 03) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-04` | Chicote de câmera real (passagem borrada) (wipe 04) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-05` | Chicote de câmera real (passagem borrada) (wipe 05) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-06` | Chicote de câmera real (passagem borrada) (wipe 06) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-07` | Chicote de câmera real (passagem borrada) (wipe 07) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-08` | Chicote de câmera real (passagem borrada) (wipe 08) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-09` | Chicote de câmera real (passagem borrada) (wipe 09) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-10` | Chicote de câmera real (passagem borrada) (wipe 10) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-11` | Chicote de câmera real (passagem borrada) (wipe 11) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-12` | Chicote de câmera real (passagem borrada) (wipe 12) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-13` | Chicote de câmera real (passagem borrada) (wipe 13) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-14` | Chicote de câmera real (passagem borrada) (wipe 14) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-15` | Chicote de câmera real (passagem borrada) (wipe 15) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-18` | Chicote de câmera real (passagem borrada) (wipe 18) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-19` | Chicote de câmera real (passagem borrada) (wipe 19) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-20` | Chicote de câmera real (passagem borrada) (wipe 20) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-22` | Chicote de câmera real (passagem borrada) (wipe 22) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-23` | Chicote de câmera real (passagem borrada) (wipe 23) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-24` | Chicote de câmera real (passagem borrada) (wipe 24) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-25` | Chicote de câmera real (passagem borrada) (wipe 25) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-31` | Chicote de câmera real (passagem borrada) (wipe 31) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-33` | Chicote de câmera real (passagem borrada) (wipe 33) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-34` | Chicote de câmera real (passagem borrada) (wipe 34) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-35` | Chicote de câmera real (passagem borrada) (wipe 35) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-36` | Chicote de câmera real (passagem borrada) (wipe 36) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:wipe-37` | Chicote de câmera real (passagem borrada) (wipe 37) | Vídeo › Transições › Cortina |  | intermediário | pack |
| `video:transicao:luz-09` | Rastro ou flash de luz (luz 09) | Vídeo › Transições › Flash |  | intermediário | pack |
| `video:transicao:luz-10` | Rastro ou flash de luz (luz 10) | Vídeo › Transições › Flash |  | intermediário | pack |
| `video:transicao:luz-14` | Rastro ou flash de luz (luz 14) | Vídeo › Transições › Flash |  | intermediário | pack |
| `video:transicao:luz-17` | Rastro ou flash de luz (luz 17) | Vídeo › Transições › Flash |  | intermediário | pack |
| `video:transicao:luz-18` | Rastro ou flash de luz (luz 18) | Vídeo › Transições › Flash |  | intermediário | pack |
| `video:transicao:luz-19` | Rastro ou flash de luz (luz 19) | Vídeo › Transições › Flash |  | intermediário | pack |
| `video:transicao:luz-23` | Rastro ou flash de luz (luz 23) | Vídeo › Transições › Flash |  | intermediário | pack |
| `video:transicao:luz-25` | Rastro ou flash de luz (luz 25) | Vídeo › Transições › Flash |  | intermediário | pack |
| `video:transicao:luz-26` | Rastro ou flash de luz (luz 26) | Vídeo › Transições › Flash |  | intermediário | pack |
| `video:transicao:luz-27` | Rastro ou flash de luz (luz 27) | Vídeo › Transições › Flash |  | intermediário | pack |
| `video:transicao:luz-28` | Rastro ou flash de luz (luz 28) | Vídeo › Transições › Flash |  | intermediário | pack |
| `video:movimento:corte-de-vidro` | Corte de vidro | Vídeo › Transições › Movimentos de transição |  | simples | copia-e-cola |
| `video:movimento:crossfade` | Fusão curta (0,3 s) | Vídeo › Transições › Movimentos de transição |  | simples | copia-e-cola |
| `video:movimento:flash-de-luz` | Flash de luz | Vídeo › Transições › Movimentos de transição |  | simples | copia-e-cola |
| `video:movimento:glitch` | Glitch | Vídeo › Transições › Movimentos de transição |  | simples | copia-e-cola |
| `video:movimento:iris` | Íris | Vídeo › Transições › Movimentos de transição |  | simples | copia-e-cola |
| `video:movimento:whoosh-corte` | Chicote (whoosh) | Vídeo › Transições › Movimentos de transição |  | simples | copia-e-cola |
| `video:movimento:wipe` | Cortina (wipe) | Vídeo › Transições › Movimentos de transição |  | simples | copia-e-cola |
| `video:transicao:papel-jornal-01` | Jornal rasgando ou amassando (papel jornal 01) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-02` | Jornal rasgando ou amassando (papel jornal 02) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-03` | Jornal rasgando ou amassando (papel jornal 03) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-04` | Jornal rasgando ou amassando (papel jornal 04) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-05` | Jornal rasgando ou amassando (papel jornal 05) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-06` | Jornal rasgando ou amassando (papel jornal 06) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-07` | Jornal rasgando ou amassando (papel jornal 07) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-08` | Jornal rasgando ou amassando (papel jornal 08) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-09` | Jornal rasgando ou amassando (papel jornal 09) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-10` | Jornal rasgando ou amassando (papel jornal 10) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-11` | Jornal rasgando ou amassando (papel jornal 11) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-12` | Jornal rasgando ou amassando (papel jornal 12) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-13` | Jornal rasgando ou amassando (papel jornal 13) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-14` | Jornal rasgando ou amassando (papel jornal 14) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-15` | Jornal rasgando ou amassando (papel jornal 15) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-16` | Jornal rasgando ou amassando (papel jornal 16) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-17` | Jornal rasgando ou amassando (papel jornal 17) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-papel-rasgando-vertical-01` | Jornal rasgando ou amassando (papel rasgando vertical 01) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-papel-rasgando-vertical-02` | Jornal rasgando ou amassando (papel rasgando vertical 02) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-papel-rasgando-vertical-03` | Jornal rasgando ou amassando (papel rasgando vertical 03) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-papel-rasgando-vertical-04` | Jornal rasgando ou amassando (papel rasgando vertical 04) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-papel-rasgando-vertical-05` | Jornal rasgando ou amassando (papel rasgando vertical 05) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-papel-rasgando-vertical-06` | Jornal rasgando ou amassando (papel rasgando vertical 06) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-papel-rasgando-vertical-07` | Jornal rasgando ou amassando (papel rasgando vertical 07) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-papel-rasgando-vertical-08` | Jornal rasgando ou amassando (papel rasgando vertical 08) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-papel-rasgando-vertical-09` | Jornal rasgando ou amassando (papel rasgando vertical 09) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-papel-rasgando-vertical-10` | Jornal rasgando ou amassando (papel rasgando vertical 10) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-papel-rasgando-vertical-11` | Jornal rasgando ou amassando (papel rasgando vertical 11) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-papel-rasgando-vertical-12` | Jornal rasgando ou amassando (papel rasgando vertical 12) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-papel-rasgando-vertical-13` | Jornal rasgando ou amassando (papel rasgando vertical 13) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-jornal-papel-rasgando-vertical-14` | Jornal rasgando ou amassando (papel rasgando vertical 14) | Vídeo › Transições › Papel de jornal |  | intermediário | pack |
| `video:transicao:papel-queimando-03` | Papel queimando que abre buraco (papel queimando 03) | Vídeo › Transições › Papel queimando |  | intermediário | pack |
| `video:transicao:papel-queimando-04` | Papel queimando que abre buraco (papel queimando 04) | Vídeo › Transições › Papel queimando |  | intermediário | pack |
| `video:transicao:papel-queimando-17` | Papel queimando que abre buraco (papel queimando 17) | Vídeo › Transições › Papel queimando |  | intermediário | pack |
| `video:transicao:papel-queimando-19` | Papel queimando que abre buraco (papel queimando 19) | Vídeo › Transições › Papel queimando |  | intermediário | pack |
| `video:transicao:papel-queimando-21` | Papel queimando que abre buraco (papel queimando 21) | Vídeo › Transições › Papel queimando |  | intermediário | pack |
| `video:transicao:papel-queimando-22` | Papel queimando que abre buraco (papel queimando 22) | Vídeo › Transições › Papel queimando |  | intermediário | pack |
| `video:transicao:punch-01` | Punch de filme (buraco que abre ou queima colorida) (punch 01) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-02` | Punch de filme (buraco que abre ou queima colorida) (punch 02) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-03` | Punch de filme (buraco que abre ou queima colorida) (punch 03) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-04` | Punch de filme (buraco que abre ou queima colorida) (punch 04) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-06` | Punch de filme (buraco que abre ou queima colorida) (punch 06) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-07` | Punch de filme (buraco que abre ou queima colorida) (punch 07) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-08` | Punch de filme (buraco que abre ou queima colorida) (punch 08) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-09` | Punch de filme (buraco que abre ou queima colorida) (punch 09) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-10` | Punch de filme (buraco que abre ou queima colorida) (punch 10) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-11` | Punch de filme (buraco que abre ou queima colorida) (punch 11) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-12` | Punch de filme (buraco que abre ou queima colorida) (punch 12) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-13` | Punch de filme (buraco que abre ou queima colorida) (punch 13) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-14` | Punch de filme (buraco que abre ou queima colorida) (punch 14) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-15` | Punch de filme (buraco que abre ou queima colorida) (punch 15) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-16` | Punch de filme (buraco que abre ou queima colorida) (punch 16) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-17` | Punch de filme (buraco que abre ou queima colorida) (punch 17) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-18` | Punch de filme (buraco que abre ou queima colorida) (punch 18) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-19` | Punch de filme (buraco que abre ou queima colorida) (punch 19) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-20` | Punch de filme (buraco que abre ou queima colorida) (punch 20) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-21` | Punch de filme (buraco que abre ou queima colorida) (punch 21) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-22` | Punch de filme (buraco que abre ou queima colorida) (punch 22) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-23` | Punch de filme (buraco que abre ou queima colorida) (punch 23) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-24` | Punch de filme (buraco que abre ou queima colorida) (punch 24) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-25` | Punch de filme (buraco que abre ou queima colorida) (punch 25) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-26` | Punch de filme (buraco que abre ou queima colorida) (punch 26) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-27` | Punch de filme (buraco que abre ou queima colorida) (punch 27) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-28` | Punch de filme (buraco que abre ou queima colorida) (punch 28) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-colorida-01` | Punch de filme (buraco que abre ou queima colorida) (punch colorida 01) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-colorida-02` | Punch de filme (buraco que abre ou queima colorida) (punch colorida 02) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-colorida-03` | Punch de filme (buraco que abre ou queima colorida) (punch colorida 03) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-colorida-04` | Punch de filme (buraco que abre ou queima colorida) (punch colorida 04) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-colorida-05` | Punch de filme (buraco que abre ou queima colorida) (punch colorida 05) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-colorida-06` | Punch de filme (buraco que abre ou queima colorida) (punch colorida 06) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-colorida-07` | Punch de filme (buraco que abre ou queima colorida) (punch colorida 07) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-colorida-08` | Punch de filme (buraco que abre ou queima colorida) (punch colorida 08) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-colorida-09` | Punch de filme (buraco que abre ou queima colorida) (punch colorida 09) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-colorida-10` | Punch de filme (buraco que abre ou queima colorida) (punch colorida 10) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-colorida-11` | Punch de filme (buraco que abre ou queima colorida) (punch colorida 11) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-colorida-12` | Punch de filme (buraco que abre ou queima colorida) (punch colorida 12) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-colorida-13` | Punch de filme (buraco que abre ou queima colorida) (punch colorida 13) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-colorida-14` | Punch de filme (buraco que abre ou queima colorida) (punch colorida 14) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-colorida-15` | Punch de filme (buraco que abre ou queima colorida) (punch colorida 15) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-colorida-16` | Punch de filme (buraco que abre ou queima colorida) (punch colorida 16) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-colorida-17` | Punch de filme (buraco que abre ou queima colorida) (punch colorida 17) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:transicao:punch-super-8` | Punch de filme (buraco que abre ou queima colorida) (punch super 8) | Vídeo › Transições › Punch |  | intermediário | pack |
| `video:som:ambiente-abafado` | Ambiente de lugar: ambiente abafado | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-banheiro-vazio` | Ambiente de lugar: ambiente banheiro vazio | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-cafeteria-aconchegante` | Ambiente de lugar: ambiente cafeteria aconchegante | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-carro` | Ambiente de lugar: ambiente carro | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-chuva-abafado` | Ambiente de lugar: ambiente chuva abafado | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-chuva-com-trovoada` | Ambiente de lugar: ambiente chuva com trovoada | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-chuva-forte-abafado` | Ambiente de lugar: ambiente chuva forte abafado | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-chuva-local-fechado` | Ambiente de lugar: ambiente chuva local fechado | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-cidade-ao-fundo` | Ambiente de lugar: ambiente cidade ao fundo | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-conversa-festa` | Ambiente de lugar: ambiente conversa festa | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-em-baixo-d-agua` | Ambiente de lugar: ambiente em baixo d agua | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-escola` | Ambiente de lugar: ambiente escola | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-escritorio` | Ambiente de lugar: ambiente escritorio | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-escritorio-moderno` | Ambiente de lugar: ambiente escritorio moderno | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-floresta` | Ambiente de lugar: ambiente floresta | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-floresta-02` | Ambiente de lugar: ambiente floresta 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-floresta-03` | Ambiente de lugar: ambiente floresta 03 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-floresta-silencio` | Ambiente de lugar: ambiente floresta silencio | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-loja` | Ambiente de lugar: ambiente loja | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-metro` | Ambiente de lugar: ambiente metro | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-restaurante` | Ambiente de lugar: ambiente restaurante | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-sala-de-espera` | Ambiente de lugar: ambiente sala de espera | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-sala-de-espera-02` | Ambiente de lugar: ambiente sala de espera 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-terminal-de-onibus` | Ambiente de lugar: ambiente terminal de onibus | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-trem-em-movimento` | Ambiente de lugar: ambiente trem em movimento | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:ambiente-urbano-diurno` | Ambiente de lugar: ambiente urbano diurno | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-cliquecaneta` | Som de ação real: cliquecaneta | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-lapis-desenho` | Som de ação real: lapis desenho | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-lapis-desenho-02` | Som de ação real: lapis desenho 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-lapis-rabiscando` | Som de ação real: lapis rabiscando | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-lapisescrevendo` | Som de ação real: lapisescrevendo | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-papel-amassado` | Som de ação real: papel amassado | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-papel-amassado-02` | Som de ação real: papel amassado 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-papel-amassado-03` | Som de ação real: papel amassado 03 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-papel-amassado-forte` | Som de ação real: papel amassado forte | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-papel-amassado-lento` | Som de ação real: papel amassado lento | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passando-a-mao` | Som de ação real: passando a mao | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passando-a-mao-basquete` | Som de ação real: passando a mao basquete | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos` | Som de ação real: passos | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos-em-areia` | Som de ação real: passos em areia | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos-em-areia-02` | Som de ação real: passos em areia 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos-em-grama-molhada` | Som de ação real: passos em grama molhada | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos-em-grama-seca` | Som de ação real: passos em grama seca | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos-em-paralelepipedo` | Som de ação real: passos em paralelepipedo | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos-em-piso-de-madeira` | Som de ação real: passos em piso de madeira | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos-em-piso-de-madeira-02` | Som de ação real: passos em piso de madeira 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos-em-piso-de-madeira-03` | Som de ação real: passos em piso de madeira 03 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos-fortes` | Som de ação real: passos fortes | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos-fortes-02` | Som de ação real: passos fortes 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos-fortes-03` | Som de ação real: passos fortes 03 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos-fortes-04` | Som de ação real: passos fortes 04 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos-fortes-graves` | Som de ação real: passos fortes graves | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos-fortes-rapidos` | Som de ação real: passos fortes rapidos | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos-graves` | Som de ação real: passos graves | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos-salto-alto-01` | Som de ação real: passos salto alto 01 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos-salto-alto-02` | Som de ação real: passos salto alto 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-passos-salto-alto-rapido` | Som de ação real: passos salto alto rapido | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-respiro-homem` | Som de ação real: respiro homem | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-respiro-homem-lento` | Som de ação real: respiro homem lento | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-respiro-homem-rapido` | Som de ação real: respiro homem rapido | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-respiro-masculino-forte` | Som de ação real: respiro masculino forte | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-respiro-ofegante` | Som de ação real: respiro ofegante | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-respiro-terror` | Som de ação real: respiro terror | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-suspiro-longo` | Som de ação real: suspiro longo | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-suspiro-longo-02` | Som de ação real: suspiro longo 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-tecladdo-digitando-forte` | Som de ação real: tecladdo digitando forte | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-teclado-digitando` | Som de ação real: teclado digitando | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-teclado-digitando-02` | Som de ação real: teclado digitando 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-teclado-digitando-lento` | Som de ação real: teclado digitando lento | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-teclado-notebook` | Som de ação real: teclado notebook | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-toque-tecido` | Som de ação real: toque tecido | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-vento-assobio-suspense` | Som de ação real: vento assobio suspense | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-vestindo-camiseta` | Som de ação real: vestindo camiseta | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:diegetico-vestindo-jaqueta-jeans` | Som de ação real: vestindo jaqueta jeans | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-afiado` | Fogo, fogos, CO2, faísca: fogo afiado | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-afiado-02` | Fogo, fogos, CO2, faísca: fogo afiado 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-bazuca-co-02` | Fogo, fogos, CO2, faísca: bazuca co 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-bola-de-fogo` | Fogo, fogos, CO2, faísca: bola de fogo | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-bola-de-fogo-02` | Fogo, fogos, CO2, faísca: bola de fogo 02 | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-bola-de-fogo-03` | Fogo, fogos, CO2, faísca: bola de fogo 03 | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-bola-de-fogo-04` | Fogo, fogos, CO2, faísca: bola de fogo 04 | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-bola-de-fogo-05` | Fogo, fogos, CO2, faísca: bola de fogo 05 | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-bola-de-fogo-06` | Fogo, fogos, CO2, faísca: bola de fogo 06 | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-bola-de-fogo-07` | Fogo, fogos, CO2, faísca: bola de fogo 07 | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-bola-de-fogo-08` | Fogo, fogos, CO2, faísca: bola de fogo 08 | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-bola-de-fogo-09` | Fogo, fogos, CO2, faísca: bola de fogo 09 | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-bola-de-fogo-10` | Fogo, fogos, CO2, faísca: bola de fogo 10 | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-bola-de-fogo-11` | Fogo, fogos, CO2, faísca: bola de fogo 11 | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-co-02` | Fogo, fogos, CO2, faísca: co 02 | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-co-02-curto-abafado` | Fogo, fogos, CO2, faísca: co 02 curto abafado | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-co-02-curto-potente` | Fogo, fogos, CO2, faísca: co 02 curto potente | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-co-02-curto-potente-02` | Fogo, fogos, CO2, faísca: co 02 curto potente 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-co-02-jato` | Fogo, fogos, CO2, faísca: co 02 jato | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-curto` | Fogo, fogos, CO2, faísca: fogo curto | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-curto-02` | Fogo, fogos, CO2, faísca: fogo curto 02 | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-curto-03` | Fogo, fogos, CO2, faísca: fogo curto 03 | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-curto-04` | Fogo, fogos, CO2, faísca: fogo curto 04 | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-curto-grave` | Fogo, fogos, CO2, faísca: fogo curto grave | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-curto-lanca-chamas` | Fogo, fogos, CO2, faísca: fogo curto lanca chamas | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-curto-lanca-chamas-02` | Fogo, fogos, CO2, faísca: fogo curto lanca chamas 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-curto-lanca-chamas-03` | Fogo, fogos, CO2, faísca: fogo curto lanca chamas 03 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-curto-lanca-chamas-04` | Fogo, fogos, CO2, faísca: fogo curto lanca chamas 04 | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-faisca` | Fogo, fogos, CO2, faísca: fogo faisca | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-faiscas` | Fogo, fogos, CO2, faísca: faiscas | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-faiscas-02` | Fogo, fogos, CO2, faísca: faiscas 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-impacto` | Fogo, fogos, CO2, faísca: fogo impacto | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-lanca-chamas` | Fogo, fogos, CO2, faísca: lanca chamas | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-lanca-foguetes` | Fogo, fogos, CO2, faísca: lanca foguetes | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-longo-lanca-chamas` | Fogo, fogos, CO2, faísca: fogo longo lanca chamas | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-longo-lanca-chamas-02` | Fogo, fogos, CO2, faísca: fogo longo lanca chamas 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-magico` | Fogo, fogos, CO2, faísca: fogo magico | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-pistola-de-fogo` | Fogo, fogos, CO2, faísca: pistola de fogo | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-pistola-de-fogo-02` | Fogo, fogos, CO2, faísca: pistola de fogo 02 | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-pistola-de-fogo-03` | Fogo, fogos, CO2, faísca: pistola de fogo 03 | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-pistola-de-fogo-04` | Fogo, fogos, CO2, faísca: pistola de fogo 04 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-pressao-ar` | Fogo, fogos, CO2, faísca: pressao ar | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-queima-de-fogos` | Fogo, fogos, CO2, faísca: queima de fogos | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-queima-de-fogos-02` | Fogo, fogos, CO2, faísca: queima de fogos 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-queima-de-fogos-03` | Fogo, fogos, CO2, faísca: queima de fogos 03 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-queima-de-fogos-04` | Fogo, fogos, CO2, faísca: queima de fogos 04 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-queima-de-fogos-05` | Fogo, fogos, CO2, faísca: queima de fogos 05 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-queima-de-fogos-cinematico` | Fogo, fogos, CO2, faísca: queima de fogos cinematico | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-queima-de-fogos-cinematico-02` | Fogo, fogos, CO2, faísca: queima de fogos cinematico 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-queima-de-fogos-cinematico-03` | Fogo, fogos, CO2, faísca: queima de fogos cinematico 03 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-queima-de-fogos-cinematico-04` | Fogo, fogos, CO2, faísca: queima de fogos cinematico 04 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-queima-de-fogos-cinematico-05` | Fogo, fogos, CO2, faísca: queima de fogos cinematico 05 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-queima-de-fogos-curta` | Fogo, fogos, CO2, faísca: queima de fogos curta | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:fogo-queima-de-fogos-grande` | Fogo, fogos, CO2, faísca: queima de fogos grande | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-rapido-jato` | Fogo, fogos, CO2, faísca: fogo rapido jato | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-rojao` | Fogo, fogos, CO2, faísca: rojao | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-tiro-unico` | Fogo, fogos, CO2, faísca: fogo tiro unico | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:fogo-tiro-unico-02` | Fogo, fogos, CO2, faísca: fogo tiro unico 02 | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:natureza-agua-corrente-em-pedra` | Som de natureza: agua corrente em pedra | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-agua-onda` | Som de natureza: agua onda | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:natureza-andar-sobre-folhas-secas` | Som de natureza: andar sobre folhas secas | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-andar-sobre-galhos` | Som de natureza: andar sobre galhos | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-barulho-sujeira` | Som de natureza: barulho sujeira | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-bater-de-asas` | Som de natureza: bater de asas | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-chuvoso-trovao` | Som de natureza: chuvoso trovao | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-fogueira` | Som de natureza: fogueira | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:natureza-folhas-secas` | Som de natureza: folhas secas | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-galhos-quebrando-lentos` | Som de natureza: galhos quebrando lentos | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-grilo` | Som de natureza: grilo | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-mergulho-agua` | Som de natureza: mergulho agua | Som › Efeitos sonoros › Ambiente e natureza |  | intermediário | pack |
| `video:som:natureza-passaros` | Som de natureza: passaros | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-passaros-cantando` | Som de natureza: passaros cantando | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-passaros-floresta` | Som de natureza: passaros floresta | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-passaros-tropicais-ao-amanhecer` | Som de natureza: passaros tropicais ao amanhecer | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-perto-de-estrada` | Som de natureza: perto de estrada | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-praia` | Som de natureza: praia | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-praia-02` | Som de natureza: praia 02 | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-riacho-com-folhagem` | Som de natureza: riacho com folhagem | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-rio` | Som de natureza: rio | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-trovao-com-chuva-forte` | Som de natureza: trovao com chuva forte | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-vento-forte-entre-arvores` | Som de natureza: vento forte entre arvores | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:natureza-vento-nas-montanhas` | Som de natureza: vento nas montanhas | Som › Efeitos sonoros › Ambiente e natureza |  | completo | pack |
| `video:som:caixa-registradora` | Dinheiro, venda, preço · caixa registradora | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:camera-cartoon-shutter` | Obturador de câmera: cartoon shutter | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-cartoon-shutter-02` | Obturador de câmera: cartoon shutter 02 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-cartoon-shutter-03` | Obturador de câmera: cartoon shutter 03 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-digital-camera` | Obturador de câmera: digital camera | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-digital-camera-02` | Obturador de câmera: digital camera 02 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-digital-camera-03` | Obturador de câmera: digital camera 03 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-digital-camera-04` | Obturador de câmera: digital camera 04 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-digital-camera-05` | Obturador de câmera: digital camera 05 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-digital-camera-06` | Obturador de câmera: digital camera 06 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-camera` | Obturador de câmera: shutter camera | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-camera-02` | Obturador de câmera: shutter camera 02 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-camera-03` | Obturador de câmera: shutter camera 03 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-camera-04` | Obturador de câmera: shutter camera 04 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-camera-05` | Obturador de câmera: shutter camera 05 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-camera-06` | Obturador de câmera: shutter camera 06 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-camera-07` | Obturador de câmera: shutter camera 07 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-camera-08` | Obturador de câmera: shutter camera 08 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-camera-09` | Obturador de câmera: shutter camera 09 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-camera-10` | Obturador de câmera: shutter camera 10 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-camera-11` | Obturador de câmera: shutter camera 11 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-camera-12` | Obturador de câmera: shutter camera 12 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-camera-13` | Obturador de câmera: shutter camera 13 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-camera-14` | Obturador de câmera: shutter camera 14 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-camera-15` | Obturador de câmera: shutter camera 15 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-camera-16` | Obturador de câmera: shutter camera 16 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-camera-17` | Obturador de câmera: shutter camera 17 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-vintage` | Obturador de câmera: shutter vintage | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-vintage-02` | Obturador de câmera: shutter vintage 02 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-vintage-03` | Obturador de câmera: shutter vintage 03 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-vintage-04` | Obturador de câmera: shutter vintage 04 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-vintage-05` | Obturador de câmera: shutter vintage 05 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-vintage-06` | Obturador de câmera: shutter vintage 06 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-vintage-07` | Obturador de câmera: shutter vintage 07 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-vintage-08` | Obturador de câmera: shutter vintage 08 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-vintage-09` | Obturador de câmera: shutter vintage 09 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-vintage-10` | Obturador de câmera: shutter vintage 10 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-vintage-11` | Obturador de câmera: shutter vintage 11 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-vintage-12` | Obturador de câmera: shutter vintage 12 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:camera-shutter-vintage-13` | Obturador de câmera: shutter vintage 13 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:contagem-bip` | Tique de contador · contagem bip | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:foley-detalhe-35mm-projetor-de-filme` | Foley de detalhe: 35mm projetor de filme | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-detalhe-abrindo-lata` | Foley de detalhe: abrindo lata | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-detalhe-andando-lento-carpete` | Foley de detalhe: andando lento carpete | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-detalhe-aviao-decolando` | Foley de detalhe: aviao decolando | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-detalhe-bebedouro` | Foley de detalhe: bebedouro | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-detalhe-bebendo-bebida` | Foley de detalhe: bebendo bebida | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-detalhe-chacoalhando-mix` | Foley de detalhe: chacoalhando mix | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-detalhe-clique-mouse` | Foley de detalhe: clique mouse | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-detalhe-corda-cabo` | Foley de detalhe: corda cabo | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-detalhe-corda-cabo-02` | Foley de detalhe: corda cabo 02 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-detalhe-curto` | Foley de detalhe: curto | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-detalhe-digitacao-digital-holograma` | Foley de detalhe: digitacao digital holograma | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-detalhe-gelo-copo-vidro` | Foley de detalhe: gelo copo vidro | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-detalhe-gelo-raspando` | Foley de detalhe: gelo raspando | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-detalhe-lapis-escrevendo` | Foley de detalhe: lapis escrevendo | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-detalhe-liquido-bebida` | Foley de detalhe: liquido bebida | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-detalhe-maquina-de-gelo` | Foley de detalhe: maquina de gelo | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-detalhe-motor-jetski` | Foley de detalhe: motor jetski | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-detalhe-passos-madeira` | Foley de detalhe: passos madeira | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-detalhe-radio-entrando-na-frequencia` | Foley de detalhe: radio entrando na frequencia | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-detalhe-radio-entrando-na-frequencia-02` | Foley de detalhe: radio entrando na frequencia 02 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-detalhe-rebobinando-dj` | Foley de detalhe: rebobinando dj | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-detalhe-splash-na-agua` | Foley de detalhe: splash na agua | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-detalhe-splash-na-agua-02` | Foley de detalhe: splash na agua 02 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-detalhe-spray-de-grama` | Foley de detalhe: spray de grama | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-detalhe-teclado-digitando` | Foley de detalhe: teclado digitando | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-detalhe-teclado-digitando-02` | Foley de detalhe: teclado digitando 02 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-detalhe-teclado-digitando-03` | Foley de detalhe: teclado digitando 03 | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-detalhe-teclado-gamer` | Foley de detalhe: teclado gamer | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-detalhe-teclado-gamer-02` | Foley de detalhe: teclado gamer 02 | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-detalhe-walkie-talkie` | Foley de detalhe: walkie talkie | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-dia-a-dia-abrindo-porta` | Som do dia a dia: abrindo porta | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-dia-a-dia-abrindo-porta-02` | Som do dia a dia: abrindo porta 02 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-dia-a-dia-batendo-na-porta` | Som do dia a dia: batendo na porta | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-dia-a-dia-porta-velha-batendo` | Som do dia a dia: porta velha batendo | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-dia-a-dia-tecido-pano` | Som do dia a dia: tecido pano | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-dia-a-dia-tecido-pano-02` | Som do dia a dia: tecido pano 02 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-dia-a-dia-tecido-pano-03` | Som do dia a dia: tecido pano 03 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-dia-a-dia-tecido-pano-04` | Som do dia a dia: tecido pano 04 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-dia-a-dia-tecido-pano-05` | Som do dia a dia: tecido pano 05 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-dia-a-dia-tecido-pano-06` | Som do dia a dia: tecido pano 06 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-dia-a-dia-tecido-pano-07` | Som do dia a dia: tecido pano 07 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-dia-a-dia-tecido-pano-08` | Som do dia a dia: tecido pano 08 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-pessoas-batida-coracao-lento` | Pessoas (grito, risada, plateia, coração): batida coracao lento | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-pessoas-batida-coracao-rapida` | Pessoas (grito, risada, plateia, coração): batida coracao rapida | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-pessoas-batidas-coracao` | Pessoas (grito, risada, plateia, coração): batidas coracao | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-pessoas-beijo` | Pessoas (grito, risada, plateia, coração): beijo | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-pessoas-estadio` | Pessoas (grito, risada, plateia, coração): estadio | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-pessoas-garotas-adolescentes` | Pessoas (grito, risada, plateia, coração): garotas adolescentes | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-pessoas-gritaria-show` | Pessoas (grito, risada, plateia, coração): gritaria show | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-pessoas-gritaria-showl` | Pessoas (grito, risada, plateia, coração): gritaria showl | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-pessoas-grito-homem` | Pessoas (grito, risada, plateia, coração): grito homem | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-pessoas-grito-homens` | Pessoas (grito, risada, plateia, coração): grito homens | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-pessoas-grito-maluco` | Pessoas (grito, risada, plateia, coração): grito maluco | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-pessoas-grito-meninas` | Pessoas (grito, risada, plateia, coração): grito meninas | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-pessoas-grito-mulher` | Pessoas (grito, risada, plateia, coração): grito mulher | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-pessoas-grito-mulher-02` | Pessoas (grito, risada, plateia, coração): grito mulher 02 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-pessoas-grito-mulher-03` | Pessoas (grito, risada, plateia, coração): grito mulher 03 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-pessoas-grito-publico` | Pessoas (grito, risada, plateia, coração): grito publico | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-pessoas-gritos-comemorando` | Pessoas (grito, risada, plateia, coração): gritos comemorando | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-pessoas-gritos-comemorando-02` | Pessoas (grito, risada, plateia, coração): gritos comemorando 02 | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-pessoas-respiro-homem` | Pessoas (grito, risada, plateia, coração): respiro homem | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-pessoas-respiro-mulher` | Pessoas (grito, risada, plateia, coração): respiro mulher | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-pessoas-risada-aplauso` | Pessoas (grito, risada, plateia, coração): risada aplauso | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-pessoas-risada-feminina` | Pessoas (grito, risada, plateia, coração): risada feminina | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-veiculo-carro-gt-passando-em-curva-fechada` | Carro, moto, avião: carro gt passando em curva fechada | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-veiculo-carro-passando-com-whoosh` | Carro, moto, avião: carro passando com whoosh | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-veiculo-carro-passando-rapido-esquerda-para-direita` | Carro, moto, avião: carro passando rapido esquerda para direita | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-veiculo-derrapagem-de-pneus-e-partida` | Carro, moto, avião: derrapagem de pneus e partida | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-veiculo-empilhadeira-ligando-e-partindo` | Carro, moto, avião: empilhadeira ligando e partindo | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-veiculo-interior-de-carro-em-transito` | Carro, moto, avião: interior de carro em transito | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-veiculo-moto-passando-da-esquerda-para-direita` | Carro, moto, avião: moto passando da esquerda para direita | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-veiculo-motor-de-porsche-911-em-marcha-e-acelerando` | Carro, moto, avião: motor de porsche 911 em marcha e acelerando | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-veiculo-motor-de-tesla-em-movimento` | Carro, moto, avião: motor de tesla em movimento | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-veiculo-mustang-68-ligar-dirigir-e-desligar` | Carro, moto, avião: mustang 68 ligar dirigir e desligar | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-veiculo-porsche-977-passando-rapido-com-giro` | Carro, moto, avião: porsche 977 passando rapido com giro | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-veiculo-sirene-classica-de-policia` | Carro, moto, avião: sirene classica de policia | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-veiculo-skoda-favorit-ligando-e-acelerando` | Carro, moto, avião: skoda favorit ligando e acelerando | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:foley-veiculo-transito-motor-de-scooter-passando` | Carro, moto, avião: transito motor de scooter passando | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:foley-veiculo-volkswagen-golf-passando-externamente` | Carro, moto, avião: volkswagen golf passando externamente | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:fs-132169-cha-ching-1` | Dinheiro, venda, preço · fs 132169 cha ching 1 | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-144418-store-scanner-beep` | Dinheiro, venda, preço · fs 144418 store scanner beep | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-170229-camera-shutter` | Foto · fs 170229 camera shutter | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-184438-cash-register-fake` | Dinheiro, venda, preço · fs 184438 cash register fake | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-188033-ticking-clock` | Relógio, cronômetro · fs 188033 ticking clock | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-209578-cash-register-purchase` | Dinheiro, venda, preço · fs 209578 cash register purchase | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-211247-scribble` | Lápis ou caneta escrevendo · fs 211247 scribble | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-233049-chalk` | Lápis ou caneta escrevendo · fs 233049 chalk | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-257518-scribble-short` | Lápis ou caneta escrevendo · fs 257518 scribble short | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-275802-ticking-stopwatch-dry` | Relógio, cronômetro · fs 275802 ticking stopwatch dry | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-326961-pen-signature-signing-2` | Lápis ou caneta escrevendo · fs 326961 pen signature signing 2 | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-351304-cha-ching` | Dinheiro, venda, preço · fs 351304 cha ching | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-352430-scribbling` | Lápis ou caneta escrevendo · fs 352430 scribbling | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-398489-writing-chalk-set-down-01` | Lápis ou caneta escrevendo · fs 398489 writing chalk set down 01 | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-412750-ticking-of-the-clock-02` | Relógio, cronômetro · fs 412750 ticking of the clock 02 | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-431588-iphone-camera-capture` | Foto · fs 431588 iphone camera capture | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-447761-synthetic-shot-timer` | Relógio, cronômetro · fs 447761 synthetic shot timer | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-447925-write-draw-with-chalk-on-board` | Lápis ou caneta escrevendo · fs 447925 write draw with chalk on board | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-455511-ios-camera-flash` | Foto · fs 455511 ios camera flash | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-524004-draw` | Lápis ou caneta escrevendo · fs 524004 draw | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-61059-350d-shutter` | Foto · fs 61059 350d shutter | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-667399-scribble` | Lápis ou caneta escrevendo · fs 667399 scribble | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-668985-stopwatch-beep` | Relógio, cronômetro · fs 668985 stopwatch beep | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-680825-countdown-start` | Relógio, cronômetro · fs 680825 countdown start | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-761665-pencil-scribble-9` | Lápis ou caneta escrevendo · fs 761665 pencil scribble 9 | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:fs-822704-drawing-with-chalk-01` | Lápis ou caneta escrevendo · fs 822704 drawing with chalk 01 | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:moeda-no-copo` | Dinheiro, venda, preço · moeda no copo | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:papel-sfx-papel-01` | Papel rasgando ou amassando: sfx papel 01 | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:papel-sfx-papel-02` | Papel rasgando ou amassando: sfx papel 02 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-03` | Papel rasgando ou amassando: sfx papel 03 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-04` | Papel rasgando ou amassando: sfx papel 04 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-05` | Papel rasgando ou amassando: sfx papel 05 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-06` | Papel rasgando ou amassando: sfx papel 06 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-07` | Papel rasgando ou amassando: sfx papel 07 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-08` | Papel rasgando ou amassando: sfx papel 08 | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:papel-sfx-papel-09` | Papel rasgando ou amassando: sfx papel 09 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-10` | Papel rasgando ou amassando: sfx papel 10 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-11` | Papel rasgando ou amassando: sfx papel 11 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-12` | Papel rasgando ou amassando: sfx papel 12 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-13` | Papel rasgando ou amassando: sfx papel 13 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-14` | Papel rasgando ou amassando: sfx papel 14 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-15` | Papel rasgando ou amassando: sfx papel 15 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-16` | Papel rasgando ou amassando: sfx papel 16 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-17` | Papel rasgando ou amassando: sfx papel 17 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-18` | Papel rasgando ou amassando: sfx papel 18 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-19` | Papel rasgando ou amassando: sfx papel 19 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-20` | Papel rasgando ou amassando: sfx papel 20 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-21` | Papel rasgando ou amassando: sfx papel 21 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-22` | Papel rasgando ou amassando: sfx papel 22 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-23` | Papel rasgando ou amassando: sfx papel 23 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-24` | Papel rasgando ou amassando: sfx papel 24 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:papel-sfx-papel-25` | Papel rasgando ou amassando: sfx papel 25 | Som › Efeitos sonoros › Dia a dia |  | intermediário | pack |
| `video:som:tempo-relogio-antigo-cinematico` | Relógio cinematográfico: relogio antigo cinematico | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:tempo-relogio-antigo-cinematico-03` | Relógio cinematográfico: relogio antigo cinematico 03 | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:tempo-relogio-antigo-cnematico-02` | Relógio cinematográfico: relogio antigo cnematico 02 | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:tempo-relogio-clock-reverb-short` | Relógio cinematográfico: relogio clock reverb short | Som › Efeitos sonoros › Dia a dia |  | completo | pack |
| `video:som:woven-camera-analog` | Foto · woven camera analog | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:woven-camera-flash` | Foto · woven camera flash | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:woven-camera-shutter-1-shot` | Foto · woven camera shutter 1 shot | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:woven-camera-shutter-8-shots` | Foto · woven camera shutter 8 shots | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:woven-camera-shutter-release` | Foto · woven camera shutter release | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:woven-money-chalking` | Dinheiro, venda, preço · woven money chalking | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:woven-several-coins` | Dinheiro, venda, preço · woven several coins | Som › Efeitos sonoros › Dia a dia |  | simples | pack |
| `video:som:coral-vozes-opera` | Vozes de ópera (coral): vozes opera | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:coral-vozes-opera-02` | Vozes de ópera (coral): vozes opera 02 | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:coral-vozes-opera-03` | Vozes de ópera (coral): vozes opera 03 | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:coral-vozes-opera-04` | Vozes de ópera (coral): vozes opera 04 | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:coral-vozes-opera-05` | Vozes de ópera (coral): vozes opera 05 | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:emocao-angustia-leve-crescente` | Cama curta de emoção: angustia leve crescente | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:emocao-ansiedade-crescente` | Cama curta de emoção: ansiedade crescente | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:emocao-calma-profunda` | Cama curta de emoção: calma profunda | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:emocao-cinematic-drama` | Cama curta de emoção: cinematic drama | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:emocao-clareza-emocional` | Cama curta de emoção: clareza emocional | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:emocao-clareza-emocional-feliz` | Cama curta de emoção: clareza emocional feliz | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:emocao-conexao-interna` | Cama curta de emoção: conexao interna | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:emocao-dramaticidade-intensa` | Cama curta de emoção: dramaticidade intensa | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:emocao-expectativa-subjetiva` | Cama curta de emoção: expectativa subjetiva | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:emocao-felicidade-solida` | Cama curta de emoção: felicidade solida | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:emocao-realizacao-subita` | Cama curta de emoção: realizacao subita | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:emocao-reflexao-profunda` | Cama curta de emoção: reflexao profunda | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:emocao-suspense-grave` | Cama curta de emoção: suspense grave | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:emocao-suspense-intenso` | Cama curta de emoção: suspense intenso | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:emocao-suspense-medio` | Cama curta de emoção: suspense medio | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:emocao-suspense-silencioso` | Cama curta de emoção: suspense silencioso | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:emocao-tensao-crescente-fino` | Cama curta de emoção: tensao crescente fino | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:emocao-tensao-subjetiva` | Cama curta de emoção: tensao subjetiva | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:epico-drama-longo-epico` | Trecho épico (trilha curta de trailer): drama longo epico | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:epico-dramatic-hit` | Trecho épico (trilha curta de trailer): dramatic hit | Som › Efeitos sonoros › Emoção e épico |  | intermediário | pack |
| `video:som:epico-trilha-epica` | Trecho épico (trilha curta de trailer): trilha epica | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:epico-trilha-epica-02` | Trecho épico (trilha curta de trailer): trilha epica 02 | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:epico-trilha-epica-03` | Trecho épico (trilha curta de trailer): trilha epica 03 | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:epico-trilha-epica-04` | Trecho épico (trilha curta de trailer): trilha epica 04 | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:epico-trilha-epica-intensa` | Trecho épico (trilha curta de trailer): trilha epica intensa | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:epico-trilha-epica-intensa-02` | Trecho épico (trilha curta de trailer): trilha epica intensa 02 | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:epico-trilha-epica-intensa-03` | Trecho épico (trilha curta de trailer): trilha epica intensa 03 | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:epico-trilha-epica-intensa-04` | Trecho épico (trilha curta de trailer): trilha epica intensa 04 | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:epico-trilha-epica-intensa-05` | Trecho épico (trilha curta de trailer): trilha epica intensa 05 | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:filme-warp-sfx-03` | Som de filme e projetor (warp): warp sfx 03 | Som › Efeitos sonoros › Emoção e épico |  | intermediário | pack |
| `video:som:filme-warp-sfx-06` | Som de filme e projetor (warp): warp sfx 06 | Som › Efeitos sonoros › Emoção e épico |  | intermediário | pack |
| `video:som:filme-warp-sfx-08` | Som de filme e projetor (warp): warp sfx 08 | Som › Efeitos sonoros › Emoção e épico |  | intermediário | pack |
| `video:som:fs-150505-huh-vocal` | Dúvida · fs 150505 huh vocal | Som › Efeitos sonoros › Emoção e épico |  | simples | pack |
| `video:som:fs-170768-hmm-question` | Dúvida · fs 170768 hmm question | Som › Efeitos sonoros › Emoção e épico |  | simples | pack |
| `video:som:fs-170779-onehmm-question` | Dúvida · fs 170779 onehmm question | Som › Efeitos sonoros › Emoção e épico |  | simples | pack |
| `video:som:fs-323527-confused-what` | Dúvida · fs 323527 confused what | Som › Efeitos sonoros › Emoção e épico |  | simples | pack |
| `video:som:fs-399093-8bit-question-mark` | Dúvida · fs 399093 8bit question mark | Som › Efeitos sonoros › Emoção e épico |  | simples | pack |
| `video:som:fs-471205-question-noise` | Dúvida · fs 471205 question noise | Som › Efeitos sonoros › Emoção e épico |  | simples | pack |
| `video:som:fs-519112-approving-hm` | Dúvida · fs 519112 approving hm | Som › Efeitos sonoros › Emoção e épico |  | simples | pack |
| `video:som:susto-jumpscare` | Jump scare: jumpscare | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:susto-jumpscare-02` | Jump scare: jumpscare 02 | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:susto-jumpscare-03` | Jump scare: jumpscare 03 | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:susto-jumpscare-04` | Jump scare: jumpscare 04 | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:susto-jumpscare-medo-terror` | Jump scare: jumpscare medo terror | Som › Efeitos sonoros › Emoção e épico |  | intermediário | pack |
| `video:som:tonal-flauta-c-maior-suave` | Nota musical em tom: flauta c maior suave | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-flauta-c-menor` | Nota musical em tom: flauta c menor | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-flauta-g-menor` | Nota musical em tom: flauta g menor | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-piano-am-longo` | Nota musical em tom: piano am longo | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-piano-c-menor-reflexivo` | Nota musical em tom: piano c menor reflexivo | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-piano-do-sustentado` | Nota musical em tom: piano do sustentado | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-piano-em-cinematico` | Nota musical em tom: piano em cinematico | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-piano-f-maior-expansivo` | Nota musical em tom: piano f maior expansivo | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-piano-f-menor-agressivo` | Nota musical em tom: piano f menor agressivo | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-piano-g-maior-abertura` | Nota musical em tom: piano g maior abertura | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-piano-g-menor-suave` | Nota musical em tom: piano g menor suave | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-piano-re-sustentado` | Nota musical em tom: piano re sustentado | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-violao-am` | Nota musical em tom: violao am | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-violao-b-menor` | Nota musical em tom: violao b menor | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-violao-c-arranjo` | Nota musical em tom: violao c arranjo | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-violao-c-maior` | Nota musical em tom: violao c maior | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-violao-c-maior-sustentado` | Nota musical em tom: violao c maior sustentado | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-violao-d-menor` | Nota musical em tom: violao d menor | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-violao-em-leve` | Nota musical em tom: violao em leve | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-violao-f-maior-acorde-aberto` | Nota musical em tom: violao f maior acorde aberto | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-violao-g-maior` | Nota musical em tom: violao g maior | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-violao-re-maior-cinematico` | Nota musical em tom: violao re maior cinematico | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-violao-sol-menor` | Nota musical em tom: violao sol menor | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-violino-am-arpejo` | Nota musical em tom: violino am arpejo | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-violino-e-menor` | Nota musical em tom: violino e menor | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-violino-em-suave` | Nota musical em tom: violino em suave | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-violino-g-maior-sustentado` | Nota musical em tom: violino g maior sustentado | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-violoncelo-do-maior-suave` | Nota musical em tom: violoncelo do maior suave | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:tonal-violoncelo-grave-sustenido` | Nota musical em tom: violoncelo grave sustenido | Som › Efeitos sonoros › Emoção e épico |  | completo | pack |
| `video:som:woven-applause` | Aplausos · woven applause | Som › Efeitos sonoros › Emoção e épico |  | simples | pack |
| `video:som:woven-cheers-and-applause` | Aplausos · woven cheers and applause | Som › Efeitos sonoros › Emoção e épico |  | simples | pack |
| `video:som:woven-female-gasp` | Reação de susto · woven female gasp | Som › Efeitos sonoros › Emoção e épico |  | simples | pack |
| `video:som:woven-frog-ribbit` | Bicho (sapo) · woven frog ribbit | Som › Efeitos sonoros › Emoção e épico |  | simples | pack |
| `video:som:woven-male-gasp` | Reação de susto · woven male gasp | Som › Efeitos sonoros › Emoção e épico |  | simples | pack |
| `video:som:acervo-impacto-1` | Impacto · acervo impacto-1 | Som › Efeitos sonoros › Impacto |  | simples | pack |
| `video:som:acervo-impacto-2` | Impacto · acervo impacto-2 | Som › Efeitos sonoros › Impacto |  | simples | pack |
| `video:som:acervo-impacto-3` | Impacto · acervo impacto-3 | Som › Efeitos sonoros › Impacto |  | simples | pack |
| `video:som:acervo-impacto-4` | Impacto · acervo impacto-4 | Som › Efeitos sonoros › Impacto |  | simples | pack |
| `video:som:batida-metal` | Batida forte · batida metal | Som › Efeitos sonoros › Impacto |  | simples | pack |
| `video:som:estalo-dedos` | Estalar de dedos · estalo dedos | Som › Efeitos sonoros › Impacto |  | simples | pack |
| `video:som:fs-348242-punch-boxing-03` | Batida forte · fs 348242 punch boxing 03 | Som › Efeitos sonoros › Impacto |  | simples | pack |
| `video:som:fs-348243-punch-boxing-02` | Batida forte · fs 348243 punch boxing 02 | Som › Efeitos sonoros › Impacto |  | simples | pack |
| `video:som:fs-428073-sub-drop-smooth` | Batida forte · fs 428073 sub drop smooth | Som › Efeitos sonoros › Impacto |  | simples | pack |
| `video:som:fs-475005-synth-bass-drop-impact` | Batida forte · fs 475005 synth bass drop impact | Som › Efeitos sonoros › Impacto |  | simples | pack |
| `video:som:impacto-cinematic-hit` | Batida forte, cinematográfica: cinematic hit | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematic-impact` | Batida forte, cinematográfica: cinematic impact | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematic-impacto` | Batida forte, cinematográfica: cinematic impacto | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematic-impacto-02` | Batida forte, cinematográfica: cinematic impacto 02 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematic-impacto-03` | Batida forte, cinematográfica: cinematic impacto 03 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematic-impacto-04` | Batida forte, cinematográfica: cinematic impacto 04 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematic-impacto-05` | Batida forte, cinematográfica: cinematic impacto 05 | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:impacto-cinematic-impacto-06` | Batida forte, cinematográfica: cinematic impacto 06 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematic-impacto-07` | Batida forte, cinematográfica: cinematic impacto 07 | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:impacto-cinematic-impacto-08` | Batida forte, cinematográfica: cinematic impacto 08 | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:impacto-cinematichits-pro-01` | Batida forte, cinematográfica: cinematichits pro 01 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematichits-pro-02` | Batida forte, cinematográfica: cinematichits pro 02 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematichits-pro-03` | Batida forte, cinematográfica: cinematichits pro 03 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematichits-pro-04` | Batida forte, cinematográfica: cinematichits pro 04 | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:impacto-cinematichits-pro-05` | Batida forte, cinematográfica: cinematichits pro 05 | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:impacto-cinematichits-pro-06` | Batida forte, cinematográfica: cinematichits pro 06 | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:impacto-cinematichits-pro-07` | Batida forte, cinematográfica: cinematichits pro 07 | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:impacto-cinematichits-pro-08` | Batida forte, cinematográfica: cinematichits pro 08 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematichits-pro-09` | Batida forte, cinematográfica: cinematichits pro 09 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematichits-pro-10` | Batida forte, cinematográfica: cinematichits pro 10 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematichits-pro-11` | Batida forte, cinematográfica: cinematichits pro 11 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematichits-pro-12` | Batida forte, cinematográfica: cinematichits pro 12 | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:impacto-cinematichits-pro-13` | Batida forte, cinematográfica: cinematichits pro 13 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematichits-pro-14` | Batida forte, cinematográfica: cinematichits pro 14 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematichits-pro-15` | Batida forte, cinematográfica: cinematichits pro 15 | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:impacto-cinematichits-pro-16` | Batida forte, cinematográfica: cinematichits pro 16 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematichits-pro-17` | Batida forte, cinematográfica: cinematichits pro 17 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematichits-pro-18` | Batida forte, cinematográfica: cinematichits pro 18 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-cinematichits-pro-19` | Batida forte, cinematográfica: cinematichits pro 19 | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:impacto-cinematichits-pro-20` | Batida forte, cinematográfica: cinematichits pro 20 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-curto` | Batida forte, cinematográfica: impacto curto | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-curto-02` | Batida forte, cinematográfica: impacto curto 02 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-distorcido` | Batida forte, cinematográfica: impacto distorcido | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-distorcido-02` | Batida forte, cinematográfica: impacto distorcido 02 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-distorcido-03` | Batida forte, cinematográfica: impacto distorcido 03 | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:impacto-drum` | Batida forte, cinematográfica: drum | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:impacto-epico` | Batida forte, cinematográfica: impacto epico | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-explosao` | Batida forte, cinematográfica: explosao | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-grave` | Batida forte, cinematográfica: impacto grave | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hard-impact` | Batida forte, cinematográfica: hard impact | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hard-impact-new` | Batida forte, cinematográfica: hard impact new | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:impacto-hard-impact-reverb-resonant` | Batida forte, cinematográfica: hard impact reverb resonant | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hit` | Batida forte, cinematográfica: impacto hit | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hit-02` | Batida forte, cinematográfica: impacto hit 02 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hit-03` | Batida forte, cinematográfica: impacto hit 03 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hit-04` | Batida forte, cinematográfica: impacto hit 04 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hit-05` | Batida forte, cinematográfica: impacto hit 05 | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:impacto-hit-06` | Batida forte, cinematográfica: impacto hit 06 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hit-impact-trailer` | Batida forte, cinematográfica: hit impact trailer | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hit-orquestra-epico` | Batida forte, cinematográfica: hit orquestra epico | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hits-cinematico` | Batida forte, cinematográfica: hits cinematico | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hits-cinematico-02` | Batida forte, cinematográfica: hits cinematico 02 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hits-cinematico-03` | Batida forte, cinematográfica: hits cinematico 03 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hits-grave-digital` | Batida forte, cinematográfica: hits grave digital | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hits-grave-digital-02` | Batida forte, cinematográfica: hits grave digital 02 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hits-rapido` | Batida forte, cinematográfica: hits rapido | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hits-rapido-02` | Batida forte, cinematográfica: hits rapido 02 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hits-rapido-03` | Batida forte, cinematográfica: hits rapido 03 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hits-sino-agudo` | Batida forte, cinematográfica: hits sino agudo | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hits-sino-agudo-02` | Batida forte, cinematográfica: hits sino agudo 02 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hits-sino-profundo` | Batida forte, cinematográfica: hits sino profundo | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hits-sino-scifi` | Batida forte, cinematográfica: hits sino scifi | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hits-sino-scifi-02` | Batida forte, cinematográfica: hits sino scifi 02 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hits-sino-scifi-03` | Batida forte, cinematográfica: hits sino scifi 03 | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hits-sombrio` | Batida forte, cinematográfica: hits sombrio | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hits-tonal` | Batida forte, cinematográfica: hits tonal | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-hits-vibrante` | Batida forte, cinematográfica: hits vibrante | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-impact-bass` | Batida forte, cinematográfica: impact bass | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:impacto-impact-sino` | Batida forte, cinematográfica: impact sino | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-impact-strike-reverb` | Batida forte, cinematográfica: impact strike reverb | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-impact-trailer` | Batida forte, cinematográfica: impact trailer | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-sub-impact-trailer` | Batida forte, cinematográfica: sub impact trailer | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:impacto-tambor-cinematic-hit` | Batida forte, cinematográfica: tambor cinematic hit | Som › Efeitos sonoros › Impacto |  | completo | pack |
| `video:som:kenney-impacto-1` | Batida forte · kenney impacto 1 | Som › Efeitos sonoros › Impacto |  | simples | pack |
| `video:som:kenney-impacto-2` | Batida forte · kenney impacto 2 | Som › Efeitos sonoros › Impacto |  | simples | pack |
| `video:som:kenney-impacto-3` | Batida forte · kenney impacto 3 | Som › Efeitos sonoros › Impacto |  | simples | pack |
| `video:som:kenney-impacto-4` | Batida forte · kenney impacto 4 | Som › Efeitos sonoros › Impacto |  | simples | pack |
| `video:som:punch-01-glitch` | Glitch, disco, atrito, impacto curto: 01 glitch | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:punch-02-glitch` | Glitch, disco, atrito, impacto curto: 02 glitch | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:punch-03-glitch` | Glitch, disco, atrito, impacto curto: 03 glitch | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:punch-04-friction` | Glitch, disco, atrito, impacto curto: 04 friction | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:punch-05-grunge-record` | Glitch, disco, atrito, impacto curto: 05 grunge record | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:punch-06-grunge-record` | Glitch, disco, atrito, impacto curto: 06 grunge record | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:punch-07-grunge-record` | Glitch, disco, atrito, impacto curto: 07 grunge record | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:punch-08-grunge-record` | Glitch, disco, atrito, impacto curto: 08 grunge record | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:punch-09-grunge-record` | Glitch, disco, atrito, impacto curto: 09 grunge record | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:punch-10-grunge-record` | Glitch, disco, atrito, impacto curto: 10 grunge record | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:punch-11-impact` | Glitch, disco, atrito, impacto curto: 11 impact | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:punch-12-impact` | Glitch, disco, atrito, impacto curto: 12 impact | Som › Efeitos sonoros › Impacto |  | intermediário | pack |
| `video:som:woven-base-drop` | Batida forte · woven base drop | Som › Efeitos sonoros › Impacto |  | simples | pack |
| `video:som:woven-bass-impact` | Batida forte · woven bass impact | Som › Efeitos sonoros › Impacto |  | simples | pack |
| `video:som:woven-dull-thud` | Batida forte · woven dull thud | Som › Efeitos sonoros › Impacto |  | simples | pack |
| `video:som:woven-explosion` | Batida forte · woven explosion | Som › Efeitos sonoros › Impacto |  | simples | pack |
| `video:som:acervo-blip-1` | Bipe · acervo blip-1 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-blip-2` | Bipe · acervo blip-2 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-blip-3` | Bipe · acervo blip-3 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-blip-4` | Bipe · acervo blip-4 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-brilho-1` | Brilho · acervo brilho-1 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-brilho-2` | Brilho · acervo brilho-2 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-click-1` | Clique · acervo click-1 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-click-2` | Clique · acervo click-2 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-click-3` | Clique · acervo click-3 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-click-4` | Clique · acervo click-4 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-ding-1` | Ding · acervo ding-1 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-ding-2` | Ding · acervo ding-2 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-ding-3` | Ding · acervo ding-3 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-ding-4` | Ding · acervo ding-4 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-erro-1` | Erro · acervo erro-1 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-erro-2` | Erro · acervo erro-2 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-glitch-1` | Glitch · acervo glitch-1 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-glitch-2` | Glitch · acervo glitch-2 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-glitch-3` | Glitch · acervo glitch-3 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-glitch-4` | Glitch · acervo glitch-4 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-pop-1` | Pop · acervo pop-1 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-pop-2` | Pop · acervo pop-2 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-toque-1` | Toque · acervo toque-1 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-toque-2` | Toque · acervo toque-2 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:clique-futurista-click` | Clique de interface: futurista click | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:clique-futurista-click-02` | Clique de interface: futurista click 02 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:clique-futurista-click-03` | Clique de interface: futurista click 03 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:clique-futurista-click-04` | Clique de interface: futurista click 04 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:clique-futurista-click-05` | Clique de interface: futurista click 05 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:clique-futurista-click-06` | Clique de interface: futurista click 06 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:clique-futurista-click-07` | Clique de interface: futurista click 07 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:clique-futurista-click-08` | Clique de interface: futurista click 08 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:clique-futurista-click-09` | Clique de interface: futurista click 09 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:clique-futurista-click-10` | Clique de interface: futurista click 10 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:clique-interruptor` | Clique de botão ou mouse · clique interruptor | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:clique-mouse` | Clique de botão ou mouse · clique mouse | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:clique-ui-interface` | Clique de interface: ui interface | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:clique-ui-interface-02` | Clique de interface: ui interface 02 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:clique-ui-interface-03` | Clique de interface: ui interface 03 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:clique-ui-interface-04` | Clique de interface: ui interface 04 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:clique-ui-interface-05` | Clique de interface: ui interface 05 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:clique-ui-interface-06` | Clique de interface: ui interface 06 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:clique-ui-interface-07` | Clique de interface: ui interface 07 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:engrenagem` | Mecanismo, engrenagem · engrenagem | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-113986-chatton` | Mensagem enviada ou recebida · fs 113986 chatton | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-116779-ringing-bell-happy` | Sino curto de acerto ou chegada · fs 116779 ringing bell happy | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-156340-snapcracklepop` | Falha digital · fs 156340 snapcracklepop | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-169085-disco-clap` | Notificação · fs 169085 disco clap | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-202230-pop-sound` | Algo aparece na tela · fs 202230 pop sound | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-220208-click-pop-two-part` | Algo aparece na tela · fs 220208 click pop two part | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-221091-cartoon-pop-or-drip` | Algo aparece na tela · fs 221091 cartoon pop or drip | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-2314-glitch096` | Falha digital · fs 2314 glitch096 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-243701-correct` | Sino curto de acerto ou chegada · fs 243701 correct | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-245646-cartoon-pop-distorted` | Algo aparece na tela · fs 245646 cartoon pop distorted | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-258269-mouth-pop` | Algo aparece na tela · fs 258269 mouth pop | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-268108-button-tick` | Clique de botão ou mouse · fs 268108 button tick | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-332711-glitch` | Falha digital · fs 332711 glitch | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-347544-mouse-click-sounds` | Digitação · fs 347544 mouse click sounds | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-361247-sci-fi-warning-beep` | Erro leve · fs 361247 sci fi warning beep | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-361263-8-bit-correct-answer` | Deu certo · fs 361263 8 bit correct answer | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-361564-ding-dong` | Sino curto de acerto ou chegada · fs 361564 ding dong | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-392624-champagne-cork` | Algo aparece na tela · fs 392624 champagne cork | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-401542-pop-sound` | Algo aparece na tela · fs 401542 pop sound | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-416777-digital-typing` | Digitação · fs 416777 digital typing | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-419023-acess-denied-buzz` | Erro leve · fs 419023 acess denied buzz | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-421002-correct` | Deu certo · fs 421002 correct | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-429677-bleep` | Falha digital · fs 429677 bleep | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-431532-popping` | Algo aparece na tela · fs 431532 popping | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-445978-error-signal-2` | Erro leve · fs 445978 error signal 2 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-447909-keyboard-typing` | Digitação · fs 447909 keyboard typing | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-447910-plop` | Algo aparece na tela · fs 447910 plop | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-448086-normal-click` | Clique de botão ou mouse · fs 448086 normal click | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-456161-correct` | Deu certo · fs 456161 correct | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-462095-sparkling-star-01` | Brilho, mágica · fs 462095 sparkling star 01 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-467951-ui-button-click` | Algo aparece na tela · fs 467951 ui button click | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-481151-cow-bells-01` | Notificação · fs 481151 cow bells 01 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-506545-pop-02` | Algo aparece na tela · fs 506545 pop 02 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-506546-pop-01` | Algo aparece na tela · fs 506546 pop 01 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-511418-data-reveal-sound` | Digitação · fs 511418 data reveal sound | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-511485-cartoon-wink-magic-sparkle` | Brilho, mágica · fs 511485 cartoon wink magic sparkle | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-528957-correct-answer-that-s-right` | Deu certo · fs 528957 correct answer that s right | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-534104-mouse-click-double-00` | Clique de botão ou mouse · fs 534104 mouse click double 00 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-537061-message-pop-sound` | Algo aparece na tela · fs 537061 message pop sound | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-562292-heal-rpg` | Brilho, mágica · fs 562292 heal rpg | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-571513-soft-notifications-bell-ding-dong` | Notificação · fs 571513 soft notifications bell ding dong | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-592772-message-sound` | Mensagem enviada ou recebida · fs 592772 message sound | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-611113-bell-ding-1` | Sino curto de acerto ou chegada · fs 611113 bell ding 1 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-634690-lil-pip` | Notificação · fs 634690 lil pip | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-669918-the-best-bubble-pop-sound-for-game-and-u` | Algo aparece na tela · fs 669918 the best bubble pop sound for game and u | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-67454-negativebeep` | Erro leve · fs 67454 negativebeep | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-715067-achievement-sparkle` | Brilho, mágica · fs 715067 achievement sparkle | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-760370-message-sent` | Mensagem enviada ou recebida · fs 760370 message sent | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:fs-824189-pop-in-sfx` | Algo aparece na tela · fs 824189 pop in sfx | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:hud-acerto-pop-up` | Som de interface futurista: hud acerto pop up | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:hud-alerta` | Som de interface futurista: hud alerta | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:hud-alerta-intermitente` | Som de interface futurista: hud alerta intermitente | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:hud-beep-grave` | Som de interface futurista: hud beep grave | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:hud-boom` | Som de interface futurista: hud boom | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-boom-fino-crescente` | Som de interface futurista: hud boom fino crescente | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:hud-confirmacao-rapida` | Som de interface futurista: hud confirmacao rapida | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:hud-erro-forte` | Som de interface futurista: hud erro forte | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:hud-erro-pop-up` | Som de interface futurista: hud erro pop up | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:hud-feedback-instantaneo` | Som de interface futurista: hud feedback instantaneo | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:hud-interferencia-drama` | Som de interface futurista: hud interferencia drama | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-lendo-arquivo` | Som de interface futurista: hud lendo arquivo | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:hud-pop-up` | Som de interface futurista: hud pop up | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-pop-up-02` | Som de interface futurista: hud pop up 02 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-pop-up-03` | Som de interface futurista: hud pop up 03 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-pop-up-04` | Som de interface futurista: hud pop up 04 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-pop-up-05` | Som de interface futurista: hud pop up 05 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-pop-up-06` | Som de interface futurista: hud pop up 06 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-pulso-relogio` | Som de interface futurista: hud pulso relogio | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:hud-rise` | Som de interface futurista: hud rise | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:hud-rise-fino-crescente` | Som de interface futurista: hud rise fino crescente | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:hud-rise-relogio` | Som de interface futurista: hud rise relogio | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:hud-scanner-curto` | Som de interface futurista: hud scanner curto | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:hud-sound` | Som de interface futurista: hud sound | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-sound-02` | Som de interface futurista: hud sound 02 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-sound-03` | Som de interface futurista: hud sound 03 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-sound-04` | Som de interface futurista: hud sound 04 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-sound-05` | Som de interface futurista: hud sound 05 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-sound-06` | Som de interface futurista: hud sound 06 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-sound-07` | Som de interface futurista: hud sound 07 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-sound-08` | Som de interface futurista: hud sound 08 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-sound-09` | Som de interface futurista: hud sound 09 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-sound-10` | Som de interface futurista: hud sound 10 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-sound-11` | Som de interface futurista: hud sound 11 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-sound-12` | Som de interface futurista: hud sound 12 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-sound-13` | Som de interface futurista: hud sound 13 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-sound-14` | Som de interface futurista: hud sound 14 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:hud-sound-15` | Som de interface futurista: hud sound 15 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:kenney-blip-1` | Bipe digital curto · kenney blip 1 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-blip-2` | Bipe digital curto · kenney blip 2 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-blip-3` | Bipe digital curto · kenney blip 3 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-blip-4` | Bipe digital curto · kenney blip 4 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-brilho-1` | Brilho, mágica · kenney brilho 1 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-brilho-2` | Brilho, mágica · kenney brilho 2 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-click-1` | Clique de botão ou mouse · kenney click 1 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-click-2` | Clique de botão ou mouse · kenney click 2 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-click-3` | Clique de botão ou mouse · kenney click 3 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-click-4` | Clique de botão ou mouse · kenney click 4 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-ding-1` | Sino curto de acerto ou chegada · kenney ding 1 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-ding-2` | Sino curto de acerto ou chegada · kenney ding 2 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-ding-3` | Sino curto de acerto ou chegada · kenney ding 3 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-ding-4` | Sino curto de acerto ou chegada · kenney ding 4 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-erro-1` | Erro leve · kenney erro 1 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-erro-2` | Erro leve · kenney erro 2 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-glitch-1` | Falha digital · kenney glitch 1 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-glitch-2` | Falha digital · kenney glitch 2 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-glitch-3` | Falha digital · kenney glitch 3 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-glitch-4` | Falha digital · kenney glitch 4 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-pop-1` | Algo aparece na tela · kenney pop 1 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-pop-2` | Algo aparece na tela · kenney pop 2 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-toque-1` | Toque na tela · kenney toque 1 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:kenney-toque-2` | Toque na tela · kenney toque 2 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:notificacao-taca` | Notificação · notificacao taca | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:pop-interface` | Algo aparece na tela · pop interface | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:retro-click-botao-radio-portatil` | Som retrô (TV, VHS, fita, rádio): click botao radio portatil | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-click-de-vcr-gravando` | Som retrô (TV, VHS, fita, rádio): click de vcr gravando | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-desligamento-de-tv-antiga` | Som retrô (TV, VHS, fita, rádio): desligamento de tv antiga | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-desligar-radio-analogico` | Som retrô (TV, VHS, fita, rádio): desligar radio analogico | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-estalo-de-radio-am` | Som retrô (TV, VHS, fita, rádio): estalo de radio am | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-fita-casete` | Som retrô (TV, VHS, fita, rádio): fita casete | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-fita-casete-02` | Som retrô (TV, VHS, fita, rádio): fita casete 02 | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-fita-cassete-enroscando` | Som retrô (TV, VHS, fita, rádio): fita cassete enroscando | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-fita-emperrada` | Som retrô (TV, VHS, fita, rádio): fita emperrada | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-fita-rebobinando` | Som retrô (TV, VHS, fita, rádio): fita rebobinando | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-leitor-de-disco-antigo` | Som retrô (TV, VHS, fita, rádio): leitor de disco antigo | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-radio-antigo-com-chiado` | Som retrô (TV, VHS, fita, rádio): radio antigo com chiado | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-som-de-fita-vhs-rodando` | Som retrô (TV, VHS, fita, rádio): som de fita vhs rodando | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-teclado` | Som retrô (TV, VHS, fita, rádio): teclado | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-teclado-b1` | Som retrô (TV, VHS, fita, rádio): teclado b1 | Som › Efeitos sonoros › Interface |  | intermediário | pack |
| `video:som:retro-teclado-mecanico-anos-90` | Som retrô (TV, VHS, fita, rádio): teclado mecanico anos 90 | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-telefone-antigo` | Som retrô (TV, VHS, fita, rádio): telefone antigo | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-telefone-com-chiado-antigo` | Som retrô (TV, VHS, fita, rádio): telefone com chiado antigo | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-transicao-crescente-textura` | Som retrô (TV, VHS, fita, rádio): transicao crescente textura | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-transmissao-com-chiado-retro` | Som retrô (TV, VHS, fita, rádio): transmissao com chiado retro | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-tv-antiga-canal` | Som retrô (TV, VHS, fita, rádio): tv antiga canal | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-tv-antiga-ligando` | Som retrô (TV, VHS, fita, rádio): tv antiga ligando | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-tv-de-tubo-ligando` | Som retrô (TV, VHS, fita, rádio): tv de tubo ligando | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-tv-falhando` | Som retrô (TV, VHS, fita, rádio): tv falhando | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-tv-fora-do-ar` | Som retrô (TV, VHS, fita, rádio): tv fora do ar | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-tv-fora-do-ar-02` | Som retrô (TV, VHS, fita, rádio): tv fora do ar 02 | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-tv-fora-do-ar-03` | Som retrô (TV, VHS, fita, rádio): tv fora do ar 03 | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-tv-ligando-grave` | Som retrô (TV, VHS, fita, rádio): tv ligando grave | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:retro-zumbido-de-linha-telefonica` | Som retrô (TV, VHS, fita, rádio): zumbido de linha telefonica | Som › Efeitos sonoros › Interface |  | completo | pack |
| `video:som:sucesso-metal` | Deu certo · sucesso metal | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:teclado-digitando` | Digitação · teclado digitando | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:woven-airplane-ding` | Sino curto de acerto ou chegada · woven airplane ding | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:woven-beep-short` | Bipe curto · woven beep short | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:woven-dj-scratch` | Disco arranhando · woven dj scratch | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:woven-elevator-ding` | Sino curto de acerto ou chegada · woven elevator ding | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:woven-glitch-logo` | Falha digital · woven glitch logo | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:woven-keyboard-typing` | Digitação · woven keyboard typing | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:woven-keyboard-typing-realistic` | Digitação · woven keyboard typing realistic | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:woven-message-pop-reply` | Mensagem enviada ou recebida · woven message pop reply | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:woven-mouse-click-1` | Clique de botão ou mouse · woven mouse click 1 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:woven-mouse-click-2` | Clique de botão ou mouse · woven mouse click 2 | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:woven-notification-ding` | Sino curto de acerto ou chegada · woven notification ding | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:woven-pop-hand` | Algo aparece na tela · woven pop hand | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:woven-record-needle-scratch` | Disco arranhando · woven record needle scratch | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:woven-record-scratch` | Disco arranhando · woven record scratch | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:woven-sideways-record-needle` | Disco arranhando · woven sideways record needle | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:woven-tick-sound` | Tique curto · woven tick sound | Som › Efeitos sonoros › Interface |  | simples | pack |
| `video:som:acervo-riser-1` | Subida · acervo riser-1 | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:acervo-riser-2` | Subida · acervo riser-2 | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:acervo-swish-1` | Swish · acervo swish-1 | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:acervo-swish-2` | Swish · acervo swish-2 | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:cauda-reverb-agudo-com-delay` | Cauda de reverb: reverb agudo com delay | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-agudo-esticado` | Cauda de reverb: reverb agudo esticado | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-alto-com-delay` | Cauda de reverb: reverb alto com delay | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-ambiencia-profunda` | Cauda de reverb: reverb ambiencia profunda | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-brilhante-com-delay` | Cauda de reverb: reverb brilhante com delay | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-brilhante-e-curto` | Cauda de reverb: reverb brilhante e curto | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-brilho` | Cauda de reverb: reverb brilho | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:cauda-reverb-brilho-continuo` | Cauda de reverb: reverb brilho continuo | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:cauda-reverb-com-cauda-de-eco` | Cauda de reverb: reverb com cauda de eco | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-curto-com-delay` | Cauda de reverb: reverb curto com delay | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-curto-com-estalo-seco` | Cauda de reverb: reverb curto com estalo seco | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-curto-com-textura` | Cauda de reverb: reverb curto com textura | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-curto-e-opaco` | Cauda de reverb: reverb curto e opaco | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-de-impacto-e-abertura` | Cauda de reverb: reverb de impacto e abertura | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-de-transicao-curta` | Cauda de reverb: reverb de transicao curta | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-distante-e-aberto` | Cauda de reverb: reverb distante e aberto | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-envolvente-e-grave` | Cauda de reverb: reverb envolvente e grave | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-espacial-abrupto` | Cauda de reverb: reverb espacial abrupto | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-espacial-agudo` | Cauda de reverb: reverb espacial agudo | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-espacial-e-abstrato` | Cauda de reverb: reverb espacial e abstrato | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-expandido-espacial` | Cauda de reverb: reverb expandido espacial | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-fantasmagorico-curto` | Cauda de reverb: reverb fantasmagorico curto | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-glitchado-curto` | Cauda de reverb: reverb glitchado curto | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-grave-e-profundo` | Cauda de reverb: reverb grave e profundo | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-grave-expandido` | Cauda de reverb: reverb grave expandido | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-impacto-e-delay` | Cauda de reverb: reverb impacto e delay | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-intenso-e-seco` | Cauda de reverb: reverb intenso e seco | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-lento-com-cauda-longa` | Cauda de reverb: reverb lento com cauda longa | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-metalico-e-agudo` | Cauda de reverb: reverb metalico e agudo | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-profundo-com-eco` | Cauda de reverb: reverb profundo com eco | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-profundo-e-lentificado` | Cauda de reverb: reverb profundo e lentificado | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-prolongado-e-brilhante` | Cauda de reverb: reverb prolongado e brilhante | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-reverso-cinematico` | Cauda de reverb: reverb reverso cinematico | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-robotico-e-seco` | Cauda de reverb: reverb robotico e seco | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-robotico-prolongado` | Cauda de reverb: reverb robotico prolongado | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-seco-com-estalo` | Cauda de reverb: reverb seco com estalo | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-subgrave-longo` | Cauda de reverb: reverb subgrave longo | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-texturizado-e-curto` | Cauda de reverb: reverb texturizado e curto | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:cauda-reverb-vibrante-e-curto` | Cauda de reverb: reverb vibrante e curto | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:fs-127197-fast-simple-chop-5` | Passagem rápida · fs 127197 fast simple chop 5 | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:fs-169867-swoosh` | Passagem rápida · fs 169867 swoosh | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:fs-243400-woosh` | Passagem rápida · fs 243400 woosh | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:fs-332003-whoosh` | Passagem rápida · fs 332003 whoosh | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:fs-346373-throwing-whip-effect` | Passagem rápida · fs 346373 throwing whip effect | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:fs-37596-sword` | Passagem rápida · fs 37596 sword | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:fs-389590-swing-woosh` | Passagem rápida · fs 389590 swing woosh | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:fs-427823-whoosh-1` | Passagem rápida · fs 427823 whoosh 1 | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:fs-503815-sweep` | Subida de tensão · fs 503815 sweep | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:fs-523088-energy-bounce-1` | Subida de tensão · fs 523088 energy bounce 1 | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:fs-561207-riser` | Subida de tensão · fs 561207 riser | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:fs-59988-swosh-01-44-1khz` | Passagem rápida · fs 59988 swosh 01 44 1khz | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:fs-60013-whoosh` | Passagem rápida · fs 60013 whoosh | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:fs-683096-woosh` | Passagem rápida · fs 683096 woosh | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:fs-683101-quick-woosh` | Passagem rápida · fs 683101 quick woosh | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:fs-685256-riser-sound-effect-short` | Subida de tensão · fs 685256 riser sound effect short | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:kenney-riser-1` | Subida de tensão · kenney riser 1 | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:kenney-riser-2` | Subida de tensão · kenney riser 2 | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:oga-swish-1` | Passagem rápida · oga swish 1 | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:oga-swish-2` | Passagem rápida · oga swish 2 | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:subida-metal` | Subida de tensão · subida metal | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:subida-miniriser-hit` | Riser: subida de tensão: miniriser hit | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-phonk` | Subida de tensão · subida phonk | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:subida-riser-alta-energia` | Riser: subida de tensão: riser alta energia | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-alta-energia-02` | Riser: subida de tensão: riser alta energia 02 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-ambiente-sombrio` | Riser: subida de tensão: riser ambiente sombrio | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-atmosferico` | Riser: subida de tensão: riser atmosferico | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-atmosferico-02` | Riser: subida de tensão: riser atmosferico 02 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-atmosferico-03` | Riser: subida de tensão: riser atmosferico 03 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-atmosferico-05` | Riser: subida de tensão: riser atmosferico 05 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-cinematic` | Riser: subida de tensão: riser cinematic | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-cinematic-muitolongo` | Riser: subida de tensão: riser cinematic muitolongo | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-cinematico` | Riser: subida de tensão: riser cinematico | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-cinematico-02` | Riser: subida de tensão: riser cinematico 02 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-cinematico-03` | Riser: subida de tensão: riser cinematico 03 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-cinematico-05` | Riser: subida de tensão: riser cinematico 05 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-clique-curto` | Riser: subida de tensão: riser clique curto | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:subida-riser-curto` | Riser: subida de tensão: riser curto | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-curto-02` | Riser: subida de tensão: riser curto 02 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-curto-cinematico` | Riser: subida de tensão: riser curto cinematico | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-curto-cinematico-02` | Riser: subida de tensão: riser curto cinematico 02 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-curto-distorcido` | Riser: subida de tensão: riser curto distorcido | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:subida-riser-epico-tensao` | Riser: subida de tensão: riser epico tensao | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-epico-vozes` | Riser: subida de tensão: riser epico vozes | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:subida-riser-fantasma-longo` | Riser: subida de tensão: riser fantasma longo | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-longo-fino` | Riser: subida de tensão: riser longo fino | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-medo` | Riser: subida de tensão: riser medo | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-misterio-longo` | Riser: subida de tensão: riser misterio longo | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:subida-riser-ouro-curto` | Riser: subida de tensão: riser ouro curto | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:subida-riser-reverb-longo` | Riser: subida de tensão: riser reverb longo | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-reverso` | Riser: subida de tensão: riser reverso | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:subida-riser-rugoso` | Riser: subida de tensão: riser rugoso | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-scifi-curto` | Riser: subida de tensão: riser scifi curto | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-shutter-travando` | Riser: subida de tensão: riser shutter travando | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:subida-riser-suave-emotivo` | Riser: subida de tensão: riser suave emotivo | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-sujeira-longo` | Riser: subida de tensão: riser sujeira longo | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-tonal-longo` | Riser: subida de tensão: riser tonal longo | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-tonal-reverse` | Riser: subida de tensão: riser tonal reverse | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-tonal-vibrante` | Riser: subida de tensão: riser tonal vibrante | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-trailer` | Riser: subida de tensão: riser trailer | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-trailer-02` | Riser: subida de tensão: riser trailer 02 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-trailer-03` | Riser: subida de tensão: riser trailer 03 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-trailer-04` | Riser: subida de tensão: riser trailer 04 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-vento` | Riser: subida de tensão: riser vento | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-riser-vento-longo` | Riser: subida de tensão: riser vento longo | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:subida-riser-whoosh-perfeito` | Riser: subida de tensão: riser whoosh perfeito | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:subida-risers-atmosfera` | Riser: subida de tensão: risers atmosfera | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:subida-risers-atmosfera-02` | Riser: subida de tensão: risers atmosfera 02 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:subida-risers-atmosfera-03` | Riser: subida de tensão: risers atmosfera 03 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-risers-eletronico` | Riser: subida de tensão: risers eletronico | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:subida-risers-percussao` | Riser: subida de tensão: risers percussao | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:subida-risers-percussao-02` | Riser: subida de tensão: risers percussao 02 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-risers-percussao-03` | Riser: subida de tensão: risers percussao 03 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-superriser-trailer` | Riser: subida de tensão: superriser trailer | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-superriser-trailer-02` | Riser: subida de tensão: superriser trailer 02 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:subida-ultra-riser-vibrante` | Riser: subida de tensão: ultra riser vibrante | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-bateria-d-02` | Som de transição com peso: transicao bateria d 02 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-bateria-d-03` | Som de transição com peso: transicao bateria d 03 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-baterial-d` | Som de transição com peso: transicao baterial d | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-digital` | Som de transição com peso: transicao digital | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-digital-02` | Som de transição com peso: transicao digital 02 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-digital-03` | Som de transição com peso: transicao digital 03 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-epico` | Som de transição com peso: transicao epico | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-epico-02` | Som de transição com peso: transicao epico 02 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-epico-03` | Som de transição com peso: transicao epico 03 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-grave` | Som de transição com peso: transicao grave | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:transicao-grave-02` | Som de transição com peso: transicao grave 02 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-grave-03` | Som de transição com peso: transicao grave 03 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-grave-04` | Som de transição com peso: transicao grave 04 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-grave-05` | Som de transição com peso: transicao grave 05 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-intenso` | Som de transição com peso: transicao intenso | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-intenso-02` | Som de transição com peso: transicao intenso 02 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-profunda` | Som de transição com peso: transicao profunda | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:transicao-profunda-02` | Som de transição com peso: transicao profunda 02 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-profunda-03` | Som de transição com peso: transicao profunda 03 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-profunda-04` | Som de transição com peso: transicao profunda 04 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-profunda-05` | Som de transição com peso: transicao profunda 05 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-profunda-06` | Som de transição com peso: transicao profunda 06 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-profunda-07` | Som de transição com peso: transicao profunda 07 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:transicao-profunda-08` | Som de transição com peso: transicao profunda 08 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:transicao-profunda-09` | Som de transição com peso: transicao profunda 09 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-profunda-10` | Som de transição com peso: transicao profunda 10 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-tonal` | Som de transição com peso: transicao tonal | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:transicao-tonal-02` | Som de transição com peso: transicao tonal 02 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-abafado` | Passagem rápida: whoosh abafado | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-abafado-grave` | Passagem rápida: whoosh abafado grave | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-brilho` | Passagem rápida: whoosh brilho | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-brilho-02` | Passagem rápida: whoosh brilho 02 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-brilho-03` | Passagem rápida: whoosh brilho 03 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-cinematicwhooshes-pro-01` | Passagem rápida: cinematicwhooshes pro 01 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-cinematicwhooshes-pro-02` | Passagem rápida: cinematicwhooshes pro 02 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-cinematicwhooshes-pro-03` | Passagem rápida: cinematicwhooshes pro 03 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-cinematicwhooshes-pro-04` | Passagem rápida: cinematicwhooshes pro 04 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-cinematicwhooshes-pro-05` | Passagem rápida: cinematicwhooshes pro 05 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-cinematicwhooshes-pro-06` | Passagem rápida: cinematicwhooshes pro 06 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-cinematicwhooshes-pro-07` | Passagem rápida: cinematicwhooshes pro 07 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-cinematicwhooshes-pro-08` | Passagem rápida: cinematicwhooshes pro 08 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-cinematicwhooshes-pro-09` | Passagem rápida: cinematicwhooshes pro 09 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-cinematicwhooshes-pro-10` | Passagem rápida: cinematicwhooshes pro 10 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-cinematicwhooshes-pro-11` | Passagem rápida: cinematicwhooshes pro 11 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-cinematicwhooshes-pro-12` | Passagem rápida: cinematicwhooshes pro 12 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-cinematicwhooshes-pro-13` | Passagem rápida: cinematicwhooshes pro 13 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-cinematicwhooshes-pro-14` | Passagem rápida: cinematicwhooshes pro 14 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-cinematicwhooshes-pro-15` | Passagem rápida: cinematicwhooshes pro 15 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-cinematicwhooshes-pro-16` | Passagem rápida: cinematicwhooshes pro 16 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-cinematicwhooshes-pro-17` | Passagem rápida: cinematicwhooshes pro 17 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-cinematicwhooshes-pro-18` | Passagem rápida: cinematicwhooshes pro 18 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-cinematicwhooshes-pro-19` | Passagem rápida: cinematicwhooshes pro 19 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-cinematicwhooshes-pro-20` | Passagem rápida: cinematicwhooshes pro 20 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-curto` | Passagem rápida: whoosh curto | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-curto-02` | Passagem rápida: whoosh curto 02 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-curto-r-to-l` | Passagem rápida: whoosh curto r to l | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-fino` | Passagem rápida: whoosh fino | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-fino-02` | Passagem rápida: whoosh fino 02 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-fino-03` | Passagem rápida: whoosh fino 03 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-fino-04` | Passagem rápida: whoosh fino 04 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-fino-05` | Passagem rápida: whoosh fino 05 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-fino-06` | Passagem rápida: whoosh fino 06 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-fino-07` | Passagem rápida: whoosh fino 07 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-fino-08` | Passagem rápida: whoosh fino 08 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-fino-09` | Passagem rápida: whoosh fino 09 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-fino-curto` | Passagem rápida: whoosh fino curto | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-fogo` | Passagem rápida: whoosh fogo | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-gelo` | Passagem rápida: whoosh gelo | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-gelo-02` | Passagem rápida: whoosh gelo 02 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-hit` | Passagem rápida: whoosh hit | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-hit-02` | Passagem rápida: whoosh hit 02 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-hit-03` | Passagem rápida: whoosh hit 03 | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-magico` | Passagem rápida: whoosh magico | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-magico-02` | Passagem rápida: whoosh magico 02 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-medio` | Passagem rápida: whoosh medio | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-metal-curto` | Passagem rápida: whoosh metal curto | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-reverso` | Passagem rápida: whoosh reverso | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-rojao` | Passagem rápida · whoosh rojao | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:whoosh-swipe` | Passagem rápida: whoosh swipe | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-swipe-02` | Passagem rápida: whoosh swipe 02 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-swipe-03` | Passagem rápida: whoosh swipe 03 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-swipe-04` | Passagem rápida: whoosh swipe 04 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-swipe-05` | Passagem rápida: whoosh swipe 05 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-swipe-06` | Passagem rápida: whoosh swipe 06 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-swipe-07` | Passagem rápida: whoosh swipe 07 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-swipe-08` | Passagem rápida: whoosh swipe 08 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-swipe-09` | Passagem rápida: whoosh swipe 09 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-swipe-10` | Passagem rápida: whoosh swipe 10 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-swipe-11` | Passagem rápida: whoosh swipe 11 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-swipe-12` | Passagem rápida: whoosh swipe 12 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-swipe-13` | Passagem rápida: whoosh swipe 13 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-tec-curto` | Passagem rápida: whoosh tec curto | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-terror` | Passagem rápida: whoosh terror | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-trailer` | Passagem rápida: whoosh trailer | Som › Efeitos sonoros › Passagem |  | completo | pack |
| `video:som:whoosh-transition-riser-whoosh` | Passagem rápida: transition riser whoosh | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-trovao` | Passagem rápida: whoosh trovao | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:whoosh-vibrante` | Passagem rápida: whoosh vibrante | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:woven-deep-whoosh` | Passagem rápida · woven deep whoosh | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:woven-fast-whoosh` | Passagem rápida · woven fast whoosh | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:woven-swish-whoosh-large` | Passagem rápida · woven swish whoosh large | Som › Efeitos sonoros › Passagem |  | simples | pack |
| `video:som:zoom-lente-camera` | Zoom de lente: zoom lente camera | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:zoom-lente-camera-02` | Zoom de lente: zoom lente camera 02 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:zoom-lente-camera-03` | Zoom de lente: zoom lente camera 03 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:zoom-lente-camera-04` | Zoom de lente: zoom lente camera 04 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:zoom-lente-camera-05` | Zoom de lente: zoom lente camera 05 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:zoom-lente-camera-06` | Zoom de lente: zoom lente camera 06 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:zoom-lente-camera-07` | Zoom de lente: zoom lente camera 07 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:zoom-lente-camera-08` | Zoom de lente: zoom lente camera 08 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:zoom-lente-camera-09` | Zoom de lente: zoom lente camera 09 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:som:zoom-lente-camera-10` | Zoom de lente: zoom lente camera 10 | Som › Efeitos sonoros › Passagem |  | intermediário | pack |
| `video:trilha:holizna-blue-skies` | Blue Skies · alegre e leve | Som › Trilhas por clima › alegre | alegre | simples | pack |
| `video:trilha:holizna-final-level` | Final Level · alegre e leve | Som › Trilhas por clima › alegre | alegre | simples | pack |
| `video:trilha:holizna-happy-dance` | Alegre-happy-dance.mp3 · alegre e leve | Som › Trilhas por clima › alegre | alegre | simples | pack |
| `video:trilha:holizna-legends` | Legends · alegre e leve | Som › Trilhas por clima › alegre | alegre | simples | pack |
| `video:trilha:holizna-letting-go-of-the-past` | Letting Go Of The Past · alegre e leve | Som › Trilhas por clima › alegre | alegre | simples | pack |
| `video:trilha:holizna-poor-but-happy` | Poor, But Happy · alegre e leve | Som › Trilhas por clima › alegre | alegre | simples | pack |
| `video:trilha:holizna-make-funk` | Make Funk · funk com balanço | Som › Trilhas por clima › balanço | balanço | simples | pack |
| `video:trilha:holizna-make-love` | Make Love · funk com balanço | Som › Trilhas por clima › balanço | balanço | simples | pack |
| `video:trilha:holizna-make-money` | Make Money · funk com balanço | Som › Trilhas por clima › balanço | balanço | simples | pack |
| `video:trilha:holizna-sleep` | Sleep · funk com balanço | Som › Trilhas por clima › balanço | balanço | simples | pack |
| `video:trilha:holizna-boredom` | Boredom · lo-fi bem calmo | Som › Trilhas por clima › calma | calma | simples | pack |
| `video:trilha:holizna-first-snow` | First Snow · lo-fi bem calmo | Som › Trilhas por clima › calma | calma | simples | pack |
| `video:trilha:holizna-ghosts` | Ghosts · lo-fi bem calmo | Som › Trilhas por clima › calma | calma | simples | pack |
| `video:trilha:holizna-glad-to-be-stuck-inside` | Glad To Be Stuck Inside · lo-fi bem calmo | Som › Trilhas por clima › calma | calma | simples | pack |
| `video:trilha:holizna-laundry-on-the-wire` | Laundry On The Wire · lo-fi bem calmo | Som › Trilhas por clima › calma | calma | simples | pack |
| `video:trilha:holizna-love` | Love · lo-fi bem calmo | Som › Trilhas por clima › calma | calma | simples | pack |
| `video:trilha:holizna-morning-coffee` | Morning Coffee · lo-fi bem calmo | Som › Trilhas por clima › calma | calma | simples | pack |
| `video:trilha:holizna-night-driving` | Night Driving · lo-fi bem calmo | Som › Trilhas por clima › calma | calma | simples | pack |
| `video:trilha:holizna-so-broke` | So Broke · lo-fi bem calmo | Som › Trilhas por clima › calma | calma | simples | pack |
| `video:trilha:holizna-vintage` | Vintage · lo-fi bem calmo | Som › Trilhas por clima › calma | calma | simples | pack |
| `video:trilha:holizna-windows-down` | Windows Down · lo-fi bem calmo | Som › Trilhas por clima › calma | calma | simples | pack |
| `video:trilha:holizna-you-loved-me-once` | You Loved Me Once · lo-fi bem calmo | Som › Trilhas por clima › calma | calma | simples | pack |
| `video:trilha:holizna-bouncing` | Corporativa-bouncing.mp3 · pop eletrônico limpo | Som › Trilhas por clima › corporativa | corporativa | simples | pack |
| `video:trilha:holizna-earth` | Corporativa-earth.mp3 · pop eletrônico limpo | Som › Trilhas por clima › corporativa | corporativa | simples | pack |
| `video:trilha:holizna-childhood` | Childhood · emocional, instrumental | Som › Trilhas por clima › emoção | emoção | simples | pack |
| `video:trilha:holizna-lost-in-your-eyes` | Lost In Your Eyes · emocional, instrumental | Som › Trilhas por clima › emoção | emoção | simples | pack |
| `video:trilha:rafaelkrux-dreamy-piano-fantasy` | Dreamy Piano Fantasy · piano de fantasia, sonhador | Som › Trilhas por clima › emoção | emoção | simples | pack |
| `video:trilha:rafaelkrux-emotional-piano` | Emotional Piano · piano emocional | Som › Trilhas por clima › emoção | emoção | simples | pack |
| `video:trilha:franknora-hip-hop-driver` | Hip Hop Driver · hip-hop com batida firme | Som › Trilhas por clima › hip-hop | hip-hop | simples | pack |
| `video:trilha:holizna-coins` | Hiphop-coins.mp3 · hip-hop com batida marcada | Som › Trilhas por clima › hip-hop | hip-hop | simples | pack |
| `video:trilha:holizna-hard-mode` | Hard Mode · hip-hop com batida marcada | Som › Trilhas por clima › hip-hop | hip-hop | simples | pack |
| `video:trilha:holizna-advertisements` | Advertisements · lo-fi com batida calma | Som › Trilhas por clima › lo-fi | lo-fi | simples | pack |
| `video:trilha:holizna-autumn` | Autumn · lo-fi com batida calma | Som › Trilhas por clima › lo-fi | lo-fi | simples | pack |
| `video:trilha:holizna-city-in-the-rearview` | City In The Rearview · lo-fi com batida calma | Som › Trilhas por clima › lo-fi | lo-fi | simples | pack |
| `video:trilha:holizna-dancing` | Dancing · lo-fi com batida calma | Som › Trilhas por clima › lo-fi | lo-fi | simples | pack |
| `video:trilha:holizna-day-jobs` | Day Jobs · lo-fi com batida calma | Som › Trilhas por clima › lo-fi | lo-fi | simples | pack |
| `video:trilha:holizna-deja-vu` | Deja Vu · lo-fi com batida calma | Som › Trilhas por clima › lo-fi | lo-fi | simples | pack |
| `video:trilha:holizna-dream-pop` | Dream Pop · lo-fi com batida calma | Som › Trilhas por clima › lo-fi | lo-fi | simples | pack |
| `video:trilha:holizna-dreams` | Dreams · lo-fi com batida calma | Som › Trilhas por clima › lo-fi | lo-fi | simples | pack |
| `video:trilha:holizna-families` | Lofi-families.mp3 · lo-fi com batida calma | Som › Trilhas por clima › lo-fi | lo-fi | simples | pack |
| `video:trilha:holizna-old-age` | Old Age · lo-fi com batida calma | Som › Trilhas por clima › lo-fi | lo-fi | simples | pack |
| `video:trilha:holizna-opinions` | Opinions · lo-fi com batida calma | Som › Trilhas por clima › lo-fi | lo-fi | simples | pack |
| `video:trilha:holizna-tension-in-the-air` | Tensao-tension-in-the-air.mp3 · tensão, suspense | Som › Trilhas por clima › tensão | tensão | simples | pack |
| `pagina:contador:7-segment-number` | Contadores: display digital · retrô | Página › Animações › Contadores e dados |  | simples | copia-e-cola |
| `pagina:contador:animated-blur-number` | Contadores: número com desfoque | Página › Animações › Contadores e dados |  | simples | copia-e-cola |
| `pagina:contador:animated-circular-progress-bar` | Contadores: anel de progresso | Página › Animações › Contadores e dados |  | simples | copia-e-cola |
| `pagina:contador:animated-counter` | Contadores: contador | Página › Animações › Contadores e dados |  | simples | copia-e-cola |
| `pagina:contador:count-down-numbers` | Contadores: seletor de quantidade +/− | Página › Animações › Contadores e dados |  | simples | copia-e-cola |
| `pagina:contador:countdown-number` | Contadores: ⏱ CONTAGEM REGRESSIVA | Página › Animações › Contadores e dados |  | simples | copia-e-cola |
| `pagina:contador:counting-number` | Contadores: counting number | Página › Animações › Contadores e dados |  | simples | copia-e-cola |
| `pagina:contador:flip-countdown` | Contadores: placas virando · conta números | Página › Animações › Contadores e dados |  | simples | copia-e-cola |
| `pagina:contador:number-flow` | Contadores: número que rola (pacote @number-flow/react) | Página › Animações › Contadores e dados |  | simples | copia-e-cola |
| `pagina:contador:sliding-number` | Contadores: sliding number | Página › Animações › Contadores e dados |  | simples | copia-e-cola |
| `pagina:movimento:anel-de-progresso` | Anel de progresso | Página › Animações › Contadores e dados |  | simples | copia-e-cola |
| `pagina:movimento:barras-que-sobem` | Gráfico de barras | Página › Animações › Contadores e dados |  | simples | copia-e-cola |
| `pagina:movimento:linha-que-se-desenha` | Gráfico de linha | Página › Animações › Contadores e dados |  | simples | copia-e-cola |
| `pagina:fundo:aether-ribbon-mesh` | Fundos: fita 3D | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:animated-gradient` | Fundos: gradiente (parecido com animated-gradient-background) | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:animated-gradient-background` | Fundos: gradiente | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:atc-shader` | Fundos: shader | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:aurora-background` | Fundos: aurora | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:background-beams` | Fundos: feixes (parecido com beams-background) | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:background-boxes` | Fundos: caixas | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:background-circles` | Fundos: círculos | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:background-paths` | Fundos: linhas fluindo · elegante | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:beams-background` | Fundos: feixes | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:canvas` | Fundos: canvas | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:constellation-grid` | Fundos: constelação | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:data-rain` | Fundos: chuva de dados · tech | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:dot-pattern` | Fundos: pontilhado leve | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:elegant-dark-pattern` | Fundos: padrão dark | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:etheral-shadow` | Fundos: sombra etérea · luxo | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:floating-paths` | Fundos: linhas (parecido com background-paths) | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:fluid-particles-background` | Fundos: partículas | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:glsl-hills` | Fundos: montanhas · shader | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:glyph-portal` | Fundos: glyph portal | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:gradient-dots` | Fundos: pontos | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:gradient-wave` | Fundos: gradient wave | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:grid-pulse` | Fundos: grid pulse | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:interactive-grid` | Fundos: interactive grid | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:kinetic-grid` | Fundos: grade | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:lamp` | Fundos: luz de luminária · dark | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:noisy-gradient-backgrounds` | Fundos: gradiente granulado · editorial | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:particle-drift` | Fundos: partículas | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:shader-animation` | Fundos: shader | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:shader-lines` | Fundos: shader | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:sonar-grid` | Fundos: sonar grid | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:space-background` | Fundos: espaço | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:sparkles` | Fundos: brilhos | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:spiral-animation` | Fundos: espiral | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:the-infinite-grid` | Fundos: grade | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:topo-field` | Fundos: curvas de nível · orgânico | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:warp-background` | Fundos: warp background | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:wave-background` | Fundos: ondas | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:wavy-background` | Fundos: ondas | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:fundo:web-gl-shader` | Fundos: shader | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:movimento:confete` | Confete | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:movimento:fundo-shader` | Fundo com shader | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:movimento:malha-que-ondula` | Malha que ondula | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:movimento:rastro-de-fluido` | Rastro de fluido | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:movimento:rede-de-pontos` | Partículas conectadas | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:movimento:texto-de-particulas` | Texto de partículas | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:movimento:viagem-nas-estrelas` | Viagem pelas estrelas | Página › Animações › Fundos animados |  | simples | copia-e-cola |
| `pagina:movimento:carregar-no-fim` | Carregar ao chegar no fim | Página › Animações › Listas e layout |  | simples | copia-e-cola |
| `pagina:movimento:filtro-de-galeria` | Filtro de galeria | Página › Animações › Listas e layout |  | simples | copia-e-cola |
| `pagina:movimento:janela-que-nasce-do-card` | Janela que nasce do card | Página › Animações › Listas e layout |  | simples | copia-e-cola |
| `pagina:movimento:lista-que-reordena` | Lista que reordena | Página › Animações › Listas e layout |  | simples | copia-e-cola |
| `pagina:movimento:paineis-que-cedem` | Painéis que cedem espaço | Página › Animações › Listas e layout |  | simples | copia-e-cola |
| `pagina:movimento:arrastar-e-soltar` | Arrastar e deslizar | Página › Animações › Ponteiro |  | simples | copia-e-cola |
| `pagina:movimento:botao-com-mola` | Botão com mola | Página › Animações › Ponteiro |  | simples | copia-e-cola |
| `pagina:movimento:cursor-com-atraso` | Cursor com atraso | Página › Animações › Ponteiro |  | simples | copia-e-cola |
| `pagina:movimento:holofote-no-ponteiro` | Holofote no ponteiro | Página › Animações › Ponteiro |  | simples | copia-e-cola |
| `pagina:movimento:particulas-que-fogem` | Partículas que fogem | Página › Animações › Ponteiro |  | simples | copia-e-cola |
| `pagina:movimento:rolagem-com-inercia` | Rolagem com inércia | Página › Animações › Ponteiro |  | simples | copia-e-cola |
| `pagina:movimento:cartoes-que-empilham` | Cartões que empilham | Página › Animações › Rolagem |  | simples | copia-e-cola |
| `pagina:movimento:faixas-que-montam` | Faixas que se montam | Página › Animações › Rolagem |  | simples | copia-e-cola |
| `pagina:movimento:galeria-de-lado` | Galeria que anda de lado | Página › Animações › Rolagem |  | simples | copia-e-cola |
| `pagina:movimento:linha-do-tempo` | Linha do tempo que se desenha | Página › Animações › Rolagem |  | simples | copia-e-cola |
| `pagina:movimento:mascara-que-revela` | Máscara que revela | Página › Animações › Rolagem |  | simples | copia-e-cola |
| `pagina:movimento:objeto-que-gira` | Objeto que gira | Página › Animações › Rolagem |  | simples | copia-e-cola |
| `pagina:movimento:quadro-a-quadro` | Sequência quadro a quadro | Página › Animações › Rolagem |  | simples | copia-e-cola |
| `pagina:movimento:texto-que-preenche` | Texto que se preenche | Página › Animações › Rolagem |  | simples | copia-e-cola |
| `pagina:movimento:contador-regressivo` | Contador regressivo | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:movimento:letras-embaralham` | Embaralhar letras | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:movimento:odometro` | Odômetro | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:movimento:palavra-por-palavra` | Revelar palavra por palavra | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:movimento:palavra-que-alterna` | Palavras que se alternam | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:animated-underline` | Textos: sublinhado | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:blurred-stagger-text` | Textos: blurred stagger text | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:flip-links` | Textos: flip links | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:gooey-text-morphing` | Textos: palavra que derrete em outra | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:hand-writing-text` | Textos: escrita à mão · acolhedor | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:hero-highlight` | Textos: destaque no título | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:hero-shutter-text` | Textos: hero shutter text | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:highlighter` | Textos: marca-texto · ótimo p/ copy | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:infinite-text-marquee` | Textos: faixa de texto | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:layered-text` | Textos: layered text | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:magic-text` | Textos: magic text | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:morphing-cursor` | Textos: cursor que vira texto | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:particle-text-effect` | Textos: texto de partículas | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:reveal-text` | Textos: reveal text | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:shining-text` | Textos: shining text | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:sparkles-text` | Textos: sparkles text | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:special-text` | Textos: special text | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:svg-follow-scroll` | Textos: svg follow scroll | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:text-block-animation` | Textos: text block animation | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:text-color` | Textos: text color | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:text-effect` | Textos: text effect | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:text-parallax-content-scroll` | Textos: text parallax content scroll | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:text-reveal` | Textos: revela ao rolar | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:text-rotate` | Textos: palavra girando | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:text-scramble` | Textos: letras embaralhando · tech | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:text-scroll-animation` | Textos: text scroll animation | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:text-shimmer` | Textos: text shimmer | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:typewriter` | Textos: máquina de escrever | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:texto-animado:vapour-text-effect` | Textos: vapour text effect | Página › Animações › Textos animados |  | simples | copia-e-cola |
| `pagina:movimento:transicao-entre-telas` | Transição entre telas | Página › Animações › Troca de tela |  | simples | copia-e-cola |
| `pagina:beneficios:accordion-feature-section` | Benefícios: sanfona + imagem | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:animated-card-diagram` | Benefícios: diagrama | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:animated-feature-carousel` | Benefícios: animated feature carousel | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:bento` | Benefícios: bento | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:bento-grid` | Benefícios: bento | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:bento-product-features` | Benefícios: bento | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:bounce-card-features` | Benefícios: divertido | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:carousel-squeeze` | Benefícios: carousel squeeze | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:color-change-card` | Benefícios: color change card | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:cybernetic-bento-grid` | Benefícios: bento tech | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:feature-carousel` | Benefícios: feature carousel | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:feature-section` | Benefícios: feature section | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:feature-section-with-hover-effects` | Benefícios: grade de ícones | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:feature-shader-cards` | Benefícios: dark-tech | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:feature-showcase` | Benefícios: feature showcase | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:feature-with-image-comparison` | Benefícios: ANTES/DEPOIS · estética, reforma | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:features-8` | Benefícios: features | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:features-9` | Benefícios: features | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:globe-feature-section` | Benefícios: globo | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:gradient-card` | Benefícios: gradient card | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:grid-feature-cards` | Benefícios: grid feature cards | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:how-it-works` | Benefícios: passo a passo | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:magnified-bento` | Benefícios: bento | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:parallax-scroll-feature-section` | Benefícios: parallax scroll feature section | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:service-card` | Benefícios: serviço | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:services-card` | Benefícios: serviços · agência/serviço local | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:shadcnblocks-com-feature108` | Benefícios: abas | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:stack-feature-section` | Benefícios: stack feature section | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:sticky-scroll-cards-section` | Benefícios: cartas empilhando | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:beneficios:sticky-scroll-reveal` | Benefícios: texto fixo + imagem | Página › Seções › Benefícios |  | simples | copia-e-cola |
| `pagina:captura:checkout-form` | Captura: checkout | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:captura:cloud-watch-form` | Captura: cloud watch form | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:captura:confetti` | Captura: confete pós-envio (efeito) | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:captura:contact` | Captura: contact | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:captura:contact-card` | Captura: contato | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:captura:contact-page` | Captura: página de contato | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:captura:contact-with-globe` | Captura: contact with globe | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:captura:credit-card-form` | Captura: checkout com cartão | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:captura:form-1` | Captura: form | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:captura:full-screen-signup` | Captura: tela cheia | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:captura:multistep-form` | Captura: várias etapas · quiz/diagnóstico | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:captura:multistep-form-2` | Captura: várias etapas (2ª opção) | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:captura:newsletter-dialog` | Captura: captura em janela | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:captura:newsletter-signup` | Captura: captura simples | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:captura:onboarding-form` | Captura: onboarding form | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:captura:popover-form` | Captura: form que abre do botão | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:captura:ride-booking-form` | Captura: agendamento · serviço local | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:captura:sign-up` | Captura: cadastro bonito | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:captura:wizard-steps` | Captura: passos | Página › Seções › Captura |  | simples | copia-e-cola |
| `pagina:cta:3d-button` | Chamada: botão 3D · divertido | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:8bit-cta1` | Chamada: 8-bit · divertido/brutalista | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:about-section` | Chamada: bloco 'sobre' + CTA | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:animated-banner-2` | Chamada: faixa de aviso | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:anti-metal-button` | Chamada: botão | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:banner-2` | Chamada: faixa | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:button` | Chamada: botão | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:call-to-action` | Chamada: bloco | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:call-to-action-1-call-to-action-four` | Chamada: bloco minimal | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:call-to-action-cta` | Chamada: bloco | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:cta-01` | Chamada: bloco | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:cta-3` | Chamada: bloco simples | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:cta-4` | Chamada: bloco limpo | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:cta-section-with-gallery` | Chamada: bloco com galeria | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:cta-with-marquee` | Chamada: parecido com cta-with-text-marquee · escolha 1 | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:cta-with-rectangle` | Chamada: bloco | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:cta-with-text-marquee` | Chamada: faixa de texto rolando | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:dot-border-button` | Chamada: botão | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:floating-dots-cta-2` | Chamada: bloco com captura | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:get-started-button` | Chamada: botão | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:glassmorphism-cta` | Chamada: vidro | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:glow-button` | Chamada: botão neon | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:hero-button-expendable` | Chamada: botão que expande | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:hero-with-group-of-images-text-and-two-buttons` | Chamada: bloco com fotos | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:lets-work-section` | Chamada: bloco 'vamos conversar' · agência/serviço | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:metallic-button` | Chamada: botão metal · luxo | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:motion-button` | Chamada: botão | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:rainbow-button` | Chamada: botão | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:cta:shiny-button` | Chamada: botão brilho | Página › Seções › Chamada para ação |  | simples | copia-e-cola |
| `pagina:comparativo:compare-2` | Comparativo: compare | Página › Seções › Comparativo |  | simples | copia-e-cola |
| `pagina:comparativo:compare-reveal` | Comparativo: antes/depois arrastando | Página › Seções › Comparativo |  | simples | copia-e-cola |
| `pagina:comparativo:comparison-02` | Comparativo: comparison | Página › Seções › Comparativo |  | simples | copia-e-cola |
| `pagina:comparativo:comparison-03` | Comparativo: comparison | Página › Seções › Comparativo |  | simples | copia-e-cola |
| `pagina:comparativo:comparison-2` | Comparativo: comparison | Página › Seções › Comparativo |  | simples | copia-e-cola |
| `pagina:comparativo:comparison-3` | Comparativo: comparison | Página › Seções › Comparativo |  | simples | copia-e-cola |
| `pagina:comparativo:comparison-table-2` | Comparativo: tabela | Página › Seções › Comparativo |  | simples | copia-e-cola |
| `pagina:comparativo:image-compare` | Comparativo: antes/depois | Página › Seções › Comparativo |  | simples | copia-e-cola |
| `pagina:comparativo:info-cards-table` | Comparativo: info cards table | Página › Seções › Comparativo |  | simples | copia-e-cola |
| `pagina:comparativo:performance-benchmark-card` | Comparativo: nós x concorrente em barras | Página › Seções › Comparativo |  | simples | copia-e-cola |
| `pagina:comparativo:plan-finder-pricing-table` | Comparativo: ajuda a escolher o plano | Página › Seções › Comparativo |  | simples | copia-e-cola |
| `pagina:comparativo:pros-cons` | Comparativo: prós e contras | Página › Seções › Comparativo |  | simples | copia-e-cola |
| `pagina:comparativo:spotlight-comparison-table` | Comparativo: spotlight comparison table | Página › Seções › Comparativo |  | simples | copia-e-cola |
| `pagina:comparativo:usage-slider-pricing-table` | Comparativo: usage slider pricing table | Página › Seções › Comparativo |  | simples | copia-e-cola |
| `pagina:depoimentos:3d-testimonails` | Depoimentos: 3D | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:animated-cards-stack` | Depoimentos: cartas empilhadas | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:animated-testimonials` | Depoimentos: foto + texto | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:case-studies` | Depoimentos: estudos de caso · agência | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:circular-testimonials` | Depoimentos: circular testimonials | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:community-testimonial` | Depoimentos: comunidade | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:design-testimonial` | Depoimentos: editorial | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:editorial-testimonial` | Depoimentos: editorial | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:glass-testimonial-swiper` | Depoimentos: vidro | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:image-testimonial-grid` | Depoimentos: grade com fotos | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:infinite-moving-cards` | Depoimentos: infinite moving cards | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:integrations-3` | Depoimentos: logos de integrações/parceiros | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:marquee` | Depoimentos: faixa genérica (logos/depoimentos) | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:minimal-testimonial` | Depoimentos: minimal | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:multi-media-testimonial` | Depoimentos: texto + vídeo | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:profile-card-testimonial-carousel` | Depoimentos: profile card testimonial carousel | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:retro-testimonial` | Depoimentos: retrô | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:scroll-reel-testimonials` | Depoimentos: estilo reels · bom p/ vídeo-depoimento | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:stagger-testimonials` | Depoimentos: stagger testimonials | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:stats-06` | Depoimentos: números de prova | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:stats-section-with-text` | Depoimentos: números de prova | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:testimonial` | Depoimentos: testimonial | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:testimonial-2` | Depoimentos: testimonial | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:testimonial-slider-1` | Depoimentos: testimonial slider | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:testimonial-v2` | Depoimentos: testimonial v2 | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:testimonials-6` | Depoimentos: testimonials | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:testimonials-columns-1` | Depoimentos: colunas rolando | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:testimonials-with-marquee` | Depoimentos: faixa rolando | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:twitter-testimonial-cards` | Depoimentos: prints de rede social | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:depoimentos:unique-testimonial` | Depoimentos: unique testimonial | Página › Seções › Depoimentos |  | simples | copia-e-cola |
| `pagina:navegacao:dorpdown-navigation` | Menu: dorpdown navigation | Página › Seções › Menu |  | simples | copia-e-cola |
| `pagina:navegacao:expandable-tabs` | Menu: abas | Página › Seções › Menu |  | simples | copia-e-cola |
| `pagina:navegacao:fluid-menu` | Menu: fluid menu | Página › Seções › Menu |  | simples | copia-e-cola |
| `pagina:navegacao:header-2` | Menu: cabeçalho | Página › Seções › Menu |  | simples | copia-e-cola |
| `pagina:navegacao:header-3` | Menu: cabeçalho | Página › Seções › Menu |  | simples | copia-e-cola |
| `pagina:navegacao:interactive-hover-links` | Menu: interactive hover links | Página › Seções › Menu |  | simples | copia-e-cola |
| `pagina:navegacao:liquid-morph-floating-menu` | Menu: menu flutuante | Página › Seções › Menu |  | simples | copia-e-cola |
| `pagina:navegacao:navigation-menu` | Menu: navigation menu | Página › Seções › Menu |  | simples | copia-e-cola |
| `pagina:navegacao:slide-tabs` | Menu: slide tabs | Página › Seções › Menu |  | simples | copia-e-cola |
| `pagina:navegacao:sterling-gate-kinetic-navigation` | Menu: menu tela cheia · agência | Página › Seções › Menu |  | simples | copia-e-cola |
| `pagina:faq:8bit-faq2` | Perguntas: 8-bit · divertido | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:accordion` | Perguntas: accordion | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:accordion-2` | Perguntas: base simples | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:faq` | Perguntas: faq | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:faq-5` | Perguntas: faq | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:faq-chat-accordion` | Perguntas: estilo chat · acolhedor | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:faq-pro` | Perguntas: faq pro | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:faq-section` | Perguntas: faq section | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:faq-section-shadcnui` | Perguntas: faq section shadcnui | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:faq-sections` | Perguntas: faq sections | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:faq-tabbed-explorer` | Perguntas: faq tabbed explorer | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:faq-tabs` | Perguntas: por abas | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:faq3` | Perguntas: faq3 | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:faqs-01` | Perguntas: faqs | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:faqs-1` | Perguntas: faqs | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:frequently-asked-questions-with-accordion` | Perguntas: frequently asked questions with accordion | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:habit-faq-scroller` | Perguntas: habit faq scroller | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:interactive-accordion` | Perguntas: interactive accordion | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:scroll-faqaccordion` | Perguntas: scroll faqaccordion | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:faq:text-reveal-faqs` | Perguntas: text reveal faqs | Página › Seções › Perguntas |  | simples | copia-e-cola |
| `pagina:precos:amount-slider` | Preço: preço por quantidade | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:bento-pricing` | Preço: bento | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:card-7` | Preço: card | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:colorful-pricing` | Preço: colorido | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:dark-gradient-pricing` | Preço: dark | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:elite-plan-card` | Preço: plano premium · luxo | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:liquid-glass-card` | Preço: vidro | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:modal-pricing` | Preço: preço em janela | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:offers-carousel` | Preço: ofertas em carrossel | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:pricing` | Preço: pricing | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:pricing-1` | Preço: pricing | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:pricing-2` | Preço: pricing | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:pricing-3` | Preço: pricing | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:pricing-4` | Preço: pricing | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:pricing-5` | Preço: pricing | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:pricing-card` | Preço: pricing card | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:pricing-card-2` | Preço: pricing card | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:pricing-card-3` | Preço: pricing card | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:pricing-card-with-features` | Preço: pricing card with features | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:pricing-interaction` | Preço: pricing interaction | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:pricing-module` | Preço: pricing module | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:pricing-section` | Preço: pricing section | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:pricing-section-2` | Preço: pricing section | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:pricing-section-3` | Preço: pricing section | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:pricing-slider-loops` | Preço: pricing slider loops | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:pricing-tab` | Preço: mensal/anual | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:pricing-table` | Preço: tabela | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:product-packs` | Preço: kits/pacotes · e-commerce | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:single-pricing-card-1` | Preço: 1 oferta só · ótimo p/ infoproduto | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:precos:squishy-pricing` | Preço: divertido | Página › Seções › Preço e oferta |  | simples | copia-e-cola |
| `pagina:rodape:footer-7` | Rodapé: corporativo | Página › Seções › Rodapé |  | simples | copia-e-cola |
| `pagina:rodape:footer-section` | Rodapé: footer section | Página › Seções › Rodapé |  | simples | copia-e-cola |
| `pagina:rodape:footer-section-2` | Rodapé: footer section | Página › Seções › Rodapé |  | simples | copia-e-cola |
| `pagina:rodape:footer-taped-design` | Rodapé: fita adesiva · divertido | Página › Seções › Rodapé |  | simples | copia-e-cola |
| `pagina:rodape:halftone-wordmark-footer` | Rodapé: nome gigante | Página › Seções › Rodapé |  | simples | copia-e-cola |
| `pagina:rodape:hover-footer` | Rodapé: hover footer | Página › Seções › Rodapé |  | simples | copia-e-cola |
| `pagina:rodape:minimal-footer` | Rodapé: minimal | Página › Seções › Rodapé |  | simples | copia-e-cola |
| `pagina:rodape:motion-footer` | Rodapé: motion footer | Página › Seções › Rodapé |  | simples | copia-e-cola |
| `pagina:rodape:ruixen-gradient-footer` | Rodapé: gradiente | Página › Seções › Rodapé |  | simples | copia-e-cola |
| `pagina:rodape:sticky-footer` | Rodapé: sticky footer | Página › Seções › Rodapé |  | simples | copia-e-cola |
| `pagina:selo:award` | Selos: prêmio | Página › Seções › Selos e faixas |  | simples | copia-e-cola |
| `pagina:selo:award-badge` | Selos: selo de prêmio · base para selo de garantia | Página › Seções › Selos e faixas |  | simples | copia-e-cola |
| `pagina:selo:images-badge` | Selos: images badge | Página › Seções › Selos e faixas |  | simples | copia-e-cola |
| `pagina:selo:marketing-badges` | Selos: selos de marketing | Página › Seções › Selos e faixas |  | simples | copia-e-cola |
| `pagina:selo:offer-carousel` | Selos: ofertas | Página › Seções › Selos e faixas |  | simples | copia-e-cola |
| `pagina:selo:spark-badge` | Selos: selo com brilho | Página › Seções › Selos e faixas |  | simples | copia-e-cola |
| `pagina:selo:status-badge` | Selos: status badge | Página › Seções › Selos e faixas |  | simples | copia-e-cola |
| `pagina:hero:aether-flow-hero` | Hero com fluxo de partículas roxo | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:ai-image-generator-hero` | Hero com carrossel de imagens e lista de vantagens | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:animated-hero` | Título com palavra que troca | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:animated-shader-hero` | Hero com shader de fogo laranja | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:animated-video-on-scroll` | Vídeo que se abre ao rolar | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:arc-gallery-hero-component` | Galeria de fotos em arco | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:blackhole-hero-section` | Buraco negro 3D | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:cinematic-landing-hero` | Hero cinematográfico com card que sobe | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:container-scroll-animation` | Tela que se inclina ao rolar | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:dynamic-hero` | Hero com linha que segue o mouse até o botão | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:floating-icons-hero-section` | Topo: ícones flutuando · integrações | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:full-screen-scroll-fx` | Topo: full screen scroll fx | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:gateway-flow` | Topo: gateway flow | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:glassmorphism-trust-hero` | Topo: vidro + selos de confiança | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:glowy-waves-hero-shadcnui` | Topo: glowy waves hero shadcnui | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:halide-topo-hero` | Topo: halide topo hero | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero` | Topo: hero | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-04` | Topo: colagem editorial | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-1` | Topo: hero | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-1-2` | Topo: hero 1 | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-10` | Topo: leque de imagens | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-195-1` | Topo: limpo, corporativo | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-2` | Topo: hero | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-3` | Topo: conferir se não repete hero-section-2 | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-ascii-one` | Topo: ASCII · brutalista/tech | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-carousel` | Topo: hero carousel | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-dithering-card` | Topo: hero dithering card | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-fashion` | Topo: editorial de moda · beleza/estética | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-gallery-scroll-animation` | Topo: hero gallery scroll animation | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-parallax` | Topo: grade de cases em parallax · agência | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-scrub` | Topo: hero scrub | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-section` | Topo: hero section | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-section-2` | Topo: hero section | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-section-6` | Topo: hero section | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-section-dark` | Topo: dark | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:hero-video` | Topo: vídeo de fundo | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:horizon-hero-section` | Topo: horizon hero section | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:image-stream-hero` | Topo: image stream hero | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:integration-hero` | Topo: integration hero | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:interactive-image-accordion` | Topo: interactive image accordion | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:interactive-selector` | Topo: interactive selector | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:liquid-metal-hero` | Topo: metal líquido · luxo | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:minimalist-hero` | Topo: minimal | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:parallax-floating` | Topo: imagens flutuando | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:parallax-scrolling` | Topo: parallax scrolling | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:pixel-perfect-hero` | Topo: pixel perfect hero | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:prisma-hero` | Topo: prisma hero | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:pulse-fit-hero` | Topo: fitness/saúde | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:responsive-hero-banner` | Topo: responsive hero banner | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:saa-s-template` | Topo: SaaS | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:scroll-expansion-hero` | Mídia que cresce ao rolar | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:scroll-locked-video-hero` | Topo: vídeo preso ao rolar · bom p/ VSL | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:scroll-morph-hero` | Topo: scroll morph hero | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:smooth-scroll-hero` | Topo: smooth scroll hero | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:spatial-product-showcase` | Topo: vitrine de produto | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:splite` | Topo: cena 3D Spline · pesado no celular | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:story-scroll` | Topo: narrativa ao rolar | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:velaris` | Topo: velaris | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:waitlist-hero` | Topo: hero com captura de e-mail · lançamento | Página › Seções › Topo |  | simples | copia-e-cola |
| `pagina:hero:zoom-parallax` | Topo: galeria com zoom · bom p/ estética/serviço local | Página › Seções › Topo |  | simples | copia-e-cola |
| `video:carrossel:bold-agency` | Bold Agency | Elementos › Carrossel | Look com foto | simples | copia-e-cola |
| `video:carrossel:bold-creator` | Bold Creator | Elementos › Carrossel | Look com foto | simples | copia-e-cola |
| `video:carrossel:girly-pop` | Girly Pop | Elementos › Carrossel | Look com foto | simples | copia-e-cola |
| `video:carrossel:horizon` | Horizon | Elementos › Carrossel | Look só tipografia | simples | copia-e-cola |
| `video:carrossel:old-money` | Old Money | Elementos › Carrossel | Look com foto | simples | copia-e-cola |
| `video:carrossel:paper` | Paper | Elementos › Carrossel | Look só tipografia | simples | copia-e-cola |
| `video:carrossel:poster` | Poster | Elementos › Carrossel | Look só tipografia | simples | copia-e-cola |
| `video:carrossel:soft-studio` | Soft Studio | Elementos › Carrossel | Look com foto | simples | copia-e-cola |
| `video:fonte:anton` | Anton | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:archivo` | Archivo | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:barlow-condensed` | Barlow Condensed | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:bodoni-moda` | Bodoni Moda | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:bricolage-grotesque` | Bricolage Grotesque | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:caveat` | Caveat | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:cormorant-garamond` | Cormorant Garamond | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:courier-prime` | Courier Prime | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:dm-sans` | DM Sans | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:figtree` | Figtree | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:fraunces` | Fraunces | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:ibm-plex-mono` | IBM Plex Mono | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:instrument-serif` | Instrument Serif | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:inter` | Inter | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:inter-tight` | Inter Tight | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:jetbrains-mono` | JetBrains Mono | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:kalam` | Kalam | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:la-belle-aurore` | La Belle Aurore | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:montserrat` | Montserrat | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:mrs-saint-delafield` | Mrs Saint Delafield | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:nanum-pen-script` | Nanum Pen Script | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:nothing-you-could-do` | Nothing You Could Do | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:permanent-marker` | Permanent Marker | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:pinyon-script` | Pinyon Script | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:sacramento` | Sacramento | Elementos › Fontes |  | simples | copia-e-cola |
| `video:fonte:space-grotesk` | Space Grotesk | Elementos › Fontes |  | simples | copia-e-cola |
| `video:objeto-3d:coracao` | Coração 3D vermelho pulsando (WebM com transparência) | Elementos › Objetos 3D |  | simples | pack |
| `video:objeto-3d:dente-argila` | Dente 3D em argila (PNG) | Elementos › Objetos 3D |  | simples | pack |
| `video:objeto-3d:explosao` | Explosão curta (WebM com transparência) | Elementos › Objetos 3D |  | simples | pack |
| `video:objeto-3d:fogo` | Chama fina, tipo isqueiro ou vela (WebM com transparência) | Elementos › Objetos 3D |  | simples | pack |
| `video:objeto-3d:fogo-largo` | Fogueira larga (WebM com transparência) | Elementos › Objetos 3D |  | simples | pack |
| `video:objeto-3d:fumaca` | Fumaça subindo (WebM com transparência) | Elementos › Objetos 3D |  | simples | pack |
| `video:objeto-3d:predio-argila` | Prédio 3D em argila (PNG) | Elementos › Objetos 3D |  | simples | pack |
| `video:objeto-3d:vidro` | Vidro estilhaçando (WebM com transparência) | Elementos › Objetos 3D |  | simples | pack |
| `video:icone-3d:3d-coin-dynamic` | Moeda 3D | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:3d-coin-front` | Moeda 3D | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:3d-coin-iso` | Moeda 3D | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:3d-dynamic` | 3D | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:3d-front` | 3D | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:3d-iso` | 3D | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:at-dynamic` | Arroba | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:at-front` | Arroba | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:at-iso` | Arroba | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:axe-dynamic` | Machado | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:axe-front` | Machado | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:axe-iso` | Machado | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:back-dynamic` | Voltar | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:back-front` | Voltar | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:back-iso` | Voltar | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:backward-dynamic` | Voltar | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:backward-front` | Voltar | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:backward-iso` | Voltar | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:bag-dynamic` | Sacola | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:bag-front` | Sacola | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:bag-iso` | Sacola | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:battery-dynamic` | Bateria | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:battery-front` | Bateria | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:battery-iso` | Bateria | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:bell-dynamic` | Sino | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:bell-front` | Sino | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:bell-iso` | Sino | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:bookmark-dynamic` | Salvar | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:bookmark-fav-dynamic` | Favorito | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:bookmark-fav-front` | Favorito | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:bookmark-fav-iso` | Favorito | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:bookmark-front` | Salvar | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:bookmark-iso` | Salvar | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:boy-dynamic` | Menino | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:boy-front` | Menino | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:boy-iso` | Menino | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:brush-dynamic` | Pincel | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:brush-front` | Pincel | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:brush-iso` | Pincel | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:bucket-dynamic` | Balde | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:bucket-front` | Balde | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:bucket-iso` | Balde | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:bulb-dynamic` | Lâmpada | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:bulb-front` | Lâmpada | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:bulb-iso` | Lâmpada | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:calculator-dynamic` | Calculadora | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:calculator-front` | Calculadora | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:calculator-iso` | Calculadora | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:calender-dynamic` | Calendário | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:calender-front` | Calendário | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:calender-iso` | Calendário | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:call-end-dynamic` | Desligar ligação | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:call-end-front` | Desligar ligação | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:call-end-iso` | Desligar ligação | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:call-in-dynamic` | Ligação recebida | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:call-in-front` | Ligação recebida | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:call-in-iso` | Ligação recebida | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:call-missed-dynamic` | Ligação perdida | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:call-missed-front` | Ligação perdida | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:call-missed-iso` | Ligação perdida | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:call-only-dynamic` | Telefone | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:call-only-front` | Telefone | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:call-only-iso` | Telefone | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:call-out-dynamic` | Ligação feita | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:call-out-front` | Ligação feita | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:call-out-iso` | Ligação feita | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:call-ringing-dynamic` | Telefone tocando | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:call-ringing-front` | Telefone tocando | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:call-ringing-iso` | Telefone tocando | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:camera-dynamic` | Câmera | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:camera-front` | Câmera | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:camera-iso` | Câmera | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:can-dynamic` | Lata | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:can-front` | Lata | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:can-iso` | Lata | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:chart-dynamic` | Gráfico | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:chart-front` | Gráfico | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:chart-iso` | Gráfico | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:chat-bubble-dynamic` | Balão de fala | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:chat-bubble-front` | Balão de fala | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:chat-bubble-iso` | Balão de fala | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:chat-dynamic` | Conversa | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:chat-front` | Conversa | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:chat-iso` | Conversa | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:chat-text-dynamic` | Mensagem de texto | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:chat-text-front` | Mensagem de texto | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:chat-text-iso` | Mensagem de texto | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:chess-dynamic` | Xadrez | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:chess-front` | Xadrez | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:chess-iso` | Xadrez | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:circle-dynamic` | Círculo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:circle-front` | Círculo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:circle-iso` | Círculo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:clock-dynamic` | Relógio | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:clock-front` | Relógio | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:clock-iso` | Relógio | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:color-palette-dynamic` | Paleta de cores | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:color-palette-front` | Paleta de cores | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:color-palette-iso` | Paleta de cores | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:computer-dynamic` | Computador | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:computer-front` | Computador | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:computer-iso` | Computador | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:copy-dynamic` | Copiar | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:copy-front` | Copiar | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:copy-iso` | Copiar | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:credit-card-dynamic` | Cartão de crédito | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:credit-card-front` | Cartão de crédito | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:credit-card-iso` | Cartão de crédito | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:crown-dynamic` | Coroa | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:crown-front` | Coroa | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:crown-iso` | Coroa | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:cube-dynamic` | Cubo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:cube-front` | Cubo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:cube-iso` | Cubo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:cup-dynamic` | Taça | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:cup-front` | Taça | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:cup-iso` | Taça | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:dollar-dynamic` | Dólar | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:dollar-front` | Dólar | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:dollar-iso` | Dólar | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:euro-dynamic` | Euro | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:euro-front` | Euro | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:euro-iso` | Euro | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:explorer-dynamic` | Bússola | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:explorer-front` | Bússola | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:explorer-iso` | Bússola | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:eyedropper-dynamic` | Conta-gotas | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:eyedropper-front` | Conta-gotas | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:eyedropper-iso` | Conta-gotas | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:file-dynamic` | Arquivo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:file-fav-dynamic` | Arquivo favorito | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:file-fav-front` | Arquivo favorito | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:file-fav-iso` | Arquivo favorito | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:file-front` | Arquivo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:file-iso` | Arquivo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:file-new-dynamic` | Arquivo novo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:file-new-front` | Arquivo novo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:file-new-iso` | Arquivo novo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:file-text-dynamic` | Documento | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:file-text-front` | Documento | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:file-text-iso` | Documento | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:fire-dynamic` | Fogo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:fire-front` | Fogo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:fire-iso` | Fogo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:flag-dynamic` | Bandeira | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:flag-front` | Bandeira | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:flag-iso` | Bandeira | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:flash-dynamic` | Raio | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:flash-front` | Raio | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:flash-iso` | Raio | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:folder-dynamic` | Pasta | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:folder-fav-dynamic` | Pasta favorita | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:folder-fav-front` | Pasta favorita | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:folder-fav-iso` | Pasta favorita | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:folder-front` | Pasta | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:folder-iso` | Pasta | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:folder-new-dynamic` | Pasta nova | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:folder-new-iso` | Pasta nova | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:forward-dynamic` | Avançar | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:forward-front` | Avançar | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:forward-iso` | Avançar | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:gift-dynamic` | Presente | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:gift-front` | Presente | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:gift-iso` | Presente | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:girl-dynamic` | Menina | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:girl-front` | Menina | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:girl-iso` | Menina | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:glass-dynamic` | Copo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:glass-front` | Copo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:glass-iso` | Copo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:gym-dynamic` | Academia | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:gym-front` | Academia | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:gym-iso` | Academia | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:hash-dynamic` | Hashtag | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:hash-front` | Hashtag | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:hash-iso` | Hashtag | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:headphone-dynamic` | Fone | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:headphone-front` | Fone | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:headphone-iso` | Fone | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:heart-dynamic` | Coração | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:heart-front` | Coração | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:heart-iso` | Coração | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:key-dynamic` | Chave | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:key-front` | Chave | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:key-iso` | Chave | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:lab-dynamic` | Laboratório | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:lab-front` | Laboratório | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:lab-iso` | Laboratório | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:link-dynamic` | Link | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:link-front` | Link | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:link-iso` | Link | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:location-dynamic` | Localização | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:location-front` | Localização | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:location-iso` | Localização | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:lock-dynamic` | Cadeado | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:lock-front` | Cadeado | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:lock-iso` | Cadeado | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:locker-dynamic` | Armário | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:locker-front` | Armário | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:locker-iso` | Armário | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:magic-trick-dynamic` | Mágica | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:magic-trick-front` | Mágica | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:magic-trick-iso` | Mágica | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:mail-dynamic` | E-mail | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:mail-front` | E-mail | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:mail-iso` | E-mail | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:map-pin-dynamic` | Pino de mapa | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:map-pin-front` | Pino de mapa | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:map-pin-iso` | Pino de mapa | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:medal-dynamic` | Medalha | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:medal-front` | Medalha | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:medal-iso` | Medalha | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:megaphone-dynamic` | Megafone | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:megaphone-front` | Megafone | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:megaphone-iso` | Megafone | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:mic-dynamic` | Microfone | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:mic-front` | Microfone | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:mic-iso` | Microfone | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:mobile-dynamic` | Celular | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:mobile-front` | Celular | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:mobile-iso` | Celular | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:money-bag-dynamic` | Saco de dinheiro | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:money-bag-front` | Saco de dinheiro | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:money-bag-iso` | Saco de dinheiro | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:money-dynamic` | Dinheiro | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:money-front` | Dinheiro | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:money-iso` | Dinheiro | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:moon-dynamic` | Lua | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:moon-front` | Lua | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:moon-iso` | Lua | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:music-dynamic` | Música | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:music-front` | Música | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:music-iso` | Música | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:next-dynamic` | Próximo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:next-front` | Próximo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:next-iso` | Próximo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:notebook-dynamic` | Caderno | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:notebook-front` | Caderno | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:notebook-iso` | Caderno | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:notify-heart-dynamic` | Notificação de curtida | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:notify-heart-front` | Notificação de curtida | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:notify-heart-iso` | Notificação de curtida | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:painting-brush-dynamic` | Pincel | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:painting-brush-front` | Pincel | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:painting-brush-iso` | Pincel | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:painting-kit-dynamic` | Kit de pintura | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:painting-kit-front` | Kit de pintura | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:painting-kit-iso` | Kit de pintura | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:pause-dynamic` | Pausa | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:pause-front` | Pausa | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:pause-iso` | Pausa | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:pencil-dynamic` | Lápis | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:pencil-front` | Lápis | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:pencil-iso` | Lápis | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:picture-dynamic` | Imagem | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:picture-front` | Imagem | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:picture-iso` | Imagem | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:pin-dynamic` | Tachinha | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:pin-front` | Tachinha | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:pin-iso` | Tachinha | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:play-dynamic` | Play | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:play-front` | Play | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:play-iso` | Play | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:plus-dynamic` | Mais | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:plus-front` | Mais | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:plus-iso` | Mais | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:pound-dynamic` | Libra | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:pound-front` | Libra | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:pound-iso` | Libra | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:puzzle-dynamic` | Quebra-cabeça | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:puzzle-front` | Quebra-cabeça | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:puzzle-iso` | Quebra-cabeça | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:rocket-dynamic` | Foguete | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:rocket-front` | Foguete | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:rocket-iso` | Foguete | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:roll-brush-dynamic` | Rolo de pintura | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:roll-brush-front` | Rolo de pintura | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:roll-brush-iso` | Rolo de pintura | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:rupee-dynamic` | Rúpia | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:rupee-front` | Rúpia | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:rupee-iso` | Rúpia | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:scissor-dynamic` | Tesoura | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:scissor-front` | Tesoura | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:scissor-iso` | Tesoura | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:setting-dynamic` | Configuração | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:setting-front` | Configuração | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:setting-iso` | Configuração | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:shield-dynamic` | Escudo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:shield-front` | Escudo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:shield-iso` | Escudo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:sphere-dynamic` | Esfera | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:star-dynamic` | Estrela | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:star-front` | Estrela | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:star-iso` | Estrela | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:sun-dynamic` | Sol | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:sun-front` | Sol | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:sun-iso` | Sol | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:takeway-cup-dynamic` | Café para viagem | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:takeway-cup-front` | Café para viagem | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:takeway-cup-iso` | Café para viagem | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:target-dynamic` | Alvo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:target-front` | Alvo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:target-iso` | Alvo | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:tea-cup-dynamic` | Xícara | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:tea-cup-front` | Xícara | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:tea-cup-iso` | Xícara | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:text-dynamic` | Texto | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:text-front` | Texto | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:text-iso` | Texto | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:thumb-down-dynamic` | Não gostei | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:thumb-down-front` | Não gostei | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:thumb-down-iso` | Não gostei | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:thumb-up-dynamic` | Curtir | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:thumb-up-front` | Curtir | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:thumb-up-iso` | Curtir | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:tick-dynamic` | Check | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:tick-front` | Check | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:tick-iso` | Check | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:toggle-dynamic` | Botão liga e desliga | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:toggle-front` | Botão liga e desliga | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:toggle-iso` | Botão liga e desliga | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:tools-dynamic` | Ferramentas | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:tools-front` | Ferramentas | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:tools-iso` | Ferramentas | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:trash-can-dynamic` | Lixeira | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:trash-can-front` | Lixeira | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:trash-can-iso` | Lixeira | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:travel-dynamic` | Viagem | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:travel-front` | Viagem | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:travel-iso` | Viagem | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:trophy-dynamic` | Troféu | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:trophy-front` | Troféu | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:trophy-iso` | Troféu | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:umbrella-dynamic` | Guarda-chuva | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:umbrella-front` | Guarda-chuva | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:umbrella-iso` | Guarda-chuva | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:video-cam-dynamic` | Filmadora | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:video-cam-front` | Filmadora | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:video-cam-iso` | Filmadora | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:wallet-dynamic` | Carteira | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:wallet-front` | Carteira | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:wallet-iso` | Carteira | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:wifi-dynamic` | Wi-fi | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:wifi-front` | Wi-fi | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:wifi-iso` | Wi-fi | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:yuan-dynamic` | Yuan | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:yuan-front` | Yuan | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:yuan-iso` | Yuan | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:zoom-dynamic` | Lupa | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:zoom-front` | Lupa | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:zoom-iso` | Lupa | Elementos › Ícones 3D | argila; colorido; degradê; escuro | simples | pack |
| `video:icone-3d:fluent-alerta` | Alerta | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-ampulheta` | Ampulheta | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-balanca` | Balanca | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-balao-fala` | Balao fala | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-bola-cristal` | Bola cristal | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-brilhos` | Brilhos | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-cadeado` | Cadeado | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-calendario` | Calendario | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-camera-foto` | Camera foto | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-cartao-credito` | Cartao credito | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-casa` | Casa | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-celular` | Celular | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-cerebro` | Cerebro | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-chave` | Chave | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-check-3d` | Check | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-claquete` | Claquete | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-coracao` | Coracao | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-cronometro` | Cronometro | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-dente` | Dente | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-despertador` | Despertador | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-diamante` | Diamante | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-documento` | Documento | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-elo-3d` | Elo | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-engrenagem` | Engrenagem | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-envelope` | Envelope | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-escova-dente` | Escova dente | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-estetoscopio` | Estetoscopio | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-estrela` | Estrela | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-festa` | Festa | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-filmadora` | Filmadora | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-fogo` | Fogo | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-foguete` | Foguete | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-fone` | Fone | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-globo` | Globo | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-grafico-barras` | Grafico barras | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-grafico-caindo` | Grafico caindo | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-grafico-subindo` | Grafico subindo | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-ima` | Ima | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-lampada` | Lampada | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-lupa` | Lupa | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-maca` | Maca | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-martelo` | Martelo | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-megafone` | Megafone | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-microfone` | Microfone | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-moeda` | Moeda | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-nota-dolar` | Nota dolar | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-notebook` | Notebook | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-pelicula` | Pelicula | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-pino-mapa` | Pino mapa | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-prancheta` | Prancheta | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-predio` | Predio | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-presente` | Presente | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-robo` | Robo | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-saco-dinheiro` | Saco dinheiro | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-sacolas` | Sacolas | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-sino` | Sino | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-tachinha` | Tachinha | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-tesoura` | Tesoura | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-trofeu` | Trofeu | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-3d:fluent-x-errado` | X errado | Elementos › Ícones 3D › Emoji 3D |  | simples | pack |
| `video:icone-traco:apple` | Apple | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:arrow-down` | Arrow down | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:arrow-right` | Arrow right | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:arrow-up-right` | Arrow up right | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:audio-waveform` | Audio waveform | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:award` | Award | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:baby` | Baby | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:badge-check` | Badge check | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:bell` | Bell | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:book-open` | Book open | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:bookmark` | Bookmark | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:brain` | Brain | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:briefcase` | Briefcase | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:brush` | Brush | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:building-2` | Building 2 | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:cake` | Cake | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:calculator` | Calculator | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:calendar` | Calendar | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:camera` | Camera | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:captions` | Captions | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:car` | Car | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:chart-bar` | Chart bar | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:chart-line` | Chart line | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:chart-pie` | Chart pie | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:check` | Check | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:circle-check` | Circle check | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:circle-help` | Circle help | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:circle-pause` | Circle pause | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:circle-play` | Circle play | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:circle-x` | Circle x | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:clipboard-list` | Clipboard list | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:clock` | Clock | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:cloud-upload` | Cloud upload | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:coffee` | Coffee | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:coins` | Coins | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:corner-down-right` | Corner down right | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:credit-card` | Credit card | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:crop` | Crop | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:crown` | Crown | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:dollar-sign` | Dollar sign | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:download` | Download | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:droplet` | Droplet | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:dumbbell` | Dumbbell | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:eye` | Eye | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:fast-forward` | Fast forward | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:file` | File | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:file-text` | File text | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:film` | Film | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:flame` | Flame | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:folder` | Folder | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:folder-open` | Folder open | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:frown` | Frown | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:gavel` | Gavel | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:gift` | Gift | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:globe` | Globe | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:graduation-cap` | Graduation cap | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:hand` | Hand | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:handshake` | Handshake | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:headphones` | Headphones | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:heart` | Heart | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:heart-pulse` | Heart pulse | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:hospital` | Hospital | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:hourglass` | Hourglass | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:house` | House | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:image` | Image | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:info` | Info | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:key` | Key | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:keyboard` | Keyboard | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:landmark` | Landmark | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:laptop` | Laptop | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:layers` | Layers | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:layout-template` | Layout template | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:leaf` | Leaf | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:lightbulb` | Lightbulb | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:link` | Link | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:list-checks` | List checks | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:loader-circle` | Loader circle | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:lock` | Lock | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:magnet` | Magnet | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:map-pin` | Map pin | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:maximize` | Maximize | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:medal` | Medal | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:megaphone` | Megaphone | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:menu` | Menu | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:message-circle` | Message circle | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:mic` | Mic | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:minimize` | Minimize | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:monitor` | Monitor | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:moon` | Moon | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:mouse-pointer-2` | Mouse pointer 2 | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:move` | Move | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:move-right` | Move right | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:music` | Music | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:notebook-pen` | Notebook pen | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:palette` | Palette | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:paperclip` | Paperclip | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:party-popper` | Party popper | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:pen-tool` | Pen tool | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:percent` | Percent | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:pill` | Pill | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:play` | Play | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:plus` | Plus | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:pointer` | Pointer | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:presentation` | Presentation | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:receipt` | Receipt | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:refresh-cw` | Refresh cw | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:repeat` | Repeat | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:rewind` | Rewind | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:rocket` | Rocket | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:ruler` | Ruler | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:scale` | Scale | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:school` | School | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:scissors` | Scissors | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:search` | Search | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:send` | Send | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:settings` | Settings | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:share-2` | Share 2 | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:shield` | Shield | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:shopping-bag` | Shopping bag | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:shuffle` | Shuffle | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:sliders-horizontal` | Sliders horizontal | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:smartphone` | Smartphone | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:smile` | Smile | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:sparkles` | Sparkles | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:square-check` | Square check | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:star` | Star | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:stethoscope` | Stethoscope | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:store` | Store | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:sun` | Sun | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:syringe` | Syringe | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:tag` | Tag | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:target` | Target | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:thumbs-up` | Thumbs up | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:ticket` | Ticket | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:timer` | Timer | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:train-front` | Train front | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:trending-up` | Trending up | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:triangle-alert` | Triangle alert | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:trophy` | Trophy | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:type` | Type | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:upload` | Upload | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:users` | Users | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:utensils` | Utensils | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:video` | Video | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:volume-2` | Volume 2 | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:wallet` | Wallet | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:wand-sparkles` | Wand sparkles | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:x` | X | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:zap` | Zap | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `video:icone-traco:zoom-in` | Zoom in | Elementos › Ícones de traço |  | simples | copia-e-cola |
| `pagina:icone:heroicons` | Ícones heroicons | Elementos › Ícones de traço › Bibliotecas para página |  | simples | copia-e-cola |
| `pagina:icone:hugeicons` | Ícones hugeicons | Elementos › Ícones de traço › Bibliotecas para página |  | simples | copia-e-cola |
| `pagina:icone:lucide` | Ícones lucide | Elementos › Ícones de traço › Bibliotecas para página |  | simples | copia-e-cola |
| `pagina:icone:phosphor` | Ícones phosphor | Elementos › Ícones de traço › Bibliotecas para página |  | simples | copia-e-cola |
| `pagina:icone:remix` | Ícones remix | Elementos › Ícones de traço › Bibliotecas para página |  | simples | copia-e-cola |
| `pagina:icone:tabler` | Ícones tabler | Elementos › Ícones de traço › Bibliotecas para página |  | simples | copia-e-cola |
