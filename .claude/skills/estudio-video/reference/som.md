# Som

> Módulo da skill `estudio-video` v2. Abra só quando o roteador (`SKILL.md`) mandar. `S`, `PY` e `P` como no roteador.

**Densidade de som:** falado = som só onde importa, uns 20 num vídeo de 30 a 40 s (regra da casa; regras em **Falado**); animado = a do Motion Studio, ~2,5 sons por segundo, cada um no quadro exato do movimento (`M.cue`).

## Falado

**Som** (`scripts/som.py`, sons primeiro do Banco-Premium, depois do Banco-Estudio no que faltar; `reference/maquina-bancos.md`):
- **Pop não acompanha toda peça** (regra da casa; `scripts/regra_som.py`): entrada de chip, lista, cartão ou palavra solta fica **sem som** (tipos `pop`, `hud`, `click`, `tick`, `notificacao`, `type`, `pulse`, `contagem`). Som só onde importa: troca de tela, título grande, impacto, número, CTA. A peça de entrada que precisa de som marca `"forcar": true` no cue. Uma sequência (lista, passos) toca **um som só**, na primeira peça.
- **Teto:** 0,55 som por segundo, entre 8 e 22 (uns 20 num vídeo de 30 a 40 s); no corte fica o forçado, depois a classe mais forte, depois o tipo que mais importa (troca e transição, depois impacto, fogo, glitch, dinheiro). **Nenhum arquivo toca mais de 2 vezes.** `ui-interface-*` fica fora do padrão (só pelo nome com `"som": {"permitir": ["ui-interface-05"]}`). O `som.json` diz em `caidos` por que cada som saiu.
- Pelo menos 0,65 s entre sons, no instante do impacto (nada de som por palavra nem tique enchendo vão de legenda); na colisão fica o forçado, depois o de classe mais forte, depois o mais cedo. A regra antiga (um som por peça, lista inteira com som) só com `"som": {"pop_em_toda_peca": true}` no plano.
- **Nível pelo pico**, com a voz em -14 LUFS: destaque -12 dBFS (no máximo 1 a cada 6 s; o seguinte desce para médio), médio -15, pequeno -18, baixo -20 (a aproximação da câmera). Cauda cortada 0,8 s depois do pico.
- **Pico no quadro:** o som entra com o ponto forte dele (catálogo) no instante do movimento; o `som.json` traz o maior desvio (meta: menos de 1 quadro).
- **Trilha só entra quando o plano pede.** Sem `"trilha"` no `"som"` (ou com `"trilha": null`), o áudio sai só com a voz e os efeitos; é o padrão do caminho plano do `editor-cortes`. Para pôr (`"som": {"trilha": "holizna-opinions"}`): escolha no `catalogo/trilhas.json` pelo clima; começa no `enche_aos_s` da faixa (ou em `"inicio"`), fica 22 dB abaixo da voz em LUFS integrado medido com o abaixamento (até 8 dB guiado pela voz) e repete com crossfade de 1 s se for curta.
- **Rodízio sem repetir:** cada tipo de cue tem uma fila de 5 a 10 sons escolhidos pelas medidas (ataque cedo, subida seca, sem chiado, sem estouro na fonte) em `base/rodizio-sons.json`: fila `premium` com o Banco-Premium e fila `estudio` só com o CC0 (Básica e Intermediária). **Nenhum som toca duas vezes no mesmo vídeo** (fila esgotada → fila vizinha; som pedido pelo nome que já tocou → outro do mesmo grupo); itens da mesma sequência dividem um som. A ordem sai da semente (`"som": {"semente": 7}`; sem ela, o nome da pasta do projeto): mesma semente, mesmo vídeo. O `som.json` traz `semente`, `sons_distintos`, `repetidos` (tem de ser `{}`) e a `escolha` de cada evento. Banco mudou → rode `$PY $S/scripts/rodizio_sons.py` (12 s) e confira com `--ver`.
- **Som casado com o que entra na tela:** tipos `hud` (chip, interface), `notificacao` (cartão), `zoom` (punch-in da câmera, nos dois caminhos), `fogo`, `papel`, `brilho` (luz, flare), `glitch` (corte de vidro, punch, trash), `dinheiro` (número), `subida` (gráfico), `camera`. Efeito do Premium com som casado toca o casado; sem ele, o tipo pelo grupo do efeito (`EFEITO_TIPO` em `rodizio_sons.py`). Na direção: `D.efeito("<efeito>", de)` põe o clipe e o som casado juntos; `cue(t, None, "medio", tipo="hud")` pede pelo tipo (rodízio) em vez do nome.
- Trocar o som de um tipo: `"som": {"sons": {"whoosh": "fs-683101-quick-woosh"}}` (nome do arquivo no banco, sem extensão; o Banco-Premium é procurado primeiro, ex.: `"impacto": "cinematichits-pro-07"`, `"subida": "superriser-trailer"`). Som de uma peça extra pelo nome: `"sons": [{"em": "<âncora>", "som": "jumpscare-medo-terror", "nivel": "destaque"}]`.

**Tirar o som de uma peça:** caminho plano → `"sem_som": true` na cena (vale para as peças extras e para `fundo`; as peças base, como gancho e destaque, não têm mudo: troque o tipo com `"som": {"tipo": "click"}` (tipos: whoosh, troca, pop, click, impacto, sucesso, contagem, transicao; o mais discreto é `click`) ou diga ao usuário que não dá); caminho direção → apague o `cue(...)` daquela batida no arquivo de direção (no `cue`, o som é o nome do arquivo sem extensão, não o `id` do catálogo); vídeo da direção automática → promova a manual (`formatos/falado.md`, 5d).

## VSL de venda
Regras completas em `formatos/vsl-venda.md` (R27 a R35). Resumo: paleta macia só (centróide < 1500 Hz e energia acima de 4 kHz < 12 %, `sons-brilho.json`); banidos riser fino, bip, glitch, HUD, clique fino, pop fino. Cada arquivo no máximo 2 vezes (livro de sons por parte). Alvo de pico por grupo: impacto -21 · whoosh -24 · transição -25 · subida -26 · pop -27 · dinheiro -30 dB. Voz: highpass 80 → compressor 0,08/4/+2 → compressor 0,25/8. Efeitos: lowpass 7 kHz, highpass 60, sidechain com a voz. Trilha -22 dB (emoção -19), lowpass 9 kHz, sidechain, uma trilha por ato com cruzamento de 1 s. Final por parte: loudnorm I -16, TP -1,5, LRA 7.

## Animado

`sound.py` do kit: trilha + um efeito por movimento (~2,5/s), 13,6 dB abaixo da voz; tipos de `M.cue` e clima em `formatos/animado.md` (passos 2 e 4).

## Banco

Qual banco procurar primeiro e o que fazer sem o Premium: `reference/maquina-bancos.md`.
