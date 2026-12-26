# Formato 3 · vídeo longo → cortes (Shorts)

> Módulo da skill `estudio-video` v2. Abra só quando o roteador (`SKILL.md`) mandar. `S`, `PY` e `P` como no roteador.

Para aula, evento, live ou podcast de 10 min a 2 h. Cada corte aprovado vira um projeto do Formato 1 pelo **caminho plano** (corte de pausas, legenda, cenas, nota); **sem trilha nem efeito sonoro, a não ser que peçam**. `P` = pasta do vídeo longo; os cortes ficam em `$P/curtos/NN-titulo/`.

1. **Analisar:** `$PY $S/shorts/analisar.py <video> $P`
   - transcrição em pedaços de ~10 min, partidos no silêncio (nenhuma palavra cortada), no Groq grátis (`GROQ_API_KEY`; `--provedor openai` como alternativa). Limites conferidos na documentação do Groq em 22/10/2027: arquivo de até 25 MB no plano grátis (o pedaço tem ~5 MB). Se o Groq pedir espera (429), o script espera e continua; se for o limite do dia, para e diz quando rodar de novo: **o que já foi transcrito fica salvo** e rodar de novo continua do pedaço seguinte;
   - grava `fonte/texto.md` (a fala em frases com o tempo) e o tipo de vídeo (`uma-pessoa`, `varias-pessoas`, `sem-rosto`).
**Quantos cortes:** o número que o usuário pediu vale; proponha cerca do dobro na tabela (a rubrica pede um a cada 5–8 min) e ele marca os que quer. **Ritmo e plano:** cada corte vai pelo caminho plano do falado (peça nova a cada 4–6 s); a trava de densidade não é exigida em corte (o portão só a aplica quando há `saida/eventos.json`). Convidado na live: o rosto e a fala dele aparecem, confirme com o usuário antes de propor trecho com dado dele.

2. **Escolher os cortes:** leia `fonte/texto.md` inteiro e `$S/shorts/rubrica.md`, e escreva `fonte/candidatos.json` (um corte a cada 5–8 min; 15 a 90 s, ~60 s o ideal; nota em 5 dimensões; gancho de tela). Não proponha trecho com dado de terceiro ou informação sensível sem confirmar.
3. **Conferir e mostrar:** `$PY $S/shorts/candidatos.py $P` ajusta as bordas (começo de frase, fim no ponto final, sem partir palavra), reprova o que foge da regra (duração, piso 60, sobreposição) e avisa começo pendurado ("como eu falei", "e isso…"). **Abra `fonte/folha-cortes-*.jpg`** (começo, meio e fim de cada corte; avisa se não há rosto no começo).
4. **Aprovação única:** mostre a **TABELA DE CORTES** (nota, gancho, por quê, avisos) e a folha. O usuário marca quais quer: `$PY $S/shorts/candidatos.py $P --aprovar 1,3,5`. **O resto roda sem parar.** Aprovar plano por plano (como no Formato 1) só se o usuário pedir: `--aprovar 1,3,5 --plano-a-plano`.
5. **Recortar e pôr em pé:** `$PY $S/shorts/recortar.py $P` (`shorts/enquadrar.py`, modo `auto` por plano):
   - `rosto`: uma pessoa (ou um grupo que cabe junto); a câmera segue devagar, com zona morta;
   - `quem-fala`: duas ou mais pessoas (podcast, grade de reunião); corte seco para quem fala, pelo movimento da boca, no mínimo 1 s em cada;
   - `inteiro`: ninguém, ou só a câmera pequena sobre uma tela compartilhada; o quadro inteiro no meio, fundo desfocado;
   - `--modo dividida` (só se pedirem): duas pessoas empilhadas, quem fala em cima. `--modo rosto|quem-fala|inteiro` força um modo.
   - Miniatura de reunião e gente ao fundo não contam como pessoa. Vídeo já em pé só é redimensionado. A transcrição de cada corte sai da do vídeo inteiro (sem outra chamada).
6. **Preparar todos:** `$PY $S/shorts/lote.py $P --preparar` (corte de pausas, juiz do corte e rosto de cada um). Corte que o juiz reprova: `ajustes.json` naquela pasta e `cortar.py` de novo, como no Formato 1.
7. **Planos:** escreva o `plano.json` de cada corte como no Formato 1, com o `gancho` da tabela (em `corte_origem.json`) na cena `gancho`. `$PY $S/shorts/lote.py $P --folhas` e **abra cada folha** (sem parar para o usuário, a não ser no plano a plano).
8. **Finalizar:** `$PY $S/shorts/lote.py $P --finalizar <pasta-de-entrega> --nome <nome>`: render, nota e export de cada um (`<nome>-NN-titulo-v001.mp4`). A nota de um corte ainda exige: duração de 15 a 90 s e primeira palavra em até 0,6 s. Um corte que falha não para os outros; o resumo diz o que ficou.
