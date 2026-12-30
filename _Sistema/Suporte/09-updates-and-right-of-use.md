# Atualizações e direito de uso

> **Resumo:** As versões novas chegam pela sua conta do GitHub. O Claude avisa quando há versão nova, mostra o que muda e só atualiza com o seu ok; dá para desfazer. Os seus projetos nunca entram na atualização. As respostas sobre cancelamento, fim da assinatura e reembolso estão na seção própria, mais abaixo.
> Este arquivo responde "como atualizo?", "tem atualização?", "a atualização vai apagar os meus projetos?", "como desfaço uma atualização?", "cancelei, perco o acesso?" e "minha assinatura terminou, e agora?".

## Como a atualização chega

Não há arquivo de atualização para baixar. As versões novas chegam direto pela sua conta do GitHub, a mesma do formulário e do convite.

- **O Claude confere sozinho.** Se houver versão nova, ele atende o seu pedido e, no fim, pergunta se você quer atualizar. A pergunta aparece no máximo uma vez por dia.
- **Você decide.** "Sim" atualiza na hora. "Agora não" deixa para o dia seguinte. "Não quero esta versão" faz ele esperar a próxima.
- **Ele não atualiza sozinho.** A atualização só acontece com o seu sim ou quando você pede.
- **Na 10.18.0 e nas anteriores,** a conferência é no máximo uma vez a cada 7 dias, e o Claude avisa em uma linha.
- **Para perguntar a qualquer hora:** diga **"tem atualização?"**.
- **Para atualizar:** diga **"atualiza a agência"**.
- **Orquestrador e Content Unleashed:** se um deles está instalado e saiu versão nova dele, a mesma conferência avisa em uma linha e diz o que falar: "atualiza o Orquestrador" ou "atualiza o Content Unleashed". Também só atualiza quando você pede.

### "Apareceu que o meu Claude está desatualizado"

É um aviso que existe desde a versão 10.18.0: ele aparece na conferência da semana e no fim de uma atualização, quando o Claude do seu computador está antigo. Siga o jeito de atualizar que o próprio aviso mostra e depois comece uma conversa nova.

O BLACK UNLEASHED continua funcionando, e os seus projetos não mudam. É a atualização do Claude, não a do BLACK UNLEASHED: esta você pede com "atualiza a agência".

### Qual versão eu tenho?

Abra o Claude na pasta do BLACK UNLEASHED e diga "confere a instalação". A primeira linha da conferência traz a versão instalada.

## O que acontece quando você pede a atualização

1. O Claude baixa a versão nova para **fora** da pasta do BLACK UNLEASHED (numa pasta chamada `.black-unleashed`, na pasta do seu usuário).
2. Confere cada arquivo baixado contra a lista oficial daquela versão. Se não bater, ele para e não aplica nada.
3. Conta, em linguagem simples: de qual versão para qual, o que há de novo, quantos arquivos entram, quantos são trocados e quantos saem.
4. Se você editou algum arquivo do produto (uma skill, por exemplo) e a versão nova também muda esse arquivo, ele mostra a diferença e pergunta, um arquivo por vez: "fico com o seu ou troco pelo novo?".
5. Pede o seu ok para a atualização inteira. Sem ok, não aplica.
6. Antes de trocar, **guarda uma cópia** do que vai ser trocado, em `.black-unleashed/copias/`, na pasta do seu usuário.
7. Aplica, confere e termina dizendo o que entrou, onde está a cópia e o que ficou seu.
8. Pede para você fechar a conversa e abrir outra. É quando o Claude passa a ler as skills novas.

## Como desfazer

Diga **"desfaz a atualização"**. O Claude volta a pasta do BLACK UNLEASHED para a versão anterior, a partir da última cópia. O que é seu não muda. O banco de mídia não volta: se você já fez a atualização dele, um projeto que pede uma peça antiga pelo nome só monta na versão nova.

## O que a atualização nunca toca

| Fica como está | O que é |
|---|---|
| `02-Projetos/` | os seus negócios, projetos e peças |
| `03-Validados/` | o que você guardou como resultado e os seus playbooks |
| `04-Mercado/` | as suas pesquisas |
| `06-Dados/` | os seus números |
| `00-Entrada/` | o que você jogou lá e ainda não arrumou |
| `05-Midia/` | a pasta que explica a pasta de mídia |
| `01-Base/Cardapio/` | o catálogo visual das peças de vídeo e de página, que fica na sua marca |
| `_Sistema/config.md` | a configuração da sua instalação |
| `_Sistema/Erros-Corrigidos.md` | os aprendizados do seu uso |
| `.obsidian/` | a arrumação do seu Obsidian |
| `CLAUDE.local.md` e `.claude/settings.local.json` | os seus ajustes pessoais |
| as skills que você criou | o que você mesmo acrescentou |

A atualização também nunca apaga: arquivo que sai do produto vai para a cópia, não para o lixo. A única exceção é a atualização do banco de mídia: se você aceitar, as peças antigas saem do computador quando as novas já estão no lugar, junto com as fichas de página das versões 6 e 7, que o produto não usa mais. Ficha ou peça que você criou ou mudou fica.

## Direito de uso: como o Claude confere

- **Na instalação:** o Claude confere se a sua conta do GitHub tem acesso. Se tem, grava no seu computador um registro da instalação. Se não tem, ele para e não baixa o produto.
- **Depois:** no máximo uma vez a cada 7 dias. É a única conferência depois da instalação.
- **Sem internet na hora da conferência:** o Claude segue com o seu pedido e tenta de novo na próxima vez.
- **O registro é de cada computador.** Trocou de computador? Faça a instalação inteira no novo.

## Cancelamento, fim da assinatura e reembolso

**"Cancelei a assinatura. Perco o acesso?"**
Não na hora. A assinatura vale pelo período que você já pagou. Cancelar só impede a renovação: o acesso às aulas e às atualizações segue até o fim desse período. Antes de terminar, você recebe um e-mail de lembrete.

**"Minha assinatura terminou."**
O acesso às aulas e às atualizações é encerrado. Para voltar, basta renovar: o acesso é liberado de novo para a mesma conta do GitHub. Os seus projetos são seus e ficam no seu computador.

**"Pedi reembolso."**
Com o reembolso, você perde o acesso ao BLACK UNLEASHED por inteiro: ao produto, às aulas, às atualizações e a tudo o que vem com a compra. O direito de usar o produto termina com o reembolso.

**Para quem atende:** responda a essas três perguntas só com os textos acima, sem acrescentar nada. Pergunta sobre o que acontece com o que já está instalado no computador vai para o suporte humano.

"Posso usar em mais de um computador?" e "meu sócio ou a minha equipe pode usar?": veja `13-purchase-access-license-and-orquestrador.md`.

## Problemas

### "O Claude avisou que a minha conta não tem mais acesso às atualizações"

O aviso traz o nome da conta do GitHub que foi conferida.

1. Confira se essa é a conta que você informou no formulário. Quem tem duas contas costuma trocar sem perceber. Como trocar de conta: `04-github-account-form-and-invite.md`.
2. Confira se o convite foi aceito.
3. Se a assinatura terminou, o caminho é renovar. O aviso indica onde: blackunleashed.nexacosintelligence.com.
4. Não é nenhum desses casos: suporte humano (blackunleashed.nexacosintelligence.com/suporte), com o e-mail da compra e o usuário do GitHub.

### "Renovei e o Claude continua dizendo que não tenho acesso"

Diga "tem atualização?": ele confere o acesso na hora. Se continuar, fale com o suporte humano e informe a conta do GitHub.

### "Pedi a atualização e ele respondeu SEM ATUALIZAÇÃO"

A versão nova não foi baixada. As causas são três: sem internet, login do GitHub por fazer neste computador, ou conta sem acesso às atualizações. O Claude diz qual foi a causa. Se for o login, diga "confere a instalação". Resolva e peça de novo.

### "A versão baixada não confere com a lista dela"

O download veio incompleto ou alterado. Peça a atualização de novo. Se repetir, é caso de suporte humano.

### "Não achei a lista de arquivos do cofre"

A pasta foi instalada pelo instalador antigo, de antes deste formato. Este atualizador não serve para ela. É caso de suporte humano. Veja `11-old-install-and-migration.md`.

### "A atualização quer trocar um arquivo que eu mexi"

É a pergunta de proteção. Você escolhe: ficar com o seu ou trocar pelo novo. Se trocar, o seu fica guardado na cópia. Na dúvida, fique com o seu.

### "Depois da atualização, algo parou de funcionar"

1. Feche a conversa e abra outra, com a pasta do BLACK UNLEASHED escolhida.
2. Diga "confere a instalação" e veja se algum item aparece como falta.
3. Quer voltar atrás: diga "desfaz a atualização".
4. Continua: suporte humano, dizendo a versão de antes, a de depois e o que parou.

### "Pedi a atualização duas vezes"

Não tem problema. Na segunda, nada aparece para trocar.

### "Posso rodar a instalação de novo para atualizar?"

Não é o caminho. Para atualizar, diga "tem atualização?". Para consertar a instalação, diga "confere a instalação": nada é copiado por cima do que é seu e nada é apagado, só se refaz o que faltou.

### "Tenho um arquivo Atualizacao-AAAA-MM-DD.zip"

Esse arquivo é do formato anterior do produto. Não aplique na instalação nova. Veja `11-old-install-and-migration.md`.

---

*v2.7 · sábado 26/12/2027*
