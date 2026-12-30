# Instalação

> Este guia fica aqui para consulta e para quando precisar reinstalar ou consertar. A aula de instalação, na área de membros, mostra cada passo na tela.

## Como instalar (e como refazer)

1. **Baixe o zip** na área de membros. Ele é pequeno: traz só o instalador. O BLACK UNLEASHED inteiro chega pelo GitHub durante a instalação, depois que a sua conta é conferida. Não precisa extrair nem escolher pasta: o Claude acha o zip, extrai e pergunta onde deixar.
2. **Abra o terminal**, em qualquer lugar. Windows: aperte a tecla Windows, digite `terminal` (no Windows 10, `powershell`) e aperte Enter. Mac: aperte Command + Espaço, digite `terminal` e aperte Enter.
3. **Cole os comandos do seu sistema, um de cada vez** (estão na central de ajuda e na aula de instalação), apertando Enter depois de cada um. Eles instalam o Claude Code e abrem o Claude. Copie de onde há o botão de copiar; texto copiado de PDF pode chegar quebrado. Na primeira vez o Claude pede para você entrar na sua conta e confiar na pasta em que ele abriu.
4. **Cole o pedido de instalação** (o texto está na central de ajuda, com botão de copiar). O Claude acha a pasta `BLACK-UNLEASHED` que você baixou, combina com você onde ela vai ficar, instala o que falta, abre o login do GitHub no navegador (você só autoriza), confere o seu acesso, baixa o BLACK UNLEASHED para essa pasta, cria a pasta da mídia, prepara o editor de vídeo e baixa o banco de mídia (cerca de 1 GB ao todo; conforme a internet, de 5 a 20 minutos; em internet lenta pode passar disso). Se ele pedir para fechar e abrir o terminal, abra, digite `claude` e cole o mesmo pedido de novo: ele continua de onde parou.
5. No fim, o Claude mostra a **Conferência final**, e a última linha dela diz **TUDO CERTO**. Ele diz também em que pasta o seu cofre ficou. Feche o terminal, abra o aplicativo Claude, aba **Code**, escolha essa pasta, comece uma conversa nova e digite `/` para ver as skills. Para ver a conferência de novo, em qualquer dia, diga ali "confere a instalação".

**Travou no meio?** Veja [[Problemas-na-Instalacao]].

**Reinstalar ou consertar:** no aplicativo Claude, com esta pasta aberta, diga "confere a instalação". Nada é copiado por cima do que é seu e nada é apagado: só se refaz o que faltou.

**Atualizar:** diga "tem atualização?". A versão nova só entra com o seu ok, e dá para desfazer.

## Onde ficou cada coisa

- **O cofre** (esta pasta): o Arquiteto, os 14 profissionais, as skills, a memória e os projetos. Só texto.
- **A pasta de mídia**: ao lado do cofre, com o mesmo nome e `-Midia` no fim. Você joga os vídeos e os arquivos pesados na `00-Entrada` dela, e o Claude arruma cada um na pasta da peça (`bruto`, `trabalho` e `final`). Lá ficam também os bancos de mídia (`Bancos`), o código de página e as coletas (`_Sistema`). Fica fora do Obsidian para ele não pesar. O endereço dela está no `CLAUDE.local.md` desta pasta.
- **Na pasta do seu usuário**: `.black-unleashed` (o registro do seu acesso, o download das atualizações e a cópia do que cada atualização trocou). As ferramentas que a instalação precisou instalar ficam onde cada uma mora; o Claude diz quais são antes de instalar.
- **O banco de mídia do editor de vídeo** (trilhas, efeitos sonoros, objetos, transições, sobreposições, molduras, texturas e ajustes de cor) já vem na instalação, com uma seleção de cada família, e fica em `Bancos/Banco-Estudio`, dentro da pasta de mídia. No Edit Unleashed, a peça que faltar baixa sozinha quando você a escolhe; para ter mais variedade no computador, diga ao Claude "baixa o banco de mídia completo" (parte dos ícones 3D e das trilhas não vem nele: baixa uma a uma, no Edit Unleashed). Se o banco não veio na instalação, diga "baixa o banco de mídia". A conferência da instalação mostra se o banco está no lugar.

> **Cofre em Google Drive, iCloud, OneDrive ou Dropbox:** o editor de vídeo precisa dos arquivos no computador. Se a pasta ficar na nuvem, deixe o cofre e a pasta de mídia como "disponível offline".

> 🔒 **Chave de API é senha.** Cole só no Terminal, quando o Claude pedir. Nunca no chat, em grupo, e-mail ou print.

## Deixe o Obsidian em português

1. Engrenagem no canto de baixo, à esquerda (**Settings**).
2. Primeira aba (**General**; em algumas versões, **About**) › linha **Language** › **Português do Brasil**.
3. Botão **Relaunch**. O Obsidian abre de novo em português.

## Ligar o que ficou para depois

No app do Claude, aba **Code**, com esta pasta aberta, diga: **"vamos conectar as ferramentas"**. O Arquiteto liga o Groq (transcrição), o Gemini (leitura da tela), o Apify (coletas grandes) e a Meta (tráfego), uma por vez, com "pular" em cada uma.

## Dúvida ou travou?

Abra a central de ajuda, em **blackunleashed.nexacosintelligence.com**: tem o passo a passo da instalação no Windows e no Mac, as contas e chaves, o banco de mídia e o que fazer quando algo dá errado. Se não resolver, fale com o suporte em blackunleashed.nexacosintelligence.com/suporte e mande o print da tela. Nunca mande senha, chave nem código de verificação.

**Próximo passo:** [[02-Primeiro-Projeto]].
