# Gerado do zero (cena que não existe na gravação)

> Módulo da skill `estudio-video` v2. Abra só quando o roteador (`SKILL.md`) mandar.

## Hoje: /gerar-video (pago, com portão)

Gancho de cinema, tomada de produto, b-roll, fundo ou efeito real (fogo, fumaça): chame a skill `gerar-video`. Ela mostra o custo e **espera o ok antes de gerar** (gasto é portão do dono); o clipe volta no `trabalho/` da pasta da peça e você encaixa na linha certa da fala (no falado, como `fundo` com `imagem`, `objeto` ou cena `tela`; ver `reference/pecas-extras.md`).

B-roll e objetos já gerados e liberados: o `broll/` e o `catalogo/objetos.json` do Banco-Estudio (procure antes de gerar).

## Antes de gastar: orçamento e folha

Monte o orçamento com teto e os quatro caminhos (premium, padrão, econômico, grátis) de `reference/custo.md` e mostre a folha de contato (`reference/folha-de-contato.md`) **antes** de gerar. O caminho grátis quase sempre existe: `formatos/filme-animado.md` (lemo-opuscar, local) ou `formatos/animado.md`.

## O que entrou do slot reservado

- **lemo-opuscar** (MIT): virou o modo **filme animado**, `formatos/filme-animado.md`, instalado pelo `scripts/instalar_lemo.sh` (GitHub oficial, commit fixo).
- **Montage Unleashed** (AGPL): **só as ideias**, reescritas por nós: folha de contato com aprovação (`reference/folha-de-contato.md`), teto de custo e tipo de produção no briefing (`reference/custo.md`). Nenhum código dele está aqui, e ele não vai em cofre vendido. Ideia já anotada da v1: **partir de um vídeo de referência** (link de Reels/TikTok/YouTube → medir ritmo, cortes por minuto, duração dos planos, tempo até o primeiro texto, legenda, paleta, trilha e densidade de som → `referencia.json` → plano ou telas; o portão informa a distância até a referência). Ideia vista no Montage Unleashed: implementação a escrever do zero. Para copiar o estilo de um reel hoje, use o formato **clonar estrutura** (`formatos/clonar.md`).
