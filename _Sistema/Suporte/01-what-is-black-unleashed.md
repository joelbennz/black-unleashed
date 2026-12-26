# O que é o BLACK UNLEASHED

> **Resumo:** O BLACK UNLEASHED é uma agência de marketing que mora numa pasta do seu computador e trabalha dentro do Claude: você conversa com o Arquiteto e ele chama 14 profissionais.
> Não é um site com login, a instalação e o trabalho são no computador e é preciso um plano pago do Claude. Este arquivo mostra as peças, a equipe e o caminho da compra ao uso.

## Em uma frase

Você escreve o que precisa (uma página de vendas, um anúncio, um vídeo, uma pesquisa de concorrentes) e o **Arquiteto** entende o pedido, faz poucas perguntas e resolve: peça pequena ele escreve na própria conversa; o resto ele passa para o profissional certo. Tudo o que você aprova fica guardado numa pasta do seu computador, organizada por **negócio** e por **projeto**.

## O que ele é e o que ele não é

| Pergunta que chega ao suporte | Resposta |
|---|---|
| "Qual é o site do BLACK UNLEASHED onde eu coloco minha senha e vejo os meus agentes?" | Não existe esse site. A agência mora no seu computador. Você fala com ela no aplicativo do Claude, na aba **Code**, com a pasta do BLACK UNLEASHED escolhida. A aba Chat, a conversa normal, não enxerga a pasta. |
| "Dá para usar pelo celular?" | A instalação e o trabalho são no computador. Existe um bônus opcional, o Arquiteto no aplicativo do Claude, que só conversa e monta o plano: ele não lê a sua pasta nem chama os profissionais. |
| "Funciona no Linux?" | O BLACK UNLEASHED foi feito para Mac (macOS 13 ou mais novo) e para Windows 10 ou 11. No Linux já há pessoas usando: quem quiser pode instalar e, se aparecer algum problema, é só falar com o suporte, que acompanha. |
| "Preciso pagar o Claude?" | Sim. É obrigatório ter uma conta do Claude com plano pago (Pro ou acima). Ela não vem junto com o BLACK UNLEASHED. Detalhes em `02-before-you-start.md`. |
| "Preciso saber programar?" | Não. Há um momento em que você usa a janela de comandos (o terminal), na instalação, guiado por aula. Depois disso, o trabalho é no aplicativo. |
| "O Orquestrador vem junto?" | É um produto à parte. Quem tem instala pedindo "instala o Orquestrador"; compra e acesso são do suporte humano. Veja `13-purchase-access-license-and-orquestrador.md`. |

## As peças

| Peça | O que é | Para que serve |
|---|---|---|
| **Claude com plano pago** | A sua assinatura do Claude | Tudo roda dentro da sua assinatura |
| **Aplicativo do Claude, aba Code** | O programa do Claude no computador | É onde você trabalha todos os dias, com a pasta do BLACK UNLEASHED escolhida |
| **O cofre** | A pasta `BLACK-UNLEASHED`, que vem dentro do zip. Na instalação, o Claude acha o zip, extrai e combina com você onde a pasta fica | Guarda o Arquiteto, os 14 profissionais, as habilidades deles (skills), os seus negócios e os seus projetos. Só texto |
| **A pasta de mídia** | Uma pasta ao lado do cofre, com o mesmo nome e `-Midia` no fim | Guarda o que é pesado: vídeos, áudios, imagens. Veja `08-video-tools-media-bank-twin-folder.md` |
| **Área de membros** | Onde ficam as aulas, o zip e o formulário de acesso | Você assiste às aulas, baixa o zip e envia o formulário de lá |
| **Conta do GitHub** | Uma conta sua no GitHub | Confirma o seu acesso e traz o produto e as atualizações. Veja `04-github-account-form-and-invite.md` |
| **Obsidian** | Um programa para ler e organizar a pasta | Mostra os projetos, as peças e os painéis. A instalação não instala o Obsidian nem depende dele |

O zip é pequeno: traz só o instalador. O BLACK UNLEASHED inteiro chega pelo GitHub durante a instalação, depois que a sua conta é conferida.

## A equipe

- **Arquiteto:** a porta de entrada. Você conversa com ele do seu jeito; ele entende, pergunta o que falta e resolve ou chama o profissional. Para chamar de propósito: `/arquiteto`.
- **Time de Copy:** Copy de Oferta (página de vendas, VSL, anúncio, e-mail de venda), Copy de Conteúdo (posts, carrosséis, roteiros), Copy de Conversa (WhatsApp, direct, scripts de venda).
- **Time de Criação:** Marca, Imagem, Página, Vídeo.
- **Time de Tráfego e Redes:** Gestor de Tráfego, Social Media.
- **Bastidor:** Espião de Mercado (pesquisa), Oráculo (lê os números), Dev (código e integrações), Mestre de Skills (ferramentas novas), Revisor (confere antes do seu ok).

Quem decide é sempre você. O Arquiteto recomenda, os profissionais fazem e mostram, e você aprova.

## Dois jeitos de trabalhar

- **A Mesa do Arquiteto:** um chat só. O Claude escreve com você a copy e o conteúdo e chama os outros profissionais quando precisa.
- **A agência em paralelo:** além da Mesa, um chat para cada time em cada projeto.
  - Para abrir o chat de um time, digite `/copy`, `/criacao` ou `/trafego`, ou peça por frase: "ativar o time de Copy no projeto <marca> › <projeto>" (ou de Criação, ou de Tráfego).
  - É **um chat por time e por projeto**. O chat fica com esse projeto do começo ao fim.
  - Na primeira resposta, o chat sugere o nome para você dar a ele: `<Time> · <marca> › <projeto>` (por exemplo, `Copy · <marca> › <projeto>`).
  - Pedido pequeno de outra área, como a imagem do anúncio que acabou de ser escrito, sai no mesmo chat. Uma frente inteira de outra área vai para o chat do outro time, e o chat entrega a frase pronta para colar lá.
  - Pediu algo de outro projeto? O chat sugere abrir outro chat e entrega a frase pronta. Se você insistir em resolver ali mesmo, ele avisa que o chat passou a ser do outro projeto e troca.
  - Os chats não enxergam a conversa uns dos outros. O que liga a agência é a pasta do projeto.
  - Vários chats ao mesmo tempo gastam o limite do plano do Claude mais rápido.

Detalhes do dia a dia em `07-daily-use-brand-and-project.md`.

## O caminho, da compra ao uso

1. **Comprar.** O acesso é liberado na área de membros.
2. **Assistir às aulas.**
3. **Criar a conta no GitHub e enviar o formulário**, que fica na área de membros, embaixo da aula que ensina a criar a conta do GitHub. Veja `04-github-account-form-and-invite.md`.
4. **Aceitar o convite**, que chega por e-mail. Veja `04-github-account-form-and-invite.md`.
5. **Baixar o `BLACK-UNLEASHED.zip`** na área de membros. É só baixar: não precisa descompactar nem escolher pasta. Veja `03-install-step-by-step.md`.
6. **Uma vez, no terminal, aberto em qualquer lugar:** colar os comandos do seu sistema, um de cada vez, e depois o pedido de instalação. O Claude acha a pasta que você baixou (ou o zip, e extrai), combina com você onde ela fica, instala o que falta, conduz o login do GitHub no navegador, confere o seu acesso, baixa o BLACK UNLEASHED, cria a pasta de mídia, prepara o editor de vídeo, baixa o banco de mídia essencial e mostra a conferência final. Veja `03-install-step-by-step.md`. O passo a passo, com os comandos prontos para copiar, também está na central de ajuda: https://blackunleashed.nexacosintelligence.com.
7. **Trabalhar no aplicativo do Claude**, aba Code, com a pasta escolhida. Veja `06-first-day.md` e `07-daily-use-brand-and-project.md`.
8. **Atualizações:** o Claude confere uma vez por semana se há versão nova e avisa em uma linha. Você também pode perguntar "tem atualização?". A versão nova só entra com o seu ok, e dá para desfazer. Veja `09-updates-and-right-of-use.md`.

## Em que idiomas estão as aulas e o material

As aulas e o material do BLACK UNLEASHED e do Orquestrador estão em **português, espanhol, italiano e inglês**. As aulas foram dubladas em cada idioma, e o material escrito também tem a sua versão.

- **As aulas no seu idioma não aparecem na sua área de membros?** Avise a equipe de atendimento da sua compra: ela libera para você.
- **A central de ajuda** também tem versão em espanhol (https://blackunleashed.nexacosintelligence.com/es/) e em italiano (https://blackunleashed.nexacosintelligence.com/it/).
- **O Claude conversa no seu idioma:** escreva na sua língua e ele responde nela, na instalação e no uso.

## Já usava uma versão anterior?

Quem instalou as versões anteriores segue um caminho próprio. Veja `11-old-install-and-migration.md`.

---
*v2.0 · terça 17/11/2027 · reescrito para a versão 10.1.4 do produto.*
*v2.1 · quarta 18/11/2027 · atualizado para a versão 10.2.6 do produto: o zip só se baixa, o terminal abre em qualquer lugar, e a instalação prepara o editor de vídeo e baixa o banco de mídia essencial.*
*v2.2 · sábado 28/11/2027 · idiomas: aulas dubladas e material do BLACK UNLEASHED e do Orquestrador em português, espanhol, italiano e inglês (Reges).*
*v2.3 · quarta 16/12/2027 · aie · Linux: quem quiser pode instalar e o suporte acompanha (decisão do Reges, 15/12/2027).*
