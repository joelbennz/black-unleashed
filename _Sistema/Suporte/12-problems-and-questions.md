# Problemas do dia a dia e perguntas frequentes

> **Resumo:** Respostas curtas para o que mais acontece depois de instalado: o Claude responde genérico, os comandos não aparecem, um chat não sabe o que o outro fez, bateu o limite, sumiu um arquivo.
> Este arquivo também explica os chats por time e por projeto, como tirar um print, o que mandar ao suporte e quando chamar o suporte humano.

## Quando usar

- O BLACK UNLEASHED já está instalado e algo não sai como esperado no uso.
- A pessoa tem uma pergunta geral que não é de instalação, de compra nem de vídeo.

Problema na instalação: `03-install-step-by-step.md`, `05-windows-problems.md` e `14-claude-screens-terminal-and-login.md`.

## Problemas no dia a dia

### "O Claude respondeu genérico, sem chamar o profissional nem a skill"

A pasta escolhida na aba Code não é o cofre (a pasta do BLACK UNLEASHED, a que tem o arquivo `CLAUDE.md`), ou é uma pasta de dentro dele, como a `02-Projetos`. Escolha a pasta inteira do BLACK UNLEASHED e comece uma conversa nova.

### "Digito `/` e os comandos do BLACK UNLEASHED não aparecem"

Mesma causa: pasta errada, ou conversa aberta no modo nuvem. Confira as três coisas: aba **Code**, trabalho **neste computador** e a pasta do BLACK UNLEASHED. Depois comece uma conversa nova e digite `/` para ver as skills.

### "O Claude pede um repositório do GitHub"

A conversa abriu no modo nuvem. Abra outra, neste computador, e escolha a pasta. Veja `14-claude-screens-terminal-and-login.md`.

### "Ele pede permissão toda hora"

Primeiro, atualize: diga **"atualiza a agência"**. A partir da versão 10.18.0, a maior parte das skills abre direto, criar um negócio ou um projeto não para a cada pasta, e o Claude lê e preenche os arquivos dos seus projetos com menos paradas. Depois de atualizar, comece uma conversa nova.

Para ele parar bem menos, use o modo Automático. A partir da versão 10.19.0, abra uma conversa nova na pasta do BLACK UNLEASHED e escreva **"ligar as configurações recomendadas"**. Veja a pergunta seguinte.

Alguns pedidos continuam, e é assim mesmo: é a proteção do Claude para o que sai do comum. Quando ele pedir permissão para rodar algo, permita. Ele mostra o que vai fazer antes.

### "O que são as configurações recomendadas?" · "Como ligo o modo Automático?"

A partir da versão 10.19.0, o Claude oferece três configurações no fim da instalação e da atualização. Para pedir a qualquer momento: **"ligar as configurações recomendadas"**.

- **Modo Automático:** o Claude para bem menos para pedir permissão. Vale em todas as pastas do computador. No BLACK UNLEASHED, ele continua pedindo o seu ok antes de ativar anúncio, mudar orçamento, publicar página, enviar mensagem por um conector ou comprar, salvo o que você liberar num Mandato de Tráfego.
- **Opus mais recente:** o modelo do Claude para tarefas complexas, sempre na versão nova. Usa mais do plano. Vale só na pasta do BLACK UNLEASHED.
- **Esforço médio:** o padrão do Opus, o equilíbrio entre qualidade e uso do plano. Vale só na pasta do BLACK UNLEASHED.

**O Claude pode deixar o Automático com você.** É normal: esse modo muda as permissões dele. No aplicativo, ele mostra um comando; clique no **▷** à direita dele. Se o ▷ não aparecer, digite `!` na caixa de mensagem, cole o comando e aperte Enter. No Terminal, copie a linha inteira que ele mostrar, cole e aperte Enter. No VS Code, escolha **Auto** no seletor de modo, embaixo da caixa de mensagem.

**Só nesta pasta, pelo menu do aplicativo:** Ctrl + Shift + M (no Mac, Cmd + Shift + M) e **Automático**.

**Deu certo se** uma conversa **nova** abre em Automático. As que já estavam abertas não mudam.

**Para voltar:** diga **"voltar às minhas configurações"**. Se ligou pelo menu, volte pelo menu.

O passo a passo está na central de ajuda: https://blackunleashed.nexacosintelligence.com/black-unleashed/modo-automatico/ (também em espanhol, inglês e italiano). Na área de membros, a aula é "Deixe o Claude no modo Automático", em português, espanhol e inglês.

### "Não achei o projeto"

Diga o nome do projeto no pedido: "para o projeto `<nome>`...". Tem mais de um negócio? Diga os dois: "para o projeto `<nome>` do negócio `<negócio>`...". O nome do projeto leva uma etiqueta na frente: `P.OF-` (oferta), `P.CT-` (conteúdo) ou `P.PD-` (produto).

### "O Claude não quis criar a peça e disse que antes precisa conhecer o negócio"

É assim mesmo. Sem nenhum negócio seu criado no cofre, nenhuma peça sai. Leva uns 5 minutos: ele pergunta uma coisa por vez e cria o negócio e o projeto. Veja `06-first-day.md`.

### "Pedi a página de vendas e ele quis preencher uma ficha antes"

Página de vendas, VSL (o vídeo de vendas) e sequência de e-mails ou de mensagens só saem com a ficha do produto preenchida. Essa ficha se chama COP. Se faltar, o Claude preenche com você primeiro e escreve depois. Veja `07-daily-use-brand-and-project.md`.

### "Uma conversa não sabe o que a outra fez"

É assim mesmo: os chats não enxergam a conversa uns dos outros. O que liga tudo é a pasta do projeto, onde fica gravado o que foi aprovado. Para saber o que andou, pergunte no chat do Arquiteto: "o que a equipe entregou?".

### "Fechei o chat e perdi o rascunho"

O rascunho fica só no chat. Ele vira arquivo quando você diz "aprovado", "pode gravar" ou "salva". O que foi aprovado está gravado na pasta do projeto. Antes de trocar de chat, aprove a peça ou peça o rascunho inteiro para colar no chat novo.

### "Bati o limite do plano"

É o limite do seu plano do Claude, não do BLACK UNLEASHED. O que foi aprovado está gravado e não se perde. Vários chats abertos ao mesmo tempo gastam o limite mais rápido.

### "Perdi um arquivo" ou "ele gravou por cima"

O Claude do cofre não apaga arquivos. Onde procurar:

- **Peça ou arquivo que saiu de cena:** na pasta `_Arquivo/` do projeto, no mesmo caminho que tinha antes.
- **Arquivo que uma atualização trocou:** a cópia fica na pasta do seu usuário, em `.black-unleashed/copias/`. Dá para desfazer a atualização: veja `09-updates-and-right-of-use.md`.
- **Versões de um vídeo:** cada ajuste vira uma versão nova (`-v001`, `-v002`) na pasta `trabalho/` da peça, na pasta de mídia. A anterior fica guardada.
- **Você mesmo apagou** pelo Obsidian, pelo Finder ou pelo Explorador: olhe a Lixeira.

Peça ao Claude: "procura a versão anterior de `<arquivo>`".

### "O Obsidian ficou lento"

Pode haver vídeo ou arquivo pesado dentro do cofre. No cofre fica só texto e imagem leve; vídeo vai para a pasta de mídia, que fica ao lado do cofre. Digite `/arrumar-cofre`: ele mostra para onde vai cada arquivo solto e só move o que você aprovar. Nunca apaga nada.

### "Não vejo as pastas `.claude` e `05-Midia` no Obsidian"

É de propósito: o Obsidian do cofre vem ajustado para não mostrar essas pastas. Elas continuam no computador.

### "A tela está diferente da que apareceu na aula"

O aplicativo do Claude muda com frequência. Mande um print ao suporte dizendo em qual passo da aula você está.

## Um chat por time e por projeto

Há dois jeitos de trabalhar:

- **Um chat só, com o Arquiteto.** Ele escreve com você e chama os outros profissionais quando precisa. Para chamar o Arquiteto de propósito: `/arquiteto`.
- **Um chat para cada time em cada projeto.** Os times são Copy, Criação e Tráfego.

### Como abrir o chat de um time

Abra um chat novo e digite `/copy`, `/criacao` ou `/trafego`. Ou peça por frase: "ativar o time de Copy no projeto `<marca>` › `<projeto>`" (ou de Criação, ou de Tráfego), com o nome do seu negócio e o do projeto. Se você não disser o projeto, ele lista os seus e pergunta qual.

### "O chat sugeriu um nome. Preciso usar?"

Na primeira resposta, o chat sugere um nome no formato `<Time> · <marca> › <projeto>`, por exemplo `Copy · Clínica Aurora › Curso de Skincare`. Serve para você dar esse nome ao chat e achar depois na barra lateral.

### "Pedi uma coisa de outra área e ele fez no mesmo chat"

Está certo. Pedido pequeno de outra área, ligado à peça em curso, sai no mesmo chat. Exemplo: a imagem do anúncio que acabou de ser escrito.

### "Ele me mandou abrir outro chat"

Acontece em três casos, e ele entrega a frase pronta para colar no chat novo:

- uma frente inteira de outra área (campanha de tráfego, página completa, identidade de marca);
- qualquer gasto com anúncios;
- decisão de caminho ou de estratégia, que é do Arquiteto.

### "Pedi outro projeto e ele sugeriu outro chat"

Cada chat trabalha em um projeto só, do começo ao fim. Para outro projeto, ele sugere um chat novo e entrega a frase pronta. Se você preferir resolver no mesmo chat, ele explica o motivo uma vez. Se você insistir, ele avisa que o chat passou a ser do outro projeto e troca.

### "Fechei o chat do time. Perdi o trabalho?"

Não o que foi aprovado. Abra outro chat com a mesma frase: ele continua do que está gravado na pasta do projeto.

## Quando o Claude marca ou recusa algo na peça

- **`[INVENTADO]`:** o que você não deu e o Claude criou para completar, como uma prova num anúncio. Você decide o que fica.
- **`[INSERIR ...]`:** fato do seu negócio que falta, como preço ou condição.
- **Carrossel recusa foto da internet:** baixe a foto para o seu computador, confira a licença dela e use o arquivo.
- **Aviso de cookies na página:** ao montar a medição da página, o Claude pergunta uma vez se você quer o aviso de cookies e segue a sua resposta. Para mudar, diga a ele.
- **Imagem ou vídeo gerado por IA:** é pago e só acontece com o seu ok, com o custo dito antes.
- **Edição de vídeo:** veja `08-video-tools-media-bank-twin-folder.md`. Se o editor recusar ou falhar, mande o print ao suporte.

## Perguntas frequentes

- **Existe um site com login onde ficam os meus agentes?** Não. A agência mora no seu computador, dentro do Claude.
- **Funciona no celular?** O trabalho é no computador. Há um bônus opcional para conversar com o Arquiteto no aplicativo do Claude, longe do computador: lá ele só monta o plano e o pedido, que você leva depois para o cofre. O guia está no cofre, em `00-Comece-Aqui/Arquiteto-no-app.md`.
- **Dá para acompanhar pelo celular uma conversa que está no computador?** Dá, com o controle remoto do próprio Claude, nos planos do Pro para cima. No computador, dentro da conversa, envie `/remote-control` e aceite a confirmação. No celular, abra o aplicativo do Claude com a mesma conta, entre na aba **Code** e escolha a conversa. O trabalho continua no seu computador: deixe-o ligado, com o Claude aberto.
- **Funciona no Linux?** O produto foi feito para Mac (macOS 13 ou mais novo) e Windows 10 ou 11. No Linux já temos clientes usando, e fizemos ajustes para ele funcionar lá: pode instalar. Se tiver alguma dificuldade no Linux, entre em contato com o suporte e peça para falar com o Reges. Veja `02-before-you-start.md`.
- **Preciso pagar o Claude?** Sim, é preciso uma conta do Claude com plano pago, assinada direto com o Claude. Veja `02-before-you-start.md`.
- **Posso guardar a pasta no Google Drive, iCloud, OneDrive ou Dropbox?** O editor de vídeo precisa dos arquivos no computador. Se a pasta ficar na nuvem, deixe o cofre e a pasta de mídia como "disponível offline".
- **Posso usar em mais de um computador? E o meu sócio?** Veja `13-purchase-access-license-and-orquestrador.md`.
- **Quero o mesmo cofre em dois computadores, com os mesmos projetos.** Dá para usar em até dois computadores, com a mesma compra e a mesma conta do GitHub, um de cada vez. Só a pasta dos projetos pode ser sincronizada pela nuvem; o BLACK UNLEASHED se instala em cada computador. Outra pessoa que for usar precisa da própria compra.
- **O Claude posta no meu Instagram?** Não. Ele entrega o calendário e os posts prontos (legenda, capa e horário) e você publica.
- **O sistema tem regras prontas sobre o que posso dizer nos anúncios?** Não. Você decide e responde pelo que publica. As suas regras ficam gravadas no negócio, e o Claude segue. Veja `07-daily-use-brand-and-project.md`.
- **Posso atender vários clientes?** Sim. Cada cliente é um negócio dentro do cofre.
- **Posso revender ou repassar o sistema aos meus clientes?** Não. Veja `13-purchase-access-license-and-orquestrador.md`.
- **Posso transcrever as aulas para estudo próprio?** Pode, só para uso próprio. Não publique, não compartilhe e não use para montar outro curso.
- **O suporte pode entrar no meu computador ou na minha conta?** Não. Nunca envie senha, chave ou código de login.

## "A instalação disse que não pode ser feita neste computador"

Fale com o suporte (blackunleashed.nexacosintelligence.com/suporte) e informe a sua conta do GitHub. É o suporte que resolve esse caso. Não tente instalar de outro jeito.

## Onde tirar dúvidas

- **Dentro do cofre:** os guias ficam na pasta `00-Comece-Aqui/` (instalação, primeiro projeto, como pedir e problemas na instalação).
- **Na central de ajuda:** https://blackunleashed.nexacosintelligence.com. Tem os guias de instalação do Windows e do Mac, as contas e o acesso, os problemas da instalação, o primeiro projeto, as contas e chaves, e a pasta e o banco de mídia.
- **Pelo próprio Claude, a partir da versão 10.3.0:** quando você relata um problema ou uma dúvida de instalação, acesso, atualização ou uso, ou diz "suporte BLACK UNLEASHED", o Claude consulta esta base antes de responder, um passo por vez. O que a base não resolve (compra, reembolso, acesso que só uma pessoa libera) sai como um pedido pronto para você enviar ao suporte humano. Quem está numa versão anterior ganha isso ao atualizar.

## Como tirar um print

- **Mac:** Cmd + Shift + 4 e selecione a área. A imagem vai para a Mesa.
- **Windows:** Win + Shift + S e selecione a área. A imagem fica copiada para colar.

Antes de enviar, confira se não aparece senha, chave ou código.

## O que mandar ao suporte

1. Mac ou Windows, e a versão do sistema.
2. A versão instalada do BLACK UNLEASHED. Diga "confere a instalação" no Claude: a primeira linha da conferência traz a versão.
3. Em que passo você está (instalação, primeiro dia, vídeo, atualização).
4. O que você fez e o que apareceu, com as palavras da tela.
5. Print do erro.
6. Um assunto por pedido de ajuda. Dois problemas diferentes, dois pedidos.

## Suporte humano

Endereço: blackunleashed.nexacosintelligence.com/suporte.

Chame depois de duas tentativas sem resolver, e sempre para compra, acesso, cobrança, reembolso e Orquestrador.

- **Horário:** segunda a sexta, em horário comercial. Não prometa prazo de resposta.
- **Reembolso e compra repetida:** veja `13-purchase-access-license-and-orquestrador.md`.

---

*v2.13 · segunda 28/12/2027*
