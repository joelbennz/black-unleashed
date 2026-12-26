---
tipo: ferramenta
area: video-voz
licenca: MIT
fonte: https://github.com/OpenCut-app/OpenCut
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# OpenCut

**Em uma frase:** um editor de vídeo de código aberto, com linha do tempo, que roda no navegador e é gratuito.

## Para quem serve

Para quem quer cortar, juntar e ajustar vídeos de Reels, anúncio ou aula sem pagar assinatura de editor. É o tipo de ferramenta para a edição na mão: você arrasta os trechos, corta, põe texto e exporta. Bom para quem prefere ver e mexer em vez de pedir tudo ao Claude.

> **Atenção, momento do projeto:** em outubro de 2027 o OpenCut está sendo reescrito do zero. A versão que funciona hoje é a "clássica", que roda no site opencut.app. A nova versão fica em new.opencut.app enquanto não fica pronta. O repositório da versão clássica foi arquivado (não recebe mais mudanças).

## Como instalar

**Jeito mais simples (Mac e Windows): não precisa instalar.**

1. Abra o navegador (Chrome, Edge ou outro atual).
2. Entre em https://opencut.app
3. Crie um projeto e arraste um vídeo para dentro.

**Rodar no seu computador (só para quem programa).** A versão nova ainda está em desenvolvimento e pede ferramentas de programador. O README usa o gerenciador "proto":

No Mac:
```bash
bash <(curl -fsSL https://moonrepo.dev/install/proto.sh)
```

No Windows (PowerShell):
```powershell
irm https://moonrepo.dev/install/proto.ps1 | iex
```

Depois, dentro da pasta do projeto baixado:
```sh
proto use
moon run web:dev
```

O editor abre em http://localhost:5173. Como essa versão muda o tempo todo, os detalhes ficam a conferir no README.

**Como saber que deu certo:** no site, você vê a linha do tempo com o seu vídeo e consegue tocar, cortar e exportar.

## Primeiro uso

Pegue um vídeo curto que você já gravou, corte o começo e o fim, junte com um segundo trecho e exporte. Isso já mostra se o editor serve para o seu dia a dia antes de você levar um projeto inteiro para ele.

## Pedido pronto para o Arquiteto

> Arquiteto, instale a ferramenta **OpenCut** (https://github.com/OpenCut-app/OpenCut) e me mostre um primeiro uso: abrir um vídeo meu que está na `00-Entrada` da pasta de mídia, cortar o começo e o fim e juntar com um segundo trecho para virar um Reels. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença

MIT · pode usar em trabalho pago, modificar e redistribuir; só pede que o aviso de copyright e a licença acompanhem o código. [Ver a licença](https://github.com/OpenCut-app/OpenCut/blob/main/LICENSE)
