# Antes de começar: o que você precisa ter

> **Resumo:** Para instalar você precisa de três coisas: um computador Mac ou Windows, uma conta do Claude com plano pago e uma conta do GitHub com o convite aceito.
> Este arquivo responde "preciso pagar o Claude?", "funciona no meu computador?" e "o que deixo pronto antes da instalação?".

## Os três requisitos

### 1. Computador

- **Mac:** macOS 13 ou mais novo. Para ver a versão: menu da maçã > Sobre Este Mac.
- **Windows:** Windows 10 ou 11.
- **Linux:** o BLACK UNLEASHED foi feito para Mac e Windows, mas já há pessoas usando no Linux. Quem quiser pode instalar; se aparecer algum problema na instalação, fale com o suporte, que acompanha o caso.
- **Celular e tablet:** não servem para instalar nem para trabalhar com a pasta.
- **Internet** durante a instalação.
- **Servidor ou computador alugado (VPS):** [A CONFIRMAR: se a instalação é atendida em servidor Windows ou em computador alugado; perguntar a quem cuida da instalação]
- **Espaço livre no disco:** [A CONFIRMAR: espaço mínimo para a instalação; o produto informa quanto a instalação baixa, cerca de 1 GB ao todo, contando o preparo do editor de vídeo (uns 400 MB) e o banco de mídia essencial (uns 570 MB), e sabe-se que o download do banco só começa com uns 1,7 GB livres; falta o mínimo para a instalação inteira] O que já se sabe: o banco de mídia pede uns 1,7 GB livres para baixar, e o editor de vídeo ocupa uns 400 MB.

### 2. Conta do Claude com plano pago

- É obrigatória e é **sua**: você assina direto com o Claude. Ela não vem junto com o BLACK UNLEASHED.
- Precisa ser plano pago (Pro ou acima). O Claude Code, que é o programa usado na instalação, não entra com a conta sem plano.
- Vários chats abertos ao mesmo tempo gastam o limite do plano mais rápido.
- O valor do plano é o que estiver no site do Claude no dia. O suporte do BLACK UNLEASHED não informa nem altera esse valor.

### 3. Conta do GitHub com o convite aceito

- É uma conta sua, criada em github.com. Serve para confirmar o seu acesso e para trazer o produto e as atualizações.
- Você envia o seu usuário do GitHub pelo formulário da área de membros e aceita o convite que chega por e-mail.
- **Sem o convite aceito, a instalação para** na hora de conferir o acesso e não baixa o produto.
- Passo a passo em `04-github-account-form-and-invite.md`.

## O que deixar pronto antes de instalar

No navegador do computador em que você vai instalar, entre nas duas contas e deixe as duas abertas:

1. **Claude:** entre em claude.ai com a conta que tem o plano pago.
2. **GitHub:** entre em github.com com a conta que você informou no formulário.
3. Confira que o convite do BLACK UNLEASHED já foi aceito.

## O aplicativo do Claude

É nele, na aba **Code**, que você trabalha depois da instalação. Ele é instalado no último passo da instalação: baixe em claude.com/download e entre com a mesma conta do plano pago.

## Quanto tempo leva

- Do pedido de instalação até a conferência final, o Claude baixa cerca de 1 GB ao todo. Conforme a internet, essa parte leva de 5 a 20 minutos.
- No Mac, se aparecer a janela da Apple pedindo para instalar as "Ferramentas de Linha de Comando", ela leva de 5 a 15 minutos.
- O download do BLACK UNLEASHED leva alguns minutos, conforme a internet.
- O preparo do editor de vídeo faz parte da instalação: baixa uns 400 MB e leva de 3 a 8 minutos.
- O banco de mídia essencial é baixado logo depois do editor: uns 570 MB.

## O que não vem no zip

- **O produto inteiro.** O zip é pequeno e traz só o instalador. O BLACK UNLEASHED chega pelo GitHub durante a instalação, depois que a sua conta é conferida.
- **O banco de mídia do editor de vídeo** (sons, trilhas e objetos). O banco essencial é baixado pela própria instalação, com a sua conta do GitHub. Os pacotes maiores, opcionais, ficam em Meus downloads, na área de membros. Veja `08-video-tools-media-bank-twin-folder.md`.

## Pode deixar para depois

Nada disto trava a instalação: ela não pede chave nenhuma. Depois, no aplicativo do Claude, aba Code, com a pasta aberta, diga **"vamos conectar as ferramentas"**. O Arquiteto liga uma por vez, com "pular" em cada uma (veja `10-keys-and-connections.md`):

- Groq (transcrição);
- Gemini (leitura da tela);
- Apify (coletas grandes);
- Meta (tráfego).

Imagem e vídeo gerados por IA paga gastam crédito por fora e só acontecem com o seu ok.

## "Ligue o Claude ao Chrome": para que serve e se é obrigatório

É o passo 4 do guia "Configurações essenciais do aplicativo do Claude", que vem antes da instalação: https://blackunleashed.nexacosintelligence.com/black-unleashed/configuracoes-essenciais-do-claude/ (em espanhol: https://blackunleashed.nexacosintelligence.com/es/black-unleashed/configuracoes-essenciais-do-claude/). A aula "Configurações essenciais" mostra o mesmo.

- **Para que serve:** é assim que o Claude usa o Chrome da pessoa, com os logins dela, para abrir um painel de anúncios, uma plataforma de vendas ou o Instagram (o Content Unleashed lê o Instagram por ele). O Claude pede aprovação site por site.
- **Como fazer:** no Chrome, abrir a página oficial https://claude.com/claude-in-chrome e instalar a extensão por ela (não procurar pelo nome na loja: há extensões parecidas que não são da Anthropic). Entrar na extensão com a mesma conta do Claude. No aplicativo do Claude: Configurações › Recursos › Onde o Claude trabalha › **Navegador preferido: Chrome (Claude in Chrome)**.
- **É obrigatório para instalar?** Não. A instalação não usa a extensão. O passo pode ser feito depois; só as tarefas que abrem sites com login dependem dele.
- **O Google Chrome em si** fica instalado no computador: o guia pede, e algumas ferramentas do produto (ex.: o gerador de carrossel) usam o Chrome do computador mesmo sem a extensão.
- **Outro navegador:** o produto é ensinado e conferido com o Google Chrome. Não há passo testado com outro navegador para esta extensão.
- **Navegador de perfis (Dolphin Anty, Multilogin, AdsPower e parecidos):** o BLACK UNLEASHED não usa esses navegadores e não há caminho testado com eles. O caminho é ter o Google Chrome comum instalado ao lado e ligar a extensão nele, só para o Claude; o navegador de perfis continua como está, para o resto do trabalho. A conexão com os anúncios da Meta não passa pela extensão: é o conector Meta Ads, dentro do aplicativo do Claude (`10-keys-and-connections.md`). Se a pessoa diz que a conta de anúncios só pode ser usada dentro do navegador de perfis, não há resposta testada: `Para humano` sim.

## No Windows: preciso ser administrador?

Não precisa abrir o terminal como administrador. Quando for preciso, o Windows pergunta sozinho ("Deseja permitir que este aplicativo faça alterações?") e você clica em **Sim**. Se o Windows pedir a senha de outra conta e você não a tem, fale com o suporte. Mais em `05-windows-problems.md`.

## O que você NÃO precisa

- Saber programar.
- Entender de GitHub: você só cria a conta, envia o formulário e aceita um convite.
- Ter chave de API para instalar.

## Cuidados

- **Pasta em Google Drive, iCloud, OneDrive ou Dropbox:** o editor de vídeo precisa dos arquivos no computador. Se a pasta ficar na nuvem, deixe o cofre e a pasta de mídia como "disponível offline", ou guarde as duas numa pasta fora da nuvem.
- **Senha é só nas páginas do Claude e do GitHub.** Nenhum passo da instalação pede senha, e você nunca cola senha no terminal nem no chat.
- **Chave de API é senha.** Cole só no terminal, quando o Claude pedir. Nunca no chat, em grupo, e-mail ou print.
- **Não envie senha, chave nem código de verificação para o suporte.**

## Perguntas ligadas

- "Posso usar em mais de um computador?" e "meu sócio ou a minha equipe pode usar?": `13-purchase-access-license-and-orquestrador.md`.
- "Nunca usei um terminal": `14-claude-screens-terminal-and-login.md`.
- O passo a passo das duas contas e do pedido de acesso também está na central de ajuda: https://blackunleashed.nexacosintelligence.com.

---
*v2.0 · terça 17/11/2027 · reescrito para a versão 10.1.4 do produto.*
*v2.1 · quarta 18/11/2027 · atualizado para a versão 10.2.6 do produto: o editor de vídeo e o banco de mídia essencial fazem parte da instalação; tempo e tamanho do download; central de ajuda.*
*v2.2 · terça 01/12/2027 · aie · seção "Ligue o Claude ao Chrome" (para que serve, se é obrigatório, outro navegador e navegador de perfis), pedido do suporte (#2064).*
*v2.3 · quarta 16/12/2027 · aie · Linux: quem quiser pode instalar e o suporte acompanha (decisão do Reges, 15/12/2027).*
