# Base de suporte do BLACK UNLEASHED · índice

> **Resumo:** Este índice diz qual arquivo responde cada pergunta e, pela tabela de sintomas, leva da frase que a pessoa escreve ao arquivo certo.
> Cada arquivo trata de um assunto só e pode ser lido sozinho. A base vale para a versão 10.14.4 do produto.

## Como usar esta base

1. Ache o sintoma ou a pergunta nas tabelas abaixo e abra o arquivo indicado.
2. Responda com o que está no arquivo, em linguagem simples, um passo por vez.
3. Onde o arquivo traz o marcador A CONFIRMAR, a informação ainda não está definida: diga isso à pessoa e encaminhe ao suporte humano. Não invente comando, endereço, preço nem prazo.
4. Onde um texto traz a linha PENDENTE DE APROVAÇÃO DO REGES, ele ainda não foi aprovado: não responda com ele nem mencione o marcador. Diga que esse assunto é tratado pelo suporte humano e passe o endereço.
5. Nunca peça nem aceite senha, chave ou código de login.
6. Primeiro descubra qual instalação a pessoa tem (versão anterior ou versão nova): `11-old-install-and-migration.md`.
7. Compra, acesso, cobrança, reembolso e Orquestrador são sempre assunto do suporte humano: blackunleashed.nexacosintelligence.com/suporte. Exceções, com resposta em `13-purchase-access-license-and-orquestrador.md`: trilhas ou abas com cadeado na área de membros; instalar ou atualizar o Orquestrador novo (a pessoa pede "instala o Orquestrador"), a tarefa agendada dele (o aviso de instrução que mudou e a tarefa criada fora da aba Code), o Orquestrador antigo de quem vem das versões 6 a 9 e o Content Unleashed (instalar, atualizar, começar e as mensagens de erro). O pedido de zip ao atualizar o Orquestrador tem resposta em `11-old-install-and-migration.md`.
8. A central de ajuda (https://blackunleashed.nexacosintelligence.com) traz os guias de instalação do Windows e do Mac, com os comandos e o pedido de instalação prontos para copiar. Pode mandar a pessoa a ela.

## Arquivos

| Arquivo | Perguntas que responde |
|---|---|
| `01-what-is-black-unleashed.md` | O que é o BLACK UNLEASHED? Existe um site com login? Roda no celular? Quais são as peças e qual é o caminho da compra ao uso? Tem aulas e material em espanhol, italiano ou inglês? |
| `02-before-you-start.md` | O que preciso ter antes de instalar? Preciso pagar o Claude? Funciona no meu computador? Funciona no Linux? |
| `03-install-step-by-step.md` | Como instalo? Preciso extrair o zip ou abrir o terminal dentro da pasta? Como sei que deu certo? Fechei o terminal no meio, e agora? O Claude não achou a pasta. Como vejo a conferência de novo? |
| `04-github-account-form-and-invite.md` | Por que preciso do GitHub? Como envio o formulário? O convite não chegou. Entrei com a conta errada. A minha conta não tem acesso. |
| `05-windows-problems.md` | O antivírus bloqueou. O Windows pergunta se pode fazer alterações. A pergunta de permissão não apareceu. `claude` não é reconhecido. `winget` não é reconhecido. A Microsoft Store abriu. |
| `06-first-day.md` | Instalei, e agora? Como é a primeira conversa? Por que o Claude quer conhecer o meu negócio antes de criar? |
| `07-daily-use-brand-and-project.md` | Como organizo negócios e projetos? O que é a pasta `Marca/`? Um produto pode ter logo e cores próprios? Como peço uma peça? Onde vejo o que espera por mim? Por que a página pede a ficha da oferta? |
| `08-video-tools-media-bank-twin-folder.md` | Onde coloco o vídeo? O que é a pasta de mídia? O banco de mídia vem na instalação? Não veio, e agora? Como preparo o editor de vídeo? |
| `09-updates-and-right-of-use.md` | Como atualizo? A atualização apaga os meus projetos? Dá para desfazer? Cancelei ou a assinatura terminou, e agora? |
| `10-keys-and-connections.md` | As chaves são obrigatórias? Como conecto Groq, Gemini, Apify e Meta? Colei a chave no chat, e agora? |
| `11-old-install-and-migration.md` | Qual instalação eu tenho? Vim de uma versão anterior: como passo para a nova? Vou perder os meus projetos? O que faço com a pasta antiga? |
| `12-problems-and-questions.md` | O Claude responde genérico. Os comandos não aparecem. Como funcionam os chats por time e por projeto? Bati o limite. Perdi um arquivo. Onde fica a central de ajuda? Como tiro print? Quando chamo o suporte humano? |
| `13-purchase-access-license-and-orquestrador.md` | Comprei e não recebi o acesso. Cancelei, perco o acesso? Posso usar em mais de um computador? Meu sócio pode usar? Posso revender? Como peço reembolso? Dúvidas sobre o Orquestrador e o Content Unleashed. |
| `14-claude-screens-terminal-and-login.md` | Nunca usei um terminal. Não consigo marcar "Yes, I trust this folder". "Not logged in". "API Usage Billing". O Claude pede um repositório do GitHub. O `/skills` mostra poucas. |

## Sintoma → arquivo

Montada a partir da leitura de 99 pedidos de ajuda reais (01/11 a 13/11/2027) e dos testes de instalação da versão nova. A coluna "Pedidos" mostra quantos tocaram no tema; um pedido pode aparecer em mais de um tema. "Caso novo" é o que veio com a versão nova ou apareceu nos testes dela.

### Compra, acesso e GitHub

| O que a pessoa diz ou vê | Pedidos | Arquivo |
|---|---|---|
| "Comprei e não recebi o acesso" · "Não acho as aulas" · "Só recebo links no grupo" | 9 | `13-purchase-access-license-and-orquestrador.md` |
| "Enviei o formulário e o convite não chegou" · "Recebi só o e-mail de pedido recebido" · "O convite venceu" | tema novo | `04-github-account-form-and-invite.md` |
| "A conta ainda não tem acesso" · "Entrei no GitHub com outra conta" | tema novo | `04-github-account-form-and-invite.md` |
| "A instalação com a conta não pode ser feita neste computador" | caso novo | `13-purchase-access-license-and-orquestrador.md` |
| "Cancelei a assinatura, perco o acesso?" · "Minha assinatura terminou" | tema novo | `13-purchase-access-license-and-orquestrador.md` · `09-updates-and-right-of-use.md` |
| "A conta não tem mais acesso às atualizações" | tema novo | `09-updates-and-right-of-use.md` · `13-purchase-access-license-and-orquestrador.md` |
| "É pagamento único ou assinatura?" | 1 | `13-purchase-access-license-and-orquestrador.md` |
| "Comprei duas vezes" · "Quero reembolso" | 1 | `13-purchase-access-license-and-orquestrador.md` |
| "Posso usar em mais de um computador?" · "Meu sócio pode usar?" · "Posso revender?" · "Quero me afiliar" | 4 | `13-purchase-access-license-and-orquestrador.md` |
| "Não achamos uma compra com este e-mail" · perguntas de quem ainda não comprou | 4 | `13-purchase-access-license-and-orquestrador.md` · `01-what-is-black-unleashed.md` |
| "Invitation not found" ao abrir o convite | caso novo | `04-github-account-form-and-invite.md` |
| "Tem um monte de abas com cadeado" · "As trilhas vão ser liberadas?" | caso novo | `13-purchase-access-license-and-orquestrador.md` |

### Antes de instalar e primeiras telas

| O que a pessoa diz ou vê | Pedidos | Arquivo |
|---|---|---|
| "Preciso pagar o Claude?" · "Tem como ter o plano pago sem pagar?" | 2 | `02-before-you-start.md` |
| "Nunca usei um terminal" · "Não sei abrir o PowerShell" · "Preciso abrir o terminal dentro da pasta?" | 9 | `14-claude-screens-terminal-and-login.md` |
| "Is this a project you created or one you trust?" · "Fica sempre em No, exit" · "Não consigo marcar Yes, I trust this folder" | (dentro dos 9) | `14-claude-screens-terminal-and-login.md` |
| Tela de cores, "Dark mode" | (dentro dos 9) | `14-claude-screens-terminal-and-login.md` |
| "Not logged in" · "login expired" · "API Usage Billing" | (dentro dos 9) | `14-claude-screens-terminal-and-login.md` |
| "Digitei /skills e aparecem poucas" · "Cadê as skills do produto?" | caso novo | `14-claude-screens-terminal-and-login.md` |
| Mac: "Not logged in" toda vez · o navegador do login não abre · `bash: No such file or directory` ao abrir o Claude | caso novo | `14-claude-screens-terminal-and-login.md` |
| O login do GitHub não abre ou não termina · código de uso único | caso novo | `14-claude-screens-terminal-and-login.md` |
| "O suporte pode entrar na minha conta?" | 1 | `14-claude-screens-terminal-and-login.md` |
| "Qual é o site onde coloco minha senha e vejo os agentes?" · "Dá para usar no celular?" · "Funciona no Linux?" | 7 | `01-what-is-black-unleashed.md` · `02-before-you-start.md` |
| "O Claude pede um repositório do GitHub" (modo nuvem) | 1 | `14-claude-screens-terminal-and-login.md` |
| "Ligue o Claude ao Chrome": é obrigatório? · posso pular? · uso outro navegador · navegador de perfis (Dolphin Anty, Multilogin, AdsPower) | caso novo | `02-before-you-start.md` |

### Instalação

| O que a pessoa diz ou vê | Pedidos | Arquivo |
|---|---|---|
| "Como instalo?" · "Parou no meio" · "Fechei a janela" · "Disse continua a instalação e ele não continuou" · item "falta" na conferência final · não apareceu "TUDO CERTO" | tema novo | `03-install-step-by-step.md` |
| "Preciso extrair o zip?" · "Qual é a pasta certa?" · "O Extrair tudo criou uma pasta dentro da outra" · "Onde a pasta ficou?" | caso novo | `03-install-step-by-step.md` |
| "O Claude não achou a pasta do BLACK UNLEASHED" · "Não é a pasta do BLACK UNLEASHED" | caso novo | `03-install-step-by-step.md` · `05-windows-problems.md` |
| "Onde estão os comandos e o pedido de instalação para copiar?" · "Existe uma página de ajuda?" | tema novo | `03-install-step-by-step.md` · `12-problems-and-questions.md` |
| "Não consegui baixar do GitHub" | caso novo | `03-install-step-by-step.md` |
| O antivírus bloqueou um download | 5 | `05-windows-problems.md` |
| Windows: "Deseja permitir que este aplicativo faça alterações no seu dispositivo?" | (dentro dos 9 abaixo) | `05-windows-problems.md` |
| Windows: a instalação de uma ferramenta falha em segundos e a pergunta de permissão não aparece · "Installer failed with exit code" | caso novo | `05-windows-problems.md` |
| Windows: "winget não é reconhecido" no comando 1 do passo 4 (ou "O termo 'winget' não é reconhecido") | 2 | `05-windows-problems.md` |
| Windows: "claude não é reconhecido" num terminal novo | caso novo | `05-windows-problems.md` · `14-claude-screens-terminal-and-login.md` |
| Windows: a Microsoft Store abriu ao rodar o Python | caso novo | `05-windows-problems.md` |
| Windows: erro `1603` / `0x80070643` ao instalar o Python ("Failed to configure per-user MSI package") | caso novo | `05-windows-problems.md` |
| Windows: `unable to get local issuer certificate` (antivírus que confere as conexões) | caso novo | `05-windows-problems.md` |
| Windows: a instalação ficou parada no ffmpeg | caso novo | `05-windows-problems.md` |
| Windows: Git, Node, GitHub CLI ou ffmpeg não instala · "instalei e o terminal não acha o programa" | 9 | `05-windows-problems.md` |
| Mac: janela da Apple pedindo "Ferramentas de Linha de Comando" | caso novo | `14-claude-screens-terminal-and-login.md` |
| Mac: o sistema pergunta se o Terminal pode acessar Documentos, Mesa ou Downloads | caso novo | `14-claude-screens-terminal-and-login.md` · `03-install-step-by-step.md` |
| Mac: "Operation not permitted" · o Terminal não acha o arquivo · proteção (sandbox) | 2 | `14-claude-screens-terminal-and-login.md` |
| "Posso deixar a pasta no Google Drive, iCloud, OneDrive ou Dropbox?" | tema recorrente | `12-problems-and-questions.md` |
| A correção saiu numa versão nova, mas a instalação parou antes de baixar o produto | caso novo | `03-install-step-by-step.md` |
| Windows: "Claude Code does not support 32-bit Windows" | caso novo | `05-windows-problems.md` |
| Windows: a instalação parou no "comando python3" com o erro 1603, com a pasta já extraída | caso novo | `05-windows-problems.md` |

### Uso

| O que a pessoa diz ou vê | Pedidos | Arquivo |
|---|---|---|
| "Instalei, e agora?" · "Por onde começo?" · "Que tipo de coisa eu peço?" | 1 | `06-first-day.md` |
| "O Claude disse que antes precisa conhecer o meu negócio" | caso novo | `06-first-day.md` · `12-problems-and-questions.md` |
| "O Claude respondeu genérico" · "Os comandos não aparecem" | tema recorrente | `12-problems-and-questions.md` |
| "Como organizo vários clientes?" · "Posso atender várias empresas?" · "Negócio, marca e projeto: qual a diferença?" | 1 | `07-daily-use-brand-and-project.md` |
| "Meu produto tem logo e cores diferentes do negócio" · "Tem modelo de página pronto?" | caso novo | `07-daily-use-brand-and-project.md` |
| "Pedi a página de vendas e ele quis preencher uma ficha antes" | caso novo | `07-daily-use-brand-and-project.md` · `12-problems-and-questions.md` |
| "Aprovei e a peça não mudou de pasta" · "Onde vejo o que espera por mim?" | caso novo | `07-daily-use-brand-and-project.md` |
| "Como abro o chat do time de Copy, de Criação ou de Tráfego?" · `/copy` · `/criacao` · `/trafego` · `/arquiteto` | caso novo | `12-problems-and-questions.md` |
| "O chat sugeriu um nome" · "Ele me mandou abrir outro chat" · "Pedi outro projeto e ele sugeriu outro chat" | caso novo | `12-problems-and-questions.md` |
| "Um chat não sabe o que o outro fez" · "Fechei o chat e perdi o rascunho" | caso novo | `12-problems-and-questions.md` |
| "A tela está diferente da aula" | 1 | `06-first-day.md` · `12-problems-and-questions.md` |
| "Bati o limite" | tema recorrente | `12-problems-and-questions.md` |
| "Perdi um arquivo" · "Ele gravou por cima" · "O Obsidian ficou lento" | tema recorrente | `12-problems-and-questions.md` |
| "Quero o mesmo cofre em dois computadores" | 1 | `12-problems-and-questions.md` |

### Vídeo e mídia

| O que a pessoa diz ou vê | Pedidos | Arquivo |
|---|---|---|
| "Onde coloco o vídeo?" · "O que é a pasta de mídia?" · "Onde fica o vídeo pronto?" | tema recorrente | `08-video-tools-media-bank-twin-folder.md` |
| "O Claude não enxerga a pasta de mídia" · "O Claude não consegue ler a pasta de mídia" · "leituras fora das pastas de trabalho bloqueadas" · "O /add-dir não resolve de vez" | caso novo | `08-video-tools-media-bank-twin-folder.md` |
| "O banco de mídia não veio" · "Onde baixo o banco?" · "Em qual pasta ele entra?" · "Preciso de Meus downloads para editar o primeiro vídeo?" | 6 | `08-video-tools-media-bank-twin-folder.md` |
| A conferência mostra o editor de vídeo ou o banco de mídia como aviso · "Instalei antes e o editor não foi preparado" | caso novo | `08-video-tools-media-bank-twin-folder.md` |
| O editor de vídeo recusa ou falha | 10 | `08-video-tools-media-bank-twin-folder.md` · suporte humano |
| As prévias do catálogo do Edit Unleashed ficam cinzas ou pretas | caso novo | `08-video-tools-media-bank-twin-folder.md` |

### Atualização

| O que a pessoa diz ou vê | Pedidos | Arquivo |
|---|---|---|
| "Tem atualização?" · "Como atualizo?" · "Dá para desfazer?" | tema novo | `09-updates-and-right-of-use.md` |
| "A atualização vai apagar os meus projetos?" | tema novo | `09-updates-and-right-of-use.md` |
| "Tenho um arquivo `Atualizacao-AAAA-MM-DD.zip`" · "Rodo o instalador novo por cima?" · "Qual versão vale para mim?" | 10 | `11-old-install-and-migration.md` |

### Conexões

| O que a pessoa diz ou vê | Pedidos | Arquivo |
|---|---|---|
| "Como conecto o Meta?" · "Como ligo o Groq, o Gemini ou o Apify?" · "A instalação não pediu chave" | 6 | `10-keys-and-connections.md` |
| "Colei a chave no chat" | tema recorrente | `10-keys-and-connections.md` |

### Versões anteriores

| O que a pessoa diz ou vê | Pedidos | Arquivo |
|---|---|---|
| "Instalei a versão 6, 7, 8 ou 9" · "Preciso reinstalar?" · "Como passo o meu cofre para a versão nova?" | 10 | `11-old-install-and-migration.md` |
| "O Claude não achou a lista de arquivos do cofre" ao pedir atualização | caso novo | `11-old-install-and-migration.md` |
| "Instalei a versão nova e não acho os meus projetos" · "Traz o meu trabalho da versão antiga" · "Parei no meio da conversão" · "Posso apagar a pasta antiga?" | caso novo | `11-old-install-and-migration.md` |
| "Usava o Orquestrador antigo e instalei a versão nova" | caso novo | `13-purchase-access-license-and-orquestrador.md` |
| "Pedi 'atualiza o Orquestrador' e o Claude pediu um zip" · "Ele não encontra o arquivo para atualizar" | caso novo | `11-old-install-and-migration.md` |
| "Baixei o zip de novo e o Claude diz que já está instalado" | caso novo | `11-old-install-and-migration.md` |
| Erros do instalador antigo (o zip não é achado, "Falta o Whisper local", `{{DONO}}`, banco de mídia que não instala) | vários | `11-old-install-and-migration.md` · suporte humano |

### Orquestrador

| O que a pessoa diz ou vê | Pedidos | Arquivo |
|---|---|---|
| Pergunta sobre o Orquestrador ("vem junto?", "onde compro?", "como instalo o novo?", pastas que ele diz que faltam) | vários | `13-purchase-access-license-and-orquestrador.md` |
| "O Claude avisou que a instrução da tarefa agendada mudou" · "A tarefa agendada roda e nada anda" · "Criei a tarefa no chat ou no Cowork" | caso novo | `13-purchase-access-license-and-orquestrador.md` |
| "Instala o Content Unleashed" · "A conta não tem o Content Unleashed" · "Só funciona sobre a versão 10" | caso novo | `13-purchase-access-license-and-orquestrador.md`, seção do Content Unleashed |
| Erro do painel do Orquestrador antigo ("Recovery needed", "Paperclip is offline") | vários | `13-purchase-access-license-and-orquestrador.md`, subseção de quem vem de uma versão anterior |

### Outros

| O que a pessoa diz ou vê | Pedidos | Arquivo |
|---|---|---|
| Dúvidas sobre a Talk Unleashed ou produto de turma parceira | 2 | `13-purchase-access-license-and-orquestrador.md` |
| "Posso transcrever as aulas?" | 2 | `12-problems-and-questions.md` |
| "Mandei o print e o suporte não recebeu" · "Como tiro print?" | 7 | `14-claude-screens-terminal-and-login.md` · `12-problems-and-questions.md` |

---
*v2.0 · terça 17/11/2027 · reescrito para a versão 10.1.4 do produto.*
*v2.1 · quarta 18/11/2027 · atualizado para a versão 10.2.6 do produto: versão da base, central de ajuda e as linhas de instalação, vídeo e marca que mudaram de resposta.*
*v2.2 · quarta 18/11/2027 · versão 10.3.0 do produto: a skill de suporte consulta esta base.*
*v2.3 · quarta 18/11/2027 · versão 10.4.0 do produto.*
*v2.4 · terça 24/11/2027 · versão 10.11.0 do produto: quem vem das versões 6 a 9 passa para a nova (arquivos 11 e 13). Sai junto com a publicação da 10.11.0.*
*v2.5 · segunda 07/12/2027 · versão 10.14.4 do produto e Orquestrador 2.0: a base passa a valer para a 10.14.4; linhas do pedido de zip ao atualizar o Orquestrador, do zip baixado de novo, da tarefa agendada, do Content Unleashed, do Python 1603, do erro de certificado, do ffmpeg parado e da pasta de mídia bloqueada. Sessão de suporte, a pedido do Reges.*
*v2.6 · segunda 07/12/2027 · sessão de suporte · fusão com a cópia da fila (Chrome, correção que não alcança quem parou antes do download, 32 bits, 1603 com a pasta extraída) e linhas novas: "Invitation not found", prévias do Edit Unleashed, abas com cadeado.*
*v2.7 · quinta 10/12/2027 18:22 · sessão de suporte · linha do `/skills` com poucas skills (arquivo 14). Ordem do Reges.*
