# Vim de uma versão anterior: como passar para a nova

> **Resumo:** Quem usava o BLACK UNLEASHED das versões 6 a 9 pode passar para a versão nova. A versão nova se instala em outra pasta, e o Claude copia e converte o trabalho da pessoa. A pasta antiga nunca é alterada.
> Este arquivo responde "qual instalação eu tenho?", "preciso reinstalar?", "como passo o meu cofre para a versão nova?", "vou perder os meus projetos?" e "o que faço com a pasta antiga?".

## Quando usar

- A pessoa instalou o BLACK UNLEASHED antes da versão 10.
- A pessoa não sabe qual instalação tem.
- A pessoa quer passar o cofre antigo para a versão nova, ou pergunta onde estão os projetos dela depois de instalar a nova.

## Qual instalação eu tenho?

O cofre é a pasta do BLACK UNLEASHED no seu computador.

| Sinal | Versão anterior | Versão nova (10) |
|---|---|---|
| Arquivo baixado | `BLACK-UNLEASHED-v6.zip` até `BLACK-UNLEASHED-v9.zip` | `BLACK-UNLEASHED.zip` |
| Conta do GitHub e convite | não precisou | precisou |
| Atualizações | arquivos `Atualizacao-AAAA-MM-DD.zip` | você pede ao Claude |

Na dúvida, abra o Claude na pasta do cofre e diga "confere a instalação". Na versão nova, ele mostra a conferência.

## Tenho uma versão anterior. O que eu faço?

Você passa para a versão nova em cinco etapas. O guia com cada uma está na central de ajuda: blackunleashed.nexacosintelligence.com.

1. **Contas e acesso.** A versão nova chega pela conta do GitHub. Faça o caminho de quem instala pela primeira vez: conta do Claude com plano pago, conta do GitHub, formulário e convite. Se o formulário não reconhecer o e-mail da compra, é caso de suporte humano. Veja `02-before-you-start.md` e `04-github-account-form-and-invite.md`.
2. **Instalar a versão nova, em outra pasta.** Veja `03-install-step-by-step.md`. Na instalação, o Claude acha a pasta antiga e avisa que não vai mexer nela.
3. **Trazer o trabalho.** No aplicativo do Claude, aba Code, escolha a pasta nova (a que o Claude mostrou no fim da instalação; as duas pastas podem ter o mesmo nome) e, numa conversa nova, diga: **traz o meu trabalho da versão antiga**. O Claude mostra o que existe na pasta antiga, pede o seu ok e copia.
4. **Converter o que mudou de forma.** Alguns documentos mudaram de formato (identidade da marca, catálogo, provas, pesquisas e estudos de mercado antigos). O Claude converte com você, um negócio por vez.
5. **Conferir.** O Claude conta o que veio, o que foi convertido e o que ficou em aberto.

O que não muda em nenhuma etapa:

- **A pasta antiga só é lida.** Nada nela é gravado, movido, renomeado nem apagado.
- **É cópia.** Tudo o que vem continua existindo na pasta antiga.
- **Os originais ficam guardados também na pasta nova**, em `02-Projetos/<Negocio>/_Arquivo/Do-cofre-antigo/`.

## O que não fazer

- **Não instale a versão nova dentro da pasta antiga**, nem por cima dela, nem numa pasta de dentro dela. As duas pastas ficam separadas, uma fora da outra.
- **Não crie nem renomeie pastas à mão** para "encaixar" o cofre antigo na versão nova. Quem converte é o Claude.
- **Não apague a pasta antiga nem a pasta de mídia** antes de usar a versão nova por um tempo.
- **Não aplique um arquivo `Atualizacao-AAAA-MM-DD.zip`** num cofre da versão nova. Esse arquivo é do formato anterior.

## "Abri o zip novo dentro da pasta antiga"

A instalação para e avisa.

- **A mensagem diz que a pasta "está dentro de um BLACK UNLEASHED de uma versão anterior":** mova a pasta nova inteira para fora da antiga (por exemplo, para Documentos) e peça a instalação de lá. Não mova nem apague nada da pasta antiga.
- **A mensagem diz que a pasta "é um BLACK UNLEASHED de uma versão anterior":** o zip foi aberto direto na pasta antiga. Pare, não rode mais nada nela. É caso de suporte humano.

## "Instalei a versão nova e não acho os meus projetos"

Eles continuam na pasta antiga. Abra uma conversa na pasta nova e diga **traz o meu trabalho da versão antiga**.

## "O Claude não achou a minha pasta antiga"

Ele pergunta onde ela fica. É a pasta que você abria no Claude ou no Obsidian; por padrão, ficava em `Cofres`, dentro da sua pasta pessoal. Se você nunca instalou a versão antiga neste computador, não há o que trazer.

A pasta antiga precisa estar no mesmo computador da versão nova.

## "Os meus vídeos e áudios vieram?"

Só com o seu pedido, porque ocupam muito espaço. Ficam na pasta antiga até você pedir: a mídia (vídeos, áudios, imagens geradas, anexos e imagens grandes) e o código das páginas. Outros arquivos muito grandes também ficam lá. O Claude diz o tamanho, diz quais são e pergunta. Ele só copia a mídia se houver espaço no disco; se não houver, diz quanto falta. O banco de mídia não precisa vir: a instalação nova já baixou o dela.

## "Abri o Obsidian e os meus projetos não estão lá"

O Obsidian reabre o último cofre usado, que é o antigo. Abra nele a pasta nova como cofre.

## "Já tinha criado um negócio na pasta nova. Ele vai ser trocado?"

Não. O que você já fez na pasta nova não é trocado: o que vem da antiga entra ao lado.

## "Apareceram arquivos com um número no nome"

Dois arquivos antigos disputavam o mesmo lugar, e os dois vieram. O Claude mostra os pares e pergunta se são a mesma coisa ou coisas diferentes.

## "O que mais vem, além dos projetos?"

O que foi validado, os relatórios, e as skills e os agentes que você criou. As skills e os agentes antigos do próprio produto não vêm: a versão nova já tem os dela.

## "Eu guardava coisas fora das pastas do BLACK UNLEASHED. Vieram?"

Sim. Anotação solta na pasta antiga, pasta de cliente fora de uma marca e sobras da pasta de dados vêm guardadas à parte, em `06-Dados/Migracao/Do-cofre-antigo/Outros/`. O Claude mostra a lista e pergunta para onde vai cada item.

## "Eu tinha duas pastas antigas neste computador"

As duas podem vir, uma de cada vez. Os originais da segunda ficam em `_Arquivo/Do-cofre-antigo-2/`, e o Claude converte as duas.

## "A conversão mexe nos originais guardados?"

Não. Na conversão o Claude copia dos originais guardados, e nunca move. Eles continuam inteiros em `_Arquivo/Do-cofre-antigo/`.

## "Pediram o relatório da migração" ou "o relatório da instalação"

Na conversa do Claude, na pasta nova, diga **gera o relatório da migração** (ou **envia o relatório da instalação**). O Claude monta o relatório só com números e com o motivo dos erros, sem nome de negócio, de projeto nem de arquivo. Ele faz quatro perguntas, mostra o que vai enviar e só envia com o seu ok. O relatório não é um pedido de ajuda: para pedir ajuda, veja `12-problems-and-questions.md`.

## "Parei no meio da conversão"

Tudo bem. Os projetos já estão na pasta nova e os originais estão guardados. Para continuar, abra uma conversa na pasta nova e diga **traz o resto da versão antiga**. Pedir de novo é seguro: o que já veio é pulado.

## "Posso apagar a pasta antiga?"

A decisão é sua, e o Claude não apaga por você. O recomendado é guardar a pasta antiga até se sentir seguro com a versão nova.

## "Pedi 'tem atualização?' na pasta antiga e o Claude não achou a lista de arquivos do cofre"

O atualizador da versão nova não serve para um cofre instalado pelas versões anteriores. A pasta antiga não se atualiza: o caminho é instalar a versão nova em outra pasta e trazer o trabalho, como está acima.

## "Pedi 'atualiza o Orquestrador' e o Claude pediu um zip" (ou "não encontra o arquivo para atualizar")

Isso acontece numa pasta das versões 6 a 9. Nelas, atualizar era aplicar um arquivo `Atualizacao-AAAA-MM-DD.zip`, e esse formato parou: não sai mais zip de atualização, nem do BLACK UNLEASHED nem do Orquestrador. O Orquestrador novo só funciona na versão nova (10).

1. Passe para a versão nova, como está em "Tenho uma versão anterior. O que eu faço?", acima. Ela começa pelo `BLACK-UNLEASHED.zip` da área de membros, instalado numa pasta nova. Na área de membros em que você comprou, siga o vídeo para quem já usa uma versão anterior (na área do BLACK UNLEASHED, "Já usa uma versão anterior? Comece por aqui", no módulo Comece Aqui). O guia por escrito está na central de ajuda: https://blackunleashed.nexacosintelligence.com/black-unleashed/vim-da-versao-antiga/
2. Com a pasta nova pronta e o trabalho trazido, peça na pasta nova: **instala o Orquestrador**. Veja `13-purchase-access-license-and-orquestrador.md`.

O único zip que se baixa é o `BLACK-UNLEASHED.zip`, para instalar a versão nova numa pasta nova. Zip de atualização não existe mais: não procure um nem aplique de novo um `Atualizacao-AAAA-MM-DD.zip` antigo.

## "Baixei o zip de novo e o Claude diz que já está instalado"

Se a pasta já é da versão nova, não há o que baixar de novo. Para conferir, abra o Claude nela e diga "confere a instalação": na versão nova, ele mostra a conferência. Daí em diante:

- As atualizações chegam pela conta do GitHub, sem zip: peça "atualiza a agência".
- Se a conversão do trabalho antigo ficou pela metade, peça **traz o resto da versão antiga** (veja "Parei no meio da conversão", acima).
- O Orquestrador novo se instala pedindo **instala o Orquestrador** na pasta nova.

## Depois de passar para a nova

- O trabalho é na pasta nova. Abra sempre ela no Claude, e não a antiga.
- As atualizações chegam pela conta do GitHub, sem zip: peça "atualiza a agência". Veja `09-updates-and-right-of-use.md`.

## Orquestrador

O painel antigo não acompanha a versão nova. Veja `13-purchase-access-license-and-orquestrador.md`.

## O que mandar ao suporte

Suporte: blackunleashed.nexacosintelligence.com/suporte.

1. O nome do zip antigo que você instalou.
2. Em que etapa parou, e a mensagem que apareceu.
3. Mac ou Windows.
4. Print do erro, se houver.

Nunca envie senha, chave ou código de login.

---
*v2.0 · terça 17/11/2027 · reescrito para a versão 10.1.4 do produto.*
*v3.0 · terça 24/11/2027 · reescrito para a versão 10.11.0 do produto: a migração das versões 6 a 9 existe (instalar a nova em outra pasta e trazer o trabalho com a skill `trazer-da-versao-antiga`). Sai junto com a publicação da 10.11.0, e não antes. Não provado em conversa real: a conversão; Windows.*
*v3.1 · terça 24/11/2027 · revisão independente: o que fica na pasta antiga (mídia, código das páginas, arquivos grandes); a recusa da instalação não é afirmada; como abrir a pasta nova; Obsidian.*
*v3.2 · terça 24/11/2027 · alinhado ao produto depois da revisão dele (commit `5c4335b`): o zip dentro da pasta antiga é barrado, com dois casos; formulário que não reconhece o e-mail; mídia só com espaço em disco; negócio que já existia; arquivos com número no nome; agentes criados.*
*v3.3 · terça 24/11/2027 · versão 10.11.0 publicada (commit `9beecbb`): o que estava fora das pastas conhecidas; segunda pasta antiga; a conversão copia dos originais guardados; relatório da migração e da instalação. A mídia que ficou dentro do cofre antigo entra na cópia de mídia (já coberto em "Os meus vídeos e áudios vieram?").*
*v3.4 · segunda 07/12/2027 · versão 10.14.4 do produto, depois do aviso do Orquestrador novo: "pedi atualiza o Orquestrador e o Claude pediu um zip" (pasta das versões 6 a 9) e "baixei o zip de novo e o Claude diz que já está instalado" (pasta já na versão nova). Sessão de suporte, a pedido do Reges.*
