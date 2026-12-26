#!/usr/bin/env bash
# Instala o lemo-opuscar (MIT, LemoLab) para o modo "filme animado" (formatos/filme-animado.md).
# Baixa do GitHub oficial num commit fixo (o testado) e instala só as dependências.
# Não vai no zip: o repositório com modelos passa de 1 GB. Pode rodar de novo.
#   bash .claude/skills/estudio-video/scripts/instalar_lemo.sh          → núcleo (Node, navegador sem tela, Python)
#   bash .claude/skills/estudio-video/scripts/instalar_lemo.sh voz      → + Kokoro e Whisper (voz de rascunho)
# Precisa de: git, node 20+, ffmpeg, uv (ou Python 3.11+). Não usa senha nem chave.
set -euo pipefail
REPO="https://github.com/lemomo-ai/lemo-opuscar.git"
COMMIT="413a6bd6d78ebd3bdd5abaec9538a26867f890df"   # 24/10/2027, testado
LIB="${ESTUDIO_VIDEO_HOME:-$HOME/.estudio-video}/terceiros/lemo-opuscar"

command -v git >/dev/null || { echo "✗ falta o git"; exit 1; }
if [ ! -d "$LIB/.git" ]; then
  mkdir -p "$(dirname "$LIB")"
  git clone --quiet --filter=blob:none "$REPO" "$LIB"
fi
git -C "$LIB" fetch --quiet origin "$COMMIT" 2>/dev/null || git -C "$LIB" fetch --quiet origin
git -C "$LIB" checkout --quiet "$COMMIT"
# Sem "lemo.managed": assim o setup.sh dele não troca o commit fixo pela main.
git -C "$LIB" config --unset lemo.managed 2>/dev/null || true

cd "$LIB"
# Diz ao setup.sh onde a biblioteca está. Sem isto, no Windows (Git Bash) ele lê o caminho pelo git como
# "C:/Users/...", trata como relativo e tenta clonar de novo ("could not create leading directories").
export LEMO_OPUSCAR_HOME="$LIB"
SETUP="plugin/skills/lemo-opuscar/scripts/setup.sh"
case "$(uname -s 2>/dev/null)" in
  MINGW*|MSYS*|CYGWIN*)
    # No Windows o ambiente do Python fica em .venv/Scripts/python.exe, e o setup.sh procura .venv/bin/python
    # ("No virtual environment found"). Roda uma cópia com esse caminho trocado; o arquivo dele fica como veio.
    SETUP_WIN="$(mktemp)"; trap 'rm -f "$SETUP_WIN"' EXIT
    sed 's#\.venv/bin/python#.venv/Scripts/python.exe#g' "$SETUP" > "$SETUP_WIN"
    SETUP="$SETUP_WIN" ;;
esac
if [ "${1:-}" = "voz" ]; then sh "$SETUP" deps voice
else sh "$SETUP" deps; fi
echo "LIB=$LIB"
