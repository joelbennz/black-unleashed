# Chaves e conexões

> **Resumo:** Todas as conexões são opcionais: o BLACK UNLEASHED funciona sem nenhuma, e a instalação não pede chave. Depois de instalado, o pedido "vamos conectar as ferramentas" liga o Groq, o Gemini, a Meta e o Apify, uma por vez, com a opção de pular cada uma.
> Este arquivo responde "as chaves são obrigatórias?", "a instalação pede chave?", "como crio a chave do Groq ou do Gemini?", "como conecto o Meta Ads?" e "colei a chave no chat, e agora?".

## Três regras

1. **Nada aqui trava a instalação nem o uso.** A instalação não pede chave. Dá para ligar depois, uma por vez, ou nunca.
2. **Chave é senha.** Nunca vai no chat, em grupo, em e-mail, em print nem para o suporte. Ela é colada numa **janela nova do Terminal** (no Windows, do PowerShell), quando o Claude mostrar o comando. Ao colar, a chave pode não aparecer na tela: é assim mesmo.
3. **Depois de ligar, feche o Claude e abra de novo** na pasta do BLACK UNLEASHED. Só assim ele enxerga a chave nova.

## Como começar

No aplicativo do Claude, aba **Code**, com a pasta do BLACK UNLEASHED escolhida, diga:

```
vamos conectar as ferramentas
```

O Arquiteto passa pelas quatro conexões, uma por vez. Em cada uma ele diz para que serve e pergunta se você conecta agora ou pula. "Pular" sempre vale. Para voltar ao assunto outro dia, é só dizer a mesma frase.

Conta e cobrança são suas: o Claude não cria conta, não aceita termos e não ativa cobrança por você.

## O que cada uma liga

| Conexão | Para que serve | Sem ela | Custo | Como liga |
|---|---|---|---|---|
| **Groq** | transformar a fala de vídeos e áudios em texto (transcrição e legenda do editor de vídeo) | a transcrição não roda | grátis, login com o Google | chave, colada no Terminal |
| **Gemini** | ler o que aparece na tela dos vídeos (slides, textos, código) e gerar a voz de IA do vídeo animado | a transcrição sai só com a fala | grátis, login com o Google | chave, colada no Terminal |
| **Meta** | ver os anúncios dos concorrentes e cuidar das suas campanhas | a pesquisa segue por outras fontes | usa a sua conta do Facebook | conector no aplicativo do Claude, sem chave |
| **Apify** | coletas grandes de Instagram, TikTok e Google Maps | só faz falta em coleta grande | conta própria; a Apify cobra pelo uso | um comando no Terminal e login, sem chave guardada |

## Groq

1. Abra console.groq.com/keys e entre com a sua conta do Google.
2. Clique em "Create API Key" e copie a chave.
3. O Claude mostra o comando do seu sistema. Cole o comando numa janela nova do Terminal (no Windows, do PowerShell) e aperte Enter. Quando ele pedir, cole a chave e aperte Enter de novo.

## Gemini

1. Abra aistudio.google.com/apikey e entre com a sua conta do Google.
2. Clique em "Create API key" e copie a chave.
3. O mesmo jeito do Groq: o Claude mostra o comando, você cola no Terminal e depois cola a chave.

Atenção: a leitura da tela usa um serviço grátis do Google que pode usar o conteúdo enviado. Para vídeo de reunião ou assunto sigiloso, avise antes e peça para transcrever só a fala.

## Meta (anúncios)

A Meta entra como **conector personalizado**. Ela não aparece pronta na lista de conectores.

1. No aplicativo do Claude: Configurações › Conectores › **Adicionar conector personalizado**.
2. Nome: **Meta Ads**. URL: **https://mcp.facebook.com/ads**.
3. Clique em **Conectar** e entre com o Facebook que tem acesso às suas contas de anúncio.

Não há chave aqui: o login fica na sua conta do Claude.

Regras do dinheiro: campanha é criada pausada. Ativar, mudar orçamento ou escalar, só com o seu "pode" no chat, a cada ação. A exceção é o modo Automático do tráfego, que só liga com um Mandato de Tráfego aprovado por você e segue os limites escritos nele. Nunca apaga campanha.

### Uso Multilogin ou AdsPower. Posso conectar a Meta?

[A CONFIRMAR: resposta oficial para navegador de múltiplos perfis (Multilogin, AdsPower). O produto não fala disso; perguntar ao suporte humano. Até lá, a resposta é: não há caminho testado, e o resto funciona sem a Meta conectada]

## Apify

1. Crie a sua conta em apify.com.
2. O Claude mostra um comando. Cole numa janela nova do Terminal (no Windows, do PowerShell).
3. Feche o Claude e abra de novo. Digite `/mcp`, escolha **apify** e entre com a sua conta.

Nenhuma chave fica guardada em arquivo. A Apify cobra pelo uso na sua conta: o Claude avisa disso antes.

## Imagem e vídeo de IA pagos

Geração paga de imagem ou de vídeo por IA só acontece com o seu ok, e o Claude diz o custo antes.

[A CONFIRMAR: como o aluno liga as contas de geração paga de imagem e vídeo (Magnific, Higgsfield). O pedido "vamos conectar as ferramentas" cobre só Groq, Gemini, Meta e Apify (`.claude/skills/arquiteto/conectar-ferramentas.md`); a skill `gerar-video` do produto cita as duas plataformas, mas não traz o passo de conexão para o aluno]

## Pixel da página

O pixel e os eventos de cada projeto de Oferta ficam anotados em `3-Estrategia/Rastreamento/`, dentro do projeto. No pedido da página, informe o ID do pixel (o número).

[A CONFIRMAR: o que o aluno precisa informar além do ID do pixel, e se algum dado do pixel nunca deve ser passado. O produto traz só o molde `_Sistema/Modelos/Projetos/Oferta/3-Estrategia/Rastreamento/Pixel-e-Eventos.md` e o exemplo de pedido em `00-Comece-Aqui/03-Como-Pedir.md`]

## Problemas

### "Colei a chave no chat" ou "mandei a chave num print"

Considere a chave exposta. O Claude não usa nem repete a chave que foi colada no chat.

1. Apague essa chave no site onde ela foi criada (console.groq.com/keys ou aistudio.google.com/apikey).
2. Crie outra.
3. Ligue a chave nova pelo Terminal, com "vamos conectar as ferramentas".

### "Liguei a chave e o Claude continua dizendo que falta"

Feche o Claude e abra de novo na pasta do BLACK UNLEASHED (regra 3). Se continuar, diga "vamos conectar as ferramentas" e refaça só essa conexão.

### "A instalação terminou e não pediu chave nenhuma. Está certo?"

Está. A instalação não pede chave. As conexões são um passo separado e opcional.

### "A transcrição não saiu" ou "a legenda não saiu"

Falta a conexão do Groq. Ligue com "vamos conectar as ferramentas".

### "A transcrição veio só com a fala, sem o que aparece na tela"

Falta a conexão do Gemini, ou você pediu só a fala.

### "Não acho a Meta na lista de conectores"

É o esperado. Ela é um conector personalizado: você adiciona pelo nome e pela URL da seção "Meta (anúncios)".

### "Quero ligar outro sistema meu ao Arquiteto (API, webhook)"

[A CONFIRMAR: se existe ou haverá uma integração oficial para outro sistema mandar pedidos ao Arquiteto. O produto publicado não traz nenhuma; perguntar ao suporte humano]

---
*v2.0 · terça 17/11/2027 · reescrito para a versão 10.1.4 do produto.*
*v2.1 · quarta 18/11/2027 · atualizado para a versão 10.2.6 do produto: o lugar novo dos moldes de projeto.*
