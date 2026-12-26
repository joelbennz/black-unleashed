#!/usr/bin/env bash
# navegador_render.sh · qual navegador o render do estudio-video usa. É a lógica única: o preparar_ambiente.sh lê este
# arquivo (". navegador_render.sh") e o instalador (2-cofre.sh e conferir.sh) roda "bash navegador_render.sh conferir".
#
# Ordem (a mesma do motor/render.mjs, do motor/auditar.mjs e do motion-studio/kit/render.mjs):
#   1. CHROME_PATH do ambiente (vale só no Terminal em que foi definido);
#   2. o navegador guardado em ~/.estudio-video/navegador.txt (uma linha com o caminho). Só é gravado com o ok da pessoa:
#      ESTUDIO_VIDEO_GUARDAR_NAVEGADOR=1 no preparar_ambiente.sh. Para desligar: renomeie o arquivo;
#   3. o navegador próprio do editor (chromium-headless-shell do Playwright).
#
# Como comando (só lê; não instala, não grava e não mexe no navegador da pessoa):
#   bash navegador_render.sh conferir   imprime uma linha e sai 0 se o render abre:
#                                         "ambiente <caminho>" | "guardado <caminho>" | "proprio"
#                                       e sai 1 se não abre:
#                                         "achado <caminho>" (o Chrome/Edge do computador abre, mas o editor não está usando)
#                                         "nenhum"
#   bash navegador_render.sh achar      imprime o primeiro Chrome/Edge do computador que abre (sai 1 se não há)
# Precisa do playwright-core em ~/.estudio-video (ou ESTUDIO_VIDEO_HOME). Bash 3.2 (macOS) e Git Bash (Windows).

NAV_AMB="${AMB:-${ESTUDIO_VIDEO_HOME:-$HOME/.estudio-video}}"
NAV_GUARDADO="$NAV_AMB/navegador.txt"

# _nav_abre <executável ou vazio>: o navegador abre de verdade (headless) pelo playwright-core? Vazio = o navegador próprio.
_nav_abre() {
  if [ -n "${1:-}" ]; then
    ( cd "$NAV_AMB" 2>/dev/null && export CHROME_PATH="$1" && node -e "require('playwright-core').chromium.launch({headless:true,executablePath:process.env.CHROME_PATH}).then(b=>b.close()).then(()=>process.exit(0),()=>process.exit(1))" ) >/dev/null 2>&1
  else
    ( cd "$NAV_AMB" 2>/dev/null && node -e "require('playwright-core').chromium.launch({headless:true}).then(b=>b.close()).then(()=>process.exit(0),()=>process.exit(1))" ) >/dev/null 2>&1
  fi
}
navegador_ok() { _nav_abre ""; }                                                        # o navegador próprio abre
chrome_path_ok() { [ -n "${CHROME_PATH:-}" ] && [ -f "$CHROME_PATH" ] && _nav_abre "$CHROME_PATH"; }   # o CHROME_PATH do ambiente abre
navegador_guardado() { local c=""; [ -f "$NAV_GUARDADO" ] && { IFS= read -r c < "$NAV_GUARDADO" || true; }; printf '%s' "$c"; }
guardado_ok() { local g; g="$(navegador_guardado)"; [ -n "$g" ] && [ -f "$g" ] && _nav_abre "$g"; }

# Onde o Chrome e o Edge ficam em cada sistema (um por linha). ESTUDIO_VIDEO_APPS troca a pasta /Applications (teste).
candidatos_chrome() {
  local apps="${ESTUDIO_VIDEO_APPS:-/Applications}" loc n c
  case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*)
      loc="${LOCALAPPDATA:-$HOME/AppData/Local}"; command -v cygpath >/dev/null 2>&1 && loc="$(cygpath -u "$loc")"
      printf '%s\n' "/c/Program Files/Google/Chrome/Application/chrome.exe" "/c/Program Files (x86)/Google/Chrome/Application/chrome.exe" "$loc/Google/Chrome/Application/chrome.exe" \
        "/c/Program Files/Microsoft/Edge/Application/msedge.exe" "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" "$loc/Microsoft/Edge/Application/msedge.exe" ;;
    Darwin)
      printf '%s\n' "$apps/Google Chrome.app/Contents/MacOS/Google Chrome" "$apps/Microsoft Edge.app/Contents/MacOS/Microsoft Edge" ;;
    *)
      for n in google-chrome google-chrome-stable chromium chromium-browser; do c="$(command -v "$n" 2>/dev/null || true)"; [ -z "$c" ] || printf '%s\n' "$c"; done ;;
  esac
}
achar_chrome() {
  local c
  while IFS= read -r c; do
    [ -n "$c" ] && [ -f "$c" ] && _nav_abre "$c" && { printf '%s\n' "$c"; return 0; }
  done < <(candidatos_chrome)
  return 1
}

# guardar_navegador <caminho>: grava ~/.estudio-video/navegador.txt (o de antes vira navegador.txt.antes-<data>). Só com o ok da pessoa.
guardar_navegador() {
  mkdir -p "$NAV_AMB" || return 1
  [ -f "$NAV_GUARDADO" ] && cp "$NAV_GUARDADO" "$NAV_GUARDADO.antes-$(date +%Y%m%d-%H%M%S)"
  printf '%s\n' "$1" > "$NAV_GUARDADO"
}

conferir_navegador() {
  local g a
  if chrome_path_ok; then echo "ambiente $CHROME_PATH"; return 0; fi
  if guardado_ok; then g="$(navegador_guardado)"; echo "guardado $g"; return 0; fi
  if navegador_ok; then echo "proprio"; return 0; fi
  if a="$(achar_chrome)"; then echo "achado $a"; else echo "nenhum"; fi
  return 1
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then
  case "${1:-}" in
    conferir) conferir_navegador; exit $? ;;
    achar) achar_chrome; exit $? ;;
    *) echo "uso: bash navegador_render.sh conferir|achar" >&2; exit 2 ;;
  esac
fi
