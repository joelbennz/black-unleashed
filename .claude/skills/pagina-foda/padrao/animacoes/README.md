# Biblioteca de animações (35 efeitos, JavaScript puro)

Origem: biblioteca do **Augusto Fonteboa**, designer do time (https://augustofonte.com/animacao/). Guardada aqui como **banco de ideias e código** para as próximas páginas. Nenhuma depende de biblioteca externa e todas respeitam "reduzir movimento".

- `biblioteca.html`: a página inteira, funcionando offline. Abra no navegador para ver cada efeito rodando.
- `efeitos/NN-nome.html`: um arquivo por efeito, com a marcação e a função `FX.nome`.
- `base.js`: utilidades comuns (`prog`, `onScroll`, `loop`, `onEnter`, `fitCanvas`, `pointer`, `clamp`, `lerp`, `ease`). Cole uma vez antes dos efeitos.

## Como usar num projeto Next.js (como o modelo)

1. Crie um componente `"use client"` com um `ref` no elemento.
2. No `useEffect`, cole a função do efeito e chame `FX.nome(ref.current, { replay(){} })`.
3. Copie as classes `.vm-*` necessárias do `<style>` da `biblioteca.html` para o `globals.css`, e troque as cores pelas da marca: no original, laranja `#F97316` e violeta `#6C4BF4`; no nosso padrão, o degradê do deck.
4. Os efeitos de canvas e laço (`net`, `trail`, `mesh`, `stars`, `shader`, `particleText`, `escape`, `frames`) já pausam fora da tela pelo `loop()` do `base.js`. Ainda assim, **use no máximo 1 ou 2 por página**, porque pesam no celular.

## Catálogo · o que é e onde usar numa página de venda

Legenda: ⭐ casa muito com o nosso padrão · ✅ já existe algo parecido no exemplo (`../../exemplos/talk-unleashed/modelo-v6/`).

### Rolagem como controle
| # | Efeito | O que faz | Onde usar na página de venda |
|---|---|---|---|
| 01 | `stack` · Cartões que empilham ⭐ | O cartão trava no topo e o próximo sobe por cima, e os de baixo encolhem | Passo a passo ("3 passos"), os 3 agentes, módulos do curso |
| 02 | `hgal` · Galeria que anda de lado ⭐ | Rola para baixo e a fita anda para o lado | Prints do produto, depoimentos, cases |
| 03 | `frames` · Sequência quadro a quadro | A rolagem vira a linha do tempo de uma animação | Produto girando ou "montando" ao rolar (hero de produto físico) |
| 04 | `fillText` · Texto que se preenche ⭐ | As palavras ganham cor conforme a rolagem | Frase-tese ("Toda venda é uma conversa"), manifesto |
| 05 | `mask` · Máscara que revela | Um círculo cresce e revela a camada de baixo | Antes e depois, "o problema → a solução" |
| 06 | `slats` · Faixas que se montam | A imagem chega em tiras que se encaixam | Entrada da foto do expert ou do mockup principal |
| 07 | `timeline` · Linha do tempo que se desenha ⭐ | O traço cresce e os marcos acendem | História do dono, jornada do cliente, cronograma do lançamento |
| 08 | `cube` · Objeto que gira | A rolagem gira um objeto de 4 faces | 4 pilares, 4 etapas da jornada |

### Ponteiro e física
| # | Efeito | O que faz | Onde usar |
|---|---|---|---|
| 09 | `cursor` · Cursor com atraso | Ponto + anel que chega depois | Páginas "premium" no computador (evitar em página de venda longa) |
| 10 | `inertia` · Rolagem com inércia | O conteúdo persegue a rolagem | Sites institucionais e portfólio; em página de venda, com cuidado |
| 11 | `drag` · Arrastar e deslizar ⭐ | Arrasta e continua com atrito | Carrossel de depoimentos ou prints no celular |
| 12 | `spotlight` · Holofote no ponteiro ✅ | Brilho segue o mouse (variáveis CSS) | Cards de vidro (já usamos `.spot` na v4) |
| 13 | `escape` · Partículas que fogem | Pontos fogem do ponteiro e voltam | Fundo do hero de produto de tecnologia |
| 14 | `elastic` · Botão com mola ⭐ | Botão magnético com mola de verdade | Botão principal de compra (no computador) |

### Texto tratado por partes
| # | Efeito | O que faz | Onde usar |
|---|---|---|---|
| 15 | `scramble` · Embaralhar letras ⭐ | Letras giram como painel de aeroporto | Palavra-chave de tecnologia ("IA", nome do produto), reveal do segredo ("É o Claude") |
| 16 | `wordReveal` · Revelar palavra por palavra ⭐ | Cada palavra entra com atraso | Headline do hero, frase de fechamento |
| 17 | `rotWords` · Palavras que se alternam ⭐ | A palavra troca dentro do título | "Conversa no seu **Instagram / WhatsApp / direct / story**" |
| 18 | `odometer` · Odômetro ⭐ | Dígitos rolam até o número | Números de prova ("R$ [N] mi+", "15 anos"), preço |
| 19 | `countdown` · Contador regressivo ⭐ | Conta o tempo até uma data | Fim do lote, fim do bônus. **Só com prazo real** |

### Listas e layout
| # | Efeito | O que faz | Onde usar |
|---|---|---|---|
| 20 | `flipList` · Reordenar lista | Itens deslizam ao trocar a ordem | Ranking, "antes e depois" de prioridade |
| 21 | `flipFilter` · Filtro de galeria ⭐ | Filtra e os itens deslizam para as vagas | Modelos de agente por nicho, galeria de cases |
| 22 | `morph` · Janela que nasce do card ⭐ | O modal abre a partir do card clicado | Detalhe de bônus, de módulo, de agente |
| 23 | `accordionH` · Painéis que cedem espaço | Um painel abre e os outros encolhem | Os 3 agentes no computador, planos |
| 24 | `infinite` · Carregar ao chegar no fim | Itens novos entram no fim da lista | Mural de depoimentos e prints |

### Dados que se constroem
| # | Efeito | O que faz | Onde usar |
|---|---|---|---|
| 25 | `bars` · Gráfico de barras ⭐ | Barras sobem e o número conta | Comparativo "com x sem", resultados |
| 26 | `ring` · Anel de progresso ✅ | O círculo se completa | Garantia (já na v4), % de resposta |
| 27 | `lineChart` · Gráfico de linha ⭐ | A linha se desenha e os pontos aparecem | Evolução de faturamento ou leads |

### Desenho direto na tela (canvas)
| # | Efeito | O que faz | Onde usar |
|---|---|---|---|
| 28 | `net` · Partículas conectadas ⭐ | Pontos ligados por linhas | Fundo de "cérebro/rede": combina com o Oráculo e o Fractal |
| 29 | `confetti` · Confete ⭐ | Confete com física | Ao clicar em comprar, terminar o simulador ou marcar um checklist |
| 30 | `trail` · Rastro de fluido | Rastro que some aos poucos | Fundo interativo de hero |
| 31 | `mesh` · Malha que ondula | Grade em perspectiva ondulando | Fundo de seção "tecnologia" ou "dados" |
| 32 | `stars` · Viagem pelas estrelas | Estrelas vindo na sua direção | Abertura, "o futuro", revelação |

### Onde a página vira outra coisa
| # | Efeito | O que faz | Onde usar |
|---|---|---|---|
| 33 | `shader` · Fundo com shader ⭐ | Cor animada calculada pela placa de vídeo | Fundo do hero ou do fechamento, no lugar das auroras |
| 34 | `particleText` · Texto de partículas ⭐ | A palavra vira pontos vivos | Nome do produto no hero, revelação ("É o Claude") |
| 35 | `viewT` · Transição entre telas | Passagem suave entre telas (View Transitions) | Funis de várias etapas, quiz, abas |

## Regras de uso (para não virar circo)

- **Uma assinatura por dobra.** Escolha o efeito que conta a história daquela dobra, e não vários.
- **Celular primeiro:** prefira os efeitos de rolagem, texto e dados, que funcionam no toque. Os de ponteiro (`cursor`, `elastic`, `escape`, `trail`) são só de computador.
- **No máximo 1 ou 2 canvas pesados** (`shader`, `particleText`, `stars`, `net`, `mesh`) por página.
- **`countdown` só com data real.** Contador falso é promessa falsa.
- Todos já respeitam "reduzir movimento". Mantenha isso ao adaptar.

## Exemplo: como foram aplicados na página da Talk Unleashed

Versões em React prontas em `animacoes/react-fx.tsx`: RotWords, Scramble, Odometer, Confetti e NetBackground.

- `rotWords` no hero: "conversa no seu **Instagram / WhatsApp / direct / story**".
- `scramble` ou `particleText` no "É o **Claude**".
- `odometer` nos cards "15 anos" e "R$ [N] mi+".
- `fillText` no "Toda venda é uma conversa".
- `net` atrás do Oráculo; `confetti` quando o simulador termina ("No ar").
- `stack` para os 3 agentes no celular, como alternativa às abas.
