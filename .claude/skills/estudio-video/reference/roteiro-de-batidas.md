# Roteiro de batidas: o modo automático no nível da casa

**Quando:** todo criativo de venda no automático (sem conversa) e toda peça do lote. O agente escreve o `batidas.json` sozinho, lendo a
fala, sem perguntar nada ao usuário. Isso leva de 5 a 10 minutos. Depois o `scripts/direcao_roteiro.py` desenha a peça.
O `direcao_auto.py` (palavra solta a cada 2,4 s) **não** é mais o automático: foi reprovado ("bem abaixo de tudo que a gente já fez").
Ele fica só como último recurso, quando não há agente para ler a fala, e a entrega avisa isso.

**Régua:** o criativo de referência escolhido no briefing (protocolo, parada 1).

## Passos

1. `montar.py <P> --so-preparar` (corte, rosto, legenda, câmera), como sempre.
2. Leia `<P>/palavras_corte.json` e liste as palavras com índice: `i:palavra(início)`.
3. Divida a fala em **ideias**: gancho, promessa, como funciona (partes), objeção, virada, prova, chamada. Cada ideia vira uma peça
   que **diz a ideia**, não uma palavra solta. Use "AGENTE DE VENDAS" e não "NASCEU", "QUEM VAI CHEGAR" e não "QUERIA DO".
4. Escolha a peça pelo **formato da ideia**:

| A fala tem... | Peça |
|---|---|
| uma promessa ou resultado no gancho | `titulo` (topo pequeno + destaque em marca-texto + serif) |
| uma enumeração ("quem chega, o que eu quero saber, onde levar") | `lista`: um item por coisa dita, cada um na palavra em que é dito |
| uma explicação com partes que dura de 6 a 12 s | `tela`: tela cheia com o vídeo em PiP e itens que entram na palavra. **1 por vídeo** quando a fala explica algo |
| pergunta, diálogo ou objeção em voz de outro | `bolha` |
| uma palavra-soco ("fora.", "matou.") | `palavra` na cor de alerta |
| muitas tentativas, testes ou erros | `grade` (SIM vira ERRO em `vira`) |
| ligar, ativar ou pôr no ar | `toggle` |
| uma virada ("é justamente o contrário") | `vidro` + `serif` |
| condições ou requisitos ("se você sabe X, Y, Z") | `check` empilhado (y 250, 360, 470) |
| prova social ou acontecendo agora | `notificacoes` |
| número ou dinheiro dito | `numero` |
| uma frase-resumo forte | `destaque` |
| uma frase longa de contexto | `kicker` |
| chamada no fim ("clica", "comenta", "link") | `cta`, **obrigatório** se a fala chama |

5. **Texto atrás da pessoa** (`atras`) em 2 ou 3 momentos fortes (gancho, virada, conclusão), 2 linhas curtas.
6. `punch`: palavras de ênfase que não têm peça (título, palavra, serif e destaque já ganham punch sozinhos).
7. `PY direcao_roteiro.py <P> --checar` vale o roteiro: vão de no máximo 3,0 s, 6 ou mais tipos, `atras`, `cta` e palavra não dita.
   Corrija até passar. Os avisos de "não foi dito" você lê um a um: rótulo honesto do que foi dito passa ("etapas" por "cada etapa"),
   promessa nova não passa.
8. `PY direcao_roteiro.py <P> --so-plano`, depois abra e **olhe** a `saida/folha-estilo.jpg` (texto cortado, peça sobre olhos ou boca,
   peça vazia). Em seguida rode o protocolo: `--aprovar-plano` depois do ok, ou `--automatico "<frase do pedido>"`.
9. `PY direcao_roteiro.py <P>`, depois `nota.py <P>` e `protocolo.py <P> --comparar` / `--veredito`, e por fim `exportar.py`.

## Campos de cada peça

Tempo: um **inteiro** é o índice da palavra; um número **com ponto** é em segundos. `ate` é opcional e o padrão é 2,2 s, que para na próxima peça.

- `titulo`: `topo`, `destaque`, `serif`
- `kicker`, `destaque`, `palavra` (`cor`), `chip` (`icone`, `cor`) e `check`: `texto`
- `lista`: `itens` [{`em`, `texto`}]
- `bolha`: `itens` [{`em`, `texto`, `lado` esq/dir}]
- `tela`: `em`, `ate`, `kicker`, `titulo`, `serif`, `pip_rotulo`, `itens` [{`em`, `texto`, `sub`, `icone`}]
- `grade`: `titulo`, `n`, `texto`, `vira` {`em`, `titulo`, `texto`, `quais`}
- `toggle`: `texto`
- `numero`: `valor`, `prefixo`, `sufixo`, `rotulo`, `dinheiro`
- `notificacoes`: `itens` [{`em`, `titulo`, `sub`, `icone`}]
- `vidro`: `em`
- `cta`: `topo`, `texto`
- Topo do arquivo: `paleta` (acido, ouro ou gelo), `moldura` (cantos de mira HUD), `trilha`, `atras` [{`em`, `ate`, `linhas`}] e `punch` [índices]

Ícones: check, x, play, moeda, casa, calendario, estrela, seta, ponto.

## Erros que reprovam

- Peça com palavra solta tirada do meio da frase ("QUERIA DO", "GENTE DE", "CADA").
- Gráfico ou ícone genérico sem relação com a fala (barras e laço em rodízio).
- Vídeo sem nenhum momento de tela cheia quando a fala explica algo com partes.
- Fim sem CTA quando a fala chama.
