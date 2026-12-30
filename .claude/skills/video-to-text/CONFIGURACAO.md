# CONFIGURACAO.md: como configurar esta skill (guia para o agente)

> **Se você é o Claude Code (ou outro agente) lendo isto:** este arquivo é o seu roteiro
> para configurar a skill junto com o usuário. Siga os passos na ordem. Se você é um
> humano lendo sozinho: os mesmos passos funcionam, e você pode simplesmente pedir ao
> seu Claude Code *"leia o CONFIGURACAO.md da skill video-to-text e me ajude a configurar"*.

## O que esta skill precisa

Duas coisas: **binários** (`ffmpeg` + `curl`; `yt-dlp` se for usar URLs) e **pelo menos
uma chave de API**. Não é preciso ter as três: a skill se adapta ao que existir.

| Chave | Papel | Onde criar | Custo |
|---|---|---|---|
| `GROQ_API_KEY` | 🎙️ **áudio, 1º elo**: rápida, grátis e com **marcas de tempo reais** | [console.groq.com/keys](https://console.groq.com/keys) | camada gratuita generosa |
| `OPENAI_API_KEY` | 🎙️ **áudio, 2º elo (pago)**: o `whisper-1` assume quando o free do Groq esgota (429) ou falta, **mantendo as marcas de tempo**. É o "plano pago" que o Groq não vende: para quem processa volume | [platform.openai.com/api-keys](https://platform.openai.com/api-keys) | $0,006/min ≈ $0,36/h |
| `GEMINI_API_KEY` | 🖼️ **vídeo, 1º elo**: analisa o **vídeo inteiro** (slides, fórmulas, código) | [aistudio.google.com/apikey](https://aistudio.google.com/apikey) | camada gratuita; depois centavos por vídeo |
| `OPENROUTER_API_KEY` | 🛟 **emergência das duas camadas**: último recurso quando os elos acima falham; também serve de rota única se for a só chave que você tem | [openrouter.ai/keys](https://openrouter.ai/keys) | pré-pago; centavos por vídeo (⚠️ áudio exige saldo ≥ $0,50; use modelos pagos, os `:free` têm 50 pedidos/dia) |

### As combinações possíveis (todas funcionam)

| Você tem | Áudio | Visual | Observação |
|---|---|---|---|
| **as 4 chaves** | Groq → OpenAI | Gemini | **modo ideal**: free até o teto → o pago assume sem perder timestamps → emergência cobre o resto |
| Groq + Gemini | Groq | Gemini | ótimo, mas um 429 no meio de um lote **para tudo** (sem 2º elo nem emergência) |
| Groq + Gemini + OpenRouter | Groq | Gemini | a emergência segura o lote no 429, podendo perder timestamps |
| OpenAI + Gemini | OpenAI | Gemini | tudo pago no áudio, timestamps reais sempre |
| Gemini + OpenRouter | OpenRouter | Gemini | áudio pela emergência: timestamps não garantidos (um guard decide por execução) |
| **só OpenRouter** | OpenRouter | OpenRouter | funciona por inteiro; timestamps não garantidos e visual por frames, o documento avisa |
| só Groq | Groq | não | documentos saem **sem** a seção da tela (com aviso explícito) |
| só Gemini | não | não | ❌ não roda: não há rota de áudio |
| nenhuma | não | não | ❌ (exceção: `--local` em Mac Apple Silicon, com `pip install mlx-whisper`) |

**Regra de prioridade (fixa):** cada camada percorre seus elos em ordem, áudio:
Groq → OpenAI → OpenRouter; vídeo: Gemini → OpenRouter. Um elo só entra se o anterior
faltar ou falhar. Ninguém "rouba" o lugar de um elo configurado e saudável.

## Passo a passo

### 1. Diagnóstico: antes de qualquer coisa

```bash
python3 .claude/skills/video-to-text/scripts/check_setup.py
```

Ele diz o que está instalado, que chaves existem, **em que modo a skill vai operar** e o
que cada chave adicional ganharia. Se o veredicto for `MODO IDEAL` ou `MODO COMPLETO`,
pule para o passo 4.

### 2. Criar as chaves que faltam

Abra os links da tabela acima com o usuário. Recomendação de ordem:

1. **Groq primeiro** (grátis, 2 minutos, e é a melhor transcrição);
2. **Gemini segundo** (grátis: sem ela perdem-se fórmulas, código e slides);
3. **OpenAI terceiro, se você processa volume** (paga por uso: quando o free do Groq
   esgotar, ela assume sem perder as marcas de tempo);
4. **OpenRouter por último** (pré-pago, ~US$ 5 já duram meses: é o seguro de emergência
   das duas camadas; mantenha ≥ $0,50 de saldo, abaixo disso o áudio recusa).

### 3. Guardar as chaves: como variáveis de ambiente

> 🔒 **Regras de segurança para o agente conduzindo este passo:**
> 1. **Não peça ao usuário para colar a chave no chat.** Instrua-o a editar o arquivo de
>    ambiente ele mesmo (ou abra o arquivo no editor para ele colar direto lá). Chave
>    colada em conversa fica no histórico da conversa.
> 2. **Nunca grave chaves em arquivos versionados.** Se a pasta de trabalho for um
>    repositório git, confira o `.gitignore` antes. Nunca hardcode chaves em scripts.
> 3. Se uma chave for exposta por acidente, a correção é **rotacionar no painel**, não
>    apagar o texto.

**macOS / Linux**: adicionar ao `~/.zshrc` (macOS) ou `~/.bashrc` (Linux):

```bash
export GROQ_API_KEY='gsk_...'
export OPENAI_API_KEY='sk-proj-...'
export GEMINI_API_KEY='...'
export OPENROUTER_API_KEY='sk-or-v1-...'
```

Depois: **abrir um terminal novo** (ou `source ~/.zshrc`). Sessões já abertas não veem
variáveis novas.

**Windows (PowerShell)**: uma vez por chave, depois reiniciar o terminal:

```powershell
setx GROQ_API_KEY "gsk_..."
setx OPENAI_API_KEY "sk-proj-..."
setx GEMINI_API_KEY "..."
setx OPENROUTER_API_KEY "sk-or-v1-..."
```

### 4. Validar de verdade

Rodar o diagnóstico de novo e depois um teste real curto (qualquer vídeo pequeno ou URL
do YouTube serve):

```bash
python3 .claude/skills/video-to-text/scripts/check_setup.py
python3 .claude/skills/video-to-text/scripts/video_to_text.py "https://www.youtube.com/watch?v=..." --idioma pt --out .
```

Um teste que termina com `✅ <arquivo>.md` e mostra a fonte usada (Groq/OpenRouter)
confirma a rota de áudio; `· com seção visual` confirma a rota da tela.

## Ajustes finos (opcionais: todos por variável de ambiente)

| Variável | Omissão | Para quê |
|---|---|---|
| `OPENAI_ASR_MODEL` | `whisper-1` | modelo de transcrição na OpenAI, o único da casa com marcas de tempo reais (medido) |
| `OPENROUTER_ASR_MODEL` | `mistralai/voxtral-small-24b-2507` | modelo da emergência de áudio, pode devolver marcas reais; um **guard** as valida por execução (monotonia + encaixe na duração) e descarta as suspeitas |
| `OPENROUTER_TS_MODELS` | `mistralai/voxtral-…` | quais modelos da emergência podem tentar marcas de tempo (o `gpt-audio` nunca, ele as fabrica) |
| `OPENROUTER_VISION_MODEL` | `google/gemini-2.5-flash-lite` | modelo de visão no OpenRouter (7/7 na auditoria, o mais rápido) |
| `OPENROUTER_FRAMES` | `16` | quantos frames o fallback visual amostra, suba para vídeos com slides muito rápidos |
| `GEMINI_MODEL` | `gemini-flash-lite-latest` | modelo da camada visual primária (alias `latest` de propósito, modelos fixos somem) |

## Problemas comuns

| Sintoma | Causa provável | Saída |
|---|---|---|
| `429` / "rate limit" no meio de um lote | limite do free tier do Groq ou Gemini | com `OPENROUTER_API_KEY` definida a skill já contorna sozinha; sem ela, espere ~1h ou configure a chave |
| "Invalid API Key" | chave colada com espaço/quebra, ou revogada | recriar no painel e substituir no arquivo de ambiente |
| chave definida mas o script diz ausente | terminal aberto antes de editar o `~/.zshrc` | abrir terminal novo |
| "requires more credits" (OpenRouter) | saldo esgotado | recarregar em [openrouter.ai/credits](https://openrouter.ai/credits) |
| transcrição sem marcas de tempo | áudio foi pelo OpenRouter (é a limitação declarada dessa rota) | configurar `GROQ_API_KEY` para ganhar timestamps |
| documento sem a seção da tela | sem rota visual, ou vídeo sem conteúdo na tela | o próprio documento diz qual dos casos é, leia o aviso no topo |
