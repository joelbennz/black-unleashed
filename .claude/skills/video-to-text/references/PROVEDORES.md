# Provedores, custos e armadilhas medidas

> Tudo neste arquivo foi **medido em uso real**, não copiado de documentação. Datas
> indicam quando cada fato foi verificado: APIs mudam; se algo aqui contradisser o
> comportamento observado, o comportamento observado ganha.

## Groq: transcrição (camada de áudio)

- Modelo: `whisper-large-v3-turbo` via `/openai/v1/audio/transcriptions`.
- **Devolve marcas de tempo por trecho** (`verbose_json`): é o que permite a transcrição
  navegável `[mm:ss]`. A OpenAI (`whisper-1`) oferece o mesmo; a emergência OpenRouter
  às vezes oferece (um guard valida por execução: ver §Arquitetura por papéis).
- Custo: ~$0,04/h de áudio. Camada gratuita generosa para uso individual.
- **Limite prático do free tier:** ~2h de áudio processado por hora. Em lotes grandes é
  ESTE teto que trava primeiro (medido: lote de 22 vídeos parou a ~14, com `429`).
  Com `OPENROUTER_API_KEY` configurada, a skill contorna sozinha.

### O limite de 25 MB quase nunca é problema: se o áudio for comprimido

Medido por hora de áudio: WAV 16k = 115 MB · FLAC = 60 MB · **Opus 24k mono = 10,5 MB**.
A skill extrai sempre Opus 24k mono: até ~2h de vídeo cabem em um único pedido. Acima
disso ela divide em blocos por tempo automaticamente.

## Gemini: leitura do vídeo (camada visual)

- Analisa o **vídeo inteiro** (amostragem ~1 fps do lado deles): lê slides, fórmulas,
  código, tabelas, com timestamps reais.
- Em `MEDIA_RESOLUTION_LOW`: 100 tokens por segundo de vídeo: 3× mais barato que o
  padrão e suficiente para slides. Custo típico: centavos por vídeo.
- **Compressão pré-upload (a skill faz sozinha):** vídeo local acima de 80 MB é
  re-encodado a 720p/CRF30 antes do upload. Medido: 380 MB → o upload dominava o tempo
  total da corrida; o Gemini amostra em resolução baixa, então o original é banda
  desperdiçada.

### 🪤 Armadilha: LISTADO ≠ UTILIZÁVEL

Um modelo pode **aparecer** na lista `/models` da sua conta e mesmo assim devolver
`404 "no longer available to new users"` na hora de usar (aconteceu com
`gemini-2.5-flash-lite` em conta nova, 08/2027). Por isso a skill usa o **alias**
`gemini-flash-lite-latest`, que resolve sempre para um modelo que a conta PODE usar.
Regra: validar um modelo = fazer uma chamada real, nunca só encontrá-lo na lista.

## OpenAI: o 2º elo do áudio (o "pago que o Groq não tem")

O Groq não oferece plano pago: quem tem volume esbarra no teto do free sem ter para onde
crescer. A OpenAI é esse teto que cresce: **`whisper-1`, $0,006/min = $0,36/h**, mesmo
formato de API do Groq (`verbose_json`) ⇒ **marcas de tempo REAIS**, mesmo chunking.

- 🪤 **O endpoint não aceita opus** (400 "Invalid file format"): a skill transcodifica
  para mp3 sozinha; você não precisa fazer nada.
- **Medido (12/08/2027):** `whisper-1` é o ÚNICO modelo OpenAI com `verbose_json`. A
  família `4o-transcribe` devolve só texto (e o `mini` chegou a misturar idiomas);
  `gpt-transcribe` deu 42% de erro. Por isso o default não é negociável sem teste.

## OpenRouter: a emergência (das duas camadas, ou rota única)

- **Quando entra:** qualquer falha do primário (429, chave inválida, indisponibilidade), ou desde o início, se for a única chave configurada.
- **Não existe endpoint de transcrição** (verificado 10/08/2027): o áudio vai como
  `input_audio` (base64) num chat multimodal. **Mas alguns modelos (Voxtral) devolvem
  marcas de tempo reais**, e outros as FABRICAM (o `gpt-audio` produziu 3/3 timelines
  monótonas e falsas). Por isso um **guard duplo** valida as marcas por execução:
  monotonia **+ encaixe do último fim na duração real** (±15%). Aprovadas → transcrição
  navegável; reprovadas → texto corrido + aviso. *Monotonia sozinha aceita mentira: as
  timelines falsas medidas eram perfeitamente monótonas: inclusive uma comprimida 2,6×
  num áudio de 6 minutos.*
- ⚠️ **Saldo mínimo:** áudio via OpenRouter exige balance ≥ $0,50 (erro 402 abaixo disso).
  A emergência morre por saldo baixo exatamente quando é precisa, mantenha reserva.
- **Visual por amostra de frames** (16 por omissão, `OPENROUTER_FRAMES` ajusta): a skill
  extrai frames uniformemente espaçados e envia com o instante de cada um. Uniforme de
  propósito: só assim os títulos `[mm:ss]` podem ser exigidos reais. Custo: um slide
  que dure menos que o intervalo pode escapar.
- **Use modelos pagos.** Os `:free` têm teto de **50 pedidos/dia** (20/min), recriariam
  exatamente o problema de rate limit que o fallback existe para resolver. Centavos
  resolvem: uma aula de 30 min pelas duas camadas custa ~$0,08.

### 📊 Os modelos default e a auditoria medida (10/08/2027)

**Default do áudio: `mistralai/voxtral-small-24b-2507`** (`OPENROUTER_ASR_MODEL`). Ele não
aparece na tabela abaixo porque a 1ª auditoria o escondeu: sem `top_p: 1` ele devolvia 400.
Corrigido isso, foi escolhido para esta edição: em português saiu impecável nos testes, custa
~25× menos que o `gpt-audio` e é o único da emergência que tenta **marcas de tempo reais**
(está em `OPENROUTER_TS_MODELS`; o guard decide por execução). O `gpt-audio` venceu a
auditoria em conteúdo e fica como **alternativa** para material técnico em espanhol ou
matemática, sempre sem marcas de tempo (ele as fabrica).

**Default da visão: `google/gemini-2.5-flash-lite`** (`OPENROUTER_VISION_MODEL`), confirmado
pela auditoria.

14 modelos testados com **verdade conhecida** (áudio TTS com termos técnicos + slide com
fórmula, código Python, subíndices e coordenadas). Custo do teste inteiro: $0,0017.

**Áudio** (WER com números normalizados; baseline Groq = 10,8%):

| Modelo | Erro | Latência | Nota |
|---|---:|---:|---|
| **`openai/gpt-audio`** | **0,0%** | 2,3s | venceu em conteúdo; **alternativa** ao default (Voxtral), sem marcas de tempo |
| `google/gemini-3-flash-preview` | 0,0% | 2,9s | mais barato, mas é *preview* (pode sumir) |
| `google/gemini-2.5-flash-lite` | 8,1% | 2,0s | não |
| `google/gemini-2.5-flash` | 10,8% | 2,2s | só empata com o Groq |
| `nvidia/nemotron…:free` | **100%** | 4,1s | ❌ respondeu "sem fala" a um áudio COM fala |

**Visão** (7 verificações objetivas, frame nas condições reais do pipeline, JPEG q4, 1024px):

| Modelo | Acertos | Latência | $/M | Nota |
|---|---:|---:|---:|---|
| **`google/gemini-2.5-flash-lite`** | **7/7** | 3,5s | $0,10 | ✅ **default**, igualou modelos 5× mais caros |
| `google/gemini-3-flash-preview` | 7/7 | 3,6s | $0,50 | alternativa se precisar de mais fidelidade em código |
| `qwen/qwen3.7-flash` | 7/7 | 40,3s | $0,03 | barato, mas 11× mais lento |

> 🪤 **A armadilha da métrica (lição que vale mais que as tabelas):** o WER ingênuo dava
> 17,6% de "erro" a uma transcrição perfeita: porque o modelo escrevia `3x²` onde a voz
> disse "três xis ao quadrado". **A métrica punia o comportamento desejável.** Antes de
> confiar num ranking automático, teste a métrica contra um caso que você SABE ser bom.

### 🪤 Alucinação em áudio sem fala: estocástica, não é "defeito de um modelo"

Um LLM transcrevendo pode **inventar** frases onde o Whisper devolveria vazio (medido:
"Obrigado por ter vindo." num áudio que só tinha um tom senoidal). O prompt da skill pede
o marcador `SEM-FALA` nesses casos: reduz o risco, **não o elimina**. E o comportamento
varia entre execuções: repetir o teste é obrigatório antes de culpar um modelo.

### ⚠️ Fidelidade de código no fallback visual

Observado uma vez: o modelo de visão traduziu um identificador (`def vertice` →
`def vertex`). Código deveria ser verbatim. Se isso aparecer no seu material, suba a
visão para `gemini-3-flash-preview` (`OPENROUTER_VISION_MODEL`).

## yt-dlp: aquisição de URLs

- Aceita ~1.900 sites. Sempre passar `--idioma` quando souber: além de melhorar o ASR,
  escolhe a legenda certa (sem ele, um vídeo em inglês pode sair em árabe).
- **Legendas humanas do YouTube** são usadas direto (custo $0, qualidade superior ao ASR);
  legendas automáticas são ignoradas: o Whisper é melhor.
- Conteúdo com login: `--cookies-from-browser chrome` (pode pedir permissão do sistema).

## ⚠️ OCR não serve para ler matemática

Tesseract e afins destroem notação (frações, expoentes, símbolos). A leitura visual desta
skill usa modelos de visão que devolvem **LaTeX**: é por isso que a camada existe.

## ⚠️ curl, não urllib

Os scripts chamam as APIs via `curl` de propósito: lida melhor com uploads grandes,
multipart e certificados em qualquer sistema. Detalhe medido: a mensagem de erro da API
vem no **stdout**: os scripts juntam stdout+stderr no erro para o motivo real nunca se
perder. O código HTTP é lido com `-w "%{http_code}"`, que funciona em qualquer curl; o
`--fail-with-body` não se usa, porque o curl 7.55 do Windows 10 não o conhece.

## Alternativa 100% local (opcional, só Apple Silicon)

`pip install mlx-whisper` → rodar com `--local`. Nada sai da máquina, nenhuma chave é
usada, mesmo modelo que o Groq serve. Medido em um Mac M-series: ~7× tempo real. Sem a
camada visual (que é sempre via API).

## Guard de repetição (as duas camadas)

Medido em uso real (lista longa de itens quase idênticos) e em bancada (áudio repetido):
o modelo entra em loop e, a partir da primeira repetição, **nada é confiável**, nem
contagem, nem valores. A skill corta a saída na repetição e declara o corte no documento.

## Extração + ARBITRAGEM: a expectativa certa para dados

Auditoria de uso real (10 vídeos contra prints oficiais): **áudio limpo 10/10 · erros
visuais em 8/10**, não-determinísticos, com alvo preferido em **identificadores** (CNPJ com
dígito vizinho, e-mail com domínio "completado", rótulo inventado) e **gráficos** (eixo e
contagem fabricados, plausíveis). Três regras práticas:

1. E-mails, documentos, chaves e IDs extraídos da tela → conferir **caractere a caractere**
   contra uma fonte estável (print, PDF, original).
2. Descrição de gráfico é **ilustrativa**, nunca dado.
3. **Aritmética levanta suspeita; quem decide é a fonte estável.** Coerência interna não
   prova fidelidade (já se mediu uma tabela autoconsistente e falsa), e incoerência não
   prova erro de extração (já se mediu a tela é que tinha o bug; a extração fiel o revelou).
