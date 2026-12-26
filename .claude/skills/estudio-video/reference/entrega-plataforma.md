# Entrega por plataforma (Entrega Unleashed, só 3 scripts)

> Camada de `reference/`. Scripts vendorizados de **Entrega Unleashed** (MIT, `terceiros/ffmpeg-skill/LICENSE`) em `terceiros/ffmpeg-skill/scripts/`: só `check.py`, `export.py`, `fit.py` e o que eles importam (`_common/`, `_platforms.py`, `_contract.py`).

**Ordem que não muda:** `hdr.py` (ingestão, HDR→SDR BT.709) → edição → portão → `exportar.py` (o `-v001` aprovado). **Só depois** destes três. Soltos, eles erram a cor do iPhone (sem `zscale`) e o reframe perde para o `enquadrar.py`/`rosto.py`.

Rode com `python3` (não `-I`: os scripts importam os vizinhos). `F=.claude/skills/estudio-video/terceiros/ffmpeg-skill/scripts`.

1. **Conferir antes de subir (portão técnico):** `python3 $F/check.py <export>.mp4 --platform reels` (também `tiktok`, `shorts`, `youtube`, `linkedin`, `x`, `facebook`). Duração, tamanho, fps, codec, tags de cor, peso, loudness e pico. Sai 1 se algo reprova; cada linha traz o comando que conserta. No teste o `x` reprovou por pico (-0,9 dBTP), e o check pegou.
2. **Versões por rede:** `python3 $F/export.py <export>.mp4 --preset tiktok -o <entrega>/<nome>-tiktok-v001.mp4` (ou `shorts`, `youtube`, `linkedin`, `x`). Grave ao lado do aprovado, com o nome da rede; nunca por cima. Rode o `check.py` de novo na saída.
3. **Feed 4:5 e 1:1:** `python3 $F/fit.py <export>.mp4 --aspect 4:5 --fit crop --crop-y <y>`, com o `<y>` da altura do rosto no `rosto.json` do projeto (0 = topo, 0,5 = centro), para não cortar a cabeça.

Não vieram (e não use): `color.py`, `render.py`, `caption`, `silence` e o `SKILL.md` dela; para isso a skill já tem o nosso caminho.
