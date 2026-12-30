# Conta do GitHub, formulário e convite

> **Resumo:** Para instalar e receber atualizações você precisa de uma conta no GitHub, informada num formulário que fica na área de membros. Depois chegam dois e-mails: um avisando que o pedido entrou e outro com o convite, que vale por 7 dias.
> Este arquivo responde "por que preciso do GitHub?", "enviei o formulário e o convite não chegou", "o formulário recusou" e "o Claude disse que a minha conta ainda não tem acesso".

## Por que o GitHub

O GitHub é o lugar onde ficam guardadas as versões do BLACK UNLEASHED. A sua conta lá serve para duas coisas:

1. **confirmar o seu acesso** durante a instalação;
2. **trazer o produto e as atualizações.** O zip traz só o instalador; o BLACK UNLEASHED inteiro desce do GitHub depois que a sua conta é conferida.

Você não precisa entender de GitHub nem publicar nada. O seu acesso é só de leitura.

## Passo 1 · Criar a conta

1. Entre em github.com e crie uma conta.
2. Guarde o seu **nome de usuário** (o que aparece depois de github.com/ no seu perfil). É ele que vai no formulário.
3. Confirme o e-mail da conta quando o GitHub pedir.

Já tem conta no GitHub? Pode usar a que você tem.

O passo a passo das duas contas e do pedido de acesso também está na central de ajuda: https://blackunleashed.nexacosintelligence.com.

## Passo 2 · Enviar o formulário

O formulário fica na área de membros, embaixo da aula que ensina a criar a conta do GitHub.

Ele pede duas coisas:

1. **o e-mail da compra.** Tem de ser o mesmo e-mail que você usou para comprar;
2. **o seu nome de usuário do GitHub.**

**Uma compra, uma conta do GitHub.** O texto completo está no fim deste arquivo, em "Meu sócio ou a minha equipe pode usar?".

Errou o usuário ou perdeu a conta? Veja "Quero trocar o usuário do GitHub", abaixo.

## Passo 3 · Os dois e-mails

1. **Pedido recebido.** Logo depois do formulário, você recebe um e-mail avisando que o pedido entrou.
2. **Convite.** Alguns minutos depois, chega outro e-mail, com o convite.

Não é preciso enviar o formulário de novo enquanto espera.

## Passo 4 · Aceitar o convite

1. Abra o e-mail do convite. Ele vem do GitHub.
2. Clique em **Join BLACK UNLEASHED**, com a mesma conta do GitHub que você informou no formulário.
3. **O convite vale por 7 dias.**

Não achou o e-mail? Olhe o spam e as abas de promoções, no e-mail da compra e no e-mail da sua conta do GitHub.

Também dá para abrir o convite direto no GitHub: entre na conta que você informou no formulário e abra https://github.com/orgs/black-unleashed/invitation.

**O convite venceu?** Envie o formulário de novo, com o mesmo e-mail da compra e o mesmo usuário do GitHub, e um convite novo chega por e-mail em alguns minutos. Se não chegar, fale com o suporte.

Só depois de aceitar o convite é que a instalação consegue baixar o produto.

## Durante a instalação: o login do GitHub

No meio da instalação, o Claude mostra um **código de uso único** e abre o navegador. Entre na **mesma conta** do GitHub que você colocou no formulário, digite o código e clique em Autorizar.

Se o navegador não abrir, abra você mesmo o endereço `github.com/login/device`, em qualquer navegador, entre na sua conta e digite o código. Se o código venceu, peça ao Claude para tentar de novo: ele gera outro.

## Problemas

### "Enviei o formulário e o convite não chegou"

1. Confira se chegou o primeiro e-mail, o que avisa que o pedido entrou. Se chegou, o pedido foi recebido e o convite chega em alguns minutos, em outro e-mail.
2. Olhe o spam e as abas de promoções.
3. Confira se o nome de usuário enviado é mesmo o seu (sem espaço, sem o @, sem o endereço inteiro).
4. Continua sem chegar: fale com o suporte (blackunleashed.nexacosintelligence.com/suporte) e informe a sua conta do GitHub. Não envie senha.

### O formulário recusou

O formulário mostra o motivo e o próximo passo. As mensagens são estas:

| O que aparece | O que fazer |
|---|---|
| "Não encontramos uma compra ativa com este e-mail." | Use o **mesmo e-mail da compra**. Se comprou há poucos minutos, espere um pouco e envie de novo. A mensagem também aparece quando a compra foi reembolsada (veja "Pedi reembolso", abaixo) ou o período terminou. Se o e-mail está certo, fale com o suporte |
| "Esta compra já tem um usuário do GitHub vinculado" (com as duas primeiras letras do usuário) | Cada compra libera um usuário. Se ele não é o seu ou está errado, veja "Quero trocar o usuário do GitHub", abaixo |
| "Este usuário do GitHub já está vinculado a outra compra." | Cada usuário serve a uma compra só. Se a conta é sua e você não reconhece o vínculo, fale com o suporte |
| "Não encontramos este usuário no GitHub." | Confira o nome de usuário: é o que aparece depois de `github.com/` no seu perfil, não o e-mail. Depois envie de novo |
| "O e-mail não parece válido." | Confira o e-mail da compra e envie de novo |
| "Não foi possível liberar por aqui." | Fale com o suporte e informe o e-mail da compra |
| "Não foi possível conferir agora." | Nada foi gravado. Tente de novo em alguns minutos |

**Não é recusa:** "O seu pedido já está na fila." e "O convite já foi enviado." No primeiro caso, o convite chega por e-mail em alguns minutos. No segundo, procure o convite como explica o passo 4.

O suporte fica em blackunleashed.nexacosintelligence.com/suporte.

### Quero trocar o usuário do GitHub

O formulário não faz a troca. Escreva ao suporte **pelo e-mail da compra** e informe o seu usuário certo do GitHub. O suporte confere o pedido. Feita a troca, a conta nova substitui a anterior e recebe um convite novo.

### "A conta ainda não tem acesso" (na instalação)

A instalação confere no GitHub se a sua conta foi liberada. Sem isso, ela para e não baixa o produto.

| Causa | O que fazer |
|---|---|
| O formulário não foi enviado | Enviar o formulário (passo 2) |
| O convite ainda não chegou | Esperar o e-mail do convite |
| O convite chegou e não foi aceito | Abrir o convite e clicar em **Join BLACK UNLEASHED** (vale por 7 dias) |
| O login foi feito com outra conta do GitHub | No terminal, rode `gh auth logout` e peça ao Claude para continuar: ele abre o login de novo. Entre com a conta do formulário |

Depois de resolver, volte ao Claude e diga **"continua a instalação"**. Ele retoma de onde parou, sem refazer o que já está pronto. Se você fechou o terminal, a frase não basta: abra o terminal, abra o Claude e cole de novo o pedido de instalação (`03-install-step-by-step.md`, passo 6).

### Entrei no GitHub com a conta errada

No terminal, rode `gh auth logout` (esse comando sai da conta do GitHub neste computador). Depois peça ao Claude para continuar: ele abre o login de novo.

### "Invitation not found" ao abrir o convite

Se o convite foi enviado há menos de 7 dias, esse aviso quase sempre quer dizer que o GitHub aberto no navegador é outra conta, diferente da que foi informada no formulário, mesmo com um nome parecido.

1. Em github.com, clique na sua foto, no canto de cima, e depois em **Your profile**.
2. Veja o endereço na barra do navegador: o que vem depois de `github.com/` é o seu usuário. Tem de ser exatamente o do formulário.
3. Se for o mesmo, abra https://github.com/orgs/black-unleashed/invitation nesse mesmo navegador e clique em **Join BLACK UNLEASHED**.
4. Se for outro, saia dessa conta e entre na do formulário. Se a conta certa é a que está aberta, fale com o suporte e informe esse usuário.

Se o convite tem mais de 7 dias, ele venceu: envie o formulário de novo, com o mesmo e-mail da compra e o mesmo usuário do GitHub, e um convite novo chega por e-mail em alguns minutos. Se não chegar, fale com o suporte.

### "A instalação com a conta não pode ser feita neste computador"

Fale com o suporte (blackunleashed.nexacosintelligence.com/suporte) e informe a sua conta do GitHub. É o suporte que resolve esse caso.

### Pedi reembolso

Com o reembolso, você perde o acesso ao BLACK UNLEASHED por inteiro: ao produto, às aulas, às atualizações e a tudo o que vem com a compra. O direito de usar o produto termina com o reembolso.
Mais em `09-updates-and-right-of-use.md` e `13-purchase-access-license-and-orquestrador.md`.

### "Meu sócio ou a minha equipe pode usar?"

A compra é de uma pessoa, ligada a uma conta do GitHub. Outra pessoa precisa da própria compra.
### "O Claude está pedindo um repositório do GitHub para abrir a agência"

Isso não tem a ver com o convite. A agência é aberta pela pasta que está no seu computador: no aplicativo do Claude, aba **Code**, escolha a pasta `BLACK-UNLEASHED` e comece uma conversa nova. Detalhes em `14-claude-screens-terminal-and-login.md`.

### "O que a instalação envia? Os meus projetos vão para o GitHub?"

O seu acesso ao GitHub é só de leitura: serve para baixar o produto e as versões novas. Na instalação, o registro do computador envia a conta do GitHub, um código embaralhado do computador, o sistema e a versão. Nada mais.

---

*v2.6 · quinta 24/12/2027*
