# SPEC: os três formatos de base lado a lado (falado, animado, cortes; lote, filme animado e clonar derivam deles)

> Módulo da skill `estudio-video` v2. Para comparar formatos ou explicar a skill a alguém; para editar, o módulo do formato basta.

**Saída:** MP4 1080×1920, 30 fps, -14 LUFS, versões `-v001`, `-v002`... (nunca sobrescreve).

| | Formato 1 · **falado** | Formato 2 · **100% animado** |
|---|---|---|
| Entrada | vídeo com a pessoa falando, **em pé (9:16)**; deitado ou quadrado é recusado já no `transcrever.py` (esticar deformaria) | **só o áudio** (m4a, mp3, wav) ou **só o roteiro em texto** (voz gerada pelo `animado/voz.py`), sem vídeo de base |
| Motor | pipeline próprio (`scripts/`, `cenas/video.js`) com peças do kit Motion Studio | **pipeline do Motion Studio** (`animado/` + `motion-studio/`) |
| Corte | lista de trechos do agente (`trechos.json`); onda medida em 10 ms dentro de cada trecho; só fica onda com palavra; palavra medida na onda; juiz separado que ouve o corte de novo | voz apertada: pausa de 0,24 s ou mais vira 0,16 s |
| Texto | legenda palavra por palavra, dividida pelo sentido, 300 px abaixo do queixo de cada trecho + títulos das cenas | sem legenda; o título gigante de cada tela faz o papel dela |
| Cenas | presas às palavras, escritas em `plano.json` | presas às palavras, escritas em `telas.js` |
| Som | trilha 22 dB abaixo da voz (LUFS, com abaixamento) + som só onde importa, uns 20 por vídeo, sem pop em toda peça (Banco-Premium primeiro, Banco-Estudio no que faltar), pico no quadro | `sound.py` do kit: trilha + um efeito por movimento (~2,5/s), 13,6 dB abaixo da voz |
| Conferência | `nota.py`: **portão tudo-ou-nada** (só PASSOU exporta; a nota de 0 a 100 fica como informação) + nota de direção | `animado/finalizar.py` (volume, duração, preto, sons/s, ritmo) |

**Densidade de som:** falado = som só onde importa: troca de tela, título, impacto, CTA; teto de 8 a 22 sons, nenhum arquivo mais de 2x (regras em `reference/som.md`); animado = a do Motion Studio, ~2,5 sons por segundo, cada um no quadro exato do movimento (`M.cue`).

**Formato 3 · vídeo longo → cortes:** entra um vídeo de 10 min a 2 h (deitado ou em pé, uma ou várias pessoas); saem vários vídeos do Formato 1, um por corte aprovado. Ver `formatos/cortes.md`.
