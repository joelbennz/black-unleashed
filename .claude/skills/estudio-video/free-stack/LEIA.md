# Stack Gratuito de Elite · documentário de mapa, Vox, arquivo e colagem

> Módulo do editor (`.claude/skills/estudio-video/`). Não é uma skill separada.
> **Origem:** vídeo "Cancelei CLAUDE… Essa IA Cria Qualquer ESTILO de VÍDEO (GRÁTIS)" do canal LABS (link `https://youtu.be/Ei2Lf3fP_6I`, 25/12/2026, 11:38), analisado quadro a quadro, e o plugin open source `https://github.com/paullabs/edit-labs-ai` (vendorizado em `estudio-video/edit-labs-ai/`).

**Promessa:** fazer vídeo com cara de documentário profissional (mapa animado, Vox, arquivo em papel, colagem) **sem gastar 1 real**, sem Claude, sem GPT, sem Higgsfield, sem cartão cadastrado. Ferramentas: DeepSeek grátis no OpenCode v2, Edit Labs AI, yt-dlp, edge-tts/VoiceBox, NASA Earth Observatory, archive.org, MapLibre GL JS + OpenFreeMap, ffmpeg.

## O pipeline em 7 passos (o que o vídeo ensina)

1. **Instalar o OpenCode v2 (grátis) e abrir a pasta do projeto.** `https://opencode.ai/download`. Clica em Open Project e cria uma pasta com o nome do canal/projeto. O DeepSeek precisa de mexer nos ficheiros do computador, e é o OpenCode que dá esse acesso. Se já tens o OpenCode, atualiza para a v2.
2. **Ligar o DeepSeek grátis.** Em baixo: modo **Build** (o modo Plan só planeia e não mexe em nada) e modelo **DeepSeek V4.1 Flash (free)**. Não precisa de conta nem cartão. Limite diário não divulgado, grátis por tempo limitado; se acabar, espera renovar; os ficheiros ficam na pasta. Alternativas gratuitas: **MiniMax M4** (3D), **GLM**, modelos chineses open source (locais só com PC bom).
3. **Instalar a skill.** Cola `https://github.com/paullabs/edit-labs-ai` no OpenCode e escreve: *"Instale essa skill no projeto. Confere se o meu computador tem tudo o que ela precisa e instala o que faltar."* Aprova as permissões. Abre uma sessão nova (já lê a skill). Neste cofre a skill já está instalada em `.claude/skills/estudio-video/edit-labs-ai/`; lê `SKILL.md` e `REGRAS.md`.
4. **Estudar referências e escrever a história.** Pede para instalar o **yt-dlp** e baixar transcrições de vídeos de referência; entrega a anatomia da narrativa sem copiar. Pede 10 histórias reais que funcionem em mapa animado. Roteiro: **até 90 palavras**, começa com uma **contradição**, levanta um **questionamento** no meio, breve desenvolvimento e fecha com uma **pergunta**. Exemplo do vídeo: *"O canal do Panamá liga dois oceanos. Mas quase metade das terras do planeta está num só hemisfério…"*
5. **Gerar a voz PRIMEIRO.** A voz define as cenas e o ritmo. `edge-tts` (Python, open source, grátis) ou **VoiceBox** (`voicebox.sh`, modelos abertos, pesado). **A edição planeia-se depois da voz**, para cada palavra e movimento darem match (quando a voz diz "Panamá", a câmara chega ao Panamá).
6. **Buscar imagens reais.** **NASA Earth Observatory** (`science.nasa.gov/earth/earth-observatory`): satélite do mundo inteiro, em grande parte utilizável até em vídeo comercial. **archive.org**: arquivo, filmes antigos, jornais, fotos. Pede ao agente para procurar e baixar para `fotos/`. Sem gerador de imagem pago; se usares IA para rascunhos, marca como gerado.
7. **Montar com os 5 detalhes de documentário e guardar o estilo.** Ver abaixo. No fim, pede para transformar o processo numa skill/plugin e guardar no GitHub (privado se quiseres). Assim qualquer estilo novo fica reutilizável. O mesmo método serve para vídeos longos e para outros modelos gratuitos.

## Os 5 detalhes que dão cara de documentário

1. **Colagem de papel:** o mundo parece feito de papel amassado/rasgado, com textura (`motor/colagem/kit/papel_antigo.jpg`, `skills/motion-arquivo/motor/kit/papel_amassado.png`).
2. **Fotos preto e branco com borda branca:** como se alguém as tivesse recortado com tesoura. Aplica `grayscale` + contraste, borda branca irregular e sombra. Fotos reais primeiro (NASA, archive.org, Wikimedia, Prelinger).
3. **Palavra-chave sublinhada na hora exata em que é dita:** a palavra importante é grifada (sublinhado/traço de caneta) sincronizada com o áudio; 1 acento de cor só.
4. **Papéis a ~14 qps sobre base de 24 a 30 qps:** o vídeo corre a 24/30 fps, mas o movimento dos recortes é animado em passos (≈14 fps, ou 10 a 12 qps em alguns estilos do plugin) para parecer stop motion. Isso dá o "toque de papel animado" e é assinatura do estilo.
5. **Efeitos sonoros:** bibliotecas de SFX (quem procura no GitHub encontra), um som por movimento/evento, **15 a 19 dB abaixo da voz**, mais trilha discreta. Voz a -16 LUFS. Nunca som por cima da fala.

**Curva de movimento suave:** `cubic-bezier(.82, 0, .3, 1)` (https://cubic-bezier.com/#.82,0,.3,1). Usa nas entradas e câmaras quando o motor não tiver easing próprio; evita linear e `ease-in-out` de fábrica. No editor: `motion-de-elite` já traz as curvas `expo-out` e esta variante lenta para revelações.

## Documentário de mapa (o estilo do vídeo)

Três tipos de mapa que prendem:
- **Mapa de caminho:** algo sai de um lugar e precisa de chegar a outro (navio, migração, rota, exército, cabo submarino). O mapa mexe e a voz explica.
- **Mapa de quantidade/comparação:** "quantas pessoas existem no Brasil?", "o que acontece se um país invadir o outro?".
- **Mapa de consequência/hipótese:** história real + "e se…", mapa a mudar em tempo real.

**Stack gratuito do mapa:** MapLibre GL JS (open source) + **OpenFreeMap** (tiles gratuitos, sem chave, `https://tiles.openfreemap.org/styles/liberty`), dados OpenStreetMap; relevo Mapzen/Tilezen (AWS); NASA GIBS Blue Marble; Sentinel-2 cloudless (EOX, CC BY 4.0); água EC JRC/Google; Natural Earth. O template pronto está em `free-stack/mapa-documentario.html`: abre no browser, define os pontos no `BU_MAPA`, grava o ecrã ou captura frames com Playwright/HyperFrames.

**Composição do documentário de mapa:**
- voz primeiro, com timestamps por palavra (faster-whisper/whisper) para disparar câmara e sublinhados;
- imagens reais em P&B com borda branca, textura de papel e grão;
- mapa com viagem de câmara por waypoints (duração 1,5 a 4 s por segmento, ease da curva acima);
- palavra-chave em serifa/caixa alta com sublinhado no instante em que é dita;
- SFX de papel, whoosh, hit, carimbo, máquina de escrever, projetor;
- música -22 a -18 dB; voz sempre à frente; créditos e licenças no fim/descrição.

## Ferramentas gratuitas (instalar com `instalar-do-github`)

| Ferramenta | Para | Obter |
|---|---|---|
| OpenCode v2 | agente grátis no PC | https://opencode.ai/download |
| DeepSeek V4.1 Flash free | modelo grátis no OpenCode (modo Build) | dentro do OpenCode |
| Edit Labs AI | skills, motor de colagem, agentes e 10 regras | `edit-labs-ai/` (já no cofre) |
| yt-dlp | baixar vídeos, transcrições e referências | release do GitHub; `free-stack/referencia.py` |
| edge-tts | voz grátis open source | `pipx install edge-tts`; `free-stack/voz.py` |
| VoiceBox | vozes abertas locais (pesado) | https://voicebox.sh |
| NASA Earth Observatory | imagens de satélite reais | https://science.nasa.gov/earth/earth-observatory |
| archive.org | filmes, fotos e áudio de arquivo | https://archive.org |
| MapLibre GL JS + OpenFreeMap | mapas animados grátis, sem chave | `free-stack/mapa-documentario.html` |
| ffmpeg | cortes, som, frames, QC | já instalado no cofre / release Gyan |
| whisper / faster-whisper | timestamps por palavra | `pipx install faster-whisper` |
| rembg (recorte) | recortar fotos sem assinatura | `pipx install rembg` |
| CiteSt Arts / Supabase | guardar estilos e assets | grátis |

## Como usar com as regras do nosso editor

1. Lê `estudio-video/SKILL.md` e este módulo. Para um estilo do plugin, lê `edit-labs-ai/skills/<estilo>/SKILL.md` e `edit-labs-ai/REGRAS.md`.
2. **Voz antes do plano de cenas.** Gera a narração (ou recebe a gravação), transcreve com timestamps por palavra.
3. **Um quadro aprovado antes do vídeo inteiro** (regra do plugin) e **legenda por último**.
4. **Imagens reais primeiro**; IA só para o que faltar e com selo de conteúdo gerado quando aplicável.
5. **Portão do vídeo continua a valer:** `nota.py` PASSOU e `protocolo.py --comparar` igual ou acima da referência.
6. **Materiais de terceiros:** guarda `fontes.json`/`CREDITOS.md` com URL, autor e licença; não apagues nada.
7. **Custo zero por omissão:** Higgsfield, Magnific e créditos pagos só com ok do dono. Sem gerador, usa foto real licenciada, recorte local (`rembg`) e cenas em código.

## Estilos do plugin edit-labs-ai (vendorizado)

| Estilo | Para | Onde ler |
|---|---|---|
| edit-labs-ai | porta de entrada e cortes de podcast/live | `edit-labs-ai/SKILL.md` · `cortes.md` |
| corte-viral | cortes, vertical, motion, B-roll, legenda | `edit-labs-ai/skills/corte-viral/` |
| motion-vox | motion editorial sobre talking head + legenda | `edit-labs-ai/skills/motion-vox/` (sem PNGs pesados) |
| explicador-vox | explicador curto de 30 a 60 s, colagem de papel | `edit-labs-ai/skills/explicador-vox/` |
| motion-arquivo | documentário de arquivo em papel (família A) | `edit-labs-ai/skills/motion-arquivo/` |
| colagem-camadas | objeto/corpo por dentro em camadas | `edit-labs-ai/skills/colagem-camadas/` |
| colagem-historia | curiosidade histórica em papel antigo + caneta | `edit-labs-ai/skills/colagem-historia/` |
| decupagem-inteligente | do bruto ao master com fases e portões | `edit-labs-ai/skills/decupagem-inteligente/` |
| time-motion | 4 agentes de motion em paralelo | `edit-labs-ai/skills/time-motion/` |

**Motor de colagem:** `edit-labs-ai/motor/colagem/` (camadas com chaves, câmara sobre o mundo, boil, traço de caneta, 14 qps configurável, som sintetizado). Em `edit-labs-ai/COFRE-BLACK-UNLEASHED.md` estão os caminhos adaptados ao nosso cofre (onde não há `CLAUDE_PLUGIN_ROOT`).

## Pronto quando

A voz existe com timestamps por palavra, as imagens têm origem e licença, o mapa ou a cena de colagem segue os 5 detalhes, o movimento usa a curva suave, a legenda é o último passo, o portão do vídeo passou e o estilo ficou guardado para reutilizar.
