---
tipo: playbook
area: marca
status: em-revisao
ticket: <id do ticket>
criado: 2027-11-04
---

# Playbook · marca

> Playbook inicial: um índice do que já existe no cofre para montar a marca (brand book, identidade visual e tom de voz). Não traz regra nova: aponta as skills, os validados e a base da área.

## Skills da área

Skills do agente Marca, em `.claude/skills/<skill>/SKILL.md`. A primeira é o método da Ficha-DNA; as cinco seguintes são as ferramentas da entrevista, nesta ordem, quando ainda não há Ficha-DNA nem brand book.

| Skill | Para quê | Quando usar |
|---|---|---|
| `plataforma-de-marca` | Constrói a Ficha-DNA do negócio em três tempos (o que já existe, primeira versão com hipóteses marcadas, kit de pesquisa) e diz o que o bloco A da COP herda. | Negócio novo, antes da COP de um produto, rebranding ou conteúdo sem linha. |
| `conducao-raio-x` | Conduz a reunião de briefing com o expert para tirar história em vez de teoria, e aponta o que falta perguntar. | Na preparação, durante e logo depois da call de Raio-X. |
| `voz-de-marca` | Extrai o guia de voz do expert ou da marca em 4 passos (descobrir, definir, demonstrar, entregar). | Para a voz de cada marca e de cada projeto. |
| `persona-por-repudio` | Define persona e posicionamento pelo que a marca abomina e ama, com a antipersona. | Ao criar ou revisar o posicionamento de expert, marca ou oferta. |
| `storytelling-de-conversa` | Garimpa e escreve histórias de produto e de marca, incluindo a história de origem. | Com respostas do Raio-X, áudio do expert ou acontecimento do dia. |
| `credibilidade-do-expert` | Garimpa, classifica e redige a credibilidade de quem assina a oferta. | Ao escrever ou revisar a seção "quem sou eu", ou quando o expert tem currículo e ninguém sabe. |
| `prisma-pensa-sente-deseja` | Monta o que uma persona concreta pensa, sente e deseja. | Depois da pesquisa de público e antes de promessa, big idea e lead. |
| `anti-ia` | Filtro contra a cara de IA na copy em português. | No texto final, antes de entregar. |

## Validados da área

Ainda não há validado de marca em `03-Validados/`. Quando algo da marca der resultado, o `/guardar-resultado` grava o registro e acrescenta a linha no seu playbook, `03-Validados/Meu-Playbook-Marca.md`.

## Base que já existe

- `_Sistema/Fabrica/Agentes/marca/AGENTS.md`: o agente dono da área (o que recebe, o que entrega, onde grava).
- Na marca:
  - `02-Projetos/<Negocio>/CLAUDE.md`: quem é, o estado da base e as regras do dono;
  - `02-Projetos/<Negocio>/Marca/Ficha-DNA.md`: a marca inteira (o porquê, o público, o inimigo, a promessa, os atributos, as linhas editoriais), uma por negócio;
  - `02-Projetos/<Negocio>/Marca/Identidade.md`: tom de voz, brand book, glossário e disclaimers; o logo em `Marca/Logo/`;
  - `02-Projetos/<Negocio>/Marca/Catalogo.md` e `Provas-e-Objecoes.md`: produtos, preço e escada; história, provas, FAQ e objeções.
- `_Sistema/Modelos/Projetos/Negocio/`: o molde de negócio vazio que o `/novo-projeto` copia.

## Regras do playbook

As regras que nascem dos seus resultados ficam no seu playbook: `03-Validados/Meu-Playbook-Marca.md`. O `/guardar-resultado` cria esse arquivo na primeira linha e acrescenta as seguintes, com o ok do dono. Quem lê este playbook lê também o do dono; onde os dois discordam, vale o do dono. Este arquivo é do produto: uma atualização pode trocá-lo, o do dono nunca.
