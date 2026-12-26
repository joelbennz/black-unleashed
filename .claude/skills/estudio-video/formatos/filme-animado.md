# Filme animado (lemo-opuscar)

> Módulo da skill `estudio-video` v2. Abra só quando o roteador (`SKILL.md`) mandar. `S`, `PY` e `P` como no roteador.

**O que é:** um curta animado de verdade, com história, personagem e estilo de ilustração (2D, 2.5D ou 3D), escrito em código pelo Claude a partir de uma biblioteca de 98 estilos. Roda tudo local, R$ 0. Teste: criativo de 30 s em ~38 min, nota 6/10 como anúncio e 7/10 como VSL.

**Quando usar (e quando não):**
- **Use** para criativo ou abertura de VSL que conta uma história em imagem ("do caos ao ponto", "a fábrica por dentro"), vinheta com personagem, explainer de método com cara de filme.
- **Não use** para vídeo falado (vai pelo `falado.md`), para telas animadas presas a uma narração com corte a cada ~2 s (vai pelo `animado.md`, que é mais rápido e tem o nosso portão) nem para vinheta de logo sem história (`motion-studio`).

## Instalar (uma vez por computador)

`bash .claude/skills/estudio-video/scripts/instalar_lemo.sh` (núcleo) ou `... instalar_lemo.sh voz` (com a voz Kokoro de rascunho). Baixa do GitHub oficial num commit fixo para `~/.estudio-video/terceiros/lemo-opuscar` (o `LIB`). Não vai no zip do cofre: tem mais de 1 GB com modelos. Licença MIT em `licencas/LICENSE-lemo-opuscar.txt`. Não use o `claude plugin install` dele: ele atualiza sozinho para a main.

## Passos

0. **Tipo de produção e teto de custo** já escolhidos no briefing (`reference/custo.md`). Aqui o custo é R$ 0, a não ser que a voz seja gerada por provedor pago.
1. **Estilo.** Leia `$LIB/styles/README.md` e escolha 1 estilo. Os que servem a infoproduto BR: **Dark Tech Keynote** (`dark-keynote`), **Living Screencast** (`living-screencast`), **Caption News** (`caption-news`), **News Package** (`news-package`) (os mais diretos para anúncio), **Whiteboard** (`whiteboard`), **Dataviz** (`dataviz`), **Swiss Motion** (`swiss-motion`) e **Microgame** (`microgame`). Abra só o `STYLE.md` do escolhido.
2. **Tratamento.** Siga o `$LIB/AGENTS.md` ("Treatment first"): escreva o `TREATMENT.md` no projeto `$P` (história em batidas, marca do `CLAUDE.md` do projeto: paleta, fontes, nomes). **Não copie a história do demo do estilo** (no teste, 3 de 6 itens saíram iguais ao demo).
3. **Voz.** Anúncio ou mídia paga: **voz gravada pelo dono** (ou pelo cliente), entra como áudio do projeto. O **Kokoro é só para rascunho** (pt-BR robótico, erra nome de marca). Alternativa sem gravação: `animado/voz.py` (Gemini) e use o `narracao.wav` dele.
4. **Folha de contato e ok** (`reference/folha-de-contato.md`): uma folha com um quadro por cena, a duração e o trecho da narração, antes do render final. **Espere o ok.**
5. **Render** pelo próprio projeto (o `build.sh` do projeto chama `core/render/events.mjs`, `video.mjs` e `mux.sh` do `LIB`). Texto em celular: no mínimo ~1,5 s por linha; 14 textos em 30 s não se leem.
6. **Portão:** volume -14 LUFS, duração, sem tela preta, legenda (`.srt`), e a folha de quadros **aberta e olhada**. **Export:** o `exportar.py` só exporta com `nota.json` e o Film Unleashed não grava esse arquivo; copie o render para o `trabalho/` da peça como `<nome>-v001.mp4` (a próxima versão livre, nunca por cima); a versão aprovada vai para o `final/` da peça com o formato no nome (`<assunto>-9x16.mp4`). Escreva o resultado deste portão na nota da peça. O `hdr.py` não se aplica (o render do Film Unleashed já é SDR; o HDR do iPhone se trata na ingestão de gravação). Versão por rede: `reference/entrega-plataforma.md`.

**Segurança (SkillSpector `--no-llm`):** o núcleo (`core/`, `plugin/`, `tools/`) só fala com GitHub, Hugging Face, Poly Haven e as bibliotecas de som livres. Os alertas críticos estão nas ferramentas dos demos (`styles/*/demo/tools/`: baixar do Wikimedia, fontes do Google, TTS Doubao com chave). **Não rode nada de `styles/*/demo/`** (as ferramentas dos demos baixam da internet) e **não use o TTS Doubao**: o demo é só leitura de técnica.

**Erros conhecidos:** autoavaliação do Film Unleashed diz que tem música quando não tem (confira no ouvido ou pelo volume) · renderização de ~2 min por 30 s em 4 processos, mas o tempo total é ~38 min (tratamento e cenas) · nome de marca com sotaque na voz Kokoro.
