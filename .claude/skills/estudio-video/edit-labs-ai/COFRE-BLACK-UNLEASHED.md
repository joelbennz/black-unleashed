# Edit Labs AI no cofre BLACK UNLEASHED

Plugin open source de edição de vídeo, vendorizado em `.claude/skills/estudio-video/edit-labs-ai/`.
Origem: https://github.com/paullabs/edit-labs-ai (MIT ou uso livre conforme o repositório original; crédito ao autor LABS / paullabs). O README, as skills e o motor originais ficam dentro desta pasta sem alterações de fundo.

## Como os caminhos funcionam aqui

O plugin foi feito para Claude Code, onde existem `${CLAUDE_PLUGIN_ROOT}` e `${CLAUDE_SKILL_DIR}`. Neste cofre:

- **Raiz do plugin** = `.claude/skills/estudio-video/edit-labs-ai/`
- **Pasta de uma skill de estilo** = `.claude/skills/estudio-video/edit-labs-ai/skills/<nome>/`
- **Comandos** = `.claude/skills/estudio-video/edit-labs-ai/bin/` (`editlabs-setup`, `editlabs-verificar`, `editlabs-baixar`, `editlabs-assets`, `vch`, `cvpy`, `mvpy`, `mv-*`, `cv-*`, `di`, `clpy`). No Windows usa os `.cmd` ou chama `python` diretamente os scripts.
- **Motor de colagem** = `.claude/skills/estudio-video/edit-labs-ai/motor/colagem/`
- **Regras comuns** = `.claude/skills/estudio-video/edit-labs-ai/REGRAS.md`
- **Referências de estilo** = `.claude/skills/estudio-video/edit-labs-ai/referencias/`

Sempre que um SKILL.md do plugin falar em `${CLAUDE_PLUGIN_ROOT}`, lê como a raiz acima. Quando falar em `${CLAUDE_SKILL_DIR}`, lê como a pasta da skill de estilo que estiver a ser usada.

## O que foi incluído

Todas as skills do plugin: `edit-labs-ai` (entrada + cortes), `corte-viral`, `motion-vox`, `explicador-vox`, `motion-arquivo`, `colagem-camadas`, `colagem-historia`, `decupagem-inteligente`, `time-motion`; os agentes, comandos `bin/`, referências e o motor de colagem.

Para caber leve no cofre, de `motion-vox` ficaram o SKILL.md, scripts, libs, fontes e referências (sem os PNGs pesados de `assets/` e `biblioteca/`, que estão no repositório original) e de `colagem-camadas/assets/3d` ficou sem o zip do crânio. O resto está intacto. Se precisares dos assets completos: `git clone https://github.com/paullabs/edit-labs-ai` na pasta de mídia e usa de lá.

## Instalação de dependências (gratuitas)

```bash
# base (Windows via winget; Mac via brew)
winget install Gyan.FFmpeg yt-dlp.yt-dlp Python.Python.3.12 Git.Git
# no cofre, podes usar a skill instalar-do-github para instalar tudo sozinho
python .claude/skills/estudio-video/edit-labs-ai/bin/editlabs-setup 2>/dev/null || true
# motor de colagem (Python: pillow, numpy, etc.)
python .claude/skills/estudio-video/edit-labs-ai/bin/editlabs-setup --colagem 2>/dev/null || true
# recorte local gratuito (rembg)
pipx install rembg
```

Se o comando `editlabs-setup` reclamar de caminhos, lê `docs/WINDOWS.md` e `bin/editlabs-setup` dentro do plugin e chama os scripts de Python diretamente.

## Ligação ao nosso editor

- A porta de entrada é `.claude/skills/estudio-video/edit-labs-ai/SKILL.md` e depois a skill do estilo em `skills/<estilo>/SKILL.md`.
- O módulo `../../free-stack/LEIA.md` explica o pipeline gratuito do vídeo (DeepSeek no OpenCode, edge-tts, NASA/archive.org, MapLibre/OpenFreeMap, documentário de mapa) e traz `voz.py`, `referencia.py` e `mapa-documentario.html`.
- O nosso `motion-de-elite` e o `estudio-video` continuam a mandar no portão de qualidade e no protocolo. O plugin acrescenta estilos, motor de colagem e regras de produção.
