# DEPENDENCIAS.md · video-to-text

## Notas do cofre que a skill lê

Nenhuma. A skill não lê nem grava nada no cofre. Ela devolve um arquivo Markdown na pasta indicada por `--out` (ou na pasta atual).

**Para a Sprint 2 (ligar ao cofre do aluno):** decidir onde as transcrições devem cair por padrão (por exemplo `00-Inbox/` do cofre do aluno) e passar esse caminho no `--out`.

## Programas

| Programa | Para quê | Obrigatório? |
|---|---|---|
| `python3` | rodar os scripts | sim |
| `ffmpeg` e `ffprobe` | extrair e cortar o áudio | sim |
| `curl` | chamar as APIs | sim (já vem no Mac) |
| `yt-dlp` | baixar vídeo de link (YouTube, Instagram, TikTok, Drive...) | só para links |
| `mlx-whisper` | transcrever sem internet com `--local` | opcional, só Mac com chip Apple |

## Chaves de API

Ver `CHAVES.md` (passo a passo de Groq e OpenAI) e `CONFIGURACAO.md` (todas as chaves).

| Variável | Papel |
|---|---|
| `GROQ_API_KEY` | áudio, primeira opção (grátis) |
| `OPENAI_API_KEY` | áudio, segunda opção (paga) |
| `GEMINI_API_KEY` | leitura da tela (grátis) |
| `OPENROUTER_API_KEY` | emergência das duas camadas |

## O que mudou em relação à versão original

- Travessões trocados por vírgula ou dois-pontos em todos os arquivos (texto e mensagens dos scripts).
- Novo `CHAVES.md` para iniciantes e aviso no `SKILL.md` apontando para ele.
- Nenhum caminho da máquina do dono e nenhuma menção pessoal foram encontrados; nada mais foi alterado.
