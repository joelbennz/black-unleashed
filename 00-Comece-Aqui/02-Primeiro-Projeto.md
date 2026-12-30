# Primeiro projeto

> No cofre, todo trabalho começa por um **negócio** e, dentro dele, um **projeto**. O negócio é você, a sua empresa ou um cliente seu: guarda quem é, a marca e as suas regras. O projeto é uma frente de trabalho: vender algo, publicar conteúdo ou construir um produto. Tudo que a agência cria fica dentro de um projeto. Você não precisa montar nada disso à mão: conte o que vende, e o Claude cria o negócio com você em uns 5 minutos.

## 1. Abra a agência no app do Claude

1. Abra o app do Claude no computador e vá na aba **Code** (a aba Chat, a conversa normal, não enxerga o cofre).
2. Escolha a pasta do cofre: `Cofres` › `BLACK-UNLEASHED`. Só ela: a pasta da mídia entra sozinha.
3. Confira: se você abriu uma pasta de dentro (por exemplo, `02-Projetos`), o Claude não acha as regras do cofre.

4. Deixe o Claude trabalhar com menos pausas: aperte **Ctrl + Shift + M** (no Mac, **Cmd + Shift + M**) e escolha **Automático**, a opção marcada como "Recomendado". É uma vez só: as próximas conversas nessa pasta já abrem assim.

> No Automático, o Claude faz sozinho o que é de baixo risco, como criar pastas, escrever textos e separar imagens. Antes de ativar anúncio, mudar orçamento, publicar página, enviar mensagem por um conector ou comprar, ele continua pedindo o seu ok, salvo o que você liberar num Mandato de Tráfego. As perguntas sobre o seu negócio e a aprovação das peças continuam com você.
>
> O Automático não aparece? Escolha o Opus mais recente no seletor de modelo. Se a sua conta é de uma empresa, o administrador pode ter desligado essa opção.

> Prefere o Terminal? `cd ~/Cofres/BLACK-UNLEASHED` e `claude` (no Windows, abra a pasta no Explorador, digite `powershell` na barra de endereço, Enter, e rode `claude`). No Terminal, a conversa já abre no modo Automático quando o Claude está em dia. Se não abrir, aperte Shift + Tab até aparecer o modo automático.

## 2. Conte o que você vende, ou peça qualquer coisa

Abra uma conversa e escreva do seu jeito, por exemplo: **"quero um anúncio"** ou **"vendo um curso de inglês para adultos por R$ 497"**.

Como o cofre ainda não tem nenhum negócio seu, o Claude não cria peça de primeira. Antes ele precisa conhecer o negócio. Leva uns 5 minutos e são **cinco perguntas, uma por vez**. As quatro primeiras:

| # | Pergunta | Exemplo de resposta |
|---|---|---|
| 1 | **De quem é o negócio?** Seu (ou da sua empresa) ou de um cliente seu | "É meu" |
| 2 | **É uma ideia ou já está rodando e vendendo?** | "Já vendo há dois anos" |
| 3 | **O que é e o que vende?** O nome, o que vende e para quem | "Clínica Bem Estar. Avaliação de postura por vídeo, R$ 97, para quem trabalha sentado" |
| 4 | **O que você já tem?** Ele pede o material: site, Instagram, página de vendas, PDF, áudio | Cole os links ou diga "nada ainda" |

Depois vem a quinta, sobre as **regras**: se há algo proibido ou que nunca se promete. Exemplo: "nunca prometer cura". "Não" também vale.

Se não souber alguma resposta, diga "não sei ainda" ou "não tenho". Ele anota e segue. Tudo se edita depois.

No fim, ele mostra as pastas que vai criar e o que entendeu do seu negócio, e pergunta: *"Vou criar isto. Pode?"*. Quer mudar algo? Diga. Está certo? Responda **"pode"**. No modo Automático, ele grava sem parar para pedir. No Manual, clique em **Permitir** quando ele pedir permissão para gravar.

> Tem agência? Cada cliente é um negócio. A sua agência também é um negócio, para os projetos dela.

## 3. O que fica pronto

O cofre guarda tudo em dois níveis. O **negócio** é você, a sua empresa ou um cliente: guarda quem é e a marca. O **projeto** é uma frente de trabalho dentro do negócio. Toda peça fica dentro de um projeto.

```
02-Projetos/Clinica-Bem-Estar/          ← o negócio (nunca recebe peça)
├── CLAUDE.md                           ← quem é, o Estado da base e as suas regras
├── Marca/                              ← a marca, que vale para todos os projetos
│   ├── Ficha-DNA.md                    ← a marca inteira (fecha na entrevista de marca)
│   ├── Identidade.md                   ← tom de voz, cores, glossário e o que nunca dizer
│   ├── Catalogo.md                     ← os produtos e os preços
│   ├── Provas-e-Objecoes.md            ← história, provas, depoimentos e objeções
│   └── Logo/
├── Painel.base                         ← o painel do negócio inteiro
└── P.OF-Avaliacao-Online/              ← o projeto (uma Oferta)
    ├── CLAUDE.md                       ← o retrato do projeto: o que é, a fase, os produtos
    ├── 1-Direcao/                      ← metas, decisões e o que está sendo feito agora
    ├── 2-Inteligencia/                 ← a pesquisa: público, concorrentes, referências
    ├── 3-Estrategia/                   ← a ficha do produto (a COP), os ângulos e os funis
    ├── 4-Entregas/                     ← as peças, uma por arquivo (anúncios, página, VSL, e-mail...)
    ├── 5-Resultados/                   ← os relatórios e o que os números ensinaram
    ├── Materiais/                      ← o que vem de fora (briefing, fotos, prints)
    ├── _Arquivo/                       ← o que saiu de cena (nada se apaga)
    └── Painel.base                     ← o painel do projeto: abra primeiro
```

O nome do projeto leva uma **etiqueta** na frente, que diz o tipo. São três:

- **`P.OF-` Oferta:** vender alguma coisa (um produto, um serviço, um lançamento). Tem página ou anúncio? É Oferta.
- **`P.CT-` Conteúdo:** uma voz que publica (você ou a sua marca). É um projeto só para todas as redes dela, não um por rede.
- **`P.PD-` Produto:** construir algo que ainda não existe (um curso, um e-book, um aplicativo, um serviço novo).

Você não precisa escolher: o Claude decide pelo que você contou e confirma em uma linha.

O que você contou e o material que mandou já entram nos arquivos, como **provisório**. Nada é inventado: o que faltou (um preço, uma garantia) fica marcado como `[INSERIR ...]`.

> Quer ver um pronto antes? Abra `02-Projetos/Exemplo-Talk-Unleashed/`: é um negócio de exemplo. Só para ler: não grave trabalho seu lá.

## 4. O mapa da base

Quando termina de criar, o Claude mostra o **Estado da base**: uma lista curta que diz o quanto o cofre já sabe do seu negócio.

- ⬜ **não começado:** o arquivo está em branco.
- 🟡 **provisório:** ele preencheu com o que você disse e com o seu material. Você ainda não conferiu.
- ✅ **aprovado:** você leu e deu o ok.

Esse mapa fica no `CLAUDE.md` do negócio e muda conforme a base cresce.

**Já dá para pedir peças.** Quanto mais completa a base, melhor elas saem. Se você chegou pedindo um anúncio, é agora que o Claude volta a ele.

## 5. Peça a primeira peça

**Peça pequena sai na hora.** Anúncio, headline, legenda, post, mensagem de WhatsApp e e-mail avulso: o Claude lê o que a base já sabe e pergunta só o que falta, **no máximo 3 perguntas**. As suas respostas ficam gravadas na ficha (a do produto, o Catálogo ou a Identidade), então ninguém pergunta a mesma coisa duas vezes. Com isso, o rascunho aparece na conversa.

**Peça grande vem depois da ficha do produto.** Página de vendas, VSL e sequência de e-mails só saem com a **COP** do produto preenchida. A COP é a ficha que guarda a promessa, o público, as provas, a oferta e a garantia daquele produto. Se ela estiver em branco, o Claude preenche com você primeiro e escreve depois. Em seguida vêm um diagnóstico e uma estrutura que você aprova, e só então a copy.

Três coisas que você vai ver no texto:

- **`[INSERIR ...]`** é um dado do seu negócio que você ainda não deu (preço, link, garantia). Troque pelo real.
- **`[INVENTADO]`** é algo que ele criou para completar a peça (um número, um depoimento). Troque pelo real ou tire.
- **"Feita com a base provisória."** Essa linha aparece no fim da peça quando a Ficha-DNA ou a COP ainda não têm o seu ok. A peça vale. É só um lembrete de que ela fica mais precisa com a base aprovada.

## 6. Aprove

O rascunho fica na conversa. Peça os ajustes que quiser. Quando gostar, diga **"aprovado"** (ou "pode gravar"). O Claude mostra onde vai gravar, pergunta se pode e grava a peça em `4-Entregas/`, na pasta do tipo dela (um anúncio vai para `Anuncios/`).

Cada peça é um arquivo, e ele tem um **status** no cabeçalho: `em-revisao` (esperando você), `aprovado`, `no-ar`. A peça **não muda de pasta** quando você aprova: só o status muda.

Às vezes um profissional entrega uma peça sem você estar olhando. Ela é gravada com o status `em-revisao`. Para achar essas peças, abra o **Painel** do projeto (`Painel.base`), na aba **Esperando você**, ou pergunte: "o que espera por mim?". Leu e gostou? Diga "aprovado", e o status muda.

## 7. Deixe a base forte

Quando tiver uns 15 minutos, abra um chat novo e cole a frase que o Claude deixou pronta no fim da criação do projeto: **"ativar o time de Criação no projeto <marca> › <projeto>; quero fazer a entrevista de marca"**. Pode ser por áudio. O Claude pergunta sobre a sua história, o seu público e o que você defende, e com isso fecha a **Ficha-DNA**, o arquivo que guarda a marca inteira. Com ela aprovada, o tom e os ângulos das peças ficam mais precisos.

Você também pode mandar, a qualquer hora, a sua história, as suas provas e as objeções dos clientes, em áudio ou texto, e pedir **"organiza isso na base do negócio"**. Ele mostra onde vai gravar antes.

Nada disso trava o trabalho. É um convite: as peças já saem com a base provisória.

## 8. Outro negócio ou outro projeto: o `/novo-projeto`

Para abrir um segundo negócio (um cliente, por exemplo) ou outro projeto no mesmo negócio, digite **`/novo-projeto`**. Ele mostra a lista dos seus negócios e você escolhe um ou pede "negócio novo".

- **Negócio novo:** as mesmas cinco perguntas da seção 2.
- **Projeto novo em um negócio que já existe:** ele pergunta só o que falta, como o nome e o objetivo do projeto, e aproveita a marca que já está lá.

Vende e também publica conteúdo? Abra um projeto de Oferta e um de Conteúdo no mesmo negócio.

## 9. Dois jeitos de trabalhar

- **A Mesa do Arquiteto:** um chat só. O Claude escreve com você, na conversa, a copy e o conteúdo, e chama os outros profissionais quando precisa: pesquisa, revisão, dados, vídeo, página e código.
- **A agência em paralelo:** além da Mesa, um chat para cada time em cada projeto. Abra um chat novo e peça: "ativar o time de Copy no projeto <marca> › <projeto>" (ou de Criação, ou de Tráfego; `/copy`, `/criacao` e `/trafego` fazem o mesmo). O chat fica com esse projeto do começo ao fim e sugere o nome para você dar a ele (`Copy · <marca> › <projeto>`), para fixar na barra lateral. Pedido pequeno de outra área, como a imagem do anúncio que acabou de ser escrito, sai no mesmo chat. Fechou o chat? Abra outro com a mesma frase: ele continua do que está gravado na pasta do projeto. Para saber o que andou, pergunte na Mesa: "o que a equipe entregou?". Vários chats ao mesmo tempo gastam o limite do plano mais rápido.

Pedidos prontos: [[03-Como-Pedir]].
