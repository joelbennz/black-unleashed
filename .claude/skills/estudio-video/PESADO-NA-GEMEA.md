# Pesado do estudio-video mora na pasta de mídia (08/11/2027)

A pasta `<gemea_dir>` abaixo é a da linha `gemea_dir:` do `_Sistema/config.md`: o `_Sistema/` da pasta de mídia.


- `efeitos/_teste/` (ensaios): os `teste*.py` gravam em `caminhos.ensaio()` (pasta de mídia). O link antigo foi guardado em `_backup/.../link-_teste-antigo`.
- `modelos/` (16 MB, .tflite) e `acervo/trilhas/` (51 MB): lidos por `caminhos.ativo("modelos/...")`, que procura no acervo (pasta de mídia) e cai na skill se não achar. Vão no zip da mídia (Fabrica-Fractal-Midia).

Achar um arquivo: `python3 .claude/skills/estudio-video/scripts/caminhos.py pesado .claude/skills/estudio-video/<sub>/...`.
Contagem e lista do que saiu: `<gemea_dir>/_backup/-estudio-video-2027-11-08/`.
Para desfazer: `mv` de volta da pasta de mídia para cá (e tirar o link `efeitos/_teste`).

Pasta do acervo: `ESTUDIO_ACERVO_DIR` > chave `estudio_acervo_dir:` no `_Sistema/config.md` > `<gemea_dir>/midia/estudio-video` > skill (sem a linha `gemea_dir:`).
Desligar: pôr `ESTUDIO_ACERVO_DIR` apontando para uma pasta vazia só testa o fallback; para voltar de vez, `mv` de volta e o `ativo()` acha na skill.
