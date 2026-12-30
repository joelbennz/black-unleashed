# Primeiro dia

> **Resumo:** Depois da instalação, o trabalho é no aplicativo do Claude, aba Code, com a pasta do BLACK UNLEASHED escolhida. Na primeira conversa o Claude conhece o seu negócio com cinco perguntas, cria as pastas com o seu "pode" e só então escreve a primeira peça.
> Este arquivo responde "instalei, e agora?", "onde eu abro a agência?", "por que o Claude não fez o anúncio que eu pedi?", "por onde começo?" e "como vejo os meus arquivos?".

## 1. Abrir a agência no aplicativo do Claude

1. Abra o aplicativo do Claude no computador.
2. Vá na aba **Code**. A aba Chat (a conversa normal) não enxerga a pasta.
3. Escolha a pasta do BLACK UNLEASHED (`BLACK-UNLEASHED`), no lugar que o Claude informou no fim da instalação. O Claude chama essa pasta de **cofre**. Só ela: a pasta de mídia entra sozinha.
4. Escolha a pasta inteira, não uma pasta de dentro dela (por exemplo, `02-Projetos`). Abrindo uma pasta de dentro, o Claude não acha as regras do BLACK UNLEASHED.
5. Comece uma conversa nova.

**Onde ficam esses botões:** logo embaixo da caixa de mensagem da conversa nova (em versões anteriores do aplicativo, acima dela). Um controle escolhe a pasta e outro escolhe onde o Claude trabalha. Escolha **Este computador** (em inglês, **Local**) e a pasta **BLACK-UNLEASHED**. Não escolha a nuvem (em inglês, **Cloud**): ela trabalha com um repositório do GitHub, e não direto na pasta do seu computador. Está certo quando aparecem **Este computador** e **BLACK-UNLEASHED** junto da caixa. Os nomes podem mudar um pouco conforme a versão do aplicativo.

**Como conferir que abriu certo:** digite `/` na caixa de mensagem. As skills do BLACK UNLEASHED aparecem na lista. Skill é uma habilidade pronta que o Claude usa para fazer um tipo de trabalho.

**O Claude pede permissão para gravar:** é normal. Clique em **Permitir**.

**Prefere o terminal?** Também funciona, mas o caminho mais simples é o aplicativo, com a pasta escolhida. No terminal, o Claude precisa ser aberto dentro da pasta do BLACK UNLEASHED: abra o terminal, digite `cd`, um espaço, o endereço da pasta, aperte Enter e só então digite `claude`.

## 2. A primeira conversa: o Claude conhece o seu negócio

Escreva do seu jeito o que você quer. Por exemplo: "quero um anúncio" ou "vendo um curso de inglês para adultos".

Se ainda não existe nenhum negócio seu nas pastas, o Claude **não cria a peça de primeira**. Isso é o esperado, não é erro. Ele diz que antes precisa conhecer o negócio e faz **cinco perguntas curtas, uma de cada vez**. Leva uns 5 minutos.

| # | Pergunta | Exemplo de resposta |
|---|---|---|
| 1 | De quem é o negócio? Seu (ou da sua empresa) ou de um cliente seu | "É meu" |
| 2 | É uma ideia ou já está rodando e vendendo? | "Já vendo há dois anos" |
| 3 | O que é e o que vende? O nome, o que vende e para quem | "Clínica Bem Estar. Avaliação de postura por vídeo, para quem trabalha sentado" |
| 4 | O que você já tem? Site, Instagram, página de vendas, PDF, áudio | Cole os links ou diga "nada ainda" |
| 5 | Tem alguma regra ou algo proibido para este negócio? | "Nunca prometer cura". "Não" também vale |

- Não sabe responder? Diga "não sei ainda" ou "não tenho". Ele anota e segue. Tudo se edita depois.
- Na pergunta 4, mande o material que tiver. Um link ou um PDF ajuda mais do que muitas respostas.
- Se você chegou pedindo uma peça, ele guarda o pedido e volta a ele no fim.

## 3. Ele mostra antes de criar

Depois das perguntas, o Claude mostra no chat:

- as pastas que vai criar (o negócio, a pasta `Marca/` e o primeiro projeto);
- o que entendeu do seu negócio, em poucas linhas.

E pergunta: **"Vou criar isto. Pode?"**

- Quer mudar algo? Diga. Ele ajusta e mostra de novo.
- Está certo? Responda **"pode"**. Nada é criado antes disso.

O que você contou e o material que mandou já entram nos arquivos como **provisório**. Nada é inventado: o que faltou (um preço, uma garantia) fica marcado como `[INSERIR ...]`.

## 4. O que fica pronto

- **O negócio:** uma pasta em `02-Projetos/` com o nome do negócio. Guarda quem é, as suas regras e a pasta `Marca/`.
- **O projeto:** uma pasta dentro do negócio, com uma etiqueta na frente do nome que diz o tipo (`P.OF-`, `P.CT-` ou `P.PD-`). Você não precisa escolher o tipo: o Claude decide pelo que você contou e confirma em uma linha.
- **O Estado da base:** uma lista curta que diz o quanto o BLACK UNLEASHED já sabe do seu negócio. Cada item está em um de três estados: não começado, provisório (ele preencheu com o que você disse, você ainda não conferiu) ou aprovado (você leu e deu o ok). Essa lista fica no arquivo `CLAUDE.md` da pasta do negócio.

O que é cada pasta e cada arquivo: `07-daily-use-brand-and-project.md`.

O Claude também avisa, uma vez, que existe um negócio de exemplo em `02-Projetos/Exemplo-Talk-Unleashed`. Ele é só para ler. Não grave trabalho seu lá.

## 5. A primeira peça

Com o negócio criado, **já dá para pedir peças**.

- **Peça pequena** (anúncio, headline, legenda, post, mensagem de WhatsApp, e-mail avulso): o Claude lê o que já sabe e pergunta só o que falta, **no máximo 3 perguntas**. As suas respostas ficam gravadas na ficha, para ninguém perguntar a mesma coisa duas vezes. Depois o rascunho aparece na conversa.
- **Peça grande** (página de vendas, VSL, sequência de e-mails): só sai com a **COP** do produto preenchida. A COP é a ficha que guarda a promessa, o público, as provas, a oferta e a garantia daquele produto. Se ela estiver em branco, o Claude preenche com você primeiro e escreve depois.

Três coisas que podem aparecer no texto:

- `[INSERIR ...]`: um dado do seu negócio que você ainda não deu (preço, link, garantia). Troque pelo real.
- `[INVENTADO]`: algo que ele criou para completar a peça (um número, um depoimento). Troque pelo real ou tire.
- "Feita com a base provisória.": aparece no fim da peça quando a ficha da marca ou a COP ainda não têm o seu ok. A peça vale. É só um lembrete.

## 6. Aprovar e guardar

- O rascunho fica no chat. Nada vira arquivo até você dizer **"aprovado"**, **"pode gravar"** ou **"salva"**.
- Antes de gravar, o Claude mostra onde vai gravar e pergunta se pode.
- A peça é gravada na pasta `4-Entregas/` do projeto, na pasta do tipo dela (um anúncio vai para `Anuncios/`).

## 7. Deixar a base forte (convite, não obrigação)

No fim da criação do projeto, o Claude deixa uma frase pronta para a **entrevista de marca**:

```
ativar o time de Criação no projeto <marca> › <projeto>; quero fazer a entrevista de marca
```

Quando tiver uns 15 minutos, abra um chat novo e cole essa frase, com o nome do seu negócio e do seu projeto. Pode responder por áudio. A entrevista fecha a ficha da marca, e o tom das peças fica mais preciso.

Você também pode mandar a sua história, as suas provas e as objeções dos clientes, em áudio ou texto, e pedir **"organiza isso na base do negócio"**. Ele mostra onde vai gravar antes.

Nada disso trava o trabalho. As peças já saem com a base provisória.

## 8. Colocar os seus materiais

- Briefing, prints e documentos do projeto: pasta `Materiais/` do projeto.
- Vídeo, áudio e arquivo pesado: não entram na pasta do BLACK UNLEASHED. Vão para a `00-Entrada` da pasta de mídia. Veja `08-video-tools-media-bank-twin-folder.md`.

## 9. Ver os arquivos no Obsidian (opcional)

O Obsidian é um programa que mostra as pastas e os arquivos de texto de um jeito fácil de navegar.

1. Abra o Obsidian e escolha abrir uma pasta como cofre ("Open folder as vault").
2. Selecione a pasta do BLACK UNLEASHED. Só ela, não a pasta de mídia.

**Obsidian em português:** engrenagem no canto de baixo, à esquerda (Settings) › primeira aba (General; em algumas versões, About) › linha Language › Português do Brasil › botão Relaunch.

Não usa o Obsidian? Tudo bem. As pastas são comuns e abrem pelo Finder (Mac) ou pelo Explorador de Arquivos (Windows).

## Problemas do primeiro dia

| O que acontece | O que fazer |
|---|---|
| "Pedi um anúncio e o Claude começou a fazer perguntas sobre o meu negócio" | É o esperado quando ainda não existe um negócio seu. Responda as cinco perguntas e diga "pode". Ele volta ao anúncio em seguida |
| "Pedi uma página de vendas e ele quer preencher uma ficha antes" | Página, VSL e sequência só saem com a COP do produto preenchida. Preencha com ele; depois ele escreve |
| Digito `/` e as skills do BLACK UNLEASHED não aparecem | A pasta escolhida não é a do BLACK UNLEASHED, ou é uma pasta de dentro dela. Escolha a pasta inteira e comece uma conversa nova. Veja `12-problems-and-questions.md` |
| O Claude responde de forma genérica, sem conhecer os meus projetos | Mesma causa. Confira a pasta e abra uma conversa nova |
| "O Claude pede um repositório do GitHub" | Veja `14-claude-screens-terminal-and-login.md` |
| "A tela está diferente da que apareceu na aula" | O aplicativo do Claude muda com frequência. Procure as mesmas duas coisas: aba Code e a pasta do BLACK UNLEASHED. Se não achar, mande um print ao suporte |
| "Não sei se a instalação terminou" | Abra o Claude na pasta e diga "confere a instalação". A última linha deve dizer TUDO CERTO. Veja `03-install-step-by-step.md` |
| O aplicativo diz que bati o limite de uso | É o limite do seu plano do Claude. Veja `12-problems-and-questions.md` |

---

*v2.3 · quinta 24/12/2027*
