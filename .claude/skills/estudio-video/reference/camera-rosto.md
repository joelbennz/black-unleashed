# Câmera viva, posição sobre a pessoa e zona segura

> Módulo da skill `estudio-video` v2. Abra só quando o roteador (`SKILL.md`) mandar. `S`, `PY` e `P` como no roteador.

**Câmera viva (automática, `scripts/camera.py`):** um bloco por frase (frase de mais de 4,5 s partida na vírgula ou no corte; de menos de 1,2 s junta com a vizinha), zoom de base alternando 1,0 e 1,12 com troca seca, e uma aproximação por bloco na palavra de ênfase (número → negação → palavra de conteúdo mais alta), com 2,5 s entre elas. Bloco com peça sobre a pessoa fica parado em 1,0. O `--folha` avisa trecho de mais de 4 s sem nada mudando. Aproximação escrita à mão (`aproxima`) é respeitada; `"camera_viva": false` no plano desliga tudo (volta o zoom alternado a cada corte).

- **Modo do vídeo:** `rosto`, `janela` (lista e passos), `cheia` (tela, simulações, logo). A legenda some durante as cenas, menos `selo`.
- **Peça sobre a pessoa (modo `rosto`) sem `y` no plano:** o montar põe 40 px acima do topo da cabeça; sem espaço, 40 px abaixo do queixo (já contando o zoom da câmera naquele trecho). Se não couber em nenhum dos dois, **avisa** ("use janela/palco ou uma peça menor") e põe onde não cobre olhos nem boca (testa ou queixo). Leia os avisos do `--folha`: com rosto grande no quadro, prefira `modo: janela` ou um título mais curto. `y` escrito à mão é respeitado e só conferido (aviso se cair sobre olhos ou boca).

**Zona segura do Reels:** x 140 a 940, y 230 a 1530. Rosto medido por `scripts/rosto.py` (YuNet).
