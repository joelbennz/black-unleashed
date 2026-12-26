---
tipo: regra
ticket: <id do ticket>
autor: Diretor de Criação
data: 2027-10-26
---
# Regras dos 2 DNAs do `editor-reels` (1 página para o dono)

**Lei:** o vídeo nasce em **um** DNA e termina nele. Peça, som, fonte e transição que não estão na lista do DNA escolhido **não entram**, nem "só uma". O DNA escolhido fica em `_Sistema/config.md` do cliente (`dna_reels: editorial | impacto`) e o próximo vídeo já sai nele. Paleta e fontes **do cliente** valem nos dois (sem marca do cliente, o fallback abaixo; nunca Montserrat/Inter por padrão, nem os verdes de check do B3).

## Roteador (qual skill para qual pedido)

| O pedido é... | Skill |
|---|---|
| Pessoa falando + motion (Reels, anúncio, criativo) | `editor-reels` (2 DNAs) |
| Vídeo 100% animado / filme animado, sem pessoa | `editor-animacao` (`gerar-video` só com ok do gasto) |
| Apresentação de software/programa (gravação de tela) | `editor-software` |
| Corte de live/aula/podcast, VSL longa | `editor-cortes` |

Nunca duas skills no mesmo vídeo. Pedido que mistura (ex.: reel com demo de software) = dois vídeos, ou o dono escolhe qual pesa mais.

## DNA Editorial (motor: Creator Studio)

Sensação: revista, calma, premium. **Poucos efeitos, fortes**: 2 a 4 no vídeo todo.

| | Lista fechada |
|---|---|
| **Peças (efeitos do Studio)** | Pull-Back Reveal · Freeze and Label · Pointer Callout · Timeline Burn · Before/After · Zoom-Through Cut · UI World e Phone Mockup (só se a câmera deixar: o `footage_check` manda) |
| **Legenda** | serifa chique: estilos `vanity`, `cool-dude`, `viral-guy`, `field-notes` ou `signature` do Studio; uma só por vídeo |
| **Fontes** | do cliente. Fallback: Instrument Serif ou Playfair Display (título/legenda) + Figtree (apoio) |
| **Sons** | poucos e macios, 6 a 10 no vídeo: pop, tick, click, whoosh leve, zoom-lente, câmera, brilho, papel; mais o som próprio de cada efeito do Studio. Sem glitch, fogo, impacto pesado, dinheiro, scratch |
| **Transições** | corte seco + as do próprio efeito (Zoom-Through Cut, Pull-Back). Nada de banco de transição (luz, papel-jornal, queima-filme, leader) |
| **Proibido** | texto atrás da pessoa em tom de grito, carimbo, glitch, P&B de choque, flare, HUD, palavra gigante |

## DNA Impacto (motor: editor-video/EDIT IA + Banco-Estudio + Banco-Premium)

Sensação: criativo de venda, algo novo a cada 2 a 3 s. Régua de `reference/densidade.md` vale inteira.

| | Lista fechada |
|---|---|
| **Peças** | as do `cenas/catalogo-pecas.json` (gancho, destaque, lista, passos, tela, selo, objeção, número, CTA, logo, fundo, palavra gigante, chat IA, cartões 3D, carimbo, preço, objeto, HUD rosto, grade) + **texto atrás da pessoa** (1+ momento forte) + carimbos, glitch, P&B, flares (`overlays/flare`, `luz-vazada`, `particulas`) |
| **Legenda** | sans pesada de impacto (`bold`, `keyword`, `karaoke` ou a do cliente), 1 a 3 palavras |
| **Fontes** | do cliente. Fallback: Anton ou Archivo Black (título) + JetBrains Mono (rótulo) |
| **Sons** | **20 a 25 efeitos**, um por peça: impacto, whoosh, glitch, hud, clique, subida, camera, zoom, pop, brilho, contagem, dinheiro, scratch (Premium primeiro, depois Estúdio, via `rodizio-sons.json`) + trilha |
| **Transições** | corte de vidro, whoosh-corte, glitch, flare/luz, punch, wipe (`transicoes/luz`, `punch`, `wipe`); regra de `densidade.md` |
| **Proibido** | efeitos do Studio de "revista" (Pull-Back, Freeze and Label, Pointer Callout, Timeline Burn), legenda serifa, vídeo calmo sem som por peça |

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

Tripé · plano médio (cintura para cima) · espaço livre em volta da cabeça e dos ombros · luz de frente e suave, fundo sem desordem · 1080p ou mais, vertical, 30 fps · áudio limpo (lapela ou perto da boca). **Se o bruto vier em selfie fechada** (rosto enchendo a tela, câmera na mão), avisar antes: os efeitos grandes do Editorial (Pull-Back, Zoom-Through, UI World, Phone Mockup) **não entram**; o vídeo sai com os que a câmera permite, ou o cliente regrava.

## Situação do que foi pedido

- Lista fechada e texto da amostra: este arquivo. Trava técnica (script recusa peça/som fora da lista do DNA) é do Mestre de Skills/Dev; até lá o Revisor confere por leitura.
- Os "checks verdes" e as fontes Montserrat/Inter do B3 vêm de `cenas/estilo-padrao.json` (`marca` e `fonte_*`): a skill precisa ler a marca do cliente. Ajuste no Mestre de Skills.

## Regra de som (o dono, 26/10 · vale para os 2 DNAs)
- O "pop" NÃO acompanha toda peça. Use só onde reforça uma entrada importante.
- **Impacto:** cerca de **20 sons por vídeo** (proporcional à duração). **Editorial:** segue os 6 a 10 da tabela (DNA calmo), até o dono decidir outra coisa.
- **Nenhum arquivo de som se repete mais de 2 vezes** no mesmo vídeo. Rodízio pelo Banco-Premium e pelo banco do DNA.
- Conferência final: listar os sons usados com contagem por arquivo; qualquer arquivo com 3+ usos reprova.

## DNA Cinema (validado pelo dono em 30/10 · padrão das peças do dono)

**Origem:** VSL do Upsell 1 do Orquestrador (registro em `03-Validados/Criativos/2027-10-30-resultado-estilo-cinema-clone-humor.md`). O dono: "eu quero manter esse estilo nos meus anúncios e conteúdos". **É o DNA padrão do dono** (VSLs, anúncios e conteúdos dele); Editorial e Impacto continuam como opção para clientes. A lei vale igual: um vídeo, um DNA.

Sensação: filme. O dono fala, e o **clone dele vive a frase** com exagero engraçado; a edição é a prova do produto.

| | Lista fechada |
|---|---|
| **Peças** | o dono falando (base) · **clone do dono em cena cheia gerada** (a cada 15 a 25 s em VSL; 1 a 3 por anúncio/reel), sempre na frase que a imagem prova · **humor por exagero visual literal** (maestro de fraque, braços demais no caos, água virando vinho, saltar o cânion) · transformações (real → personagem, noite → manhã) · **prints reais grandes** correndo na tela · tipografia gigante em 2 níveis (rótulo mono espaçado + palavra em degradê laranja) · listas em 2 colunas |
| **Cor** | dor em P&B noir; virada, desejo e resultado em quente/dourado |
| **Legenda** | sans pesada, palavra-chave, desenhada por palavra (sem estado) |
| **Sons** | regras da VSL do front: centróide abaixo de 1.500 Hz, nenhum arquivo mais de 2 vezes, trilha por emoção, -16 LUFS |
| **Ferramentas** | Higgsfield via API (Grok Imagine para o clone a partir de um quadro do bruto, Kling 5 s para animar, Seedance para transformação). **Gasto só com ok do dono**, com teto por peça. **Prompt:** `gerar-video` com `generos/cinematic.md` (blocos do `base.md` §7) + identidade pelo personagem treinado da pessoa em cena, na plataforma que o dono usa, rosto nunca descrito |
| **Proibido** | rosto de terceiro reconhecível sem perguntar ao dono uma vez se ele tem autorização (sem resposta, entrega com "uso do rosto de <quem>: autorização a confirmar por você"); cena gerada no meio de explicação técnica; print vazio; print com preço, teto de verba ou nome interno que conflite com a oferta (ex.: "Cofre-Semente", "R$ 197"); vinheta de marca no fim (o vídeo acaba quando a fala acaba); mão ou braço "errado" que pareça defeito (exagero tem que ser claramente proposital) |

**Revisão obrigatória (crivo de alto nível):** folha de contato por parte + quadros exatos em volta de cada cena gerada; varredura de texto proibido em todas as telas; conferência de legenda e som. Só então vai ao dono.
