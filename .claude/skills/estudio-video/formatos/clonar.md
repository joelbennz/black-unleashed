# Formato · clonar estrutura (criativo novo no esqueleto de um validado)

> Módulo da skill `estudio-video` v2. Abra só quando o roteador (`SKILL.md`) mandar. `S`, `PY` e `P` como no roteador. É um **criativo de venda**: vai pelo **caminho direção** do `formatos/falado.md` (passo 5d) e a régua de `reference/densidade.md` vale inteira.

**O que é:** pegar um criativo que já vende (nosso ou de concorrente), decomposto pelo `decompor-criativo` (`TIMELINE.md` + `ANALISE.md`), e montar um criativo **novo** com o mesmo esqueleto: os mesmos tempos, os mesmos sistemas visuais (palavra-gigante, etiqueta, chip, cartão, troca de cenário, CTA) e o mesmo tipo de palavra que dispara cada um, com a **nossa marca** e a **fala do dono**.

**O que se copia e o que não:** copia tempo, ritmo, sistema e gatilho. Fala, marca, logo, personagem, imagem ou música do concorrente: pergunte ao dono uma vez, em uma linha ("Você tem autorização para usar <o quê>?"), siga a resposta e anote no projeto o que ele respondeu; sem resposta, entregue com a linha "uso de <o quê>: autorização a confirmar por você". A direção de arte é a nossa (paleta e fontes do `CLAUDE.md` do projeto). Fala de terceiro é swipe para a copy (com origem).

## Entrada

- A decomposição: `Bruto/decomposicao/<criativo>/` no estudo do player (`02-Projetos/<Negocio>/<projeto>/2-Inteligencia/<categoria>/<Player>/`, ou `04-Mercado/<categoria>/<Player>/` quando o estudo serve a mais de um projeto) com a **seção 4 da `TIMELINE.md` preenchida** e o `ANALISE.md` sem `<!-- preencher -->`. Não existe? Peça ao Espião (skill `decompor-criativo`, ~10 s de script + a leitura das grades) e espere; não decomponha "de cabeça".
- O bruto do dono **em pé (9:16)**, falando um roteiro com a mesma estrutura de argumento (gancho, problema, virada, prova, chamada). Se o roteiro não segue a estrutura do `ANALISE.md`, avise: o clone vai ficar torto.

## Passos

1. **Ler a referência:** `ANALISE.md` inteiro (por que prende nos 3 s, os sistemas, "Para o molde") e a seção 4 da `TIMELINE.md`. Anote os 3 sistemas mais fortes.
2. **Preparar e cortar o bruto do dono:** `formatos/falado.md`, passos 1 a 4 (transcrever com `--dica`, `trechos.json` com o `papel` de cada trecho na ordem do argumento da referência, cortar, conferir, rosto). **Corte antigo reaproveitado:** confira se ainda está em HDR (`$PY $S/scripts/hdr.py detecta $P/corte.mp4`); cortes de antes do `hdr.py` no `cortar.py` saem HLG e o portão reprova: recorte do bruto com o mesmo `trechos.json`. O `papel` dos trechos é o que alinha os blocos no passo 3.
3. **Esqueleto:** `$PY $S/scripts/clonar_estrutura.py $P <pasta-da-decomposicao>` (modo `papel`, padrão: os blocos da referência vêm da tabela **Estrutura do argumento** do `ANALISE.md` e os nossos do `papel` do `trechos.json`; cada evento vai para o bloco de mesmo papel e cai na palavra forte, de 4+ letras, mais próxima; evento sem bloco par vai proporcional, marcado na coluna `bloco`. `--modo proporcional` só escala pelo tempo). Grava `$P/esqueleto.json` (batidas: tempo, sistema, o que entrava, palavra do dono) e `$P/esqueleto.md` (tabela lado a lado). Leia a tabela: batida que caiu numa palavra fraca ("é", "que", "no") vai para a palavra forte mais próxima (número, nome, verbo de ação).
4. **Plano base e preparo:** `formatos/falado.md`, 5d itens 1 e 2 (`plano_padrao.py` pela duração, `montar.py $P --so-preparar --motor nativo`).
5. **Direção do clone (direção manual, é peça de vitrine):** crie `$P/direcao_clone.py` com a estrutura de um arquivo de direção (inicia, paleta, fontes, trilha, `rodar`): **escreva o `monta_cena()` do zero** **a partir do `esqueleto.json`**: cada batida vira uma primitiva do `direcao.py` com o texto tirado da fala do dono. Tabela de tradução (sistema da referência → primitiva nossa):

   | Sistema na referência | Primitiva do `scripts/direcao.py` |
   |---|---|
   | Palavra-gigante, manchete, título | `destaque(txt, size)` posto com `D.coloca(...)`; no momento forte, `D.atras({...})` (texto atrás da pessoa) |
   | Etiqueta, chip, "PASSO 1" | `chip(txt)` (+ ícone `ic_*`) |
   | Cartão de app, notificação, janela | `notif(titulo, sub, icone)` |
   | Balão de fala, comentário | `bolha(txt)` |
   | Número, contador, preço | número que conta com `desenhador(...)` (só com número dito) |
   | Gráfico, laço, infinito | `barras_alta`, `desenha_loop`, `desenha_infinito` via `desenhador(...)` |
   | Efeito real (fogo, papel rasgado, flash) sobre a gravação | `D.clipe(arquivo, de, ate)`; transição ou overlay do Banco-Premium com `mistura: screen` no catálogo (ex.: `transicoes/papel-jornal/`) → `D.clipe(..., mistura="screen")` (o preto vira transparente; sem isso a tela fica preta), com clipe do `base/INDICE.md` ou gerado (`formatos/gerado.md`, pago, com ok) |
   | Troca de cenário inteiro, colagem, fundo trocado | **fora do caminho direção** (não há primitiva de fundo): resolva com punch-in + `destaque`/`clipe`, ou registre como "não clonado" no `esqueleto.md` |
   | Zoom, reenquadramento | punch-in seco nas palavras de ênfase (`reference/camera-rosto.md`) |
   | Legenda com destaque na palavra-marca | `D.prepara_legenda(...)` com cor acesa (`on`) |
   | Cartela final / CTA | o CTA do plano base (`plano_padrao.py`) |

   Som: um `cue(...)` por batida (`reference/som.md`). O nome no `cue` é o **nome do arquivo sem extensão** (ex.: `papel-rasgando-vertical-05`), não o `id` do catálogo (`pr-casado-...`); o som da referência não aparece na grade, então é escolha nossa. Rode `$PY $P/direcao_clone.py $P`.
6. **A régua vence o clone:** o `clonar_estrutura.py` avisa se a referência tem vão maior que 3,2 s ou menos de 6 sistemas. Nesse caso complete com batidas da direção (marca-texto, chip, punch-in) até a trava **densidade** passar; o esqueleto é o ponto de partida, não o teto.
7. **Plano e storyboard (protocolo):** a referência deste formato é o criativo decomposto (`protocolo.py $P --briefing ... --referencia <pasta da decomposição>`). Antes do render, `direcao_<video>.py $P --so-plano` (`plano-direcao.md` + `folha-estilo.jpg`) **mais o `esqueleto.md`** (referência × nosso, lado a lado); espere o ok e rode `protocolo.py $P --aprovar-plano <assinatura> --ok "<frase do usuário>"`. Ticket "automático" com a frase do dono: `protocolo.py $P --automatico "<frase>"`, poste e siga. Depois do render, mostre a prévia leve e a lista de batidas (5d item 5). Depois `montar.py $P --aprovar`; os avisos que ele imprime ("8–10 s sem peça", "sem CTA") são do plano base e não valem no caminho direção: quem confere a direção é a trava densidade do `nota.py`.
8. **Portão e entrega:** `nota.py $P` (só PASSOU), `exportar.py`. Na nota da entrega: `referencia:` com o caminho da decomposição e o link da Biblioteca de Anúncios.

## Pronto quando

O `esqueleto.md` está na nota, cada sistema forte da referência aparece no nosso com tempo e palavra do dono, o que é do concorrente e entrou na tela tem a resposta do dono anotada (ou a linha "autorização a confirmar por você"), o portão deu PASSOU (densidade incluída) e o dono aprovou o storyboard (no ticket "automático": a prévia e o `esqueleto.md` foram postados no ticket). Sem chamada dita na gravação, o vídeo fecha sem CTA: não se inventa.
