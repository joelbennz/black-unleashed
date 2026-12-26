---
tipo: ferramenta
area: video-voz
licenca: Apache-2.0
fonte: https://github.com/heygen-com/hyperframes
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# HyperFrames

**Em uma frase:** você descreve o vídeo, o Claude monta a animação como se fosse uma página da web, e a ferramenta transforma isso num arquivo MP4.

## Para quem serve

Para quem precisa de vídeo animado sem abrir um editor: vinheta de marca, abertura de Reels, legenda animada, gráfico que cresce na tela, anúncio com texto em movimento. Como o vídeo nasce de um pedido em texto, dá para fazer várias versões de um mesmo criativo trocando só a frase ou a cor.

> **Já vem no seu cofre:** o HyperFrames já vem dentro da **estudio-video**, que usa ele por dentro para montar as cenas animadas. Você só precisa instalar à parte se quiser usar sozinho, fora da skill.

## Como instalar

Precisa de duas coisas antes: **Node.js 22 ou mais novo** e **FFmpeg** (o programa que grava e junta áudio e vídeo).

**No Mac** (com o Homebrew instalado):

1. Instale o Node e o FFmpeg:
   ```bash
   brew install node ffmpeg
   ```
2. Se você usa o Claude Code, instale o HyperFrames como plugin:
   ```bash
   claude plugin marketplace add heygen-com/hyperframes
   claude plugin install hyperframes@hyperframes
   ```

**No Windows** (no PowerShell):

1. Instale o Node e o FFmpeg:
   ```powershell
   winget install OpenJS.NodeJS.LTS
   winget install Gyan.FFmpeg
   ```
2. Feche e abra o terminal de novo, e instale o plugin no Claude Code com os mesmos dois comandos do Mac.

**Sem o Claude Code**, dá para usar direto pelo terminal, nos dois sistemas:

```bash
npx hyperframes init meu-video
cd meu-video
npx hyperframes preview
```

O README mostra um app próprio para Mac e Linux. Para Windows, o caminho é o terminal; detalhes, conferir no README.

**Como saber que deu certo:** o comando `npx hyperframes preview` abre uma prévia do vídeo no navegador. Se ela aparecer, está funcionando. Para gerar o MP4, rode `npx hyperframes render` dentro da mesma pasta.

## Primeiro uso

Peça ao Claude um vídeo curto e simples, por exemplo uma abertura de 10 segundos com o nome da sua marca entrando na tela e uma música de fundo. Veja a prévia no navegador, peça um ajuste (cor, tempo, frase) e só depois gere o MP4.

## Pedido pronto para o Arquiteto

> Arquiteto, instale a ferramenta **HyperFrames** (https://github.com/heygen-com/hyperframes) e me mostre um primeiro uso: uma abertura de 10 segundos, em formato vertical para Reels, com o nome da minha marca entrando na tela e uma frase de chamada no final. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença

Apache-2.0 · pode usar em trabalho pago e modificar; se redistribuir o código, mantenha o aviso de copyright, a licença e a indicação do que você mudou. [Ver a licença](https://github.com/heygen-com/hyperframes/blob/main/LICENSE)
