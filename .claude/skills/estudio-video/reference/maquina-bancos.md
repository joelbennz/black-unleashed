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

**Banco de mídia (Banco-Estudio):** sons, trilhas, transições, overlays, molduras, texturas, filtros de cor, ícones 3D, objetos e b-roll ficam fora da skill, no banco do cofre. A skill acha o banco pela linha `banco_midia: 05-Midia/Banco-Estudio` do `<cofre>/_Sistema/config.md` (caminho relativo ao cofre; `ESTUDIO_BANCO` no ambiente sobrepõe, para teste). Sem isso, para e avisa. O que existe e quando usar está em `<banco>/catalogo/sons.json`, `trilhas.json`, `efeitos.json`, `luts.json`, `3d.json` e `objetos.json` (papel, quando_usar, palavras_chave, duração, licença); leia o catálogo para escolher trilha e sons, nunca invente nome de arquivo. Recibo de cada arquivo em `<banco>/_manifesto.jsonl` e `<banco>/licencas/`.

**O que há nos catálogos:** `sons.json` (whoosh, impacto, subida, transição, cauda, tonal, emoção, susto, tempo, coral, épico, HUD, clique, câmera, retrô, fogo, papel, ação, ambiente, natureza; `casado` = o som feito junto com cada efeito), `efeitos.json` e `luts.json` (8 climas de cinema em três forças, looks, ajustes "pro" e conversões de log de câmera, que nunca vão em vídeo de celular). Em `efeitos.json`, cada item traz `mistura`, `ativo` e, nas transições, `corte_s`:
- **transições:** luz, chicote de câmera, papel e jornal, papel rasgando, papel queimando, furo de filme, película velada, contagem;
- **overlays:** efeito curto de filme (queima, X riscado, letra de rolo, faixas de luz), rabisco à mão (seta, coração, círculo, sublinhado, X, certo, estrela, raio, números), tinta, queima de filme e película antiga, reflexo de lente, luz vazada, arco-íris, partículas, moldura de 8 mm. Os que têm `"emenda": true` repetem sem salto;
- **molduras:** quadro e tira de filme, mesa de luz, projeção e cinema, foto instantânea; **texturas:** grão, poeira, fitas e fundos gastos.

Escolha pelo `quando_usar` e pelas palavras-chave.

**Peça que não está nos catálogos deste computador:** a instalação traz uma seleção de cada família. Escolha entre as que estão nos catálogos; se o dono pediu uma peça certa que não veio, diga que ela pode vir com o banco completo e, com o ok dele, rode `instalar.py banco-trocar --completo --aplicar` (sem o `--aplicar`, ele diz quanto baixa: o que falta, até cerca de 1 GB). Ícone 3D ou trilha que falta: não mande buscar no completo, porque parte deles não está lá; ofereça um parecido que já está nos catálogos. Não baixe a peça avulsa para usar aqui: ela chega sem entrar nos catálogos, e este editor só acha a peça pelo catálogo.

**Peça antiga (Banco-Premium):** o banco agora é um só, o Banco-Estudio, e as peças do Banco-Premium deram lugar a peças novas. Nome ou caminho antigo num plano continua valendo: o editor usa a que entrou no lugar (`base/pecas-trocadas.json`, lida por `scripts/pecas_trocadas.py`). Quem ainda tem a pasta `Banco-Premium` de uma instalação antiga pode seguir usando até rodar `instalar.py banco-trocar --aplicar`, que põe as novas e tira as antigas que elas substituem (fica cópia só dos catálogos, dos recibos e dos textos); enquanto ela existir, o editor procura nela primeiro. Efeito pedido pelo nome que não está em nenhum catálogo interrompe a montagem; som pedido pelo nome que não está instalado toca o equivalente (`EQUIVALENTE_ESTUDIO` no `som.py`).
