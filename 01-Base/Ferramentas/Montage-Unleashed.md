---
tipo: ferramenta
area: video-voz
licenca: AGPL-3.0
fonte: https://github.com/calesthio/OpenMontage
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Montage Unleashed

**Em uma frase:** transforma o Claude numa produtora de vídeo: você descreve o vídeo, e ele pesquisa, escreve o roteiro, narra, busca imagens e trechos, legenda e entrega o arquivo final.

> **Atenção, licença AGPL-3.0.** **Instale à parte, numa pasta só dela, e não misture o código com as skills do cofre.** Usar no seu computador para os seus vídeos não traz obrigação extra. Mas se você modificar o programa e oferecer como serviço para outras pessoas, a AGPL obriga a abrir o código modificado.

## Para quem serve

Para quem quer um vídeo inteiro a partir de uma ideia: vídeo explicativo, montagem com imagens de banco, mini documentário, vídeo vertical com legenda palavra por palavra. Antes de gerar, ele mostra opções de conceito, um quadro com as cenas para você aprovar e quanto vai custar.

**Custo, de forma geral:** dá para usar de graça. Sem nenhuma chave paga, ele narra com uma voz gratuita que roda no computador, usa imagens e vídeos de bancos e acervos abertos, e monta tudo. Se você conectar serviços pagos de imagem, vídeo, voz ou música (como geradores de vídeo por IA), o custo é por uso, cobrado pelo serviço, e costuma ficar na casa de poucos dólares por vídeo curto. O próprio Montage Unleashed mostra a estimativa antes de gastar e tem um teto de gasto que você configura.

## Como instalar

Precisa de quatro coisas antes: **Python 3.10 ou mais novo**, **FFmpeg**, **Node.js 18 ou mais novo** e um assistente como o Claude Code.

**No Mac** (com o Homebrew instalado):

1. Instale o que falta:
   ```bash
   brew install python ffmpeg node
   ```
2. Vá para uma pasta **fora do cofre e fora da pasta de skills**, só para ele, e baixe o projeto:
   ```bash
   git clone https://github.com/calesthio/OpenMontage.git
   cd OpenMontage
   make setup
   ```

**No Windows** (no PowerShell):

1. Instale Python, FFmpeg e Node:
   ```powershell
   winget install Python.Python.3.12
   winget install Gyan.FFmpeg
   winget install OpenJS.NodeJS.LTS
   ```
2. Feche e abra o terminal. Numa pasta só dele, fora do cofre, rode:
   ```powershell
   git clone https://github.com/calesthio/OpenMontage.git
   cd OpenMontage
   py -3 -m venv .venv; .\.venv\Scripts\Activate.ps1; python -m pip install -r requirements.txt; cd remotion-composer; npm install; cd ..; python -m pip install piper-tts; Copy-Item .env.example .env
   ```
   Se o `npm install` der erro `ERR_INVALID_ARG_TYPE`, troque por `npx --yes npm install`.

As chaves de serviços pagos são opcionais e ficam no arquivo `.env` dentro da pasta do OpenMontage.

**Como saber que deu certo:** no Mac, dentro da pasta, rode `make demo`. Ele gera vídeos de exemplo sem nenhuma chave paga. Se aparecer um vídeo pronto, está funcionando. No Windows o comando `make` normalmente não existe: peça ao Claude, dentro da pasta, um vídeo de teste curto sem chave paga (conferir no README).

## Primeiro uso

Abra a pasta do OpenMontage no Claude Code e peça um vídeo curto sem custo, por exemplo um explicativo de 30 segundos sobre um tema do seu nicho, narrado em português, só com imagens de banco gratuito. Aprove o conceito e o quadro de cenas que ele mostrar antes de deixar ele montar.

## Pedido pronto para o Arquiteto

> Arquiteto, instale a ferramenta **Montage Unleashed** (https://github.com/calesthio/OpenMontage) e me mostre um primeiro uso: um vídeo vertical de 30 segundos explicando o principal benefício do meu produto, narrado em português, só com recursos gratuitos e sem nenhuma chave paga. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença

AGPL-3.0 · pode usar em trabalho pago e modificar; se oferecer uma versão modificada como serviço para outras pessoas, precisa abrir o código dessa versão. Por isso ele fica numa pasta só dele, separado das skills. Algumas peças que ele usa por dentro têm licença própria (o Remotion, por exemplo, tem regras próprias para empresas; confira a licença dele antes de usar no trabalho). [Ver a licença](https://github.com/calesthio/OpenMontage/blob/main/LICENSE)
