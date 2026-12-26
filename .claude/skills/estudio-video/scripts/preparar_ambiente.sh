#!/usr/bin/env bash
# Prepara o ambiente do estudio-video em ~/.estudio-video (uma vez por computador). Pode rodar de novo.
# Precisa de: ffmpeg, node (22.19+, o mínimo do HyperFrames) e uv. Não usa senha e não mexe no navegador do usuário.
# Windows: rode no Git Bash (o "bash" que vem com o Git for Windows). Se já tem Chrome/Edge instalado, defina
# CHROME_PATH com o caminho do chrome.exe e o script não baixa navegador nenhum (SQU-482).
set -euo pipefail
AMB="${ESTUDIO_VIDEO_HOME:-$HOME/.estudio-video}"
SKILL="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$AMB"
case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) WIN=1 ;; *) WIN=0 ;; esac
# No Windows o Python do venv fica em Scripts\python.exe; no Mac/Linux, em bin/python
if [ "$WIN" = 1 ]; then PY="$AMB/venv/Scripts/python.exe"; else PY="$AMB/venv/bin/python"; fi
falta=()
command -v ffmpeg >/dev/null || falta+=("ffmpeg")
command -v node >/dev/null || falta+=("node")
command -v uv >/dev/null || falta+=("uv")
# #2127, #2161: com antivírus que inspeciona HTTPS ou proxy de empresa, o uv recusava o pypi.org (UnknownIssuer)
# porque usa a lista de certificados própria. Com os do sistema, vale o certificado que o antivírus ou a empresa instalou.
# UV_SYSTEM_CERTS é o nome do uv 0.12+; UV_NATIVE_TLS, o das versões anteriores (a 0.11.16 fixada no Mac). Uma versão ignora o nome que não conhece.
export UV_SYSTEM_CERTS=1 UV_NATIVE_TLS=1
if [ ${#falta[@]} -gt 0 ]; then echo "falta: ${falta[*]}"; exit 1; fi

# OPR-166: no Windows o "uv venv --python 3.12" aceita qualquer 3.12, inclusive um de 32 bits já instalado; o scipy não tem pacote
# para 32 bits e a instalação dos pacotes do editor trava. Por isso, no Windows: (1) o venv existente de 32 bits é guardado e recriado;
# (2) o venv novo pede a arquitetura de 64 bits (o uv ignora o Python de 32 bits e baixa o 3.12 de 64 bits dele, sem tocar no do aluno).
# Mac e Linux não mudam: nada disso roda fora do Windows.
bits_python() { "$1" -c 'import struct;print(struct.calcsize("P")*8)' 2>/dev/null | tr -d '\r\n ' || true; }
ARQ_PY="x86_64"
if [ "$WIN" = 1 ]; then
  case "$(printf '%s' "${PROCESSOR_ARCHITEW6432:-${PROCESSOR_ARCHITECTURE:-}}" | tr 'A-Z' 'a-z')" in arm64) ARQ_PY="aarch64" ;; esac
  if [ -x "$PY" ] && [ "$(bits_python "$PY")" = "32" ]; then
    VELHO="$AMB/venv.32bits-$(date +%Y%m%d-%H%M%S)"
    echo "O ambiente Python do editor foi criado com um Python de 32 bits, que não serve para o editor. Guardei ele em $VELHO e vou criar outro, de 64 bits."
    mv "$AMB/venv" "$VELHO"
  fi
fi
if [ ! -x "$PY" ]; then
  if [ "$WIN" = 1 ]; then
    uv venv --python "cpython-3.12-windows-$ARQ_PY" "$AMB/venv" -q || { echo "não consegui obter um Python 3.12 de 64 bits. Instale o Python 3.12 de 64 bits (python.org/downloads, instalador \"Windows installer (64-bit)\") e rode este script de novo. Seu Python de 32 bits não precisa ser removido."; exit 1; }
    if [ "$(bits_python "$PY")" = "32" ]; then echo "o ambiente Python do editor saiu de 32 bits de novo. Instale o Python 3.12 de 64 bits (python.org/downloads) e rode este script de novo."; exit 1; fi
  else
    uv venv --python 3.12 "$AMB/venv" -q
  fi
fi
uv pip install --python "$PY" -q numpy scipy pillow requests "opencv-python-headless<5"
# recorte do fundo (ai-edge-litert) e da pessoa (onnxruntime): sem versão para algumas máquinas (Mac Intel); sem eles o editor
# funciona (corte, legenda, zoom, sons, textos), só não põe texto atrás da pessoa
uv pip install --python "$PY" -q ai-edge-litert 2>/dev/null \
  || echo "aviso: o recorte do fundo não tem versão para esta máquina; o resto do editor funciona"
uv pip install --python "$PY" -q onnxruntime 2>/dev/null \
  || echo "aviso: o recorte da pessoa (texto atrás) não tem versão para esta máquina; o resto do editor funciona"
# Whisper local (modo básico/intermediário sem chave do Groq): faster-whisper, CPU, roda em Windows, Mac Intel e Apple
"$PY" -c "import faster_whisper" 2>/dev/null || uv pip install --python "$PY" -q faster-whisper
echo "ok python"

cd "$AMB"
# npm init -y recusa o nome da pasta (".estudio-video" começa com ponto): o package.json vai escrito à mão
[ -f package.json ] || printf '{\n  "name": "estudio-video-ambiente",\n  "private": true\n}\n' > package.json
[ -d node_modules/playwright-core ] || npm i -s playwright-core@1.58 >/dev/null
# Chromium próprio, sem o Chrome do usuário. Confere se abre de verdade (não só se o comando terminou),
# tenta de novo se a descompactação travar ou o processo for encerrado (SQU-395) e limpa o pedaço baixado pela metade.
# navegador_ok, chrome_path_ok, achar_chrome e o navegador guardado: lógica única em navegador_render.sh (o instalador usa a mesma).
# Navegador que o usuário já tem (CHROME_PATH): se abre, é o que o render usa (motor/render.mjs lê a mesma variável) e não baixa nada.
. "$SKILL/scripts/navegador_render.sh"
# Sem CHROME_PATH neste Terminal, vale o navegador guardado (~/.estudio-video/navegador.txt), se ainda abre.
NAV_DO_GUARDADO=0
if [ -z "${CHROME_PATH:-}" ] && guardado_ok; then CHROME_PATH="$(navegador_guardado)"; export CHROME_PATH; NAV_DO_GUARDADO=1; fi
# Raiz do cache do Playwright (onde o navegador baixado fica); o vigia de download também mede o tamanho dela.
if [ "$WIN" = 1 ]; then
  LOCAL="${LOCALAPPDATA:-$HOME/AppData/Local}"; command -v cygpath >/dev/null 2>&1 && LOCAL="$(cygpath -u "$LOCAL")"
  RAIZ="${PLAYWRIGHT_BROWSERS_PATH:-$LOCAL/ms-playwright}"
elif [ "$(uname -s)" = "Darwin" ]; then RAIZ="${PLAYWRIGHT_BROWSERS_PATH:-$HOME/Library/Caches/ms-playwright}"
else RAIZ="${PLAYWRIGHT_BROWSERS_PATH:-$HOME/.cache/ms-playwright}"; fi
LOG_NAV="$AMB/instalar-navegador.log"
MOTIVO=""; TRAVOU_100=0
# Baixa o navegador chamando o CLI do playwright-core direto (sem npx: menos uma camada sensível à versão do Node/npm), saída no log.
# Vigia (o macOS não tem "timeout"): teto total ESTUDIO_VIDEO_TEMPO_NAVEGADOR (600 s) e, sem progresso por
# ESTUDIO_VIDEO_TEMPO_PARADO (180 s), mata. Progresso = o log crescer ou o cache ($RAIZ) crescer. Deixa o motivo em $MOTIVO. (SQU-511)
instalar_navegador() {
  local teto="${ESTUDIO_VIDEO_TEMPO_NAVEGADOR:-600}" parado="${ESTUDIO_VIDEO_TEMPO_PARADO:-180}" t=0 sem=0 ult="" atual rc=0 pid
  MOTIVO=""; : > "$LOG_NAV"
  node "$AMB/node_modules/playwright-core/cli.js" install chromium-headless-shell >"$LOG_NAV" 2>&1 &
  pid=$!
  while kill -0 "$pid" 2>/dev/null; do
    sleep 2; t=$((t+2))
    atual="$(wc -c < "$LOG_NAV" 2>/dev/null | tr -d ' ' || true)/$(du -sk "$RAIZ" 2>/dev/null | cut -f1 || true)"
    if [ "$atual" != "$ult" ]; then ult="$atual"; sem=0; else sem=$((sem+2)); fi
    if [ "$t" -ge "$teto" ]; then MOTIVO="passou do teto de ${teto}s"; elif [ "$sem" -ge "$parado" ]; then MOTIVO="travou sem progresso por ${parado}s"; fi
    if [ -n "$MOTIVO" ]; then pkill -TERM -P "$pid" 2>/dev/null || true; kill -TERM "$pid" 2>/dev/null || true; break; fi
    [ $((t % 30)) -eq 0 ] && echo "  ainda baixando… (${t}s)"
  done
  wait "$pid" 2>/dev/null || rc=$?   # set -e: o 143 do processo morto não pode derrubar o script antes das outras tentativas
  [ -n "$MOTIVO" ] || { [ "$rc" -eq 0 ] && MOTIVO="o comando terminou, mas o navegador não abriu" || MOTIVO="terminou com erro (código $rc)"; }
  # Chegou a 100% e foi morto pelo vigia = travou na descompactação
  case "$MOTIVO" in travou*|passou*) tr '\r' '\n' < "$LOG_NAV" 2>/dev/null | grep -q '100% of' && { TRAVOU_100=1; MOTIVO="$MOTIVO depois de chegar a 100% (travou ao descompactar)"; } ;; esac
  return 0
}
# Caminho sem Node para baixar e descompactar: pergunta ao próprio playwright-core a URL, a pasta e o executável,
# baixa com curl (que tem vigia próprio: --speed-time e --max-time) e descompacta com extrair_zip (ditto, unzip, Python do venv ou tar.exe). Não usa senha.
# OPR-455: o Git Bash do Windows NÃO traz unzip. Extratores, em ordem: ditto (Mac), unzip, o Python do venv deste script
# ("$PY -m zipfile -e", já criado antes desta etapa; é o caminho do Windows), tar.exe do System32 (bsdtar do Windows 10/11).
_py_extrator() { [ -x "$PY" ] && echo "$PY" && return 0; command -v python3 2>/dev/null; }
_tar_windows() { local t="${SYSTEMROOT:-${SystemRoot:-C:\\Windows}}"; command -v cygpath >/dev/null 2>&1 && t="$(cygpath -u "$t")"; [ -x "$t/System32/tar.exe" ] && echo "$t/System32/tar.exe"; }
extrator_zip() { # imprime o nome do extrator que vale neste sistema (vazio = nenhum)
  if [ "$WIN" = 1 ]; then
    if [ -n "$(_py_extrator || true)" ]; then echo python; elif [ -n "$(_tar_windows || true)" ]; then echo tar; elif command -v unzip >/dev/null 2>&1; then echo unzip; fi
    return 0
  fi
  if [ "$(uname -s)" = "Darwin" ] && command -v ditto >/dev/null 2>&1; then echo ditto
  elif command -v unzip >/dev/null 2>&1; then echo unzip
  elif [ -n "$(_py_extrator || true)" ]; then echo python
  fi
  return 0
}
# extrair_zip <zip> <pasta>: descompacta com o extrator de extrator_zip; se ele falhar no Windows, tenta o tar.exe como segunda opção.
extrair_zip() {
  local z="$1" d="$2" e py
  e="$(extrator_zip)"
  if [ "$WIN" = 1 ] && command -v cygpath >/dev/null 2>&1; then z="$(cygpath -m "$z")"; d="$(cygpath -m "$d")"; fi
  case "$e" in
    ditto) ditto -x -k "$z" "$d" ;;
    unzip) unzip -q -o "$z" -d "$d" ;;
    python) py="$(_py_extrator)"; "$py" -I -m zipfile -e "$z" "$d" || { [ "$WIN" = 1 ] && [ -n "$(_tar_windows || true)" ] && "$(_tar_windows)" -xf "$z" -C "$d"; } ;;
    tar) "$(_tar_windows)" -xf "$z" -C "$d" ;;
    *) return 127 ;;
  esac
}
pode_direto() { command -v curl >/dev/null 2>&1 && [ -n "$(extrator_zip)" ]; }
instalar_direto() {
  local teto="${ESTUDIO_VIDEO_TEMPO_NAVEGADOR:-600}" parado="${ESTUDIO_VIDEO_TEMPO_PARADO:-180}" info dir exe url tmp criou=0
  MOTIVO=""; : > "$LOG_NAV"
  info="$(node -e "const r=require(process.argv[1]).registry.findExecutable('chromium-headless-shell');console.log([r.directory,r.executablePath(),...r.downloadURLs].join('\n'))" \
    "$AMB/node_modules/playwright-core/lib/server/registry/index.js" 2>>"$LOG_NAV")" || { MOTIVO="não consegui ler a URL do navegador no playwright-core"; return 0; }
  dir="$(printf '%s\n' "$info" | sed -n 1p)"; exe="$(printf '%s\n' "$info" | sed -n 2p)"
  if [ "$WIN" = 1 ] && command -v cygpath >/dev/null 2>&1; then dir="$(cygpath -u "$dir")"; exe="$(cygpath -u "$exe")"; fi
  [ -n "$dir" ] && [ -n "$exe" ] || { MOTIVO="o playwright-core não informou a pasta do navegador"; return 0; }
  tmp="$(mktemp -d "${TMPDIR:-/tmp}/estudio-video-nav.XXXXXX")"
  MOTIVO="não consegui baixar o zip (curl)"
  while IFS= read -r url; do
    [ -n "$url" ] || continue
    echo "baixando $url" >> "$LOG_NAV"
    if curl -fL --connect-timeout 30 --speed-limit 1024 --speed-time "$parado" --max-time "$teto" -sS -o "$tmp/nav.zip" "$url" >>"$LOG_NAV" 2>&1; then MOTIVO=""; break; fi
  done < <(printf '%s\n' "$info" | sed -n '3,$p')
  if [ -z "$MOTIVO" ]; then
    rm -rf "$dir"; mkdir -p "$dir"; criou=1
    extrair_zip "$tmp/nav.zip" "$dir" >>"$LOG_NAV" 2>&1 || MOTIVO="não consegui descompactar ($(extrator_zip))"
  fi
  if [ -z "$MOTIVO" ]; then
    [ "$WIN" = 1 ] || chmod +x "$exe" 2>/dev/null || true   # o Python e o tar do Windows não guardam/precisam do bit de execução
    : > "$dir/INSTALLATION_COMPLETE"   # o mesmo marcador que o playwright-core grava ao fim da instalação
    echo "instalado em $dir (sem Node)" >> "$LOG_NAV"
    MOTIVO="baixou e descompactou, mas o navegador não abriu"
  elif [ "$criou" = 1 ]; then rm -rf "$dir"; fi   # só apaga o que esta função criou
  rm -rf "$tmp"
  return 0
}
# Node 26+ trava na descompactação do playwright-core: vai direto pelo caminho sem Node. ESTUDIO_VIDEO_METODO_NAVEGADOR=cli|direto força.
metodo_navegador() {
  local m="${ESTUDIO_VIDEO_METODO_NAVEGADOR:-}" nm
  case "$m" in cli) echo cli; return ;; direto) pode_direto && echo direto || echo cli; return ;; esac
  pode_direto || { echo cli; return; }
  [ "$1" -gt 1 ] && { echo direto; return; }   # da 2ª tentativa em diante, sempre o caminho sem Node
  nm="$(node -v 2>/dev/null || true)"; nm="${nm#v}"; nm="${nm%%.*}"
  case "$nm" in ''|*[!0-9]*) echo cli ;; *) [ "$nm" -ge 26 ] && echo direto || echo cli ;; esac
}
# Se o aluno já tem Chrome/Edge que abre com o Playwright, imprime a linha pronta de CHROME_PATH (já na 1ª falha e de novo na falha final).
sugerir_chrome() {
  local c
  c="$(achar_chrome || true)"
  [ -z "$c" ] || echo "Achei o seu navegador (Chrome ou Edge) em $c e ele abre. Rode: export CHROME_PATH=\"$c\" e depois este script de novo."
  return 0
}
# OPR-441 (Windows): o navegador baixa inteiro em %LOCALAPPDATA%\ms-playwright, mas o Windows pode recusar abrir de lá (erro de
# configuração lado a lado, "side-by-side"; vale também para AppData\Roaming). Fora do AppData abre. Então, no Windows, se o que foi baixado
# na raiz padrão não abre, instala de novo numa pasta fora do AppData ($HOME/.ms-playwright; PLAYWRIGHT_BROWSERS_PATH só durante esta
# instalação), confere que abre e guarda o executável em ~/.estudio-video/navegador.txt (o render, o auditar e o Motion Studio já leem).
# É um navegador nosso: guarda sem pedir o ok (o Chrome/Edge do aluno continua só com ESTUDIO_VIDEO_GUARDAR_NAVEGADOR=1).
# Desligar: ESTUDIO_VIDEO_NAVEGADOR_FORA_APPDATA=0. Outra pasta: ESTUDIO_VIDEO_PASTA_NAVEGADOR.
fora_ligado() { [ "${ESTUDIO_VIDEO_NAVEGADOR_FORA_APPDATA:-1}" != 0 ]; }
_posix() { if command -v cygpath >/dev/null 2>&1; then cygpath -u "$1"; else printf '%s' "$1"; fi; }
_nativo() { if command -v cygpath >/dev/null 2>&1; then cygpath -m "$1"; else printf '%s' "$1"; fi; }   # C:/Users/...: o Node e o bash entendem
# Já baixou por inteiro (marcador INSTALLATION_COMPLETE) o navegador na raiz atual?
baixou_completo() {
  local d
  for d in "$RAIZ"/chromium_headless_shell-*/; do [ -f "${d}INSTALLATION_COMPLETE" ] && return 0; done
  return 1
}
# Executável do chromium-headless-shell na raiz atual (a do PLAYWRIGHT_BROWSERS_PATH, se definida), lido do próprio playwright-core.
exe_do_navegador() {
  node -e "const r=require(process.argv[1]).registry.findExecutable('chromium-headless-shell');console.log([r.directory,r.executablePath()].join('\n'))" \
    "$AMB/node_modules/playwright-core/lib/server/registry/index.js" 2>/dev/null | sed -n 2p | tr -d '\r'
}
# Grava no log do navegador por que o Windows recusou abrir (a mensagem do próprio Playwright), para o suporte ler.
registrar_falha_ao_abrir() {
  { echo "--- tentativa de abrir $1 ---"; ( cd "$AMB" && CHROME_PATH="$1" node -e "require('playwright-core').chromium.launch({headless:true,executablePath:process.env.CHROME_PATH}).then(b=>b.close(),e=>{console.log(String(e.message||e).split('\n').slice(0,12).join('\n'));process.exit(1)})" ) 2>&1 | head -20; } >> "$LOG_NAV" 2>&1 || true
}
# Linux (fora dos sistemas oficiais): o navegador do render baixa inteiro, mas não abre se faltam bibliotecas do sistema,
# o que é comum em servidor sem área de trabalho. Baixar de novo não resolve: mostra o que falta e a linha do apt, sem rodar
# (pede a senha de administrador, então é com a pessoa). Instalação real num Ubuntu 24.04, 10/12/2027.
FALTAM_LIBS=""
libs_que_faltam() {
  [ "$(uname -s)" = Linux ] || return 1
  command -v ldd >/dev/null 2>&1 || return 1
  local exe; exe="$(exe_do_navegador || true)"
  [ -n "$exe" ] && [ -f "$exe" ] || return 1
  FALTAM_LIBS="$(ldd "$exe" 2>/dev/null | awk '/not found/{print $1}' | sort -u | tr '\n' ' ' || true)"
  [ -n "${FALTAM_LIBS// /}" ]
}
mensagem_libs_linux() {
  echo "erro: o navegador do render baixou, mas este Linux não tem as bibliotecas que ele usa: $FALTAM_LIBS"
  echo "É comum em servidor sem área de trabalho. Instale as bibliotecas (pede a senha de administrador) e rode este script de novo:"
  echo "  Ubuntu 24.04 (testado): sudo apt-get install -y libnss3 libgbm1 libasound2t64 libatk1.0-0t64 libatk-bridge2.0-0t64 libcups2t64 libxkbcommon0 libxcomposite1 libxdamage1 libxrandr2 libpango-1.0-0 libcairo2"
  echo "  outra versão ou distribuição (o Playwright escolhe os nomes e pede a senha): \"$(command -v node)\" \"$AMB/node_modules/playwright-core/cli.js\" install-deps chromium-headless-shell"
  sugerir_chrome
}
FORA_EXE=""; FORA_BAIXOU=0
usar_fora_do_appdata() {
  local fora="${ESTUDIO_VIDEO_PASTA_NAVEGADOR:-$HOME/.ms-playwright}" raiz_ant="$RAIZ" ant_set=0 ant_val="" t exe="" ok=1
  FORA_EXE=""; FORA_BAIXOU=0
  fora_ligado || return 1
  [ "$WIN" = 1 ] || return 1
  [ "$RAIZ" != "$fora" ] || return 1   # já é a pasta de fora: não adianta repetir
  echo "O Windows baixou o navegador, mas não deixa abrir de dentro de $raiz_ant (erro de configuração lado a lado, 'side-by-side')."
  echo "Vou instalar o navegador do editor numa pasta fora do AppData: $fora (nada de senha; o navegador que você já tem não é mexido)."
  if [ "${PLAYWRIGHT_BROWSERS_PATH+x}" = x ]; then ant_set=1; ant_val="$PLAYWRIGHT_BROWSERS_PATH"; fi
  mkdir -p "$fora" || return 1
  RAIZ="$fora"; export PLAYWRIGHT_BROWSERS_PATH="$(_nativo "$fora")"
  for t in 1 2; do
    echo "  baixando fora do AppData (tentativa $t de 2)…"
    for d in "$RAIZ"/chromium_headless_shell-*/; do [ -d "$d" ] && [ ! -f "${d}INSTALLATION_COMPLETE" ] && rm -rf "$d"; done
    if [ "$(metodo_navegador "$t")" = direto ]; then instalar_direto || true; else instalar_navegador || true; fi
    baixou_completo && FORA_BAIXOU=1
    exe="$(exe_do_navegador || true)"; exe="$(_posix "${exe:-}")"
    if [ -n "$exe" ] && [ -f "$exe" ] && _nav_abre "$exe"; then ok=0; break; fi
    [ -z "$exe" ] || [ ! -f "$exe" ] || registrar_falha_ao_abrir "$exe"
    echo "  não abriu (tentativa $t): ${MOTIVO:-sem motivo}."
  done
  # volta ao ambiente de antes (a variável só valia para esta instalação)
  RAIZ="$raiz_ant"; if [ "$ant_set" = 1 ]; then export PLAYWRIGHT_BROWSERS_PATH="$ant_val"; else unset PLAYWRIGHT_BROWSERS_PATH; fi
  [ "$ok" = 0 ] || return 1
  FORA_EXE="$(_nativo "$exe")"
  guardar_navegador "$FORA_EXE"
  CHROME_PATH="$FORA_EXE"; export CHROME_PATH
  return 0
}
mensagem_lado_a_lado() {
  echo "O Windows baixou o navegador do editor, mas recusa abrir (erro de configuração lado a lado, 'side-by-side'), dentro e fora do AppData."
  echo "O que costuma resolver: instalar o pacote 'Microsoft Visual C++ Redistributable 2015-2022 (x64)' (aka.ms/vs/17/release/vc_redist.x64.exe), reiniciar o computador e rodar este script de novo."
  echo "Saída sem esperar: se você já tem o Google Chrome ou o Edge, defina CHROME_PATH (e rode de novo com ESTUDIO_VIDEO_GUARDAR_NAVEGADOR=1 para o editor guardar):"
  echo "  Git Bash:   export CHROME_PATH=\"/c/Program Files/Google/Chrome/Application/chrome.exe\""
  echo "O motivo exato que o Windows deu fica em $LOG_NAV (mande esse arquivo ao suporte)."
}
if chrome_path_ok; then
  if [ "$NAV_DO_GUARDADO" = 1 ]; then
    echo "ok render (usando o navegador guardado em $NAV_GUARDADO: $CHROME_PATH; nada foi baixado)"
  elif [ "${ESTUDIO_VIDEO_GUARDAR_NAVEGADOR:-}" = 1 ]; then
    guardar_navegador "$CHROME_PATH"
    echo "ok render (usando o navegador de CHROME_PATH: $CHROME_PATH; nada foi baixado)"
    echo "guardei o caminho em $NAV_GUARDADO: o editor usa este navegador também fora deste Terminal (para voltar ao navegador próprio, renomeie o arquivo)"
  else
    echo "ok render (usando o navegador de CHROME_PATH: $CHROME_PATH; nada foi baixado)"
    echo "aviso: este CHROME_PATH vale só neste Terminal. Para o editor usar sempre este navegador (só com o ok da pessoa), rode de novo com ESTUDIO_VIDEO_GUARDAR_NAVEGADOR=1 na frente: grava em $NAV_GUARDADO e não mexe no ~/.zshrc."
  fi
elif ! navegador_ok; then
  [ -z "${CHROME_PATH:-}" ] || echo "aviso: CHROME_PATH ($CHROME_PATH) não existe ou não abriu; vou tentar o navegador próprio."
  FORA_OK=0; LADO_A_LADO=0
  for d in "$RAIZ"/chromium_headless_shell-*/; do   # primeiro limpa só o que ficou pela metade (como no laço abaixo)
    [ -d "$d" ] && [ ! -f "${d}INSTALLATION_COMPLETE" ] && rm -rf "$d"
  done
  if baixou_completo && libs_que_faltam; then mensagem_libs_linux; exit 1; fi
  # OPR-441: já tem navegador inteiro baixado nesta raiz e ele não abre (Windows): baixar de novo no mesmo lugar não resolve; vai para fora do AppData.
  if [ "$WIN" = 1 ] && fora_ligado && baixou_completo; then
    if usar_fora_do_appdata; then FORA_OK=1; else LADO_A_LADO=1; fi
  fi
  for tentativa in 1 2 3; do
    [ "$FORA_OK" = 1 ] || [ "$LADO_A_LADO" = 1 ] && break
    echo "baixando o navegador do render (tentativa $tentativa de 3)…"
    for d in "$RAIZ"/chromium_headless_shell-*/; do   # só o que ficou pela metade (sem INSTALLATION_COMPLETE); não mexe no que já está inteiro
      [ -d "$d" ] && [ ! -f "${d}INSTALLATION_COMPLETE" ] && rm -rf "$d"
    done
    if [ "$(metodo_navegador "$tentativa")" = direto ]; then
      echo "  pelo caminho sem Node (curl + $(extrator_zip)), direto da CDN do Playwright"
      instalar_direto || true
    else instalar_navegador || true; fi
    navegador_ok && break
    if baixou_completo && libs_que_faltam; then mensagem_libs_linux; exit 1; fi
    # OPR-441: baixou por inteiro e mesmo assim não abre (Windows): refazer no mesmo lugar é inútil; tenta fora do AppData.
    if [ "$WIN" = 1 ] && fora_ligado && baixou_completo; then
      echo "  a tentativa $tentativa baixou o navegador inteiro, mas ele não abre."
      if usar_fora_do_appdata; then FORA_OK=1; else LADO_A_LADO=1; fi
      break
    fi
    echo "  a tentativa $tentativa não deu certo: $MOTIVO."
    echo "  últimas linhas do log ($LOG_NAV):"
    tr '\r' '\n' < "$LOG_NAV" 2>/dev/null | grep -v '^[[:space:]]*$' | tail -5 | sed 's/^/    /' || true
    # Já na 1ª falha: se o Chrome/Edge do aluno abre, mostra a saída sem esperar as outras tentativas
    if [ "$tentativa" = 1 ]; then
      SUG="$(sugerir_chrome || true)"
      [ -z "$SUG" ] || { echo "  atalho, se não quiser esperar: $SUG"; echo "  (sigo tentando o navegador próprio)"; }
    fi
  done
  if [ "$FORA_OK" = 1 ]; then
    echo "navegador do editor instalado fora do AppData: $FORA_EXE"
    echo "guardei o caminho em $NAV_GUARDADO: o editor usa este navegador também fora deste Terminal (para voltar ao navegador próprio, renomeie o arquivo)"
  elif [ "$LADO_A_LADO" = 1 ]; then
    echo "erro: o navegador do render não abre neste Windows."
    mensagem_lado_a_lado
    sugerir_chrome
    exit 1
  elif ! navegador_ok; then
    echo "erro: o navegador do render (chromium-headless-shell) não ficou instalado nem depois de 3 tentativas."
    echo "Saída sem baixar nada: se você já tem o Google Chrome (ou o Edge) instalado, defina CHROME_PATH com o caminho do navegador e rode este script de novo."
    echo "  Git Bash:   export CHROME_PATH=\"/c/Program Files/Google/Chrome/Application/chrome.exe\""
    echo "  Mac/Linux:  export CHROME_PATH=\"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome\""
    echo "Ou feche outros programas pesados e rode de novo para tentar baixar."
    NV="$(node -v 2>/dev/null || echo desconhecida)"; echo "Versão do Node: $NV · log do download: $LOG_NAV"
    NM="${NV#v}"; NM="${NM%%.*}"
    # OPR-455: a saída é o CHROME_PATH ou rodar este script de novo (ele descompacta sem o Node); não mandamos trocar de Node.
    if [ "$TRAVOU_100" = 1 ]; then
      echo "O download chegou a 100% e travou ao descompactar (acontece com o Node $NV). Este script descompacta sem o Node (Python do ambiente ou tar do Windows): rode-o de novo."
      echo "Saída mais rápida: use o CHROME_PATH (acima)."
    fi
    sugerir_chrome
    exit 1
  fi
  echo "ok render"
else
  echo "ok render"
fi

[ -f "$AMB/fontes/fonts.css" ] || node "$SKILL/motor/fonts.mjs" "Montserrat:500,700,800,900" "JetBrains Mono:500,700,800" --out "$AMB/fontes" >/dev/null
echo "ok fontes"

# HyperFrames: os efeitos e as legendas animadas usam o GSAP que vem dentro do pacote. A primeira chamada do npx baixa o pacote
# (uma vez por computador); sem ele o montador para com "GSAP local não achado".
if npx --yes hyperframes --version >/dev/null 2>&1; then
  # confere que o pacote ficou onde o montador procura (Mac/Linux: ~/.npm · Windows: %LOCALAPPDATA%\npm-cache)
  HF_LOCAL="${LOCALAPPDATA:-}"; [ -n "$HF_LOCAL" ] && command -v cygpath >/dev/null 2>&1 && HF_LOCAL="$(cygpath -u "$HF_LOCAL")"
  if ls "$HOME"/.npm/_npx/*/node_modules/hyperframes/dist/vendor/npm/gsap@*/dist/gsap.min.js >/dev/null 2>&1 \
     || { [ -n "$HF_LOCAL" ] && ls "$HF_LOCAL"/npm-cache/_npx/*/node_modules/hyperframes/dist/vendor/npm/gsap@*/dist/gsap.min.js >/dev/null 2>&1; }; then
    echo "ok efeitos (HyperFrames)"
  else
    echo "aviso: o HyperFrames baixou, mas não está na pasta onde o editor procura (o npm deste computador guarda os pacotes em outro lugar: $(npm config get cache 2>/dev/null)). Os efeitos e as legendas animadas podem parar com \"GSAP local não achado\": avise o suporte com esta linha."
  fi
else
  NVH="$(node -v 2>/dev/null || echo v0)"; NVA="${NVH#v}"; NVM="${NVA%%.*}"; NVN="${NVA#*.}"; NVN="${NVN%%.*}"
  if [ "${NVM:-0}" -lt 22 ] 2>/dev/null || { [ "${NVM:-0}" -eq 22 ] && [ "${NVN:-0}" -lt 19 ]; } 2>/dev/null; then
    echo "aviso: o HyperFrames precisa do Node 22.19 ou mais novo, e este computador usa o $NVH. Os efeitos e as legendas animadas precisam dele: atualize o Node (peça ao Claude \"confere a instalação\": ele mostra como atualizar) e rode este script de novo."
  else
    echo "aviso: não consegui baixar o HyperFrames agora (sem internet?). Os efeitos e as legendas animadas precisam dele: rode este script de novo com internet."
  fi
fi

[ -n "${GROQ_API_KEY:-}${OPENAI_API_KEY:-}" ] && echo "ok chave de transcrição" || echo "falta: GROQ_API_KEY ou OPENAI_API_KEY (veja CHAVES.md da skill video-to-text)"
