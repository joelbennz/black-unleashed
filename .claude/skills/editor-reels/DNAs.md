# Regras dos 2 DNAs do `editor-reels`

**Lei:** o vídeo nasce em **um** DNA e termina nele. Peça, som, fonte e transição que não estão na lista do DNA escolhido **não entram**, nem "só uma". O DNA escolhido fica em `_Sistema/config.md` do cliente (`dna_reels: editorial | impacto`) e o próximo vídeo já sai nele. Paleta e fontes **do cliente** valem nos dois (sem marca do cliente, o fallback abaixo; nunca Montserrat/Inter por padrão).

## Roteador (qual skill para qual pedido)

| O pedido é... | Skill |
|---|---|
| Pessoa falando + motion (Reels, anúncio, criativo) | `editor-reels` (2 DNAs) |
| Vídeo 100% animado / filme animado, sem pessoa | `editor-animacao` (`gerar-video` só com ok do gasto) |
| Apresentação de software/programa (gravação de tela) | `editor-software` |
| Corte de live/aula/podcast, VSL longa | `editor-cortes` |

**uma skill dirige o vídeo, e as outras só entregam peça.** A que dirige é dona do ritmo, da legenda, do som, do portão e do export. Peça de outra skill (3D da `rcx-blender-studio`, clipe da `gerar-video`, trecho animado, trecho de tela) entra no plano de cenas como material e passa pelo portão junto com o resto. Nunca duas skills montando o mesmo vídeo. Trecho curto de tela ou de 3D num reel é peça; demonstração inteira de software é outro vídeo, e o cliente escolhe.

**Peça em 3D conta como efeito forte do DNA:** no Editorial, no máximo 1 no vídeo, calma e nas cores do cliente; no Impacto, entra na conta da densidade, com som próprio. Nos dois, fora dos olhos e da boca.

## DNA Editorial

Sensação: revista, calma, premium. **Poucos efeitos, fortes**: 2 a 4 no vídeo todo.

| | Lista fechada |
|---|---|
| **Peças** | do `cenas/catalogo-pecas.json`, só as calmas: destaque, tela, número, passos, logo, CTA, fundo. Uma ideia visual por vídeo |
| **Legenda** | serifada, uma só por vídeo, 1 a 4 palavras por vez |
| **Fontes** | do cliente. Fallback: Instrument Serif ou Playfair Display (título/legenda) + Figtree (apoio) |
| **Sons** | poucos e macios, 6 a 10 no vídeo: pop, tick, click, whoosh leve, zoom-lente, câmera, brilho, papel. Sem glitch, fogo, impacto pesado, dinheiro, scratch |
| **Transições** | corte seco. Nada de banco de transição (luz, chicote, papel, furo, película, contagem) |
| **Proibido** | texto atrás da pessoa em tom de grito, carimbo, glitch, P&B de choque, flare, HUD, palavra gigante |

## DNA Impacto

Sensação: criativo de venda, algo novo a cada 2 a 3 s. Régua de `reference/densidade.md` vale inteira.

| | Lista fechada |
|---|---|
| **Peças** | as do `cenas/catalogo-pecas.json` (gancho, destaque, lista, passos, tela, selo, objeção, número, CTA, logo, fundo, palavra gigante, chat IA, cartões 3D, carimbo, preço, objeto, HUD rosto, grade) + **texto atrás da pessoa** (1+ momento forte) + carimbos, glitch, P&B, reflexos e luzes (`overlays/reflexo`, `luz-vazada`, `particulas`) |
| **Legenda** | sans pesada de impacto (`bold`, `keyword`, `karaoke` ou a do cliente), 1 a 3 palavras |
| **Fontes** | do cliente. Fallback: Anton ou Archivo Black (título) + JetBrains Mono (rótulo) |
| **Sons** | **20 a 25 efeitos**, um por peça: impacto, whoosh, glitch, hud, clique, subida, camera, zoom, pop, brilho, contagem, dinheiro, scratch (do banco de mídia, via `rodizio-sons.json`) + trilha |
| **Transições** | corte de vidro, whoosh-corte, glitch, luz, furo e película de filme, chicote de câmera (`transicoes/luz`, `furo`, `pelicula`, `chicote`); regra de `densidade.md` |
| **Proibido** | legenda serifa, vídeo calmo sem som por peça |

Valem nos dois: zona segura x 140–940, y 230–1530; nada sobre olhos e boca; nunca cortar negação; uma ideia visual por vídeo; HDR do iPhone tratado.

## Fluxo obrigatório (nesta ordem, cada passo com ok)

1. **Briefing + referência** (objetivo, público, duração, 1 criativo validado de referência; sem referência, a régua propõe 2 ou 3; se o cliente não tem e deixa a escolha com você, `protocolo.py --referencia nenhuma` e vale a régua do DNA).
2. **Amostra de 10 s do gancho nos 2 DNAs** (mesmo trecho, lado a lado). O cliente **escolhe vendo**. Grava `dna_reels` no `_Sistema/config.md` e o DNA no projeto (`protocolo.py <P> --dna editorial|impacto`): o portão mede cada DNA pela régua dele.
3. **Pauta cena a cena no DNA escolhido** (`plano-direcao.md` + folha), aprovada.
4. **Vídeo inteiro**, só com o que a lista do DNA permite.
5. **Conferência contra a referência** (`protocolo.py --comparar`) e contra a lista do DNA: peça, som, fonte ou transição fora da lista = reprova.

## Texto da amostra de 10 s (o agente manda ao cliente)

> Antes de editar o vídeo inteiro, fiz o **mesmo gancho de 10 segundos em dois estilos**.
> **Editorial:** elegante, legenda em serifa, poucos efeitos e bem marcados. Combina com marca premium, mentoria, autoridade calma.
> **Impacto:** rápido, texto atrás de você, carimbos, som a cada movimento. Combina com anúncio, venda direta, atenção no feed.
> Veja os dois e me diga qual é a sua cara. **Esse fica salvo e os próximos vídeos já saem nele**, sem misturar os dois estilos no mesmo vídeo.

## Regra de gravação (vai no briefing, antes de gravar)

Tripé · plano médio (cintura para cima) · espaço livre em volta da cabeça e dos ombros · luz de frente e suave, fundo sem desordem · 1080p ou mais, vertical, 30 fps · áudio limpo (lapela ou perto da boca). **Se o bruto vier em selfie fechada** (rosto enchendo a tela, câmera na mão), avisar antes: as peças grandes (tela cheia, fundo trocado) **ficam apertadas**; o vídeo sai com os que a câmera permite, ou o cliente regrava.

