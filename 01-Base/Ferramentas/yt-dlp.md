---
tipo: ferramenta
area: video-voz
licenca: Unlicense
fonte: https://github.com/yt-dlp/yt-dlp
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# yt-dlp

**Em uma frase:** baixa vídeo ou só o áudio de um link (YouTube e muitos outros sites) direto para o seu computador, pelo terminal.

## Para quem serve

Para guardar uma cópia dos seus próprios vídeos publicados, juntar o material de um cliente que autorizou o uso, ou tirar só o áudio de uma aula sua para transcrever. Com o arquivo na mão, dá para cortar trechos, legendar ou reaproveitar em outro formato.

> **Já vem no seu cofre:** o yt-dlp já vem dentro da **video-to-text**, que usa ele por dentro quando você manda um link. Você só precisa instalar à parte se quiser usar sozinho, fora da skill.

> **Uso responsável:** respeite os termos de uso de cada plataforma. Baixe só o seu próprio conteúdo ou o que você tem direito de usar (o do cliente com autorização, ou o liberado pelo autor). Se o material tiver dado de pessoa (nome, contato, perfil), ele cai na LGPD: não colete nem guarde sem base legal e finalidade clara.

## Como instalar

Para funcionar bem, ele precisa do **FFmpeg** (junta o vídeo com o áudio) e do **Deno** (necessário para o YouTube funcionar por completo).

**No Mac** (com o Homebrew instalado):

1. Instale o yt-dlp (o Deno vem junto) e o FFmpeg:
   ```bash
   brew install yt-dlp ffmpeg
   ```

**No Windows** (no PowerShell):

1. Instale o yt-dlp (o Deno e o FFmpeg vêm junto):
   ```powershell
   winget install --source winget --id yt-dlp.yt-dlp
   ```
2. Feche e abra o terminal de novo.

**Como saber que deu certo:** rode `yt-dlp --version`. Se aparecer um número de versão, está instalado.

**Para atualizar** (os sites mudam com frequência e versões velhas param de baixar): no Mac, `brew upgrade yt-dlp`; no Windows, `winget upgrade --source winget --id yt-dlp.yt-dlp`.

## Primeiro uso

Pegue o link de um vídeo do seu próprio canal e rode:

```bash
yt-dlp "LINK-DO-SEU-VIDEO"
```

O arquivo aparece na pasta em que o terminal está. Para baixar só o áudio (bom para transcrever), use `yt-dlp -x "LINK-DO-SEU-VIDEO"`.

## Pedido pronto para o Arquiteto

> Arquiteto, instale a ferramenta **yt-dlp** (https://github.com/yt-dlp/yt-dlp) e me mostre um primeiro uso: baixar só o áudio de um vídeo do meu próprio canal, pelo link que eu vou te passar, e guardar na `00-Entrada` da pasta de mídia. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença

Unlicense (domínio público) · o autor abriu mão dos direitos: pode usar em trabalho pago, modificar e redistribuir sem nenhuma exigência. Alguns componentes que vêm junto têm licença própria (listadas no repositório). [Ver a licença](https://github.com/yt-dlp/yt-dlp/blob/master/LICENSE)
