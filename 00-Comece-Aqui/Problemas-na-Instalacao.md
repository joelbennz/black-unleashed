# Problemas na instalação

> Consulta rápida para quando a instalação para. Em cada caso, depois de resolver, volte ao Claude e diga **"continua a instalação"**; se você fechou o terminal, abra outro, digite `claude` e cole de novo o pedido de instalação. Ele retoma de onde parou e não refaz o que já está pronto.

## "A conta ainda não tem acesso"

A instalação confere no GitHub se a sua conta foi liberada. Sem isso, ela para e não baixa o produto.

1. Envie o seu usuário do GitHub pelo formulário que fica na área de membros, embaixo da aula que ensina a criar a conta do GitHub.
2. Você recebe um e-mail avisando que o pedido entrou. O GitHub limita quantos convites saem por dia; quando o seu sair, chega outro e-mail.
3. Abra o convite e clique em **Join BLACK UNLEASHED**, com a mesma conta do GitHub que você informou. O convite vale por 7 dias.
4. Volte ao Claude e diga "continua a instalação".

Entrou no GitHub com outra conta? No terminal, rode `gh auth logout` e peça ao Claude para continuar: ele abre o login de novo.

## "A instalação com a conta não pode ser feita neste computador"

Fale com o suporte (blackunleashed.nexacosintelligence.com/suporte) e informe a sua conta do GitHub. É o suporte que resolve esse caso.

## O login do GitHub não abre ou não termina

O Claude mostra um código de uso único e o endereço `github.com/login/device`. Abra esse endereço em qualquer navegador, entre na sua conta, digite o código e clique em Autorizar. Se o código venceu, peça ao Claude para tentar de novo: ele gera outro.

## "Não consegui baixar do GitHub"

Quase sempre é internet ou rede de empresa bloqueando o GitHub. Teste abrir `github.com` no navegador. Com a internet de volta, diga "continua a instalação".

## Mac: o Claude abre com "Not logged in" toda vez, e o navegador do login não abre

Sinais: ao abrir o Claude aparece um erro com `bash: No such file or directory`, o `/login` mostra um endereço em vez de abrir o navegador, e o login não fica guardado. Acontece quando um comando da instalação foi colado quebrado em duas linhas (texto copiado de PDF), e a janela do Terminal ficou sem enxergar os programas do sistema.

O conserto: feche essa janela do Terminal. Abra outra (Command + Espaço, digite `terminal`, Enter), digite `~/.local/bin/claude` e aperte Enter. Se ele pedir, entre na sua conta de novo e cole o pedido de instalação. Nada do que já foi instalado se perde.

## Windows: instalei e o terminal não acha o programa

A instalação enxerga na hora a ferramenta que acabou de instalar e segue na mesma conversa. Se o Claude disser que não achou o programa depois de tentar duas vezes, saia do Claude (`/exit`), feche a janela do terminal, abra outra, digite `claude` e cole de novo o pedido de instalação.

## Windows: digitei `claude` e o terminal diz que não é reconhecido

O Claude Code está instalado, mas o Windows ainda não sabe onde ele mora. A instalação do BLACK UNLEASHED arruma isso sozinha; se aconteceu antes de ela terminar, cole no terminal a linha abaixo e aperte Enter. Ela abre o Claude pelo endereço completo:

```
& "$env:USERPROFILE\.local\bin\claude.exe"
```

Com o Claude aberto, cole de novo o pedido de instalação. Do próximo terminal em diante, digitar `claude` funciona.

## Windows: abriu a Microsoft Store quando rodou o Python

É normal em Windows sem o Python instalado. O Claude instala o Python e cria o comando certo; se a loja abriu, só feche a janela dela.

## Windows: `winget` não é reconhecido

O `winget` é o instalador de programas do próprio Windows. Se o Claude está aberto, diga a ele "o winget não é reconhecido": ele tenta o conserto sozinho. Se você ainda está nos comandos do terminal, tente nesta ordem; depois de cada tentativa, digite `winget --version`: se aparecer um número de versão, está resolvido.

1. Cole no PowerShell e aperte Enter: `Add-AppxPackage -RegisterByFamilyName -MainPackage Microsoft.DesktopAppInstaller_8wekyb3d8bbwe`. Se ainda não reconhecer, feche o terminal, abra de novo e teste.
2. Abra a Microsoft Store, procure **Instalador de Aplicativo** e clique em **Atualizar** (ou **Obter**). Feche o terminal, abra de novo e teste.
3. Se a loja não abre: menu Iniciar, digite `PowerShell`, clique com o botão direito em **Windows PowerShell**, escolha **Executar como administrador** e clique em **Sim**. Cole uma linha de cada vez e espere cada uma terminar (a primeira vale só para essa janela):

```
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
```

```
Install-PackageProvider -Name NuGet -Force | Out-Null
```

```
Install-Module -Name Microsoft.WinGet.Client -Force -Repository PSGallery | Out-Null
```

```
Repair-WinGetPackageManager -Force -Latest
```

Se nada resolver: aperte Windows + R, digite `winver` e aperte Enter e olhe o número depois de **Compilação do SO**. Menor que 17763: atualize o Windows e comece de novo. 17763 ou maior, erro em vermelho ou pedido de senha de outra conta: fale com o suporte e mande o print.

## Windows: "Deseja permitir que este aplicativo faça alterações?"

É o Windows pedindo confirmação para instalar uma ferramenta (Git, Node, GitHub CLI ou ffmpeg). Clique em **Sim**.

## Windows: a instalação de uma ferramenta falhou e a pergunta de permissão não apareceu

Sinais: a instalação do Git, do Node, do GitHub CLI ou do ffmpeg falha em poucos segundos, com um aviso de código de saída (em inglês, `Installer failed with exit code`), e a janela "Deseja permitir que este aplicativo faça alterações?" não apareceu. O Windows recusou o pedido de permissão sem mostrar a pergunta.

O conserto: diga ao Claude "a pergunta de permissão não apareceu". Ele abre uma janela azul do PowerShell como administrador; clique em **Sim** e espere a instalação terminar. Se a janela não abrir, faça à mão: menu Iniciar, digite `PowerShell`, clique com o botão direito em **Windows PowerShell**, escolha **Executar como administrador**, cole a linha `winget install ...` que o Claude mostrou e aperte Enter. Depois volte ao Claude e diga "continua a instalação". Se o Windows pedir a senha de outra conta e você não a tem, fale com o suporte.

## Mac: abriu uma janela da Apple pedindo para instalar "Ferramentas de Linha de Comando"

Clique em **Instalar** e espere terminar (de 5 a 15 minutos). Depois diga "continua a instalação".

## O antivírus bloqueou um download

Não desligue o antivírus. Anote o nome do arquivo que ele bloqueou e mande ao suporte.

## O Claude não achou a pasta do BLACK UNLEASHED

Ele procura a pasta `BLACK-UNLEASHED` (a que tem o arquivo `CLAUDE.md`) e o `BLACK-UNLEASHED.zip` em Documentos, na Área de Trabalho e em Downloads. Se você guardou em outro lugar, cole o caminho da pasta no chat. Windows: segure **Shift**, clique na pasta com o botão direito e escolha **Copiar como caminho**. Mac: arraste a pasta para a janela do terminal. Se você não tem mais o zip, baixe de novo na área de membros.

## Não resolveu

Suporte: blackunleashed.nexacosintelligence.com/suporte. Mande o print da mensagem que apareceu.
