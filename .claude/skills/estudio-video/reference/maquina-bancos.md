# Modo da máquina e bancos de mídia

> Módulo da skill `estudio-video` v2. Abra só quando o roteador (`SKILL.md`) mandar. `S`, `PY` e `P` como no roteador.

## Modo da máquina (completo, intermediário, básico)

Decide o que o editor pode pedir ao computador. Veja o modo antes do primeiro render num computador novo: `$PY $S/scripts/modo.py` (mostra o modo, de onde veio e o que liga).

| | Completo | Intermediário | Básico |
|---|---|---|---|
| Para quem | Mac Apple (M1 ou mais novo) com 16 GB ou mais | PC ou Mac médio (8 núcleos ou mais e 12 GB ou mais) | PC fraco (menos de 8 núcleos ou menos de 12 GB) |
| Motor | o que o plano pedir (hyperframes na vitrine) | só nativo (ffmpeg) | só nativo (ffmpeg) |
| Recorte da pessoa | livre | **leve:** texto atrás da pessoa até 2,5 s, RVM com resolução menor | **nenhum** (sem fundo, sem texto atrás) |
| Encoder | hardware (VideoToolbox) | software (libx264) | software (libx264) |
| Vídeos ao mesmo tempo | até 4 | até 2 | 1 |
| Transcrição | Groq → OpenAI → Whisper local | Groq → Whisper local "small" (OpenAI pago desligado) | igual ao intermediário |

- **Quem manda, nesta ordem:** `--modo` no comando (`lote_criativos.py`, `montar.py`) ou `ESTUDIO_MODO` → a escolha gravada (`$PY $S/scripts/modo.py --gravar basico|intermediario|completo`; `--gravar auto` volta ao automático) → `detectar_maquina.py` do instalador (contrato: `python detectar_maquina.py --json` imprime `{"modo": "..."}`; procurado em `ESTUDIO_DETECTAR`, ao lado do `modo.py` ou em `~/.estudio-video/`) → regra de reserva do `modo.py` (Apple Silicon com 16 GB ou mais = completo; 8+ núcleos e 12 GB ou mais = intermediário; o resto = básico). No Windows sem o detector, a reserva vale do mesmo jeito.
- Cena que o modo não aguenta sai do plano com aviso (não trava). No básico, o portão não exige texto atrás da pessoa; as outras travas valem iguais.
- Tempos medidos (este Mac, criativo de 30 s): básico 41 s, intermediário 46 s, ambos PASSOU. Num PC de 4 núcleos, estimativa sem medir: 3 a 5 min (básico), 4 a 7 min (intermediário).

## Bancos de mídia

> **Nota:** o Banco-Premium é nosso e entra nas 3 versões do cofre (básica, intermediária, completa); as versões diferem só em tamanho e curadoria. Onde o texto abaixo diz "uso interno", leia: não sai do nosso cofre e dos cofres que vendemos (não se redistribui avulso). Num computador sem o Premium (aluno com versão menor, teste), a skill toca o equivalente do Banco-Estudio.

**Banco de mídia (Banco-Estudio):** sons, trilhas, ícones 3D, objetos e b-roll ficam fora da skill, no banco do cofre. A skill acha o banco pela linha `banco_midia: 05-Midia/Banco-Estudio` do `<cofre>/_Sistema/config.md` (caminho relativo ao cofre; `ESTUDIO_BANCO` no ambiente sobrepõe, para teste). Sem isso, para e avisa. O que existe e quando usar está em `<banco>/catalogo/sons.json`, `trilhas.json`, `3d.json` e `objetos.json` (papel, quando_usar, palavras_chave, duração, licença); leia o catálogo para escolher trilha e sons, nunca invente nome de arquivo. Recibo de cada arquivo em `<banco>/licencas/`.

**Banco-Premium (procure aqui PRIMEIRO):** se o config tiver `banco_premium: 05-Midia/Banco-Premium` (`ESTUDIO_BANCO_PREMIUM` sobrepõe), toda escolha de som, transição, overlay, textura, moldura ou cor começa nele; o Banco-Estudio fica para trilhas, ícones 3D, objetos e o que faltar. Catálogos em `<premium>/catalogo/`: `sons.json` (~975 sons de sound design: whoosh, impacto, subida/riser, transição, cauda de reverb, tonal, emoção, susto, tempo, coral, épico, HUD, clique, câmera, retrô, fogo, foley, ambiente, natureza; `casado` = o som que veio com cada efeito), `efeitos.json` (transições: wipe, luz, punch, papel queimando, jornal; overlays: trash, queima de filme, queima vertical, luz vazada, flare, espectro, partículas, moldura 8 mm; texturas: grão 8/16/35 mm, poeira; molduras de filme em PNG; cada um com `mistura`, `ativo` e `corte_s`) e `luts.json` (14 filmes × suave/cinematic/estilizado, looks e "pro" descritos pelo que fazem; `log` nunca em vídeo de celular). Escolha pelo `quando_usar` e pelas palavras-chave; com o premium, whoosh, troca, impacto, transição e clique já saem premium sozinhos. Uso interno (`<premium>/ORIGEM.md`).

**Sem o Premium (ou com só parte dele):** som do Premium pedido pelo nome toca o equivalente do Banco-Estudio (`EQUIVALENTE_ESTUDIO` no `som.py`). Versão com parte do Premium: o `catalogo/sons.json` dela lista só os arquivos que foram junto (item sem arquivo quebra a mixagem). **O banco essencial não traz sobreposições (overlays) nem texturas:** escolha só o que está no `efeitos.json` do banco instalado; efeito pedido pelo nome que não está no catálogo para a montagem. Com o Premium só em parte, o rodízio de sons completa a fila do Premium com a do Banco-Estudio, tipo por tipo: nenhum tipo fica com menos opções do que teria sem o Premium. É o caso do **banco essencial**, que a instalação baixa (`instalar.py banco`): Banco-Estudio da Básica, mais transições, molduras, LUTs, os sons casados das transições e os sons pedidos pelo nome. Os 30 sons que o lote e os criativos aprovados pedem pelo nome somam 25 MB (as chaves do `EQUIVALENTE_ESTUDIO`).
