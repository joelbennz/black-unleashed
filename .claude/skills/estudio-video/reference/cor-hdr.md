# HDR e cor

> Módulo da skill `estudio-video` v2. Abra só quando o roteador (`SKILL.md`) mandar. `S`, `PY` e `P` como no roteador.

## HDR do iPhone → SDR BT.709 (automático)

- O iPhone grava em HDR (HLG ou PQ, BT.2020, 10 bits). Sem conversão o vídeo sai lavado ou estourado. **Vale para todo cliente que grava no iPhone.**
- A conversão é feita na ingestão, sozinha: `scripts/hdr.py` gera uma LUT 3D (65³) em numpy e o ffmpeg só aplica (`lut3d`). Usada no `cortar.py` (Formato 1 e lote) e no `assemble.py` do Studio. Curva calibrada contra o tonemap da Apple (v1.6: erro 0,027, contra 0,171 do v003): branco de referência 235 nits, joelho em 0,5, teto 97% (céu não estoura), 7% menos saturação, preto sem lavar.
- Linha de comando: `$PY $S/scripts/hdr.py detecta <video>` (`hlg`, `pq` ou `sdr`) · `filtro <video>` · `converte <entrada> <saida>`.
- O export do hyperframes é remarcado BT.709 sem recodificar (`hdr.marca_bt709`).
- **Portão:** `nota.py` reprova export em HDR ou sem as 3 marcas bt709 (colorspace, primaries, trc).

## Cor do vídeo inteiro (LUT e textura)

**Cor do vídeo inteiro** (`"cor"` no plano, aplicada depois do render e antes do portão): `{"lut": "areia-quente-suave", "forca": 1.0, "textura": "grao-fino", "textura_forca": 0.35}`. Comece pela LUT "suave" do clima que combina com o vídeo (cada clima tem três forças: `-suave`, `-medio`, `-forte`); `grao-fino` ou `grao-fino-leve` no falado; `grao-medio`, `grao-grosso` e a poeira (`poeira-leve`, `riscos-de-projetor`) só para cara de filme antigo. LUT `log` é recusada sem `"log": true`.

LUTs e texturas estão no `catalogo/luts.json` e no `catalogo/efeitos.json` do banco de mídia (`reference/maquina-bancos.md`): cada LUT diz no `faz` o que muda na medida (esfria, esquenta, contraste, cor) e no `quando_usar` para que serve. Nome antigo de LUT ou de textura num plano já feito segue valendo: entra a peça nova de resultado mais próximo (`base/pecas-trocadas.json`). Banco de versão anterior pode não trazer texturas (o vídeo sai sem ela, com um aviso) nem os filtros novos (a montagem para e diz como trazer: "troca as peças antigas do banco de mídia").
