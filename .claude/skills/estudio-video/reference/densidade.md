# Padrão de direção de criativo (densidade) · obrigatório

> Módulo da skill `estudio-video` v2. Abra só quando o roteador (`SKILL.md`) mandar. `S`, `PY` e `P` como no roteador.

Vale para todo criativo falado 9:16 (Formato 1, Reels, anúncio, lote). Régua: o criativo do escritório, aprovado ("ficou muito bom"); um vídeo só com legenda e um título é reprovado por falta disto. Preset: `cenas/preset-densidade.json`. O `nota.py` tem a trava **densidade** (lê `saida/eventos.json`): maior vão sem nada novo ≤ 3,2 s, 6 ou mais tipos de peça, ao menos um texto atrás da pessoa. Criativo sem direção reprova.
- **Algo novo a cada 2 a 3 s:** marca-texto na palavra forte, chip com ícone, lista que entra palavra a palavra, cartão de notificação, número que conta, gráfico que cresce, laço/infinito desenhados, toggle, corte de vidro, punch-in seco.
- **Texto atrás da pessoa** em pelo menos 1 momento forte: `D.atras({...})` (camada de letras que sobem + a pessoa por cima; RVM no CoreML **só na janela**, `recorte_janela.py`, com limpeza de borda e fechamento de lente de óculos).
- **Direção de arte própria** por vídeo/projeto: paleta de 3 cores + 1 de alerta, 2 a 3 fontes, uma linguagem (HUD do escritório). Nada da Talk Unleashed por hábito.
- **Som com sentido:** um do Banco-Estudio por evento (cue por peça); o `som.mixar` corta o que passa da densidade.
- **Câmera:** punch-in nas palavras de ênfase; durante texto atrás da pessoa a câmera fica em 1,0.
- **Posição:** peça e legenda desviam de olhos e boca com o zoom real (`D.coloca`, `D.y_livre`, `render_nativo.busca_y`); respeitam a zona segura (x 140 a 940, y 230 a 1530); legenda some quando um grafismo repete a palavra.
- **Como escrever:** `scripts/direcao.py` é a biblioteca; cada vídeo tem o seu arquivo (`monta_cena()`). Rodada limpa de um criativo de 40 s: ~20 s de motion+som+encode, fora a direção.
- **Caminho e comandos** (avulso): `formatos/falado.md`, passo 5d. Números da régua: `cenas/preset-densidade.json` (vão máximo 3,2 s, alvo 2–3 s, 6+ tipos da lista `tipos_de_peca`, 1+ texto atrás). **Reel no DNA Editorial** usa `cenas/preset-densidade-editorial.json` (vão máximo 8,5 s, 2+ tipos, texto atrás não exigido), quando o DNA está gravado no projeto (`protocolo.py <P> --dna editorial`).
- **Por modo da máquina:** a direção roda em Python + ffmpeg (sem navegador) em qualquer modo, então os 6 tipos cabem até no básico. No básico não há recorte: sem texto atrás, e o portão não o exige. No intermediário, texto atrás até 2,5 s, RVM na CPU (o CoreML é só do Mac). Som pedido pelo nome antigo toca o que entrou no lugar dele (`reference/maquina-bancos.md`).
- **Transição:** no caminho direção a transição é o **corte de vidro** (`transicao_vidro`, 0,22 s, conta como um dos 6 tipos). O `direcao_auto.py` põe um a cada 5 peças depois dos 3 s (cerca de 1 a cada 12 s); na direção manual, no máximo 1 a cada ~10 s e nunca escondendo o rosto mais de 0,4 s. Transição de banco (tela cheia) é do caminho plano (1 por vídeo), não do criativo.
- **Lote:** `scripts/direcao_auto.py` gera uma direção base automática (marca-texto, chips, números, punch-in, som) para o criativo em volume; peça de vitrine ganha direção manual.
