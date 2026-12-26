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

- [A CONFIRMAR: como trocar o usuário do GitHub ligado à compra, quando a pessoa errou o nome ou perdeu a conta; hoje a orientação é falar com o suporte humano]

## Passo 3 · Os dois e-mails

1. **Pedido recebido.** Logo depois do formulário, você recebe um e-mail avisando que o pedido entrou.
2. **Convite.** O GitHub limita quantos convites saem por dia. Quando o seu sair, chega outro e-mail, com o convite.

Não é preciso enviar o formulário de novo enquanto espera.

## Passo 4 · Aceitar o convite

1. Abra o e-mail do convite. Ele vem do GitHub.
2. Clique em **Join BLACK UNLEASHED**, com a mesma conta do GitHub que você informou no formulário.
3. **O convite vale por 7 dias.**

Não achou o e-mail? Olhe o spam e as abas de promoções, no e-mail da compra e no e-mail da sua conta do GitHub.

- [A CONFIRMAR: o que fazer quando o convite venceu sem ser aceito, e onde o convite aparece dentro do site do GitHub para quem não acha o e-mail; perguntar a quem cuida do fluxo de acesso]

Só depois de aceitar o convite é que a instalação consegue baixar o produto.

## Durante a instalação: o login do GitHub

No meio da instalação, o Claude mostra um **código de uso único** e abre o navegador. Entre na **mesma conta** do GitHub que você colocou no formulário, digite o código e clique em Autorizar.

Se o navegador não abrir, abra você mesmo o endereço `github.com/login/device`, em qualquer navegador, entre na sua conta e digite o código. Se o código venceu, peça ao Claude para tentar de novo: ele gera outro.

## Problemas

### "Enviei o formulário e o convite não chegou"

1. Confira se chegou o primeiro e-mail, o que avisa que o pedido entrou. Se chegou, o pedido está na fila: o GitHub limita quantos convites saem por dia.
2. Olhe o spam e as abas de promoções.
3. Confira se o nome de usuário enviado é mesmo o seu (sem espaço, sem o @, sem o endereço inteiro).
4. Continua sem chegar: fale com o suporte (blackunleashed.nexacosintelligence.com/suporte) e informe a sua conta do GitHub. Não envie senha.

### O formulário recusou

O formulário recusa o pedido em algumas situações e, em cada uma, diz o motivo e o próximo passo. As mais comuns:

| Situação | O que fazer |
|---|---|
| Não achou compra para o e-mail | Use o **mesmo e-mail da compra**. Muita gente compra com um e-mail e tenta outro |
| A compra já tem um GitHub ligado | Alguém já enviou o formulário para essa compra (você mesmo, numa tentativa anterior). Se o usuário ligado não é o seu ou está errado, fale com o suporte |
| O usuário do GitHub não existe | O nome foi digitado diferente do que está no GitHub. Entre no seu perfil, copie o nome de usuário e envie de novo |
| A compra foi reembolsada | Veja "Pedi reembolso", abaixo |
| Pedido repetido | Siga o próximo passo que a mensagem do formulário indicar |

Continua recusando com os dados certos: fale com o suporte.

- [A CONFIRMAR: o texto exato de cada mensagem de recusa do formulário; pedir a quem cuida do formulário de acesso]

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

Se o convite tem mais de 7 dias, ele venceu: fale com o suporte para receber um novo.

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
*v2.0 · terça 17/11/2027 · reescrito para a versão 10.1.4 do produto.*
*v2.1 · terça 17/11/2027 · textos de assinatura, reembolso, outro computador e equipe aprovados pelo Reges; saem as marcas de pendente. Reembolso: perde o acesso ao produto por inteiro.*
*v2.2 · quarta 18/11/2027 · atualizado para a versão 10.2.6 do produto: retomada da instalação depois de fechar o terminal (colar o pedido de novo) e central de ajuda.*
*v2.3 · segunda 07/12/2027 · sessão de suporte · "Invitation not found" com o convite ainda válido: conta diferente aberta no navegador (caso #2097, decisão do Reges).*
