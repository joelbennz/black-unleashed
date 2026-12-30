# Como usar o modo lote (criativos em volume)

Para várias gravações curtas de uma vez. Você joga os vídeos numa pasta, diz para que é o lote e qual a referência, aprova o plano de uma amostra, roda os comandos (preparar, status, prévias, aprovar, finais), aprova a lista das prévias e recebe os finais. Sem conversa vídeo a vídeo, mas nunca sem o seu ok no plano (protocolo do dono, 25/10).

**O que serve:** vídeos **em pé (9:16)**, uma pessoa falando, **sem duração fixa** (de 15 s até ~75 s). Pode ser um vídeo pronto por criativo ou **blocos gravados separados** (gancho + meio + CTA) que o lote junta sozinho: veja "Criativo por blocos" abaixo. Vídeo deitado ou quadrado é recusado. Vídeo que precisa de lista, tela de produto ou prova na tela não entra no lote (vai pelo fluxo normal).

## Passo a passo

`PY=~/.estudio-video/venv/bin/python` e `S=.claude/skills/estudio-video` (na pasta do cofre). `L` = a pasta do lote: o `trabalho/` da pasta do lote na pasta de mídia (ex.: `L="$(python3 $S/scripts/caminhos.py midia)/02-Projetos/<Negocio>/<projeto>/4-Entregas/Anuncios/2027-10-20-lote-outubro/trabalho"`; nos comandos, `$L`). No cofre, o lote é `4-Entregas/Anuncios/2027-10-20-lote-outubro/Lote.md`.

1. **Os vídeos:** o dono joga na `<midia>/00-Entrada/`; você guarda os originais no `bruto/` da pasta do lote e copia para `$L` (o `trabalho/`), que é a entrada dos comandos. Um `.mp4` por criativo. Se tiver nomes de marca ou produto, grave-os em `dica.txt` na mesma pasta (um por linha).
1b. **Briefing e referência do lote** (obrigatório): `$PY $S/scripts/protocolo.py $L --lote --briefing --objetivo "..." --publico "..." --duracao "30 s" --formato "reels 9:16" --referencia <vídeo validado ou nome da régua>`. Sem referência sua, `$PY $S/scripts/protocolo.py $L --regua` mostra os criativos aprovados: escolha um. Sem nenhuma, `--referencia nenhuma` segue pela régua do formato. Sem isso, o preparar não roda.
2. **Preparar** (transcreve, corta pausas e erros, acha o rosto, monta o plano padrão):
   `$PY $S/scripts/lote_criativos.py --entrada $L --preparar --formato reels-15` (ou `reels-30`; sem `--formato` ele escolhe pela duração). O comando volta na hora; o trabalho segue sozinho, mesmo se você fechar o terminal.
3. **Acompanhe:** `... --entrada $L --status` mostra cada vídeo, a etapa e o tempo.
3b. **Aprove o plano numa amostra** (obrigatório): escolha um vídeo do lote e rode `$PY $S/scripts/montar.py $L/<amostra> --so-preparar --motor nativo` e `$PY $S/scripts/direcao_auto.py $L/<amostra> --so-plano --com-atras`. Abra `L/<amostra>/saida/plano-direcao.md` (cena a cena, com motion, som e texto por tempo) e `folha-estilo.jpg` (cada peça em miniatura), compare com a referência e, se estiver bom, `$PY $S/scripts/protocolo.py $L/<amostra> --aprovar-plano <assinatura> --ok "<frase do usuário>" --lote`. Esse ok vale para o lote todo. Sem ele, as prévias não rodam.
4. **Prévias** (leves, em meia resolução): `... --entrada $L --previas`. Quando terminar, abra `L/folha-lote.jpg` (um quadro de cada) e assista às prévias em `L/<nome>/saida/rascunho.mp4`.
5. **Você aprova a lista:** `... --entrada $L --aprovar 1,3,5` (os números da tabela do `--status`) ou `--aprovar-todos`. É a última decisão sua (as outras: o briefing com a referência e o plano da amostra).
6. **Finais:** `... --entrada $L --finais`. Renderiza só os aprovados, passa cada um no portão automático (`nota.py`) e exporta os que **passarem** em `L/entrega/` (padrão do script). Os que o dono aprovar você copia para o `final/` da pasta do lote, cada um com o formato no nome (`<assunto>-9x16.mp4`); as outras versões ficam em `L/entrega/`.
7. **Veja o resultado** em `L/relatorio-lote.md`: nota do portão de cada vídeo, o que reprovou e por quê, tempos por etapa. Os vídeos prontos estão em `L/entrega/`.

**Parou no meio** (Mac dormiu, terminal fechado, um vídeo travou)? Rode o mesmo comando de novo: o que já estava pronto é pulado e só o que parou é refeito. Cada vídeo tem um `render.log` em `L/<nome>/`.

**Quer ver sem rodar nada:** `... --entrada $L --simular`.

## Criativo por blocos (gancho + meio + CTA, duração livre)/80

Regra: **criativo não tem duração-alvo**; tem o tamanho que a história pede (referência de 45 s a 1 min 12 s). Você grava os blocos uma vez e o lote monta as combinações.

1. **Jogue os blocos** em `L/blocos/` (um arquivo por bloco: cada gancho, cada meio, cada CTA). Mesmo enquadramento em todos, para a emenda não pular.
2. **Escreva `L/combinacoes.csv`**, uma linha por criativo:
   ```
   nome,gancho,meio,cta
   AM_C1_GF1-1_A,G-F1-1.mov,C1-longo.mov,CVI-A.mov
   AM_C1_GF1-4_B,G-F1-4.mov,C1-parte1.mov+C1-parte2.mov,CVI-B.mov
   ```
   Meio gravado em duas partes: junte com `+`. `corpo` vale como sinônimo de `meio`; o CTA é opcional.
3. **Rode os mesmos comandos** de cima (`--preparar`, `--previas`, `--aprovar`, `--finais`). Cada bloco é transcrito **uma vez só** (o mesmo corpo serve a 10 criativos). Acima de 40 s o formato vira `criativo-longo` sozinho.

**O que o plano padrão faz com os blocos:** o título do gancho fica **dentro do bloco de gancho** (não vaza para o meio); os destaques se espalham **só no meio**, um a cada ~10 s (até 6 num criativo de 75 s), com 1 s de folga de cada emenda; a chamada do CTA é procurada **no bloco de CTA inteiro** (o botão aparece porque o CVI fala "toca", e o texto sai inteiro: "TOCA EM SAIBA MAIS"). A direção automática (densidade) cobre o vídeo todo, qualquer duração. Vídeo de um arquivo só, sem blocos, segue a regra por tempo.

**Tempo de um criativo de ~60 s (medido pelo Dev, 24/10):** criativo de **61,4 s** juntado de 5 blocos (gancho + meio em 3 partes + CTA, HLG do iPhone), do bruto ao export em **3 min 02 s de máquina** (3 min 10 s de parede, sem a aprovação). Por etapa: junção + transcrição 2 s (sem cache, 4 a 6 s) · corte 50 s · rosto 10 s · plano 1 s · prévia com direção 1 min 47 s (recorte 37 s, encode 36 s) · final + portão + export 12 s. Portão 90, PASSOU, 1080×1920 BT.709. **Meta de menos de 5 min: bate.** Ressalvas: lote de 1, com a máquina dividida com outros agentes; 50 em paralelo não foi medido (pela conta, ~2 h 30 min de máquina; confira no `relatorio-lote.md` do lote real, que grava o tempo de cada etapa por criativo). A conferência do corte pode reprovar um bloco (palavra engolida ou pausa no meio dele); aí só os criativos daquele bloco travam. Ainda não junta um meio já editado, só blocos brutos.

**Selo de canto da marca (25/10):** a opção `--selo <png>` vai em `--previas` e em `--finais`, por exemplo `--selo 02-Projetos/<Negocio>/Marca/Logo/selo-video-escuro.png`. O `scripts/selo.py` põe o selo no vídeo cheio logo depois da direção automática, antes do rascunho. Por isso a folha e o portão já veem o selo. Medidas padrão do Brand-Book §7: 90 px de altura, 64 px das bordas, 95% de opacidade, canto de cima à esquerda. O vídeo sem selo fica em `saida/video-sem-selo.mp4`, e rodar de novo não empilha selo. Leva poucos segundos por vídeo.

**Ensaio de lote (25/10, 6 criativos de 45 s, 3 em paralelo, máquina com carga de 170 por causa de outros agentes):** 13 min de parede para 3 criativos, do bruto ao export; 3 PASSOU com selo. Os 3 do outro corpo pararam na conferência do corte, por uma pausa de 0,28 s num bloco do meio. **Um corpo reprovado trava todas as combinações dele:** confira o corte de cada corpo numa combinação só antes de soltar as outras.

## O que o plano padrão faz (e o que não faz)

Gancho nos primeiros 2 s com a frase de abertura, um destaque (até dois no `reels-30`) na palavra de ênfase do meio, CTA no fim **só se você disser a chamada** ("clica no link", "comenta"), legenda, câmera que se mexe, trilha e sons do banco. Não troca o fundo (recortar a pessoa é a etapa mais lenta; só liga se você pedir) e nunca põe número ou preço que você não falou.

## Direção automática e cor (desde a v1.6; vale na v2; leia antes de rodar o lote de 50)

- **Cada criativo recebe direção automática** (`direcao_auto.py`, padrão de densidade: algo novo a cada 2 a 3 s, texto atrás da pessoa na abertura, punch-in, som do Banco-Estudio por peça). A prévia já é o vídeo cheio com essa direção; o `--finais` só confere o portão e exporta. `--direcao nenhuma` desliga (e o portão reprova: trava `densidade`).
- **Cor:** vídeo de iPhone em HDR (HLG/PQ) é convertido na ingestão pela curva ajustada ao tonemap da Apple (`hdr.py`); o export sai BT.709 nas três marcas.
- **Medido (trecho de 30 s de um bruto, lote de 1, M4 Max):** bruto → export em **55 s** (transcrever 1 s · corte 14 s · rosto 3 s · prévia com direção e recorte da abertura 33 s · portão 3 s). Meta de 5 min por criativo de 30 s: cumprida com folga; em lote de 3 a 4 em paralelo cada um fica mais lento, o conjunto anda mais rápido.
- **Criativo longo (45 s a 1 min 12 s, 24/10):** formato `criativo-longo` (corte acima de 40 s cai nele sozinho; ou `--formato criativo-longo`): gancho + até 6 destaques + CTA. A direção automática fecha qualquer vão acima de 2,9 s com uma batida na palavra do meio, e o som final passa por limitador (antes, a fala longa estourava o pico de -1 dBTP). **Medido (bruto de teste, lote de 1, M4 Max com a máquina dividida com outros agentes):** criativo de **45 s em 1 min 38 s** (transcrever 1 s · corte 27 s · rosto 4 s · prévia com direção 43 s · recorte da abertura 17 s · portão 5 s) e de **71 s em 2 min 11 s** (1 s · 37 s · 7 s · 60 s · 16 s · 9 s). Os dois PASSOU.
- **Peça de vitrine** (~4 min por rodada limpa) ganha arquivo de direção manual sobre o mesmo `direcao.py`.

## Como o lote renderiza (motor nativo) e quanto tempo leva

**Motor padrão = ffmpeg nativo** (`scripts/render_nativo.py`), não o hyperframes. Zoom da câmera, legenda queimada, gancho/destaque/CTA, LUT de cor e a mixagem de som saem numa passada só, com o encoder de hardware do Mac, sem navegador. O hyperframes (navegador, ~1,5 quadro/s, ~25 min para 65 s) fica **só para peça de vitrine**: se o plano tiver cena que o nativo não faz (`fundo`, lista, passos, tela, número, selo, objeção, quadro, logo, efeito, textura), o `--motor auto` do lote cai no hyperframes **só naquele vídeo** e o relatório mostra "Motor de render". Para forçar: `--motor nativo` ou `--motor hyperframes`.

**Meta do Cérebro: criativo de 30 s do bruto ao export em menos de 5 min.** O relatório do lote diz quantos ficaram dentro da meta.

**Medido (24/10, M4 Max, só cronômetro: trecho de 38 s de um bruto, que virou um criativo de 30,8 s):**

| Etapa | Antes (código de 23/10, mesmo bruto) | Depois (v1.4, criativo de 30 s; medida histórica de 24/10, não remedida na v2.2) |
|---|---|---|
| Transcrever (Groq) | 2 s | 2 s |
| Corte + conferência | 4 min 56 s (127 s de vídeo) | **17 s** |
| Rosto | 1 min 22 s (127 s de vídeo) | 29 s |
| Plano | 1 s | 1 s |
| Prévia | 34 s (127 s de vídeo) | 10 s |
| Final | 5 min 16 s (127 s de vídeo); hyperframes: ~25 min para 65 s e sem export | **25 s** |
| Portão `nota.py` | 2 min 29 s (127 s de vídeo) | 14 s |
| **Total do bruto ao export** | **14 min 39 s para 127 s de vídeo** (hyperframes: ~2 h para 65 s, 3 h na pior edição) | **1 min 36 s** |

Os mesmos 127 s de vídeo no código novo: corte 35 s, final 1 min 32 s, portão ~1 min 20 s. O que mudou: (1) `cortar.py` abria a fonte uma vez e dividia em 73 `trim`, cada um lendo todos os quadros; agora cada trecho é uma entrada com busca própria e o encode do corte usa o hardware do Mac; (2) a legenda era 1 overlay por frase (193 filtros em cadeia); agora é uma camada só; (3) o hyperframes saiu do caminho padrão; (4) `nota.py` mede o volume sem decodificar o vídeo e confere preto em miniatura; (5) o render nativo normaliza para -14 LUFS (antes saía a -17,6). **Meta (5 min por criativo de 30 s, nenhum acima de 15 min): cumprida com folga.** Ainda não medido: lote de 50 em paralelo e a qualidade com as gravações reais do lançamento.

**Aviso de qualidade do portão num bruto de teste (não é de velocidade):** o `nota.py` deu 95 e reprovou por olhos/boca cobertos (12 instantes, 2,4 s: destaque e legenda) e, no corte de 127 s, o `conferir_corte` reprovou 3 palavras mudas. É o portão fazendo o trabalho dele; o teste de qualidade com as gravações reais diz se a colocação das peças precisa de ajuste.

**Premissas:** Mac M4 Max; sem recorte (com cena `fundo` o plano vai ao hyperframes e entra o recorte, ~1 min por segundo de vídeo na CPU, bem menos na GPU com `RVM_PROVIDER=auto`); transcrição pelo Groq (segundos); vídeo já cortado em pausas. **O nativo não tem o balão de áudio do gancho nem o rótulo mono do hyperframes** (só o título com a palavra em degradê, legenda e botão de CTA): é o preço de ser 20 a 60 vezes mais rápido. O `relatorio-lote.md` do primeiro lote traz os tempos reais; **troque esta tabela por eles.**
