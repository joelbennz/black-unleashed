# Problemas no Windows

> **Resumo:** Os problemas mais comuns da instalação no Windows são: terminal aberto no programa errado, a pergunta de permissão que não aparece, o terminal que não enxerga uma ferramenta recém-instalada e o comando `claude` não reconhecido.
> Este arquivo lista cada sintoma com as palavras que aparecem na tela e diz o que fazer. No fim, há uma lista curta de sintomas que ainda não têm resposta conferida.

Depois de resolver qualquer caso abaixo, volte ao Claude e diga **"continua a instalação"**. Ele retoma de onde parou e não refaz o que já está pronto. Se você fechou o terminal, a frase não basta: abra o terminal (passo 3), digite `claude` e cole de novo o pedido de instalação do passo 6.

Os passos e os comandos citados aqui ("passo 3", "comando 2") são os de `03-install-step-by-step.md`.

## Antes de tudo

- Windows 10 ou 11.
- O terminal certo é o **PowerShell**. Pode abrir de qualquer lugar: não precisa estar dentro de nenhuma pasta. A linha começa com `PS`.
- Não use o Prompt de Comando (a linha começa com `C:\`, sem `PS`) nem o Windows PowerShell (x86).
- Não precisa abrir como administrador: quando for preciso, o Windows pergunta sozinho.
- Para colar no terminal: Ctrl+V. Cole um comando de cada vez e espere terminar.
- Letra pequena? No terminal, Ctrl + = (ou Ctrl + roda do mouse) aumenta, e Ctrl + - diminui.

## Pasta e terminal

### Não sei abrir o terminal

Aperte a tecla Windows, digite `terminal` e aperte Enter. No Windows 10, digite `powershell` no lugar de `terminal`.

Outros dois jeitos, que funcionam no Windows 10 e no 11:

- aperte Windows + X e escolha **Terminal** (no Windows 10, **Windows PowerShell**);
- aperte Windows + R, digite `powershell` e aperte Enter.

### "Não é a pasta do BLACK UNLEASHED", ou abri o terminal em outra pasta

O terminal não precisa estar dentro da pasta: o Claude acha a pasta `BLACK-UNLEASHED` sozinho. Isso vale também quando o "Extrair tudo" do Windows criou uma pasta por fora com o nome do zip: o cofre é a pasta `BLACK-UNLEASHED` que está **dentro** dela, a que tem o arquivo `CLAUDE.md`, e o Claude confere isso. Se a mensagem "não é a pasta do BLACK UNLEASHED" aparecer, ele acha a pasta de novo e repete o comando.

### O Claude não achou a pasta do BLACK UNLEASHED

Ele procura o zip e a pasta `BLACK-UNLEASHED` na sua pasta de usuário, em Documentos, na Área de Trabalho e em Downloads. Se você guardou em outro lugar, ele pede o endereço da pasta: segure Shift, clique com o botão direito na pasta ou no zip, escolha **Copiar como caminho** e cole na caixa do Claude. Se você não tem mais o zip, baixe de novo na área de membros.

### `irm` não é reconhecido

A janela aberta não é o PowerShell. A linha tem de começar com `PS`. Feche e volte ao passo 3. Ou digite `powershell` nessa mesma janela e aperte Enter.

### `winget` não é reconhecido

O `winget` é o instalador de programas do próprio Windows, que a instalação usa para instalar as ferramentas. Ele vem no Windows 11 e no Windows 10 da versão 1809 em diante. Em alguns computadores ele existe, mas ainda não foi ligado para a sua conta.

Tente nesta ordem. Depois de cada tentativa, digite `winget --version` e aperte Enter: se aparecer um número de versão, está resolvido. Volte ao comando 1 do passo 4.

**1. Peça ao Windows para ligar o `winget`.** No PowerShell do passo 3, cole e aperte Enter:

```
Add-AppxPackage -RegisterByFamilyName -MainPackage Microsoft.DesktopAppInstaller_8wekyb3d8bbwe
```

Se o `winget` ainda não for reconhecido, feche o terminal, abra de novo (passo 3) e teste outra vez.

**2. Atualize o Instalador de Aplicativo.** Abra a Microsoft Store, procure **Instalador de Aplicativo** e clique em **Atualizar** (ou **Obter**). O endereço direto é https://apps.microsoft.com/detail/9nblggh4nns1. Feche o terminal, abra de novo e teste.

**3. Conserte sem a loja.** Serve quando a Microsoft Store não abre ou não existe no computador. Menu Iniciar, digite `PowerShell`, clique com o botão direito em **Windows PowerShell**, escolha **Executar como administrador** e clique em **Sim**. Na janela azul, cole uma linha de cada vez e espere cada uma terminar. A primeira vale só para essa janela e não muda nada no computador:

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

Feche essa janela, abra o terminal do passo 3 e teste.

**Se nenhuma das três resolver:** aperte Windows + R, digite `winver` e aperte Enter. Olhe o número que vem depois de **Compilação do SO**. Se for menor que 17763, o `winget` não funciona nesse Windows: atualize o Windows (Configurações › Atualização e Segurança › Windows Update) e comece de novo. Se for 17763 ou maior, se alguma linha mostrou erro em vermelho ou se o Windows pediu a senha de outra conta, fale com o suporte e mande o print.

### `winget` falha com `0x8a15000f`, ou `winget source update` termina em "Cancelado"

**Sinais:** o `winget` existe (`winget --version` mostra um número), mas todo `winget install` falha com `0x8a15000f` (em inglês, `Data required by the source is missing`). O `winget source update` termina em "Cancelado".

**O que quer dizer:** a lista de programas que o `winget` guarda no computador estragou ou sumiu. Sem ela, nenhuma instalação pelo `winget` funciona. O conserto refaz essa lista.

Tente nesta ordem. Depois de cada tentativa, cole `winget show --id Git.Git -e` e aperte Enter: se aparecerem os dados do Git (versão, quem publica), está resolvido. Diga ao Claude "continua a instalação".

**1. Atualize o Instalador de Aplicativo.** Abra a Microsoft Store, procure **Instalador de Aplicativo** e clique em **Atualizar** (ou **Obter**). O endereço direto é https://apps.microsoft.com/detail/9nblggh4nns1. Feche o terminal, abra de novo e teste.

**2. Registre de novo a lista do `winget`.** Não pede administrador. No PowerShell do passo 3, cole uma linha de cada vez:

```
Add-AppxPackage -RegisterByFamilyName -MainPackage Microsoft.Winget.Source_8wekyb3d8bbwe
```

```
winget source update
```

Se ainda falhar, na mesma janela, baixe a lista de novo direto da Microsoft e atualize outra vez:

```
Add-AppxPackage -Path https://cdn.winget.microsoft.com/cache/source.msix
```

```
winget source update
```

**3. Refaça a lista como administrador.** Aqui, sim, é preciso abrir como administrador, **na sua própria conta do Windows**: o `winget` guarda a lista separada para cada conta, e o conserto feito na conta de outra pessoa não vale para a sua. Menu Iniciar, digite `PowerShell`, clique com o botão direito em **Windows PowerShell**, escolha **Executar como administrador** e clique em **Sim**. Na janela azul, cole uma linha de cada vez:

```
winget source reset --force
```

```
winget source update
```

Se o `winget` pedir para aceitar os termos, responda **Sim** (digite a letra que aparece para Sim e aperte Enter).

Feche essa janela, abra o terminal do passo 3 e teste.

**Se a janela de administrador não abrir, se ela pedir a senha de outra conta, ou se o `source.msix` der `0x80070005` (acesso negado):** veja a seção abaixo.

### A janela de administrador não abre, e a pergunta do Windows não aparece

**Sinais:** "Executar como administrador" não faz nada, ou a janela pisca e fecha, sem a pergunta "Deseja permitir que este aplicativo faça alterações?". Ou então, no lugar da pergunta, o Windows pede a senha de outra conta. Às vezes vem junto um `0x80070005` (acesso negado).

**O que quer dizer:** a sua conta do Windows não é administradora. Num computador pessoal, o Windows pede a senha de quem é o administrador. Num computador de empresa ou de escola, é comum ele recusar direto, sem perguntar nada.

**Confira duas coisas:**

1. **A sua conta é administradora?** Configurações › Contas › **Suas informações**. Embaixo do seu nome aparece **Administrador** ou **Conta padrão** (ou **Usuário padrão**).
2. **O computador é de uma empresa ou escola?** Configurações › Contas › **Acessar trabalho ou escola**. Se houver uma conta de empresa ou de escola conectada ali, o computador é gerenciado por ela.

**O que fazer:**

- **Computador de empresa ou de escola:** a instalação precisa instalar programas, e quem libera isso é a equipe de TI de lá. Peça a ela para instalar Git, GitHub CLI, Python 3.12, Node.js (versão LTS), ffmpeg e uv, ou use um computador pessoal. Não tente contornar as regras do computador da empresa.
- **Computador pessoal, com Conta padrão:** peça a quem tem a conta de administrador do computador para transformar a sua conta em administradora (na conta dela: Configurações › Contas › Outros usuários › a sua conta › **Alterar tipo de conta** › Administrador). Depois saia da sua conta e entre de novo, e faça o passo 3 da seção acima **na sua conta**. Não adianta a outra pessoa fazer o conserto na conta dela, nem digitar a senha dela na sua janela: o conserto fica valendo só para a conta dela.
- **A sua conta é Administrador e mesmo assim a janela não abre:** fale com o suporte e mande o print das duas telas acima.

## Janelas de permissão

### "Claude Code does not support 32-bit Windows"

Essa mensagem nem sempre quer dizer que o Windows é de 32 bits. O Windows tem duas entradas do PowerShell no menu Iniciar: **Windows PowerShell** e **Windows PowerShell (x86)**. A do (x86) roda em 32 bits e dá essa mensagem mesmo num computador de 64 bits. Na mesma janela em que o erro apareceu, cole e aperte Enter:

```
[Environment]::Is64BitOperatingSystem
```

- **True:** o Windows está certo. Feche essa janela, abra o **Windows PowerShell** sem o "(x86)" no nome e cole os comandos de novo, a partir do comando 1.
- **False:** o Windows é de 32 bits. O Claude Code só funciona em Windows de 64 bits; neste computador a instalação não segue. É caso de suporte humano.

Fonte: documentação oficial do Claude Code, "Troubleshoot installation and login", seção "Claude Code does not support 32-bit Windows" (https://code.claude.com/docs/en/troubleshoot-install): "The x86 entry runs as a 32-bit process and triggers this error even on a 64-bit machine." O `winget` também pode não ser reconhecido nessa janela; na janela certa, se ainda não for, veja a seção acima.

### "Deseja permitir que este aplicativo faça alterações?"

É o Windows pedindo confirmação para instalar uma ferramenta (Git, Node, GitHub CLI ou ffmpeg). Clique em **Sim**. Pode aparecer mais de uma vez, uma para cada ferramenta.

### A instalação de uma ferramenta falhou e a pergunta de permissão não apareceu

**Sinais:** a instalação do Git, do Node, do GitHub CLI ou do ffmpeg falha em poucos segundos, com um aviso de código de saída (em inglês, `Installer failed with exit code`; o texto pode vir em português), e a janela "Deseja permitir que este aplicativo faça alterações?" não apareceu. O Windows recusou o pedido de permissão sem mostrar a pergunta. Repetir a mesma linha dá o mesmo erro.

**O que fazer:**

- **Durante a instalação conduzida pelo Claude (passo 6):** diga ao Claude **"a pergunta de permissão não apareceu"**. Ele abre uma janela azul do PowerShell como administrador. Clique em **Sim** e espere a instalação terminar.
- **Se a janela não abrir, ou se foi no comando 1 do passo 4 (o do Git):** faça à mão. Menu Iniciar, digite `PowerShell`, clique com o botão direito em **Windows PowerShell**, escolha **Executar como administrador**, cole a linha `winget install ...` que falhou e aperte Enter. No aviso do Windows, clique em **Sim**. Depois volte à janela do passo 3 e siga de onde parou.
- **Se o Windows pedir a senha de outra conta** e você não a tem (a sua conta não é a administradora do computador): fale com o suporte.

## Ferramentas e comandos que o terminal não acha

A instalação confere e instala o que faltar entre Git, GitHub CLI, Python, Node e ffmpeg, pelo `winget`.

### Instalei uma ferramenta e o terminal não acha o programa

O terminal aberto ainda não enxerga o que acabou de ser instalado. Faça nesta ordem:

1. Saia do Claude: digite `/exit` e aperte Enter.
2. Feche a janela do terminal.
3. Abra outra (passo 3).
4. Digite `claude`, aperte Enter e cole de novo o pedido de instalação do passo 6.

Pode acontecer mais de uma vez durante a instalação.

Num computador sem Python, o Claude pede isso logo no começo, quando o Windows ainda pode não reconhecer o nome `claude`. Nesse ponto ele já diz o comando que abre o Claude sempre: é o comando 4 do passo 4 (veja o item abaixo).

### Digitei `claude` e o terminal diz que não é reconhecido

O Claude Code está instalado, mas o Windows ainda não sabe onde ele mora. A instalação do BLACK UNLEASHED arruma isso sozinha. Se aconteceu antes de ela terminar, cole no terminal a linha abaixo (é o comando 4 do passo 4) e aperte Enter. Ela abre o Claude pelo endereço completo:

```
& "$env:USERPROFILE\.local\bin\claude.exe"
```

Com o Claude aberto, cole de novo o pedido de instalação do passo 6. Do próximo terminal em diante, digitar `claude` funciona.

### O comando 4 não abre o Claude

O comando 2 (o que instala o Claude Code) não terminou. Enquanto baixa, ele não mostra o progresso. Cole o comando 2 de novo, espere a linha com `PS` voltar e cole o comando 4.

### Abriu a Microsoft Store quando rodou o Python

É normal em Windows sem o Python instalado. O Claude instala o Python e cria o comando certo. Só feche a janela da loja.

### Já tenho um Python no computador

A instalação usa um Python 3 que já exista no computador (versão 3.9 ou mais nova) e ignora o atalho da Microsoft Store. Se não houver um que sirva, o Claude instala o Python só para o seu usuário, sem pedir administrador. Se o Python que existe estiver numa pasta do sistema, o Claude também instala um só para o seu usuário e pede para você fechar e abrir o terminal. Esse Python do usuário é de outra versão (por exemplo, 3.13 quando o do sistema é 3.12): o Windows não aceita a mesma versão instalada duas vezes e, se isso for tentado, responde com o erro `1603` / `0x80070643` ("Failed to configure per-user MSI package"). Se você viu esse erro, não mexa no Python do sistema: siga a seção "A instalação parou no 'comando python3' com o erro 1603", logo abaixo.

### A instalação parou no "comando python3" com o erro 1603

**Sintoma:** Windows; a instalação para em "comando python3"; o Python do computador está em `C:\Program Files`; a cópia só do usuário falha com **1603 / 0x80070643** ("Failed to configure per-user MSI package"), ou o winget só atualiza o Python que já existe.

**Causa:** foi pedida a mesma versão do Python que já está instalada para todos os usuários (por exemplo, 3.12), e o Windows não aceita a mesma versão duas vezes. Não é defeito do computador.

**Saída:** instalar outra versão só para o usuário (a 3.13 quando o sistema tem a 3.12) e rodar com ela o `instalar.py python3`. Não mexer no Python que já existe. Pedido para colar no Claude, aberto no terminal:

```
Instale o Python 3.13 só para o meu usuário com winget install --id Python.Python.3.13 -e --source winget --scope user --accept-source-agreements --accept-package-agreements. Depois, com esse Python novo, pelo endereço completo dele (%LOCALAPPDATA%\Programs\Python\Python313\python.exe), rode .claude/skills/instalar-black-unleashed/scripts/instalar.py python3 na minha pasta do BLACK UNLEASHED e continue a instalação de onde parou.
```

Se o sistema tiver a 3.13, troque 3.13 por 3.12 no pedido, inclusive no endereço (`Python312`).

Da versão 10.14.2 em diante, o próprio instalador indica a versão certa. Isso só alcança quem ainda não extraiu o zip. **Quem já parou neste ponto, com a pasta extraída, usa o pedido acima; não mande atualizar nem baixar o zip de novo:** o pedido de instalação acha a pasta que já existe e segue com o instalador dela. Depois do `python3`, a instalação continua e, ao baixar o produto, já recebe a versão nova sozinha.

### O Claude diz que só tem o PowerShell, sem o Bash

Falta o Git para Windows. O Claude instala o Git e pede para você fechar e abrir o terminal e o Claude.

## Download, antivírus e rede

### O antivírus ou o navegador bloqueou um download

Não desligue o antivírus. Anote o nome do arquivo que ele bloqueou e mande ao suporte (blackunleashed.nexacosintelligence.com/suporte).

### "Não consegui baixar do GitHub"

Quase sempre é a internet, ou a rede de uma empresa bloqueando o GitHub. Teste abrir `github.com` no navegador. Com a internet de volta, diga "continua a instalação".

### "unable to get local issuer certificate"

Acontece com antivírus que conferem as conexões seguras (Avast, Kaspersky, ESET e outros): o `github.com` abre no navegador, mas a instalação, a atualização, o Orquestrador, o Content Unleashed ou o banco de mídia param com esse erro. Desde a versão 10.14.1, o Claude tenta de novo sozinho usando a lista de certificados do Windows, a mesma do navegador. Não desligue o antivírus. Se o erro apareceu na atualização, peça a atualização de novo. Se apareceu na instalação, diga "continua a instalação"; se ele voltar, baixe de novo o `BLACK-UNLEASHED.zip` da área de membros (o instalador vai dentro dele, e um zip baixado antes pode não ter essa correção) e comece a instalação por ele, numa pasta nova. Se continuar, mande ao suporte o print da mensagem e o nome do antivírus.

### A instalação ficou parada no ffmpeg

Às vezes o `winget` fica parado sem baixar o ffmpeg. Desde a versão 10.14.4, o Claude espera no máximo 10 minutos e instala o mesmo ffmpeg por outro caminho (cerca de 260 MB, direto de quem o publica), na pasta do seu usuário, sem pedir administrador. Deixe a janela aberta e espere. Se ela fechou no meio, diga "continua a instalação". Se passar de 15 minutos parada no ffmpeg, o zip pode ter sido baixado antes dessa correção: baixe de novo o `BLACK-UNLEASHED.zip` da área de membros e comece a instalação por ele, numa pasta nova.

### "Parei no meio da cópia"

Algum programa segurou um arquivo. Feche o Obsidian, pause a sincronização de nuvem dessa pasta (se houver) e diga "continua a instalação". Ele continua de onde parou.

## Conta e pastas do Windows

### O cofre está no OneDrive

Em muitos computadores com Windows, as pastas Documentos e Área de Trabalho ficam dentro do OneDrive sem a pessoa perceber. O editor de vídeo precisa dos arquivos no computador. Há dois caminhos:

- deixar a pasta do cofre e a pasta de mídia como "disponível offline"; ou
- mover as duas para uma pasta fora da nuvem (veja o item abaixo).

Na instalação, o Claude costuma propor deixar a pasta do BLACK UNLEASHED em Documentos. Se os seus Documentos ficam no OneDrive, ele propõe a sua pasta de usuário no lugar.

A conferência final mostra um aviso quando a pasta está em serviço de nuvem. Aviso não impede o uso.

### Quero mover o cofre para outra pasta ou outro disco

Leve juntas a pasta do cofre (`BLACK-UNLEASHED`) e a pasta de mídia (`BLACK-UNLEASHED-Midia`). Depois abra o aplicativo do Claude, aba Code, escolha a pasta no lugar novo, comece uma conversa nova e diga: **"movi a pasta do cofre; conserta a instalação"**. Ele refaz o preparo desta máquina e mostra a conferência de novo.

### A pasta `AppData\...\Claude` é o meu cofre?

Não. O seu cofre é a pasta `BLACK-UNLEASHED`, a que tem o arquivo `CLAUDE.md`, no lugar que o Claude informou no fim da instalação. Ao lado dela fica a pasta de mídia, `BLACK-UNLEASHED-Midia`.

### "A instalação com a conta não pode ser feita neste computador"

Fale com o suporte (blackunleashed.nexacosintelligence.com/suporte) e informe a sua conta do GitHub. É o suporte que resolve esse caso.

## Conta do GitHub

"A conta ainda não tem acesso", login do GitHub que não abre e conta errada: `04-github-account-form-and-invite.md`.

## Vídeo no Windows

Os assuntos de vídeo e da pasta de mídia estão em `08-video-tools-media-bank-twin-folder.md`.

## Sintomas que não estão nos guias

Estes sintomas apareceram em versões anteriores ou podem aparecer, e o produto publicado e os guias de instalação não trazem resposta para eles. Os que já têm saída trazem o passo aqui. Nos marcados com A CONFIRMAR, se um aluno relatar algum, peça o print e encaminhe ao suporte (blackunleashed.nexacosintelligence.com/suporte).

- **Nome de usuário do Windows com acento ou espaço.** [A CONFIRMAR: se atrapalha a instalação da versão 10]
- **WSL (Linux dentro do Windows).** A instalação pelo WSL não foi testada. Quem usa WSL já tem o Windows: instale direto nele, pelo PowerShell, seguindo os guias.
- **"A execução de scripts foi desabilitada neste sistema".** Os quatro comandos do passo 4 não esbarram nisso: esse bloqueio do Windows vale para arquivos de script, e nenhum deles abre um. Leia no erro o nome do arquivo:
  - `claude.ps1`: há neste computador uma instalação do Claude Code feita pelo npm. Abra o Claude pelo comando 4 do guia, `& "$env:USERPROFILE\.local\bin\claude.exe"`. Se ele disser que não achou o arquivo, cole antes o comando 2 do guia.
  - `npm.ps1`: digite `npm.cmd` no lugar de `npm`, no mesmo comando.
  - Outro nome: peça o print e encaminhe ao suporte.
- **Erro "EBUSY" ou "The process cannot access the file… because it is being used by another process" ao instalar o Claude Code (comando 2).** Quer dizer que outro programa está usando o arquivo que acabou de baixar: quase sempre outra janela instalando ao mesmo tempo, ou o antivírus examinando o download. Não desligue o antivírus.
  1. Feche as outras janelas do PowerShell, inclusive as que estejam com o Claude aberto, e espere alguns minutos.
  2. Cole esta linha, que apaga só a pasta de download do instalador: `Remove-Item -Recurse -Force "$env:USERPROFILE\.claude\downloads"` Se aparecer que o caminho não existe, tudo bem: siga.
  3. Cole de novo o comando 2: `irm https://claude.ai/install.ps1 | iex`
  4. Repetiu? Mande o print e o nome do antivírus ao suporte.
- **Navegador que recusa baixar o zip com aviso de vírus.** A orientação geral do produto é não desligar o antivírus e mandar o nome do arquivo ao suporte. [A CONFIRMAR: resultado do download do `BLACK-UNLEASHED.zip` no Chrome e no Edge com o Defender ligado]

## O que mandar ao suporte

1. Versão do Windows (10 ou 11).
2. Print da mensagem que apareceu.
3. O texto inteiro da **Conferência final**, se a instalação chegou até ela (para ver de novo: abra o Claude na pasta e diga "confere a instalação").
4. Nome do antivírus, se ele bloqueou algo, e o nome do arquivo bloqueado.

Nunca mande senha, chave nem código de verificação. Como tirar print: `12-problems-and-questions.md`.

---

*v2.8 · quinta 24/12/2027*
