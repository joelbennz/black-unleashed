# Inventário de criativos e Pedido de criativo (contrato Tráfego ↔ Copy ↔ Criação)

> O Tráfego não espera faltar criativo para pedir. Ele mantém um inventário por camada e por ângulo, e quando um gatilho dispara, faz o **Pedido de criativo** no formato abaixo. A Copy escreve, a Criação produz e o criativo volta ao Tráfego como teste PAUSADO. O contrato completo, com quem grava o quê, está em `_Sistema/Fabrica/Contratos.md`, seção "Tráfego ↔ Copy ↔ Criação".

## 1. Inventário

**Onde:** nas próprias peças. Cada criativo é a nota dele em `02-Projetos/<Negocio>/<projeto>/4-Entregas/Anuncios/`: os números (`cliques`, `vendas`, `custo_por_venda`), a camada (`camada:`), o ângulo (`angulo:`) e o estado (`estado_anuncio:`) vão no cabeçalho; o formato e os outros campos abaixo, na seção "Resultado" da peça. A visão de todos juntos é a aba Resultados do `Painel.base` do projeto; não existe tabela à parte no cofre. Dono: Tráfego. Atualizado em toda rodada da rotina.

```
| ID | Camada | Ângulo | Formato | Estado | Desde | Campanha · anúncio (id) | Gasto | Compras | CPA | Impressões | CTR link | CTR pico | Hook rate | Freq. 7d | Origem (nota da Criação / Pedido) |
```

- **ID:** o ID de peça do cofre (ex.: `JP-A012-dor-silenciosa`); sem ID, use o nome do anúncio.
- **Camada:** `topo` (inconsciente: curiosidade, sem termo técnico) · `meio` (consciente do problema: fala técnico, mostra outra solução, quebra objeção) · `fundo` (consciente do produto: oferta, prova, garantia, urgência). Para a estrutura de campanha, meio e fundo andam juntos (seção 2 do `SKILL.md`); no inventário ficam separados, para saber qual falta.
- **Ângulo:** a ideia que o criativo vende, em 2 a 4 palavras (ex.: "inimigo: o algoritmo", "prova: aluna em 30 dias").
- **Números:** reais, do conector, com o período no cabeçalho da tabela. Nada inventado. **CTR pico** = o maior CTR do link do criativo num dia com ≥ 1.000 impressões; só sobe.
- **Classificação:** `meio` cita o problema com termo técnico, outra solução ou o mecanismo, mesmo dizendo o nome do produto; `fundo` fala de oferta, preço, bônus, garantia ou urgência. Criativo cujo assunto não leva à oferta (ex.: técnica de bolo para um curso de precificação) recebe `fora-da-oferta` na coluna Ângulo e não sobe sem ajuste: diga o porquê e proponha a ponte.

**Estados:**

| Estado | Quando |
|---|---|
| `aguardando` | Chegou da Criação, aprovado, ainda não subiu |
| `testando` | Ativo há menos de 3 dias ou com menos de 2× o CPA máximo de gasto *(proposta)* |
| `campeao` | ≥ 3 compras no período com CPA ≤ 80% do CPA máximo, **ou** é o anúncio que o CBO escolheu (≥ 50% do gasto do conjunto) com CPA dentro da trava *(proposta da skill, a confirmar pelo dono)* |
| `fadiga` | Era campeão ou bom e agora bate um gatilho de fadiga (seção 2) |
| `perdedor-bussola` | Não vende, mas fica ligado dentro de um CBO que vende (ajuda o Meta a achar o público) |
| `pausado` | Pausado por regra (R2), por fadiga crítica ou pelo dono; com o motivo na coluna Origem |

## 2. Gatilhos de pedido

| Gatilho | Condição (números: *(proposta da skill, a confirmar pelo dono)*; o Mandato pode mudar) | Pedido |
|---|---|---|
| **Camada curta** | Menos de **N** criativos ativos (`testando` + `campeao` + `perdedor-bussola`; `fadiga` não conta) numa camada: topo 3, meio 2, fundo 2 *(proposta)* | Ângulos novos para a camada que falta (3, para o teste 1-1-3) |
| **Fadiga chegando** | Frequência 7d **≥ 3** (prospecção) ou **≥ 3,5** (remarketing) · CTR do link **30%** abaixo do pico do próprio criativo (com ≥ 1.000 impressões) · CPA **+40%** sobre a média dos 7 dias anteriores *(proposta)* | 3 variações do mesmo conceito (o conceito ainda vale; a execução cansou). Peça já: a produção leva tempo |
| **Campeão novo** | Criativo virou `campeao` | **Automático:** "escreva 3 a 5 variações disto" (gancho novo, mesmo ângulo; mesmo gancho, outro formato) |
| **Camada inteira morta** | Todos os criativos da camada em `fadiga` ou `pausado` | Pedido urgente + avise o dono: a campanha da camada vai parar |

**Sem pedido repetido.** Antes de abrir, confira os pedidos abertos no `Trafego/Decisoes.md` do funil. Chave: campeão novo e fadiga = o ID do criativo de referência; camada curta e camada morta = a camada. Já existe pedido aberto com a chave: não abra outro, atualize os números nele. Na primeira rodada do inventário, todo campeão conta como novo, mas vale a mesma chave.

## 3. Pedido de criativo (formato padrão)

```
## Pedido de criativo PC-AAAAMMDD-<n> · <projeto>
- Gatilho: camada curta | fadiga | campeão novo | camada morta
- Camada: topo | meio | fundo
- Ângulo: <novo: qual> | <variação do campeão ID>
- Público: quem é e o nível de consciência (inconsciente / consciente do problema / do produto)
- Campeão de referência: ID · gancho (as palavras dos 3 primeiros segundos ou a headline) · números reais (gasto, compras, CPA, CTR link, hook rate, período)
- O que mudar: gancho | formato | prova | abertura (o resto fica)
- Quantas variações: 3 a 5
- Formato: vídeo 9:16 até 30 s | estático 1080×1350 | carrossel | Reels com fala do dono
- Produção: gravação do dono | IA (dentro do teto de crédito do Mandato: R$ ___ ; sem teto ou teto zero = pedir ok)
- Prazo: copy em minutos, produção em horas (gravação do dono = espera do dono, escrita aqui)
- Volta para: Tráfego, como teste PAUSADO na campanha <nome>
```

## 4. O caminho do pedido

**Orquestrador (Paperclip), pedido vira ticket entre agentes:**
1. O Tráfego anota o pedido aberto no `Trafego/Decisoes.md` do funil e abre um ticket para a **Copy de Oferta** (anúncio pago; é o padrão) ou para a **Copy de Conteúdo** (quando o campeão é post orgânico ou o pedido é de topo com cara de Reels), com o pedido no corpo, o ticket da rotina como pai e o Diretor de Copy em cópia.
2. A Copy escreve as variações (`bateria-de-anuncios-dr`, `ganchos-de-conversa`, `copy-unleashed`), passa pelo Revisor e pelo portão da copy, e abre o ticket de produção para a **Criação** (Diretor de Criação, que distribui ao Vídeo ou à Imagem), com o pedido original junto.
3. A Criação produz: **gravação do dono** (roteiro + espera do dono) ou **IA** (só dentro do teto de crédito do Mandato; sem teto, pede o ok do gasto). Grava a nota da peça em `4-Entregas/Anuncios/` (com `status: em-revisao`; a mídia fica na pasta de mídia, no mesmo caminho) e devolve o ticket ao Tráfego.
4. O Tráfego põe o criativo no inventário como `aguardando`, cria o anúncio **PAUSADO** na campanha certa e pede o ok para ligar (ou liga pela R6 do Mandato, se estiver ligada).

**Front (um Claude só), mesma conversa:**
1. Mostre ao aluno o pedido no formato da seção 3, com o motivo em uma linha ("seu topo tem 1 criativo ativo; o teste precisa de 3").
2. Chame a skill de copy (`copy-unleashed`) na mesma conversa, com o pedido como briefing. Ela segue o caminho dela (diagnóstico → estrutura → copy) e o aluno aprova.
3. Produção: com gravação, entregue o roteiro e diga o que gravar; depois a edição pela `estudio-video`. Com IA (`gerar-video`), só dentro do teto de crédito do Mandato ou com o ok do aluno.
4. Volte ao tráfego: inventário como `aguardando`, anúncio criado PAUSADO, pedido de ok para ligar.

## 5. Sem direcionamento ("tá aqui meus anúncios, sobe aí")

No Copiloto, sempre:
1. **Classifique cada criativo** em topo, meio ou fundo, com o ângulo, numa tabela (o critério está na seção 1). Na dúvida, diga por que pôs naquela camada.
2. **Escolha a estrutura** pela tabela da seção 2 do `SKILL.md`: conta começando = **um** CBO; com 3 ângulos de topo, teste `1-1-3`; com meio/fundo, `1-2-4 a 5` no remarketing; low ticket, `1-1-3` de low ticket.
3. **Proponha o orçamento** pelo ticket líquido (seção 5 do `SKILL.md`), com a conta mostrada e dentro do teto.
4. **Diga o que falta:** se uma camada não tem criativo suficiente para a estrutura escolhida, diga qual camada, quantos faltam e já ofereça o Pedido de criativo.
5. **Crie tudo PAUSADO** depois do ok da estrutura, confira o `PAUSED` na resposta e peça o ok para ligar, um item por ação.
6. Abra o inventário com os criativos que subiram (`testando` depois de ligados).

Falta o básico (ticket líquido, teto, conta ou pixel)? Faça as perguntas da apresentação (`modos-e-mandato.md` §1) antes de propor qualquer estrutura.
