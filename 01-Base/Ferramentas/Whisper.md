---
tipo: ferramenta
area: video-voz
licenca: MIT
fonte: https://github.com/openai/whisper
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Whisper

**Em uma frase:** transforma a fala de um áudio ou vídeo em texto, rodando no seu próprio computador, e entende português.

## Para quem serve

Para transcrever o que foi dito em vídeos, aulas, lives, entrevistas e reuniões. Com o texto na mão, fica fácil tirar ganchos, montar legenda, reaproveitar um vídeo em post ou estudar o roteiro de um anúncio que funcionou. Como roda no computador, o áudio não precisa sair dele.

> **Já vem no seu cofre:** o Whisper já vem dentro da **video-to-text**, que usa ele por dentro para transcrever. Você só precisa instalar à parte se quiser usar sozinho, fora da skill.

## Como instalar

Precisa de duas coisas antes: **Python** (o README cita as versões 3.8 a 3.11; versões mais novas podem funcionar, conferir no README) e **FFmpeg** (o programa que lê áudio e vídeo).

**No Mac** (com o Homebrew instalado):

1. Instale o FFmpeg:
   ```bash
   brew install ffmpeg
   ```
2. Instale o Whisper:
   ```bash
   pip install -U openai-whisper
   ```

**No Windows** (no PowerShell, com o Chocolatey ou o Scoop instalado):

1. Instale o FFmpeg com um dos dois:
   ```powershell
   choco install ffmpeg
   ```
   ```powershell
   scoop install ffmpeg
   ```
2. Instale o Whisper:
   ```powershell
   pip install -U openai-whisper
   ```

Se a instalação der erro dizendo que o ambiente é "externally managed", ou pedir o Rust, não force: peça ao Arquiteto para instalar num ambiente separado.

**Como saber que deu certo:** rode `whisper --help`. Se aparecer a lista de opções, está instalado.

## Primeiro uso

Escolha um vídeo curto seu e rode:

```bash
whisper meu-video.mp4 --language Portuguese
```

Na primeira vez ele baixa o modelo, o que pode demorar. No fim, aparecem arquivos de texto e de legenda com o mesmo nome do vídeo. Modelos maiores acertam mais, mas pedem mais memória e são mais lentos.

## Pedido pronto para o Arquiteto

> Arquiteto, instale a ferramenta **Whisper** (https://github.com/openai/whisper) e me mostre um primeiro uso: transcrever em português um vídeo meu que está na `00-Entrada` da pasta de mídia e me mostrar as três frases mais fortes para usar como gancho. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença

MIT · pode usar em trabalho pago, modificar e redistribuir; só pede que o aviso de copyright e a licença acompanhem o código. [Ver a licença](https://github.com/openai/whisper/blob/main/LICENSE)
