# Módulo Studio: efeitos, estilos e variações

> Módulo da skill `estudio-video` v2. Abra só quando o roteador (`SKILL.md`) mandar. `S`, `PY` e `P` como no roteador.

O motor é o nosso (`formatos/falado.md`). O Studio entra como camada extra, nesta ordem:

1. **Nosso corte, transcrição, legenda e som** (fluxo normal desta skill). Onde o Studio faz a mesma coisa, vale o nosso.
2. **Efeitos do Studio só onde a fala pede**, no máximo 1 ou 2 por reel curto. Lista e regras em `studio/effects/INDEX.md`; cada efeito tem a pasta dele em `studio/effects/<nome>/`. Recorte da pessoa: `studio/scripts/cutout.py`. Criar e rodar efeito: `studio/scripts/fx_new.py`, `fx_run.py`, `fx_add.py`.
3. **Nossa checagem final** (portão desta skill) e a zona segura do Studio (`studio/references/checks.md`).
   Reel montado pelo Studio não tem o nosso plano, então o portão dele é `$PY $S/scripts/nota_studio.py <projeto-studio> <render.mp4> --corte $P` (ou `--sem-corte`): juiz do corte, buraco na fala, volume, duração, preto, rosto e área segura (frames_check do Studio). Quadros dentro dos efeitos só passam olhando a folha `work/check/<render>.jpg`; conferiu, rode de novo com `--olhei`. Só PASSOU exporta. **Export:** o `exportar.py` lê `nota.json` e o `nota_studio.py` grava `nota-studio.json`, então ele não exporta reel do Studio; com PASSOU, copie o render para o `trabalho/` da peça como `<nome>-v001.mp4` (a próxima versão livre, nunca por cima), com o `nota-studio.json` ao lado como `<nome>-v001.json`; a versão aprovada vai para o `final/` da peça com o formato no nome (`<assunto>-9x16.mp4`). Se o reel nasceu no Studio mas vai receber direção nossa, leve-o para o nosso formato (`studio_para_corte.py`, `formatos/falado.md` 5d) e o portão e o export passam a ser os normais.

Dois cuidados do Studio:
- **Fala em português:** `ingest.py` e `transcribe_cut.py` do Studio transcrevem pelo nosso motor (Groq, com a dica de nomes do `dica.txt` do projeto) via `studio/scripts/fala.py`. O idioma vem de `STUDIO_LANG` (padrão `pt`; `en` volta ao Whisper inglês do Studio). Sem chave, cai no Whisper local multilíngue.
- **Cabeça escondida** (gola alta, capuz, cabelo nos ombros): os efeitos que medem a cabeça usam a do `layout.json` do projeto quando a medida passa do razoável. Se a caixa ainda estiver errada, escreva `fx/<slot>/head.json` com `{"width": 548, "top": 372, "chin": 1084, "cx": 496}` (números da folha `check.jpg`); ele vence o layout.

Quando usar cada parte:
- "põe efeito", "efeito de capa de revista", "parede atrás", "sair da moldura" → `studio/effects/INDEX.md`.
- "copia o estilo desse reel", "salva esse estilo", "edita no estilo X" → `studio/references/replicate.md`, `motion.md`, `my-styles.md`.
- "troca a legenda" para um dos 20 estilos do Studio → `studio/captions/styles.json` + `studio/references/captions.md`.
- "faz variações", "trial reels" → `studio/references/variations.md`.
- "faz um carrossel", "carrossel desse vídeo" → `carrossel/SKILL.md` (o Studio de vídeo fica em `studio/`).
- "posta", "agenda" → `studio/references/posting.md`.

Dados do Studio (setup, estilos salvos, picks) ficam fora da skill, na pasta de dados dele (`~/Library/Application Support/video-studio`). O setup roda uma vez: `bash studio/scripts/start.sh`.
Sem previews nem vídeos de demonstração nesta cópia (o seletor visual abre sem miniaturas).
