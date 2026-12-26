# Formato 1 · falado (VSL, talking head, criativo)

> Módulo da skill `estudio-video` v2. Abra só quando o roteador (`SKILL.md`) mandar. `S`, `PY` e `P` como no roteador. Antes do passo 5, abra `reference/densidade.md` (criativo) e, no passo 8, `reference/portao.md`.

0. **Protocolo, parada 1 (SKILL.md, "Protocolo obrigatório"):** briefing (objetivo, público, duração, formato) e referência gravados: `$PY $S/scripts/protocolo.py $P --briefing ... --referencia ...` (sem referência do usuário, `--regua` e proponha 2 ou 3; se ele não tem e deixa com você, `--referencia nenhuma`). Sem isso o `plano_padrao.py` para.
1. **Transcrever:** `$PY $S/scripts/transcrever.py <video> $P --dica "Marca, Produto, Nome"`. Passe **sempre** os nomes de marca, produto e pessoa que aparecem no vídeo (ou grave em `$P/dica.txt`); as muletas comuns vão junto sozinhas. Se avisar "pouca fala" ou "voz sem palavra", ouça o trecho antes de cortar. Outra tomada em outro arquivo: `transcrever.py <arquivo2> $P --fonte b`.
2. **Escolher os trechos** (`$P/trechos.json`): leia a transcrição e escreva a lista de trechos **já na ordem final do vídeo**, um por frase, cada um com `id`, `fonte` (`principal` ou a chave de `"fontes"`), `de` e `ate` (segundos da fonte, tirados da transcrição), `papel` (gancho, problema, virada, prova, chamada), `fala` (o que deve ser ouvido) e `motivo`.
   ```json
   {"fontes": {"b": "/caminho/tomada2.mp4"},
    "trechos": [{"id": "gancho", "fonte": "b", "de": 0.86, "ate": 3.58, "papel": "gancho",
                 "fala": "Eu escrevi uma frase e eu ganhei uma página.", "motivo": "abre com o resultado"}]}
   ```
   - Pode reordenar e juntar arquivos; escolha a melhor tomada de cada frase. Tomada repetida ou erro: simplesmente não entra na lista.
   - **Nunca crie frase que ninguém disse** (juntar meia frase de um lugar com meia de outro) **nem tire ressalva** ("mas", "só se", "em geral", "não").
   - Sem `trechos.json`, o corte usa o arquivo inteiro e o `$P/ajustes.json` antigo (`{"remover": [[i0, i1]]}`, índices de palavras).
3. **Cortar e conferir:** `$PY $S/scripts/cortar.py <video> $P`, depois `$PY $S/scripts/conferir_corte.py $P`. Só siga com PASSOU.
   - O corte mede a onda de cada fonte (limiar = chão + 14 dB, preso entre 28 e 20 dB abaixo da fala forte, impresso na saída), acha a fala dentro de cada trecho e pode parti-lo nas pausas; cabeça e cauda recuam/esticam até 0,20 s pela consoante fraca; estalo e sobra curta sem pico saem. O começo de cada palavra é medido na onda e vira o tempo de todas as âncoras.
   - O juiz **ouve o corte de novo** e imprime, trecho a trecho, o que devia ser dito e o que se ouve. Falta na borda = palavra mordida: alargue `de`/`ate` daquele trecho. Falta no meio, longe das bordas, costuma ser o Whisper ouvindo mal (confira ouvindo).
   - **Volume:** se o juiz sugerir `"ganho_db"` para um trecho, ponha no trecho de mesmo `id` no `trechos.json` e corte de novo. Os avisos falam sempre no `id` que você escreveu.
   - Teto de 3 voltas no corte; na terceira que reprovar, pare e mostre o problema ao usuário.
   - **Negação é sagrada:** o juiz reprova se sumir ou ficar muda qualquer "não", "nunca", "sem", "nem", "jamais", "nenhum" ou "ninguém" dentro de um trecho (tirar um "não" inverte o sentido), e avisa negação logo fora da borda de um trecho. Se reprovar, refaça a lista sem tirar a negação.
   - **Pausa dramática** (só no modo `ajustes.json`): antes de uma virada ("…é justamente o contrário"), a pausa pode ser de propósito. Marque `"pausa_antes": [i]` (índice da palavra que vem depois da pausa): o silêncio fica inteiro (até 1,5 s) e o juiz não reprova. Com `trechos.json`, ponha a pausa num trecho próprio.
4. **Rosto:** `$PY $S/scripts/rosto.py $P` (YuNet, um rosto por trecho do corte: caixa, zona proibida, topo da cabeça, queixo, olhos e boca). A câmera mira o rosto do trecho, e cada cena recebe o rosto do trecho em que entra.
5. **Plano.** Primeiro decida o caminho (o roteador, passo 4): **criativo de venda → caminho direção (5d, abaixo)**; VSL, aula, explicativo → caminho plano (este item). **Caminho plano:** leia `palavras_corte.json`, escolha as peças no **`cenas/catalogo-pecas.json`** pela frase de gatilho (`quando_usar`) e encaixe **uma por comando**: `$PY $S/scripts/encaixar.py $P <peça> --de <âncora> [--ate <âncora>] [--depois <âncora>] --json '{...}'`. O encaixe resolve as âncoras em segundos, respeita o piso de cada peça, espera a janela fechar, centra transição no corte, segura a peça final até o último quadro, põe na camada certa, liga o extra que ela usa e **recusa peça numérica sem número na fala**. Direção: **uma ideia visual por vídeo, que reforça a fala**; poucas peças, com respiro; nada sobre o rosto em vídeo de venda (efeito no rosto só se o assunto for tecnologia/bastidor). Ritmo (o `--folha` avisa): peça nova a cada 4–6 s, nada parado mais de 4 s, no máximo uma tela que tira a pessoa (tela cheia ou janela, pela área) a cada 15–20 s, lettering 2–3 por minuto, 1 transição por vídeo.
5d. **Caminho direção (criativo de venda; obrigatório: o `nota.py` reprova criativo sem `saida/eventos.json`).** Regras e ritmo em `reference/densidade.md`, que **vence** a regra de ritmo do item 5 (4–6 s) para criativo.
   1. Plano base: `$PY $S/scripts/plano_padrao.py $P --formato <f>` com `<f>` pela duração do corte: até 17 s `reels-15`, até 40 s `reels-30`, acima `criativo-longo` (é a regra do lote). Ou um `plano.json` curto pelo `encaixar.py`. Vale para a direção automática e para a manual (a direção lê o `plano_resolvido.json`).
   2. `$PY $S/scripts/montar.py $P --so-preparar --motor nativo` (grava `plano_resolvido.json`, que a direção lê).
   3. **Direção:** criativo comum → `$PY $S/scripts/direcao_auto.py $P [--com-atras] [--marca <marca.json>]` (cores e fontes saem do `marca.json` do cliente: `$P/marca.json`, o da pasta de cima ou `--marca`; sem ele, sai na paleta de fábrica, com aviso; `--paleta ouro|acido|gelo` só a pedido) (`--com-atras` põe a frase forte atrás da pessoa; sem ele, o portão reprova fora do modo básico). Peça de vitrine (o usuário pediu "padrão da v004", "direção de vitrine", "no padrão/visual do escritório", uma linguagem visual própria, ou é o criativo principal da campanha) → um arquivo de direção por vídeo: crie `$P/direcao_<video>.py` sobre a biblioteca `scripts/direcao.py` (inicia, paleta, fontes, trilha, `rodar`) e **escreva o `monta_cena()`** (tempos pelo `palavras_corte.json`), e rode `$PY $P/direcao_<video>.py $P`. Marca e paleta: do `CLAUDE.md` do projeto; sem projeto, pergunte antes. Primitivas: `D.atras({...})` (texto atrás, RVM só na janela), `D.prepara_legenda(...)`, `cue(t, som, nivel)`, `desenhador(...)`, `D.clipe(...)`: assinaturas no topo de `scripts/direcao.py`.
   3b. **Plano de direção para aprovar (protocolo, parada 2; nada é renderizado):** rode a mesma direção com `--so-plano` (`$PY $S/scripts/direcao_auto.py $P --so-plano [--com-atras] [--paleta ...]` ou `$PY $P/direcao_<video>.py $P --so-plano`). Ela grava `saida/plano-direcao.md` (cena a cena: tempo, peça/motion, texto, som, fala; câmera, texto atrás, transições, trilha, paleta, fontes) e `saida/folha-estilo.jpg` (miniatura de cada peça). Mostre os dois **ao lado da referência** e espere o ok. Com o ok: `$PY $S/scripts/protocolo.py $P --aprovar-plano <assinatura> --ok "<frase do usuário>"` (a assinatura é a do topo do `plano-direcao.md` que o usuário viu; o script recusa se outra execução gravou um plano diferente na pasta, e cada plano fica guardado em `saida/planos/`). Depois rode a direção **sem** `--so-plano` e **com os mesmos argumentos**: se o plano mudou (outra paleta, outra batida), ela recusa e pede nova aprovação.
   4. Sai `saida/video.mp4` (cheio) + `saida/eventos.json` + `saida/cues.json`. Selo de canto da marca, se pedido: `$PY $S/scripts/selo.py $P --selo <png>`.
   5. **Prévia:** mostre ao usuário uma prévia leve (`ffmpeg -v error -y -i $P/saida/video.mp4 -vf scale=540:960 -c:v libx264 -preset veryfast -crf 28 -c:a aac -b:a 96k $P/saida/rascunho.mp4`, o mesmo do lote) e a lista das batidas (segundo, peça, texto, som, do `eventos.json`); espere o ok; depois `$PY $S/scripts/montar.py $P --aprovar`.
   6. Siga para o passo 8 (portão) e 9 (export). **Não rode** o `montar.py $P` sem `--so-preparar` neste caminho: ele renderiza por cima do vídeo da direção.
   - **Motor:** a direção desenha em Python e junta no ffmpeg (sem navegador), também na vitrine. O hyperframes só entra se o plano base pedir peça que só ele faz (ver `formatos/lote.md`, regra f); evite em criativo.
   - **Ajustar um vídeo da direção automática** (legenda, som de uma batida): o `direcao_auto.py` não tem mudo por peça nem estilo de legenda. Promova a direção manual: `cp $S/scripts/direcao_auto.py $P/direcao_<video>.py`, troque a linha `AQUI = Path(__file__).resolve().parent` por `AQUI = Path("<caminho de S>/scripts")`, edite o `monta_cena()` (o `D.prepara_legenda` está no fim; cada som é um `cue(...)`) e rode `$PY $P/direcao_<video>.py $P [--com-atras] [--paleta ...]`.
   - Na direção, a legenda é a do `D.prepara_legenda` (tamanho, fonte, cor acesa e apagada), não o `"legenda"` do `plano.json`; e o som de cada batida é um `cue(...)` no arquivo de direção (tirar o som = tirar o `cue`).
6. **Olhar antes (caminho plano):** `$PY $S/scripts/montar.py $P --folha` e **abra a folha de contato**. Corrija e repita.
6b. **Aprovação do usuário:** mostre a folha e a **tabela de cenas** que o `--folha` imprime (segundo, âncora, cena, texto; também em `saida/tabela-cenas.md`) e **espere o ok**. Com o ok: `$PY $S/scripts/montar.py $P --aprovar`. O render recusa um plano que o usuário não viu (o ok vale só para aquele plano; mudou uma cena, mostra de novo). Só se o usuário pediu com todas as letras para não parar: `protocolo.py $P --automatico "<frase dele>"` e `"automatico": true` no plano (o `plano_padrao.py` só escreve `true` com o automático registrado).
7. **Render:** `$PY $S/scripts/montar.py $P` (exporta os cues, mistura o som e renderiza).
8. **Portão:** `$PY $S/scripts/nota.py $P`. Só segue com **PASSOU**; qualquer reprovação barra, por mais alta que seja a nota. Reprovou: siga a **Revisão** (`reference/portao.md`) e volte ao 6.
8b. **Portão contra a referência (protocolo, parada 3):** `$PY $S/scripts/protocolo.py $P --comparar` grava `saida/comparacao-referencia.jpg` + `.md` (referência e nosso nos mesmos pontos; trocas de quadro por 10 s nos dois). Preencha a conferência (ritmo, motions, transições, texto, som, acabamento), mostre ao usuário e grave `--veredito igual|acima|abaixo --nota "..."`. Abaixo: Revisão e volta ao plano. O `exportar.py` recusa sem `igual` ou `acima`.
9. **Exportar:** `$PY $S/scripts/exportar.py $P <pasta-de-entrega> <nome>`.


## Plano (`plano.json`)

```json
{"aproxima": [{"em": "pensou", "nivel": 1.15, "dura": 1.0}],
 "som": {"trilha": null},
 "cenas": [{"tipo": "destaque", "de": "só-0.35", "ate": "fora+0.2", "texto": "E QUEM SÓ VEIO [TESTAR?]",
            "ancoras": {"entra": "só"}, "aproxima": {"em": "só", "nivel": 1.15, "dura": 1.2}}]}
```

- **Âncora:** `"palavra"` (primeira depois do começo da cena), `"palavra#2"`, `"palavra+0.3"`, `"i:117"`, `"w:68"` (a palavra falada "68"; sem `w:` número vira segundos) ou segundos. Palavra de até 3 letras só casa exata e acento não conta: prefira 4 letras ou mais.
- **`[palavra]`** = palavra em degradê (uma por título).
- **Modo do vídeo:** `rosto`, `janela` (lista e passos), `cheia` (tela, simulações, logo). A legenda some durante as cenas, menos `selo`.
- **Peça sobre a pessoa (modo `rosto`) sem `y` no plano:** o montar põe 40 px acima do topo da cabeça; sem espaço, 40 px abaixo do queixo (já contando o zoom da câmera naquele trecho). Se não couber em nenhum dos dois, **avisa** ("use janela/palco ou uma peça menor") e põe onde não cobre olhos nem boca (testa ou queixo). Leia os avisos do `--folha`: com rosto grande no quadro, prefira `modo: janela` ou um título mais curto. `y` escrito à mão é respeitado e só conferido (aviso se cair sobre olhos ou boca).

| Tipo | Campos |
|---|---|
| `gancho` | `texto`, `rotulo`, `ancoras: {bolha, rotulo, entra}` |
| `destaque` | `texto`, `y`, `tamanho`, `sublinha` (padrão sim), `ancoras: {entra}` |
| `lista` | `itens: [{texto, em}]`, `marca: "check"`, `fecho: {texto, em}` |
| `tela` | `imagens: [{src, largura, recorte, de, ate, rolagem: [{em, y}], destaques: [{em, ate, caixa, circulo}], toque: {em, xy}}]` |
| `simulacoes` | `titulo`, `rodape`, `ancoras: {titulo, cartoes, erro, vira, rodape}` |
| `selo` | `texto`, `y`, `ancoras: {entra}` |
| `objecao` | `objecao`, `virada`, `ancoras: {objecao, risca, virada}` |
| `passos` | `titulo`, `itens: [{texto, em}]` (3, em linha), `ancoras: {titulo}` |
| `numero` | `valor`, `decimais`, `prefixo`, `sufixo`, `rotulo`, `ancoras: {conta}` (só número fornecido pelo cliente) |
| `cta` | `texto`, `y`, `ancoras: {entra}` |
| `logo` | `"de": "fim"`, `depois`, `dura`, `imagem` |

Toda cena aceita `aproxima: {em, nivel, dura}`.


**Peças do Motion Studio no falado** (citadas em comentário no `cenas/video.js`): títulos que sobem da máscara com leve rotação e um *pop* por palavra; rótulo mono que decodifica; íris na tela cheia (nunca crossfade); empurrão de entrada e aproximação lenta nas cenas de janela e tela cheia; traço desenhado (sublinhado e círculo); contador; digitação; motion blur nas entradas; sons curtos sintetizados com os instrumentos do `sound.py`.

**Camadas que o plano pode pedir (abra só a que usar):** peças extras, efeito premium e fundo trocado → `reference/pecas-extras.md` · cor do vídeo inteiro → `reference/cor-hdr.md` · legenda → `reference/legenda.md` · câmera e posição sobre a pessoa → `reference/camera-rosto.md` · som → `reference/som.md` · portão e revisão → `reference/portao.md`.
