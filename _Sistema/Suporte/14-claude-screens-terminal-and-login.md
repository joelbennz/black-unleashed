# Telas do Claude, terminal e login

> **Resumo:** Na instalação o Claude mostra algumas telas em inglês (cores, login, "confia nesta pasta?") que não são erro; quase todas se respondem com as setas do teclado e Enter.
> Este arquivo responde "nunca usei um terminal", "não consigo marcar Yes, I trust this folder", "aparece Not logged in", "aparece API Usage Billing" e "o Claude pede um repositório do GitHub".

## Quando usar

- A pessoa travou numa tela do Claude ou do terminal, antes ou durante a instalação.
- O login do Claude não fica guardado, ou o navegador do login não abre.
- No aplicativo do Claude, a agência não aparece.

## O terminal, em poucas linhas

O terminal é uma janela onde se cola um comando e se aperta Enter. Você usa na instalação, seguindo a aula.

Na instalação, o terminal pode ser aberto **em qualquer lugar**: não precisa estar dentro de nenhuma pasta.

| Sistema | Como abrir o terminal |
|---|---|
| Mac | aperte Command + barra de espaço, digite `Terminal` e aperte Enter |
| Windows 11 | aperte a tecla Windows, digite `terminal` e aperte Enter |
| Windows 10 | aperte a tecla Windows, digite `powershell` e aperte Enter |

- Não precisa extrair o zip nem procurar a pasta: o Claude acha o zip que você baixou e cuida disso. O jeito antigo, com o terminal aberto dentro da pasta `BLACK-UNLEASHED`, continua funcionando.
- **Colar:** Cmd + V no Mac; Ctrl + V ou botão direito no Windows. Depois, Enter.
- **Cole os comandos um de cada vez**, apertando Enter depois de cada um. No Mac são 2 comandos; no Windows, 4. Eles estão na aula de instalação e na central de ajuda (https://blackunleashed.nexacosintelligence.com).
- **Copie de onde há o botão de copiar.** Texto copiado de PDF pode chegar quebrado.
- No terminal, **o mouse não escolhe opções**. Use as setas do teclado e o Enter.
- A instalação no Mac não pede senha. Se o computador pedir uma, digite na janela do próprio sistema, nunca no chat.

O passo a passo completo da instalação está em `03-install-step-by-step.md`.

## Telas que aparecem na primeira vez

Na primeira vez, o Claude pede para você entrar na sua conta e confiar na pasta.

### Tela de cores ("Dark mode", "Light mode")

Não é erro. É a primeira vez do Claude no computador. Aperte **Enter** para aceitar.

### Login do Claude

O Claude abre o navegador para você entrar. Entre com a conta que tem o **plano pago** e volte ao terminal.

- Escolha a conta do Claude (a da assinatura), **não** a opção de "Console" ou de "API".
- **O navegador não abriu:** o terminal mostra um link. Copie e abra no navegador. No Mac, se isso acontece toda vez, veja o caso "Not logged in toda vez", abaixo.

### "Is this a project you created or one you trust?"

O Claude pergunta se você confia na pasta. A resposta é **Yes**.

- A pasta que aparece nessa tela é a sua pasta de usuário, e não a do BLACK UNLEASHED: é o esperado.

- A tela começa marcada em **"No, exit"**. O mouse não muda a opção.
- Aperte a **seta para baixo** (ou para cima) até **"Yes, I trust this folder"** e depois **Enter**.
- Apertou Enter em "No, exit"? O Claude fecha. É só abrir de novo.

### Pedidos de permissão

Quando o Claude pedir permissão para rodar algo, permita. Ele mostra o que vai fazer antes. Na instalação ele pede várias vezes, e é o normal. Não escolha a opção que diz para não perguntar de novo: ela deixa uma permissão permanente gravada no seu computador.

### Login do GitHub (durante a instalação)

O Claude mostra um código de uso único e o endereço `github.com/login/device`. Abra esse endereço em qualquer navegador, entre na sua conta do GitHub, digite o código e clique em Autorizar. Se o código venceu, peça ao Claude para tentar de novo: ele gera outro.

Conta do GitHub, formulário e convite: `04-github-account-form-and-invite.md`.

[A CONFIRMAR: lista das telas que aparecem, em ordem, na instalação no Mac e no Windows, com print de cada uma; olhar nos guias de instalação e na aula]

## Problemas de login

### Mac: o Claude abre com "Not logged in" toda vez, e o navegador do login não abre

**Sinais:** ao abrir o Claude aparece um erro com `bash: No such file or directory`, o `/login` mostra um endereço em vez de abrir o navegador, e o login não fica guardado.

**Causa:** um comando da instalação foi colado quebrado em duas linhas (texto copiado de PDF), e a janela do Terminal ficou sem enxergar os programas do sistema.

**O que fazer:**

1. Feche essa janela do Terminal.
2. Abra outra (Command + barra de espaço, digite `Terminal`, Enter).
3. Digite `~/.local/bin/claude` e aperte Enter.
4. Se ele pedir, entre na sua conta de novo.

Nada do que já foi instalado se perde. Depois, cole de novo o pedido de instalação (`03-install-step-by-step.md`, passo 6).

### "Not logged in" ou "login expired", mas estou logado no aplicativo

O login do aplicativo e o do terminal são separados. Dentro do Claude, no terminal, digite `/login` (com a barra), aperte Enter, entre com a conta do plano pago e volte.

### Aparece "API Usage Billing" no alto da tela

O Claude não está usando a sua assinatura; está numa conta de cobrança por uso. Digite `/login` e refaça o login escolhendo a conta do Claude com o plano pago.

### "Descobri agora que preciso pagar o Claude"

Sim, a conta do Claude com plano pago é obrigatória e é paga à parte, direto ao Claude. Veja `02-before-you-start.md`.

### "O suporte pode entrar na minha conta para terminar a instalação?"

Não. A equipe não tem acesso ao seu computador nem à sua conta. Nunca envie senha nem código de login.

## No Windows

### Digitei `claude` e o terminal diz que não é reconhecido

O Claude Code está instalado, mas o Windows ainda não sabe onde ele mora. O conserto está em `05-windows-problems.md`.

### Outros problemas do Windows

Antivírus, a janela "Deseja permitir que este aplicativo faça alterações?", ferramenta que não instala e a Microsoft Store abrindo ao rodar o Python: `05-windows-problems.md`.

## No Mac

### Abriu uma janela da Apple pedindo para instalar "Ferramentas de Linha de Comando"

Clique em **Instalar** e espere terminar (de 5 a 15 minutos). Depois diga ao Claude "continua a instalação".

### O Mac perguntou se o Terminal pode acessar Documentos, Mesa ou Downloads

Clique em **Permitir**. É assim que o Claude acha o zip que você baixou.

Se você clicou em **Não Permitir**, o Claude não enxerga essas pastas. Abra os Ajustes do Sistema, entre em Privacidade e Segurança, depois em Arquivos e Pastas, e ligue as pastas na linha do Terminal. Feche o Terminal, abra de novo, abra o Claude com `~/.local/bin/claude` e cole o pedido de instalação outra vez.

### O Terminal não acha um arquivo que está na pasta, ou aparece "Operation not permitted"

[A CONFIRMAR: se este erro e o aviso de proteção (sandbox) do Claude ainda acontecem na instalação da versão nova no Mac, e qual é o passo certo; o produto publicado não trata disso; olhar nos relatórios de teste do Mac]

Enquanto isso, mande o print ao suporte: blackunleashed.nexacosintelligence.com/suporte.

## No aplicativo do Claude

### Onde trabalhar depois de instalar

Com a instalação terminada, feche o terminal e abra o aplicativo do Claude:

1. Aba **Code** (não a aba de chat).
2. Trabalhar **neste computador**, não na nuvem.
3. Escolher a pasta do BLACK UNLEASHED, inteira.
4. Começar uma conversa nova e digitar `/` para ver as skills.

### "Digitei `/skills` e aparecem poucas" (por exemplo, 16)

O Claude foi aberto fora da pasta do BLACK UNLEASHED. Nesse caso ele mostra só as skills da sua conta do Claude. Abra uma conversa nova escolhendo a pasta do BLACK UNLEASHED, inteira, como no passo 3 acima: ali aparecem também as skills do produto, mais de cem. Vale no Mac e no Windows.

### "O Claude está pedindo um repositório do GitHub para abrir a agência"

A conversa foi aberta no **modo nuvem**. O BLACK UNLEASHED trabalha na pasta do seu computador. Abra uma conversa nova, escolha trabalhar neste computador e escolha a pasta.

Isso não tem relação com a conta do GitHub usada no formulário e no convite: aquela serve para conferir o seu acesso e trazer o produto e as atualizações.

### "Só aparece a opção de nuvem ou de repositório"

Atualize o aplicativo do Claude e abra de novo.

[A CONFIRMAR: nomes exatos das opções de trabalho neste computador e na nuvem na aba Code da versão atual do aplicativo; olhar no aplicativo do Claude e na aula de instalação]

### "Liguei uma chave e o aplicativo não enxerga"

Feche o aplicativo por completo e abra de novo (Mac: Cmd + Q; Windows: feche a janela e confira que ele saiu também da bandeja, perto do relógio). Chaves e conexões: `10-keys-and-connections.md`.

## Mandou áudio ou print e o suporte não recebeu?

Mande de novo como imagem (print) e escreva em texto o que aparece na tela. Como tirar print: `12-problems-and-questions.md`.

---
*v2.0 · terça 17/11/2027 · reescrito para a versão 10.1.4 do produto.*
*v2.1 · quarta 18/11/2027 · atualizado para a versão 10.2.6 do produto: o terminal abre em qualquer lugar, a pasta de usuário na tela de confiança, a permissão do Terminal no Mac e a retomada colando o pedido de instalação.*
*v2.2 · quinta 10/12/2027 18:22 · sessão de suporte · "Digitei /skills e aparecem poucas": o Claude aberto fora da pasta (caso visto na instalação de 10/12/2027). Ordem do Reges.*
