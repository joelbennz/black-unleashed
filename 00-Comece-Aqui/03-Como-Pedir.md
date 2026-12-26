# Como pedir

> Uma cola de pedidos prontos. Copie, troque o que está entre `< >` e cole no Claude. Você não precisa saber o nome da skill: basta pedir com as suas palavras, e o Claude escolhe a certa.

**Três regras que valem para tudo:**

1. **Diga o projeto.** "Para o projeto `<nome>`..." faz o Claude ler o negócio (quem é, a marca e as suas regras) e o projeto antes de começar. O nome do projeto leva uma etiqueta na frente (`P.OF-` para vender, `P.CT-` para conteúdo, `P.PD-` para construir um produto), como em `P.OF-Avaliacao-Online`. Tem mais de um negócio? Diga também qual: "para o projeto `<nome>` do negócio `<negócio>`...". Ainda não tem negócio? Conte ao Claude o que você vende, e ele cria tudo com você ([[02-Primeiro-Projeto]]).
2. **Rascunho fica no chat.** Nada vira arquivo até você dizer **"aprovado"**, **"pode gravar"** ou **"salva"**. Antes de gravar, ele mostra onde vai gravar e pergunta se pode.
3. **Inventado vem marcado.** O que você não deu e a skill criou aparece como `[INVENTADO]`; o que é do seu negócio e falta (preço, condição) aparece como `[INSERIR ...]`.

---

## ✍️ Copy (copy-unleashed)

Para: **página de vendas, advertorial (pré-venda), VSL, headline e anúncio**, pensados para quem chega frio de anúncio (Meta e Google).

Como ela trabalha: primeiro coleta o briefing, depois faz um **diagnóstico** (em que nível de consciência o cliente chega, qual a ideia central, se a oferta está forte), propõe a **estrutura** e **para** para você aprovar. Só depois escreve. Página de vendas, VSL e sequência de e-mails pedem antes a ficha do produto (a COP) preenchida: se faltar, o Claude preenche com você primeiro. A copy sai com toda a força que a oferta e a prova sustentam, sem suavizar por medo. No fim, ela oferece uma **revisão de risco** (Meta, Google e lei brasileira), que é **opcional e só roda se você pedir**: aponta cada trecho com risco e uma versão alternativa ao lado, e você escolhe o que trocar.

**Simples**
```
Para o projeto <nome>, escreve 5 opções de headline para a página de vendas.
```

**Intermediário**
```
Para o projeto <nome>, quero a copy de uma página de vendas para tráfego frio do Instagram.
Pode fazer o briefing comigo pelo chat.
```

**Avançado**
```
Para o projeto <nome>, quero o roteiro de uma VSL de uns 12 minutos para tráfego frio, seguindo a Diretriz de VSL da base.
O cliente chega sabendo que tem o problema, mas não conhece a solução.
Antes da estrutura, me diga se a oferta está fraca e o que falta nela.
Depois escreve uma seção por vez e espera o meu ok antes da próxima.
```

> Dica: se preferir, peça o **formulário de briefing**. Ele abre no navegador, você preenche e cola as respostas no chat.

---

## 🌐 Página (pagina-foda)

Para: **montar a página de verdade** (landing page, página de vendas, captura, site de serviço) a partir de uma copy já aprovada, conferida no celular e no computador.

Como ela trabalha: pergunta qual **referência visual você ama**, mostra **3 direções visuais** para você escolher (é a única pausa) e vai até o fim sozinha. **Não publica no ar sem você pedir.** Imagem gerada por IA gasta crédito e só acontece com o seu ok.

**Simples**
```
Monta a página do projeto <nome> com a copy aprovada que está em 4-Entregas/Paginas.
```

**Intermediário**
```
Monta a página do projeto <nome> com a copy aprovada.
A referência visual que eu amo é <link ou print>. O logo está na pasta Marca do negócio e as fotos em Materiais.
Link do checkout: <link>. WhatsApp: <número>.
```

**Avançado**
```
Monta a página do projeto <nome> no padrão do Playbook de páginas, celular primeiro.
Referência: <link>. Vai rodar anúncio na Meta, então quero a medição completa (pixel <ID>, UTM até o checkout).
Use no máximo 3 animações do banco, uma por dobra.
Quando estiver pronta, me mostra os prints e a lista do que falta. Depois eu peço para colocar no ar.
```

> Ajustes que você pode pedir depois: "mais calmo", "mais ousado", "mais animação", "melhorar tipografia", "melhorar espaçamento", "colocar no ar".

---

## 🎙️ Transcrição (video-to-text)

Para: transformar **vídeo em texto**, seja arquivo do computador ou link (YouTube, Instagram, TikTok, Vimeo, Drive). Separa o que é **falado** do que **aparece na tela** (slides, tabelas, código, números).

O que ela não faz: não identifica quem está falando, e vídeo com mais de 2 horas pode precisar ir sem a leitura da tela.

**Simples**
```
Transcreve este vídeo: <link>
```

**Intermediário**
```
Transcreve esta aula para eu estudar: <link>. O vídeo é em português.
Guarda como referência no projeto <nome>.
```

**Avançado**
```
Transcreve esta VSL de concorrente: <link>. Está em português.
Quero a fala e o que aparece na tela, separados.
Depois me mostra a estrutura dela (gancho, história, mecanismo, oferta, garantia, CTA) para eu estudar no projeto <nome>.
```

> Onde fica: a transcrição entra no material bruto de um estudo, na pesquisa do projeto (`2-Inteligencia/`): em `Concorrentes/` se é de quem disputa o seu cliente, em `Referencias/` se é aula, podcast ou curso. Os seus vídeos vão para `2-Inteligencia/Referencias/` do seu projeto de Conteúdo (`02-Projetos/<Negocio>/<projeto>/`). O estudo que serve a mais de um projeto sobe para `04-Mercado/`, nas mesmas pastas.
> Vídeo de reunião ou assunto sigiloso? Avise antes: a leitura da tela usa um serviço grátis do Google que pode usar o conteúdo enviado. Dá para transcrever só a fala.

---

## 🎬 Edição de vídeo (estudio-video)

Para vídeo **vertical** (Reels, anúncio, criativo), em dois formatos:

- **Falado:** você olhando para a câmera, gravado no celular. Corta pausas, respiros e erros, põe legenda palavra por palavra e encaixa animações presas ao que você fala.
- **100% animado:** você grava **só o áudio** (m4a, mp3 ou wav) e ela monta telas animadas presas às palavras, sem o seu rosto e sem legenda (o texto grande de cada tela faz esse papel).
  Sem vontade de gravar? Mande **só o roteiro em texto**: ela gera a narração com voz de IA, com um narrador e quantos personagens quiser (a fala entre aspas é do personagem citado antes). Ela te mostra as vozes escolhidas antes de montar. Precisa da chave do Gemini (ligue com "vamos conectar as ferramentas").

Nos dois, ela confere o resultado antes de exportar. O que ela **ainda não faz**: vídeo deitado (16:9) e vídeo com mais de uma câmera.

Antes de pedir: coloque o vídeo (ou o áudio) na **Entrada** da pasta de mídia (`Cofres/BLACK-UNLEASHED-Midia/00-Entrada/`, ao lado do cofre), um por arquivo e com nome que diga o que é. O Claude arruma cada um na pasta da peça; se não souber de qual peça é, ele pergunta. Nos pedidos abaixo, `<arquivo>` é o que você deixou nessa Entrada.

**Simples**
```
Edita o vídeo <arquivo>.mp4 que está na Entrada da mídia: corta as pausas e os erros e põe legenda.
É do projeto <nome>.
```

**Intermediário**
```
Edita o vídeo <arquivo>.mp4 que está na Entrada da mídia, no padrão do Playbook de vídeo, com música e efeitos.
É um anúncio do projeto <nome>. No fim, entra o logo da marca.
```

**Animado (só áudio)**
```
Faz um vídeo 100% animado com o áudio <arquivo>.m4a que está na Entrada da mídia, no padrão do Playbook.
É um conteúdo do projeto <nome>. Quando eu falar "<número>", mostra o número subindo.
```

**Animado sem gravar (só o texto)**
```
Faz um vídeo 100% animado com este roteiro, gerando a voz:
<cole o roteiro, uma frase por linha; falas de personagem entre aspas>
Narrador com voz grave e calma. O <personagem> fala de um jeito <malandro, cansado, animado...>.
```

**Avançado**
```
Edita o vídeo <arquivo>.mp4 que está na Entrada da mídia, no padrão do Playbook, com música e efeitos.
É um anúncio do projeto <nome>. Gancho com a frase "<promessa>" e destaque na palavra <palavra>.
Quando eu falar "<objeção>", risca a objeção e mostra a virada.
Quando eu falar do painel, mostra o print 02-Projetos/<Negocio>/<projeto>/Materiais/<print>.png numa janela.
Fecha com o botão "CLICA AQUI EMBAIXO".
```

> Música e efeitos só entram se você pedir **com essas palavras**. O vídeo original nunca é alterado. Cada versão sai na pasta `trabalho/` da peça, na pasta de mídia, como `-v001`; cada ajuste vira `-v002`, `-v003`, e o anterior fica guardado. A versão que você aprovar vai para a pasta `final/` da peça, com o formato no nome (`<assunto>-9x16.mp4`).
> A conferência mede corte, legenda, ritmo e som. Ela não mede gosto: assista antes de aprovar.

---

## 🏆 Guardar o que deu certo (/guardar-resultado)

Para: quando uma peça **deu certo** e você quer que a agência repita. Guarda em `03-Validados/` com o porquê, e sugere uma regra nova para o seu playbook da área (`03-Validados/Meu-Playbook-<Área>.md`).

Dois jeitos de validar. O Claude pergunta: **tem número ou é um padrão que você quer repetir?**

- **Pelo número:** foi ao ar e o número provou. Traga o que foi medido (cliques, vendas, custo por venda, visualizações). É o que prova que vende.
- **Pelo dono:** você olhou e disse "é esse o padrão" (um design de página, um jeito de VSL, um tom de anúncio). Não precisa de número, precisa do porquê. Quando o número chegar, o mesmo registro vira validado pelo número.

**Simples**
```
/guardar-resultado
```

**Intermediário**
```
O anúncio do projeto <nome> que aprovamos semana passada deu 3,2% de cliques no Meta Ads.
Quero guardar esse resultado.
```

**Avançado**
```
/guardar-resultado
A página de vendas do projeto <nome> rodou de 01/11 a 15/11 na Meta.
Converteu 4,1% contra 2,3% da versão anterior: 41 vendas a R$ 97.
Acho que foi a headline com a pergunta do cliente.
Se fizer sentido, sugere a linha nova para o meu playbook de páginas.
```

**Pelo dono (sem número)**
```
/guardar-resultado
Esse jeito de abrir a VSL do projeto <nome>, com a cena do cliente antes da promessa, é o meu padrão.
Ainda não rodou. Quero que todo roteiro novo abra assim, porque é como eu falo com o cliente na vida real.
```

---

## 🧹 Arrumar o cofre (/arrumar-cofre)

Para: quando há **arquivos soltos** (na `00-Entrada` do cofre, na `00-Entrada` da pasta de mídia, na raiz do cofre ou fora do lugar dentro de um projeto). Mostra uma tabela com para onde vai cada arquivo e por quê, e **só move o que você aprovar. Nunca apaga nada.**

**Simples**
```
/arrumar-cofre
```

**Intermediário**
```
Arruma a minha Entrada. Os prints que estão lá são do projeto <nome>.
```

**Avançado**
```
/arrumar-cofre
Os vídeos que estão na Entrada da mídia são do anúncio do projeto <nome>: põe na pasta dessa peça.
As transcrições de concorrentes vão para a pesquisa do mesmo projeto,
e o que for de um projeto que ainda não existe pode ficar na Entrada.
Me mostra a tabela que eu escolho os números.
```

---

**Não achou o seu pedido aqui?** Peça com as suas palavras. Se o Claude não souber onde gravar ou qual skill usar, ele pergunta.
