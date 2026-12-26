# Instalação passo a passo

> **Resumo:** A instalação acontece uma vez: você baixa o zip, abre o terminal em qualquer lugar, cola os comandos do seu sistema (2 no Mac, 4 no Windows), um de cada vez, e depois o pedido de instalação. O Claude acha a pasta, faz o resto e termina com a conferência final.
> Este arquivo responde "como instalo?", "o que o Claude instala?", "como sei que deu certo?" e "o que faço se parou no meio?".

## Antes de instalar

Confira se você já tem (`02-before-you-start.md`):

1. um Mac com macOS 13 ou mais novo, ou um Windows 10 ou 11, com internet;
2. conta do Claude com plano pago (Pro ou acima);
3. conta do GitHub com o formulário enviado e o **convite aceito** (`04-github-account-form-and-invite.md`).

Sem o convite aceito, a instalação para na conferência do acesso e não baixa o produto.

Senha é só nas páginas do Claude e do GitHub. Nenhum passo da instalação pede senha, e você nunca cola senha no terminal nem no chat.

## Passo 1 · Confira as duas contas

No navegador deste computador, entre nas duas contas e deixe as duas abertas:

- **Claude:** claude.ai, com a conta que tem o plano pago.
- **GitHub:** github.com, com a conta que você informou no formulário.

## Passo 2 · Baixe o zip

1. Baixe o `BLACK-UNLEASHED.zip` na área de membros (o link também está na central de ajuda). Ele é pequeno: traz só o instalador. O BLACK UNLEASHED inteiro chega pelo GitHub no passo 6.
2. É só baixar. Não precisa extrair nem mudar o arquivo de lugar: o Claude acha o zip, extrai e combina com você onde a pasta fica, no passo 6.
3. A pasta `BLACK-UNLEASHED` que sai do zip é o seu **cofre**: é ela que você vai escolher no aplicativo do Claude todos os dias.

**Deu certo se:** o arquivo `BLACK-UNLEASHED.zip` está na sua pasta Downloads. No Mac, se o navegador abriu o zip sozinho, o que aparece lá é a pasta `BLACK-UNLEASHED`: também serve.

- Já extraiu o zip? Não tem problema: o Claude acha a pasta. No Windows, o "Extrair tudo" cria uma pasta por fora com o nome do zip; a pasta certa é a `BLACK-UNLEASHED` de dentro, a que tem o arquivo `CLAUDE.md`. O Claude confere isso sozinho.
- Se a pasta ficar no Google Drive, no iCloud, no OneDrive ou no Dropbox, deixe-a como "disponível offline". O editor de vídeo precisa dos arquivos no computador.
- [A CONFIRMAR: se nome de usuário do computador ou caminho de pasta com acento ou espaço atrapalha a instalação; não há nada sobre isso no produto publicado nem nos guias de instalação]

## Passo 3 · Abra o terminal

O terminal é a janela de comandos do computador. Pode abrir de qualquer lugar: não precisa estar dentro de nenhuma pasta.

- **Mac:** aperte Command + barra de espaço, digite `Terminal` e aperte Enter.
- **Windows 11:** aperte a tecla Windows, digite `terminal` e aperte Enter.
- **Windows 10:** aperte a tecla Windows, digite `powershell` e aperte Enter.

**Não conseguiu abrir no Windows?** Outros dois jeitos, que funcionam no Windows 10 e no 11:

- aperte Windows + X e escolha **Terminal** (no Windows 10, **Windows PowerShell**);
- aperte Windows + R, digite `powershell` e aperte Enter.

**Deu certo se:**

- **Mac:** abriu uma janela do Terminal, com uma linha esperando você digitar.
- **Windows:** a linha começa com `PS`. Se não começa com `PS`, digite `powershell` nessa mesma janela e aperte Enter.

No Windows, não use o Prompt de Comando (a linha começa com `C:\`, sem `PS`) nem o Windows PowerShell (x86). Não precisa abrir como administrador: quando for preciso, o Windows pergunta sozinho.

O jeito antigo, com o terminal aberto dentro da pasta `BLACK-UNLEASHED`, continua funcionando.

Nunca usou um terminal? Leia antes `14-claude-screens-terminal-and-login.md`.

## Passo 4 · Cole os comandos do seu sistema, um de cada vez

Os comandos estão na aula de instalação e na central de ajuda (https://blackunleashed.nexacosintelligence.com), com botão de copiar. Cole um, aperte Enter e **espere terminar** antes de colar o próximo.

Copie de onde há o botão de copiar. Texto copiado de PDF pode chegar quebrado em duas linhas e estragar a janela do terminal.

### Mac: 2 comandos

Comando 1, instala o Claude Code (o programa do Claude que roda no terminal):

```
curl -fsSL https://claude.ai/install.sh | bash
```

Espere a linha em que você digita aparecer de novo. Comando 2, abre o Claude:

```
~/.local/bin/claude
```

### Windows: 4 comandos

Comando 1, instala o Git:

```
winget install --id Git.Git -e --source winget --accept-source-agreements --accept-package-agreements
```

O Windows pergunta "Deseja permitir que este aplicativo faça alterações?": clique em **Sim**. Se ele disser que o Git já está instalado, siga para o próximo.

Comando 2, instala o Claude Code:

```
irm https://claude.ai/install.ps1 | iex
```

Enquanto baixa, ele não mostra o progresso. Espere até a linha com `PS` aparecer de novo.

Comando 3, faz esta janela enxergar o Git:

```
$env:Path = $env:Path + ';' + $env:ProgramFiles + '\Git\cmd'
```

Não aparece nada na tela. É o normal.

Comando 4, abre o Claude:

```
& "$env:USERPROFILE\.local\bin\claude.exe"
```

**Deu certo se:** apareceu a tela de boas-vindas do Claude Code, pedindo para escolher o tema ou entrar na conta.

## Passo 5 · Entre na conta do Claude e confie na pasta

1. Escolha o tema (as cores).
2. Se ele perguntar como você quer entrar, escolha a conta do Claude com assinatura (a do plano pago).
3. O login abre no navegador. Entre com a conta do Claude do passo 1 e autorize.
4. De volta ao terminal, o Claude pergunta se você confia nos arquivos da pasta em que ele abriu. Responda que sim. Se você abriu o terminal em qualquer lugar, a pasta que ele mostra aqui é a sua pasta de usuário, e não a do BLACK UNLEASHED: é o esperado.

No Mac, se o sistema perguntar, neste passo ou no próximo, se o Terminal pode acessar uma pasta sua, como Documentos, Mesa ou Downloads, clique em **Permitir**.

**Deu certo se:** o Claude mostra a caixa para você escrever o seu pedido.

As telas dessa primeira vez aparecem em inglês. Nenhuma é erro. Mais em `14-claude-screens-terminal-and-login.md`.

## Passo 6 · Cole o pedido de instalação e acompanhe

Cole na caixa do Claude e aperte Enter:

```
Instale o BLACK UNLEASHED neste computador. Primeiro ache a pasta BLACK-UNLEASHED que eu baixei: é a que tem o arquivo CLAUDE.md e a pasta .claude/skills/instalar-black-unleashed. Se existir o arquivo .black-unleashed/pasta.txt na minha pasta de usuário, comece pela pasta escrita nele. Se não achar por ele, procure na minha pasta de usuário, em Documentos, na Área de Trabalho e em Downloads. Só se não achar a pasta, extraia o arquivo BLACK-UNLEASHED.zip numa pasta nova; se o pasta.txt existia, pergunte antes de extrair. Depois leia o arquivo .claude/skills/instalar-black-unleashed/SKILL.md dessa pasta e siga o que ele diz até a conferência final.
```

É um texto só, para começar e para retomar. Ele também está na central de ajuda, com botão de copiar.

Daqui em diante quem conduz é o Claude. Ele acha a pasta que você baixou, diz o que vai instalar e para que serve, pede o seu ok e roda um passo por vez. Em ordem:

| O que o Claude faz | O que você faz |
|---|---|
| Acha a pasta `BLACK-UNLEASHED` (ou o zip, e extrai), diz onde achou e pergunta onde deixá-la | Responder que sim, ou dizer em que lugar você prefere. Ele costuma propor Documentos. Se os seus Documentos ficam na nuvem (no Windows, é comum ficarem no OneDrive), ele propõe a sua pasta de usuário. **Mac:** se o sistema perguntar se o Terminal pode acessar Documentos, Mesa ou Downloads, clique em **Permitir** |
| Confere e instala as ferramentas que faltam: Git, GitHub CLI, Python, Node e ffmpeg (e o `uv`, que monta o editor de vídeo) | Quando ele pedir permissão para rodar algo, escolha **Sim**. Ele pede várias vezes, e é o normal. Não escolha a opção que diz para não perguntar de novo: ela deixa uma permissão permanente gravada no seu computador. **Windows:** na pergunta "Deseja permitir que este aplicativo faça alterações?", clique em **Sim**. **Mac:** se abrir a janela da Apple pedindo as "Ferramentas de Linha de Comando", clique em **Instalar** e espere |
| Conduz o login do GitHub: mostra um código de uso único e abre o navegador | Entrar na **mesma conta do GitHub** que você informou no formulário, digitar o código e autorizar |
| Confere o seu acesso | Nada. Se a conta ainda não tem acesso, ele para aqui e não baixa nada (veja abaixo) |
| Baixa o BLACK UNLEASHED do GitHub para a pasta | Esperar. Leva alguns minutos, conforme a internet |
| Pergunta o seu nome e cria a pasta de mídia ao lado do cofre | Responder o nome, uma vez |
| Prepara o editor de vídeo, sem perguntar: baixa uns 400 MB e leva de 3 a 8 minutos | Esperar. É a parte mais demorada, e a tela pode ficar um tempo sem novidade. Não feche o terminal |
| Baixa o banco de mídia essencial, uns 570 MB, com a sua conta do GitHub | Esperar. A tela mostra quanto já baixou. Não feche o terminal. Se a internet cair, é só continuar: ele retoma de onde parou |
| Mostra a **Conferência final** | Ler a lista e a última linha |

Nessa etapa, a instalação registra este computador para a sua conta. Ela envia a conta do GitHub, um código embaralhado do computador, o sistema e a versão. Nada mais.

O Claude anota onde a pasta ficou no arquivo `.black-unleashed/pasta.txt`, na sua pasta de usuário. É por essa anotação que ele acha a pasta nas próximas vezes.

Se o preparo do editor de vídeo ou o download do banco de mídia falhar duas vezes, a instalação segue e a conferência mostra o item como aviso. O que fazer depois: `08-video-tools-media-bank-twin-folder.md`.

### Quando o Claude pedir para fechar e abrir o terminal

Pode acontecer mais de uma vez: o terminal aberto ainda não enxerga uma ferramenta que acabou de ser instalada. Faça nesta ordem:

1. Digite `/exit` e aperte Enter.
2. Feche a janela do terminal.
3. Abra o terminal de novo (passo 3).
4. Abra o Claude: no **Mac**, cole o comando 2 do passo 4; no **Windows**, digite `claude` e aperte Enter (se aparecer que `claude` não é reconhecido, cole o comando 4 do passo 4).
5. Cole de novo **o mesmo pedido de instalação** deste passo e aperte Enter.

Ele acha a pasta sozinho, retoma de onde parou e não refaz o que já está pronto. A frase "continua a instalação" só vale dentro da mesma conversa: depois de fechar o terminal, cole o pedido de novo.

No Windows sem Python, o Claude pede para fechar e abrir o terminal logo no começo. Nesse ponto ele já diz o comando que abre o Claude mesmo que o Windows ainda não reconheça o nome `claude`: é o comando 4 do passo 4.

## Passo 7 · Como saber que deu certo

- A última mensagem da instalação tem o título **Conferência final** e a lista inteira. A última linha diz **RESULTADO: TUDO CERTO**.
- Cada item da lista aparece como `ok`, `falta`, `aviso` ou `info`:
  - `falta` precisa ser resolvido. A seta embaixo do item diz o que fazer.
  - `aviso` não impede o uso. O esperado é o editor de vídeo e o banco de mídia aparecerem como `ok`. Se um deles vier como aviso, veja `08-video-tools-media-bank-twin-folder.md`.
  - `info` é só informação (por exemplo, o banco premium, que é opcional).
- Existe uma pasta de mídia ao lado do cofre: `BLACK-UNLEASHED-Midia`.
- Depois da lista, o Claude informa em que pasta o BLACK UNLEASHED ficou.

**Para ver a conferência de novo, em qualquer dia:** no aplicativo do Claude, aba **Code**, com a pasta `BLACK-UNLEASHED` escolhida, diga **confere a instalação**.

## Passo 8 · Abra no aplicativo do Claude

1. Feche o terminal.
2. Instale o aplicativo do Claude, em claude.com/download, e entre com a mesma conta.
3. Abra a aba **Code**, escolha a pasta `BLACK-UNLEASHED` que o Claude informou no fim da instalação e comece uma conversa nova.
4. Digite `/` na caixa de mensagem.

**Deu certo se:** aparece a lista de skills do BLACK UNLEASHED, como `/novo-projeto` e `/guardar-resultado`.

Escolha a pasta `BLACK-UNLEASHED` inteira. Se você abrir uma pasta de dentro (por exemplo, `02-Projetos`), o Claude não acha as regras do cofre nem lista as skills.

Próximo passo: `06-first-day.md`.

## Onde ficou cada coisa

- **O cofre** (a pasta `BLACK-UNLEASHED`, no lugar que o Claude informou no fim da instalação): o Arquiteto, os 14 profissionais, as skills e os seus projetos. Só texto.
- **A pasta de mídia** (`BLACK-UNLEASHED-Midia`, ao lado do cofre): vídeos e arquivos pesados, e o banco de mídia essencial, em `Bancos/Banco-Estudio` e `Bancos/Banco-Premium`. Veja `08-video-tools-media-bank-twin-folder.md`.
- **Na pasta do seu usuário:** `.black-unleashed`, com o registro do seu acesso, a anotação de onde a pasta ficou (`pasta.txt`), o download das atualizações e a cópia do que cada atualização trocou.
- **As ferramentas** que a instalação precisou instalar ficam onde cada uma mora. O Claude diz quais são antes de instalar.

## Se algo não saiu como esperado

Em cada caso, depois de resolver, volte ao Claude e diga **"continua a instalação"**. Se você fechou o terminal, a frase não basta: abra o terminal (passo 3), abra o Claude (Mac: comando 2 do passo 4; Windows: `claude`, ou o comando 4) e cole de novo o pedido de instalação do passo 6.

A central de ajuda traz estes mesmos casos, com os comandos prontos para copiar: https://blackunleashed.nexacosintelligence.com.

### Parou no meio: fechei a janela, caiu a internet ou o computador desligou

Abra o terminal (passo 3), abra o Claude (Mac: comando 2 do passo 4; Windows: `claude`, ou o comando 4) e cole de novo o pedido de instalação do passo 6. Ele acha a pasta e retoma de onde parou. Um download que parou no meio é refeito; o que terminou não desce outra vez.

### A correção saiu numa versão nova, mas a minha instalação parou antes de baixar o produto

Quem já extraiu o zip e parou antes de o produto descer do GitHub continua com o instalador da pasta extraída: colar o pedido de novo, ou baixar o zip de novo, **não** traz o instalador novo. Primeiro, use a saída manual do problema, se a base tiver uma (por exemplo, o Python no Windows, em `05-windows-problems.md`).

Só quando não houver saída manual e a correção estiver apenas na versão nova, e **só se a pasta não tiver o arquivo `_Sistema/manifesto.json`** (sinal de que o produto ainda não desceu e a pasta tem só o que veio no zip):

1. Renomeie a pasta `BLACK-UNLEASHED` para um nome que não comece assim (por exemplo, `AM-antigo`). A busca do pedido de instalação deixa de achá-la, e nada se perde.
2. Baixe o zip de novo na área de membros.
3. Cole o mesmo pedido de instalação do passo 6. Se o Claude perguntar se pode extrair o zip, responda que sim.

**Nunca** faça isso numa pasta que já tem `_Sistema/manifesto.json`: ali está o trabalho da pessoa, e o caminho certo é a atualização.

### A conferência final não apareceu, ou fechei o terminal antes

Abra o terminal (passo 3), abra o Claude (Mac: comando 2 do passo 4; Windows: `claude`, ou o comando 4) e cole de novo o pedido de instalação do passo 6. O Claude não refaz o que já está pronto e chega à conferência final. Se a instalação já tinha terminado, também serve abrir a pasta no aplicativo do Claude, aba **Code**, e dizer **confere a instalação**.

### Algum item apareceu como "falta"

Leia a linha e a seta embaixo dela: ela diz o que faltou e o que fazer. Diga ao Claude **continua a instalação** (ou **conserta a instalação**). Nada é copiado por cima do que é seu e nada é apagado: só se refaz o que faltou.

### Parece travado

Algumas etapas ficam um tempo sem mostrar nada. Espere antes de fechar:

- **Windows, comando 2 (Claude Code):** não mostra o progresso enquanto baixa. Espere a linha com `PS` voltar.
- **Mac, janela "Ferramentas de Linha de Comando":** de 5 a 15 minutos.
- **Download do BLACK UNLEASHED:** alguns minutos, conforme a internet.
- **Preparo do editor de vídeo:** baixa uns 400 MB e leva de 3 a 8 minutos.
- **Download do banco de mídia essencial:** uns 570 MB. A tela mostra quanto já baixou.

### "A conta ainda não tem acesso"

A instalação confere no GitHub se a sua conta foi liberada. Sem isso, ela para e não baixa o produto. Causas mais comuns: o formulário não foi enviado, o convite ainda não chegou ou não foi aceito, ou o login foi feito com outra conta do GitHub. O que fazer em cada caso: `04-github-account-form-and-invite.md`.

### O login do GitHub não abre ou não termina

O Claude mostra um código de uso único e o endereço `github.com/login/device`. Abra esse endereço em qualquer navegador, entre na sua conta, digite o código e clique em Autorizar. Se o código venceu, peça ao Claude para tentar de novo: ele gera outro.

### "Não consegui baixar do GitHub"

Quase sempre é a internet, ou a rede de uma empresa bloqueando o GitHub. Teste abrir `github.com` no navegador. Com a internet de volta, diga "continua a instalação".

### "Parei no meio da cópia"

Algum programa segurou um arquivo. Feche o Obsidian, pause a sincronização de nuvem dessa pasta (se houver) e diga "continua a instalação". Ele continua de onde parou.

### "Não é a pasta do BLACK UNLEASHED"

Um comando rodou fora da pasta do cofre (a pasta `BLACK-UNLEASHED` que tem o arquivo `CLAUDE.md`). Você não precisa fazer nada: o Claude acha a pasta de novo e repete o comando. No Windows, o "Extrair tudo" cria uma pasta por fora com o nome do zip: a certa é a que está dentro dela, e o Claude confere isso sozinho. Se ele não achar a pasta, veja o item abaixo.

### O Claude não achou a pasta do BLACK UNLEASHED

Ele procura o zip e a pasta `BLACK-UNLEASHED` na sua pasta de usuário, em Documentos, na Área de Trabalho e em Downloads. Se você guardou em outro lugar, ele pede o endereço da pasta. Para copiar o endereço:

- **Windows:** segure Shift, clique com o botão direito na pasta ou no zip e escolha **Copiar como caminho**. Cole na caixa do Claude.
- **Mac:** arraste a pasta ou o zip para dentro da janela do Terminal. O endereço aparece sozinho na caixa do Claude.

Se você ainda não baixou o zip, ou não o tem mais, baixe na área de membros (passo 2).

### "A instalação com a conta não pode ser feita neste computador"

Fale com o suporte (blackunleashed.nexacosintelligence.com/suporte) e informe a sua conta do GitHub. É o suporte que resolve esse caso. Não adianta rodar a instalação de novo.

### Mac · `command not found: claude`

O Claude Code está instalado, mas esta janela do Terminal ainda não sabe onde ele mora. Cole o comando 2 do passo 4: ele abre o Claude pelo endereço completo. Se o comando 2 der erro, o comando 1 não terminou: cole o comando 1 de novo, espere a linha voltar e cole o comando 2.

### Mac · o Claude abre com "Not logged in" toda vez, ou o navegador do login não abre

Sinais: ao abrir o Claude aparece um erro com `bash: No such file or directory`, o login mostra um endereço em vez de abrir o navegador, e o login não fica guardado. Acontece quando um comando foi colado quebrado em duas linhas (texto copiado de PDF), e aquela janela do Terminal ficou sem enxergar os programas do Mac.

O conserto: feche essa janela do Terminal. Abra outra (passo 3) e cole o comando 2 do passo 4. Se ele pedir, entre na sua conta de novo. Depois cole de novo o pedido de instalação do passo 6. Nada do que já foi instalado se perde. Mais em `14-claude-screens-terminal-and-login.md`.

### Mac · janela da Apple pedindo para instalar "Ferramentas de Linha de Comando"

Clique em **Instalar** e espere terminar (de 5 a 15 minutos). Depois diga ao Claude "continua a instalação".

### Mac · instalei uma ferramenta e o Terminal não acha o programa

O Terminal aberto ainda não enxerga o que acabou de ser instalado. Saia do Claude com `/exit`, feche a janela, abra outra (passo 3), cole o comando 2 do passo 4 e cole de novo o pedido de instalação do passo 6.

### Mac · o sistema perguntou se o Terminal pode acessar Documentos, Mesa ou Downloads

Clique em **Permitir**. É assim que o Claude acha o zip que você baixou.

Se você clicou em **Não Permitir**, o Claude não enxerga essas pastas. Abra os Ajustes do Sistema, entre em Privacidade e Segurança, depois em Arquivos e Pastas, e ligue as pastas na linha do Terminal. Feche o Terminal, abra de novo (passo 3), cole o comando 2 do passo 4 e cole o pedido de instalação outra vez.

### O antivírus bloqueou um download

Não desligue o antivírus. Anote o nome do arquivo que ele bloqueou e mande ao suporte.

### Windows

Os problemas de instalação do Windows têm arquivo próprio: `05-windows-problems.md`.

## Instalar em outro computador, ou troquei de computador

No computador novo, faça a instalação inteira: o registro de instalação é de cada computador.

Pode instalar no seu outro computador, com a mesma conta do GitHub: é só repetir a instalação nele. Se a instalação disser que não pode ser feita naquele computador, fale com o suporte e informe a sua conta do GitHub.
Mais sobre isso em `13-purchase-access-license-and-orquestrador.md`.

## Reinstalar ou consertar

No aplicativo do Claude, aba **Code**, com a pasta `BLACK-UNLEASHED` escolhida, diga **confere a instalação**. Nada é copiado por cima do que é seu e nada é apagado: só se refaz o que faltou.

## Mudei a pasta de lugar

Leve juntas a pasta do cofre e a pasta de mídia. Depois abra o Claude na pasta nova e diga: **"movi a pasta do cofre; conserta a instalação"**. Ele refaz o preparo desta máquina e mostra a conferência de novo.

## O que mandar ao suporte

- O print da mensagem que apareceu na tela.
- O texto inteiro da **Conferência final** (para ver de novo: "confere a instalação").
- O seu sistema (Mac ou Windows, e a versão).

Nunca mande senha, chave nem código de verificação. Suporte: blackunleashed.nexacosintelligence.com/suporte. Como tirar print: `12-problems-and-questions.md`.

## Depois da instalação, preciso do terminal de novo?

Não para o trabalho do dia a dia: ele acontece no aplicativo do Claude, aba Code. O terminal volta em casos pontuais, como colar uma chave quando o Claude pedir (`10-keys-and-connections.md`).

---
*v2.0 · terça 17/11/2027 · reescrito para a versão 10.1.4 do produto.*
*v2.1 · terça 17/11/2027 · textos de assinatura, reembolso, outro computador e equipe aprovados pelo Reges; saem as marcas de pendente.*
*v2.2 · quarta 18/11/2027 · atualizado para a versão 10.2.6 do produto: instalação aberta de qualquer lugar (o zip só se baixa, pedido de instalação novo, retomada colando o mesmo pedido), editor de vídeo e banco de mídia essencial na instalação, comando do `claude` no Windows e central de ajuda.*
*v2.3 · quarta 02/12/2027 · sessão de suporte · entrada nova: correção que saiu numa versão nova não alcança quem parou antes de baixar o produto; saída manual primeiro, e o caminho de renomear a pasta só sem `_Sistema/manifesto.json` (receita do aie, 14:43).*
