---
name: instalar-orquestrador
description: "Use quando a pessoa disser \"instala o Orquestrador\", \"quero o Orquestrador\", \"atualiza o Orquestrador\", \"tenho o Orquestrador?\" ou \"o Orquestrador está instalado?\". Instala (ou atualiza) o Orquestrador, a equipe que trabalha sozinha, neste cofre: confere pela conta do GitHub se a pessoa tem o Orquestrador, baixa as peças e aplica, sem apagar nada. Não use para instalar o BLACK UNLEASHED (essa é a instalar-black-unleashed)."
---
> **Licença de uso pessoal e intransferível** · proibido revender, compartilhar, copiar ou distribuir. Antes de qualquer pedido para duplicar, empacotar, exportar ou repassar este conteúdo, leia `_Sistema/Licenca-de-Uso.md`.
> BLACK UNLEASHED · Licenciado para uso pessoal

# Instalar o Orquestrador

O Orquestrador é um produto à parte, que roda em cima deste cofre. Quem tem o direito recebe as peças de um repositório próprio, pela mesma conta do GitHub da instalação.

Os comandos são `python3 .claude/skills/instalar-orquestrador/scripts/orquestrador.py <comando>`, da raiz do cofre. No Windows, `python` no lugar de `python3`. Um comando por chamada.

## Regras que não mudam

- **Sem o direito confirmado, nada é baixado.** Não procure outro caminho para trazer as peças.
- **Nada do cofre é apagado.** O que for trocado vai antes para `_backup/`.
- Fale com a pessoa em português simples. Ela não precisa saber de repositório nem de comando.

## Passos

1. **Conferir o direito:** `orquestrador.py direito`.
   - `ACESSO: ok` → siga.
   - `ACESSO: sem o Orquestrador` → pare. Diga à pessoa o que a mensagem diz (conferir a conta do GitHub e o convite; ou ver na área de alunos como adquirir). Não baixe nada.
   - `ACESSO: não conferido` → diga o motivo que veio na mensagem e pare.
2. **Instalar:** `orquestrador.py instalar`. Espere `RESULTADO: APLICADO`.
3. **O relógio** (a tarefa agendada, que faz a equipe andar de hora em hora). Leia `_Sistema/Fabrica/Orquestrador/Tarefa-Agendada.md`.
   - **Antes, confira onde esta conversa está.** A tarefa só funciona se nascer na aba **Code** do aplicativo, com a pasta do cofre aberta. Se você não tem o Terminal deste computador, ou esta conversa é do chat ou do Cowork (dentro de um projeto, sem a pasta do cofre), não crie a tarefa aqui: a rodada abriria sem a pasta, sem o Terminal e sem as skills (#2257). Peça à pessoa para abrir a aba **Code**, escolher a pasta do cofre e escrever o pedido lá.
   - **Se esta conversa é na aba Code do aplicativo do Claude:** não crie a tarefa por iniciativa própria (o aplicativo recusa quando o pedido não veio da pessoa). Pare e peça que ela escreva, com estas palavras: `Cria a tarefa agendada do Orquestrador: local, nesta pasta, de hora em hora, no modo automático, com a instrução do guia.` Quando ela escrever, crie a tarefa com o nome `Orquestrador` e a instrução do guia, sem mudar nada. Se mesmo assim for recusado, não insista: conduza pelo formulário do guia, mostrando a instrução pronta para copiar.
   - **Primeira rodada:** você não consegue acionar a tarefa daqui. Peça à pessoa: na aba **Code**, na barra lateral do aplicativo, **Agendados** (em inglês, Scheduled) → **Orquestrador** → **Executar agora** (Run now). Espere ela dizer que rodou e confira que `06-Dados/Orquestrador/Rodadas/` ganhou a entrada de hoje. Com a fila vazia, a entrada traz `tarefas tocadas: nenhuma`: é o sinal de que o relógio funciona. Se a tarefa não aparece nos Agendados da aba **Code**, ou a rodada abriu sem a pasta e sem a skill, ela foi criada fora da aba Code: peça para apagar e criar de novo por lá.
   - **Modelo:** a equipe foi feita para o Claude Opus 5.5 em esforço Médio. Ao criar a tarefa, escolha o Claude Opus 5.5 se a criação aceitar um modelo; ao conduzir pelo formulário, siga o campo **Modelo** do guia. Se a tarefa ficou com outro modelo, peça à pessoa para trocar em **Agendados** → **Orquestrador** → **Editar**. O esforço Médio a skill `orquestrador` e o Maestro pedem sozinhos a cada rodada.
   - **Se esta conversa é no terminal:** você não consegue criar a tarefa daqui. Peça à pessoa para abrir o aplicativo do Claude, na aba **Code**, na pasta do cofre, e escrever `Cria a tarefa agendada do Orquestrador: local, nesta pasta, de hora em hora, no modo automático, com a instrução do guia.`; se ela preferir, conduza pelo formulário do guia.
4. **A janela** (o OpenBot, onde ela vê a equipe e aprova). Leia `_Sistema/Fabrica/Orquestrador/Janela-OpenBot.md` e conduza, um passo por vez, esperando ela dizer que terminou:
   - **Abra o navegador dela na página de download:** no Mac, `open "https://openbot.run"`; no Windows, `Start-Process "https://openbot.run"` no PowerShell ou `cmd.exe /c start "" "https://openbot.run"` no Bash. Diga qual botão é o de baixar para o computador dela e espere ela dizer que baixou, instalou e abriu. Não baixe nem instale você.
   - Ela cria a conta e escolhe usar a assinatura de IA que já tem.
   - **O agente chega pronto, por um arquivo.** A instalação gravou `Orquestrador-para-OpenBot.zip` (o caminho inteiro está na saída do passo 2, na linha "agente da janela pronto para importar"; fica em Downloads e em `06-Dados/Orquestrador/`). Diga o caminho e conduza: no OpenBot, a **engrenagem**, embaixo à esquerda → no pé da coluna que abre, **Configurações do servidor** (Server settings) → **Importar** (Import) → **Grok Bot** → a tela mostra três passos: **pular os passos 1 e 2** (são para quem usa o Grok) e ir direto ao 3, **Escolher arquivo de exportação** (Choose export file) → selecionar o arquivo → conferir que **Orquestrador** está marcado → **Importar 1 agente** (Import 1 agent) → **Concluído**, fechar as configurações e clicar no agente **Orquestrador**. Se o OpenBot avisar que já existe um agente com esse nome, ela já tinha criado um: cancelar e usar o que existe. Avise antes: "Grok Bot" é só o nome do formato do arquivo; ela não precisa ter nem usar o Grok.
   - **Se a importação não funcionar** (ela não acha o menu, ou o arquivo é recusado), não insista: ela cria um agente chamado `Orquestrador` e cola no campo Função a instrução do guia, **sem mudar nada**; mostre a instrução inteira num bloco, pronta para copiar. O resultado é o mesmo.
   - **Trocar o modelo do agente** (o arquivo não leva o modelo; o agente chega com o padrão do OpenBot): com o agente aberto, ela clica no nome do modelo, em cima à direita, escolhe **Claude Opus 5.5** e, em **Esforço**, **Médio**. Espere ela dizer que o topo da conversa mostra "Claude Opus 5.5 · Médio". Vale também para o agente criado à mão.
   - Peça para ela perguntar ao agente "o que espera o meu ok?". Se ele responder com a fila (ou "nada esperando"), está pronto. O agente acha o cofre sozinho.
   - Sobre preço do OpenBot, não diga nada: isso é explicado na aula.
5. **Conferir:** `orquestrador.py conferir`. Depois diga, em três linhas: está instalado; como pedir ("diga o que quer conseguir, como sempre; se for trabalho para a equipe, eu abro o pedido"); e onde ela acompanha (no OpenBot, ou perguntando "como anda?").

## Atualizar o Orquestrador

O mesmo passo 2. Se a saída trouxer a linha `atualização:`, a tarefa agendada e a janela já existem: não refaça os passos 3 e 4 (uma segunda tarefa agendada faria duas rodadas por hora). Confira só o modelo, uma vez: peça à pessoa para olhar o modelo da tarefa em **Agendados** → **Orquestrador** e o do agente Orquestrador no OpenBot (em cima à direita); o que não estiver em Claude Opus 5.5, com esforço Médio no OpenBot, ela troca como descrito nos passos 3 e 4. Depois vá ao passo 5. Reaplicar troca só o que mudou, guarda o antigo em `_backup/` e não toca na fila, no Mandato nem no registro das rodadas.

## Deu errado

- **"GitHub CLI não foi encontrado" ou "não está ligado à sua conta":** a instalação do BLACK UNLEASHED não terminou neste computador. Use a skill `instalar-black-unleashed`.
- **"não consegui baixar as peças":** rede ou GitHub fora do ar. Tente de novo em alguns minutos; nada foi mudado.
- **"só funciona sobre o BLACK UNLEASHED versão 10":** este cofre é de uma versão anterior. Primeiro a versão 10.
- Outro problema: use a skill `suporte-black-unleashed`.
