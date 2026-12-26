# Formato 2 · 100% animado (pipeline do Motion Studio)

> Módulo da skill `estudio-video` v2. Abra só quando o roteador (`SKILL.md`) mandar. `S`, `PY` e `P` como no roteador. O portão deste formato é o `animado/finalizar.py`, não a rubrica do Motion Studio. Para a parte criativa do `telas.js`, abra o exemplo `animado/exemplos/hyperframes/telas.js` (o modelo) e, **só se precisar de ideia de cena**, `$S/motion-studio/references/inteligencia/00_LEIA-PRIMEIRO.md` (roteador da base de 60 cenas); não leia o `motion-studio/SKILL.md` inteiro.

O mesmo processo do vídeo aprovado "HyperFrames · animado" (21/10/2027), agora dentro da skill.

0. **Sem áudio gravado? Gere a narração a partir do texto:** `$PY $S/animado/voz.py roteiro.txt $P`
   - `roteiro.txt`: uma frase ou bloco por linha. Fala entre aspas é do **personagem** citado antes dela na mesma linha (`O Espião abre o anúncio. "Esse aqui tá vendendo."`); o resto é do **narrador**.
   - `$P/elenco.json` (na primeira vez o script só cria o modelo): voz e estilo do narrador e de cada personagem, `voz_openai` para a alternativa, `pronuncia` (troca só o que a voz fala, não a tela) e as pausas entre frases e linhas. **Mostre o elenco (vozes e estilos) ao usuário logo depois de preencher o `elenco.json` e antes de gerar a voz** (voz recusada depois das telas escritas obriga a refazer os tempos). As 30 vozes do Gemini e os estilos: veja o modelo que o `voz.py` cria na primeira vez.
   - Provedores: **Gemini** `gemini-3.8-flash-tts` (30 vozes, estilo escrito em português, PT-BR confirmado) e, sem `GEMINI_API_KEY`, **OpenAI** `gpt-4o-mini-tts` (vozes otimizadas para inglês; modelo sai do ar em 06/01/2027). Um pedido por fala, então cabe qualquer número de vozes (o Gemini aceita no máximo 2 vozes por pedido).
   - Cache em `~/.estudio-video/cache/tts/`: mudou uma linha, só ela é gerada de novo. Grava `voz/narracao.wav` e `voz/falas.json` (quem, voz, início e fim de cada fala).
   - Depois, no passo 1, use `--sem-apertar` (as pausas já vêm planejadas): `$PY $S/animado/preparar.py $P/voz/narracao.wav $P --sem-apertar`.
   - Mudou o roteiro com o `telas.js` já escrito: gere a voz de novo, rode o preparar e **remapeie os tempos** das telas pelas palavras que continuaram iguais (antes e depois em `audio/words.json`); confira à mão só as telas cujas palavras mudaram.

1. **Preparar:** `$PY $S/animado/preparar.py <audio> $P --marca <marca.json do cliente>` (sem `--marca`, usa `$P/marca.json`; as cores, o degradê e as fontes do `sistema.js` e da `cena.html` saem dele, e o que foi aplicado fica em `$P/marca-aplicada.json`; sem marca o preparo para). **No `telas.js`, cor só pelos tokens `C.*` e fonte só pelas classes da `cena.html` (`tb`, `mono`): nunca um `#hex` nem um nome de fonte escrito à mão.** O `telas.js` de exemplo ainda traz as cores e a fonte de fábrica escritas: copie a estrutura dele, não as cores
   - transcreve, aperta a voz (`audio/voz.wav`), grava `audio/words.json` (tempo de cada palavra na voz apertada) e `audio/env.js` (envelope da voz por quadro);
   - copia o kit do Motion Studio (`motion.js`, `render.mjs`, `fonts.mjs`, `sound.py`), o `sistema.js`, o `final.js`, o `cena.html` e as fontes.
2. **Escrever `$P/telas.js`** (é a parte criativa; siga o exemplo `animado/exemplos/hyperframes/telas.js`, o `motion-studio/references/inteligencia/` só se precisar de ideia de cena, e o Playbook; o `motion-studio/SKILL.md` inteiro não):
   - `const DUR = <duração da voz + ~1,1 s>;`
   - uma tela por frase com `add(de, ate, (L, g, U, a) => { ... })`, corte seco na palavra (`de` e `ate` tirados do `words.json`);
   - título com `txt(L, U, [[['Palavra', t, ''], ['chave', t, 'g']]], { y, size })` (cada palavra sobe no seu tempo e já registra um *pop*);
   - rótulo que decodifica com `mono(L, U, 'texto', { y, t0 })`; numeração de lista com `counter(L, U, n, t0)`;
   - desenhos prontos do `sistema.js`: `eyeG` (olho), `lockG` (cadeado), `gearD` (engrenagem), `starD` (estrela); o resto, desenhe em SVG no `g` da tela;
   - um `M.cue(t, tipo)` em **cada** coisa que entra, abre ou voa (`pop`, `tick`, `click`, `whoosh`, `type`, `notes`, `pulse`, `hit`, `big`, `rise`, `swell`, `end`), mirando **~2,5 sons por segundo**. Só esses tipos existem no `sound.py`: outro nome (ex.: `success`) sai **mudo** e ainda conta na densidade. Para "deu certo", use `notes` com duas notas subindo;
   - texto em degradê (classe `g`) com letras animadas uma a uma: ponha a classe `g` em **cada letra**, não no pai (o recorte do degradê não chega a letra com `inline-block` e `transform`, e ela some);
   - `M.blur(t0, t1, 6)` nos trechos rápidos; animação sempre função pura do tempo (`U.push(t => ...)`);
   - modelo completo: `animado/exemplos/hyperframes/telas.js`.
3. **Olhar antes e aprovar:** `$PY $S/animado/finalizar.py $P --folha` (um quadro por tela) e **abra a folha**. Mostre ao usuário a folha e a **tabela de telas** (segundo, tela, sons; também em `saida/tabela-telas.md`) e **espere o ok**; depois `$PY $S/animado/finalizar.py $P --aprovar`. Para isso funcionar, comece cada `add()` com um comentário `// N · TÍTULO: o que aparece`. Se o usuário pediu para não parar, use `--automatico` no passo 4.
4. **Finalizar:** `$PY $S/animado/finalizar.py $P [--clima tech]`
   - exporta os cues → `sound.py` sintetiza trilha + efeitos no clima escolhido (`tech` é o do aprovado; também `grave`, `epico`, `clean`, `ambient`, `pop`);
   - mistura a voz com a trilha 13,6 dB abaixo (medido no aprovado);
   - renderiza com motion blur, grão e -14 LUFS, e confere: volume, duração, preto, sons/s (2,0 a 3,2) e ritmo (nada parado mais de 0,7 s).
5. **Exportar:** `$PY $S/scripts/exportar.py $P <pasta-de-entrega> <nome>`.

**Regras do formato (do Motion Studio e do Playbook):** corte seco de tela a cada ~2 s e algo novo a cada ~1 s; títulos de 1 a 3 palavras com uma em degradê; prova com print real numa janela, com número subindo; ilustração vetorial feita em código; nada fica imóvel (push-in contínuo por tela, brilhos que trocam de lugar, grão, deriva). O `cena.html` dá para abrir no navegador com `?dev=1` (barra de tempo, quadro a quadro, áreas seguras com S).

> Legado: o `cenas/animado.js` (cena `quadro` no `plano.json`, versões v001 e v002 do teste) foi substituído por este pipeline. Não use para vídeo novo.
