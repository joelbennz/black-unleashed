---
tipo: especificacao
ticket: <id do ticket>
status: em-revisao
versao: 2
criado: 2027-10-26
atualizado: 2027-10-26
autor: Gestão de Skills
---

# ESPEC · o que cada efeito faz (sala limpa) · v2

> Escrito a partir do **comportamento visível** de cada efeito. Sem código, sem nomes de variável e sem tempos, limites ou ajustes do original. **Os tempos são decisão de quem implementa**: o ESPEC só diz a ordem dos momentos, a palavra que dispara cada um e o critério ("dá para ler", "assenta sem quicar"). Quem implementa (o Designer de Página) mede na folha e escolhe. **Não abra o `studio/`.** Dúvida: pergunte no ticket.
>
> v2 (volta 1 do Revisor): tirados os tempos e limites que vinham do original; "Onde falha" reescrito como **Riscos**, com a nossa própria divisão (espaço, recorte, movimento, tempo); contador em fonte de conta; palavra-chave na cor de destaque ou no degradê.

## Regras comuns a todos

- **Marca do cliente em tudo.** Cor, fonte, raio de canto, brilho e ícone saem do `marca.json` (`marca.schema.json`). Nenhuma cor escrita no código. Trocar a marca troca o efeito inteiro.
- **Preso à palavra.** Cada momento do efeito entra no tempo de uma palavra da fala (`const T`, tempos relativos ao início da cena). Nada em tempo fixo.
- **Bordas limpas.** O primeiro e o último quadro da cena são o bruto intocado (ou transparência, quando o efeito é sobreposição). O efeito cai em qualquer ponto do vídeo sem salto de cor ou de brilho.
- **Rosto livre.** Nada sobre olhos e boca. Texto e cartões dentro da zona segura (x 140 a 940, y 230 a 1530 num quadro de 1080 × 1920).
- **Texto é da fala ou da copy aprovada.** Contagem, número, nome e passo só o que é verdade naquele vídeo. Sem dado verdadeiro, o efeito não entra.
- **Tempo de leitura.** Todo texto fica na tela o bastante para ser lido em voz baixa uma vez, contado na folha. A cena tem que ter fala suficiente para isso; se não tem, corte texto, não acelere.
- **Mudo.** O efeito sai sem som. O Editor põe um som por movimento na montagem; o `LEIA-ME.md` de cada efeito sugere qual tipo (whoosh, pop, tique, impacto).
- **O que vem do bruto** vem do motor, nunca do `studio/`: quadro (`ffmpeg`), caixa do rosto (`scripts/rosto.py`) e recorte da pessoa (`scripts/recorte.py`, MediaPipe, Apache 2.0). A janela de uma cena se recorta com `scripts/recorte_cena.py $P --cena <id> [--png]`: `$P/pecas/recorte/<id>/pessoa.webm` com alfa, e a sequência RGBA com `--png`.

---

## 1. pull-back-reveal (Recuo para a janela)

**O que se vê.** A pessoa fala em tela cheia. Numa palavra, a imagem inteira encolhe e vira um cartão de vídeo (que continua tocando) dentro de uma janela de programa, sobre o fundo da marca. Em volta do cartão aparece o bastidor daquela edição: uma lista de passos que vão sendo marcados como feitos, cada um na sua palavra; uma faixa de linha do tempo com os blocos dos cortes do próprio vídeo e um marcador correndo por ela; um contador que sobe até o número dito. Quando tudo fica feito, o cartão cresce de volta até a tela cheia e a janela some por trás.

**Para que serve.** Prova: "este vídeo foi feito com…", "olha o que acabou de acontecer", "foram N passos". Gancho ou meio.

**Do bruto.** A imagem inteira vai para o cartão, então qualquer enquadramento serve e a pessoa nunca é cortada. Sem recorte. Um plano contínuo, sem corte no meio.

**Dados da cena.** Palavra do recuo e da volta; os passos, cada um com a palavra que o marca; os cortes reais do vídeo (blocos da linha do tempo); número e rótulo do contador (só se ditos); título da janela (texto simples, sem logo de produto real).

**Marca.** Fundo em `bg` (ou `paper` na dobra clara, respeitando `contraste_proibido`), janela em `panel` com fio `line` e o raio da marca, título e linha do tempo na fonte `rotulo`, passos na fonte `apoio`, "feito" na cor `destaque` com o ícone da marca e brilho. **Contador na fonte `rotulo` (de conta) na cor `numero`.**

**Movimento.** Recuo e volta com a mesma curva (sai decidido, assenta devagar). Cada passo marca com um pulso curto e o brilho do ícone. O contador sobe e desacelera perto do número final.

**Riscos.** *Espaço:* a lista, a barra da janela e a linha do tempo tomam as bordas do cartão; o que importa no bruto (rosto, mão, produto) precisa estar longe delas, e a lista muda de lado se o rosto estiver do lado dela. *Tempo:* a cena precisa de fala para ler cada passo; se não tem, menos passos. *Movimento:* nada.

**Conferir na folha.** Antes do recuo · janela montada · último passo marcado com o contador no número · meio da volta · depois.

## 2. freeze-and-label (Congela e etiqueta)

**O que se vê.** Numa palavra, a imagem congela e a voz continua. O fundo atrás da pessoa perde foco e escurece; a pessoa fica nítida por cima. Etiquetas curtas aparecem uma a uma, cada uma na sua palavra, ligadas por uma linha fina a um ponto do corpo da pessoa congelada. No fim, corte seco de volta ao vídeo vivo.

**Para que serve.** Apresentar ou explicar ("esse é o fulano: dono de agência, dez anos de tráfego").

**Do bruto.** Um quadro nítido perto da palavra (o mais nítido da vizinhança, não o exato) e o recorte da pessoa só nesse quadro.

**Dados da cena.** Palavra do congelamento; cada etiqueta com texto, palavra e ponto do corpo; palavra da volta.

**Marca.** Etiqueta em `panel` com fio `line` e raio da marca, texto na fonte `rotulo`; linha e ponto na cor `destaque` com brilho leve. O escurecimento puxa para o `bg` da marca, não para preto puro.

**Movimento.** Congelar é instantâneo; o desfoque e o escurecimento chegam logo depois, sem pressa. Cada linha se desenha do corpo até a etiqueta, e a etiqueta abre quando a linha chega. A volta é corte seco.

**Riscos.** *Espaço:* as etiquetas vão primeiro no espaço livre (lado, acima); sem espaço, sobre o corpo, nunca sobre a cabeça; enquadramento fechado = poucas etiquetas e curtas. *Recorte:* o contorno de cabelo e ombro aparece contra o fundo desfocado; recorte ruim, efeito fora. *Tempo:* cada etiqueta precisa do seu tempo de leitura antes da volta.

**Conferir na folha.** Último quadro vivo · congelado com o fundo já desfocado · todas as etiquetas abertas · primeiro quadro vivo depois.

## 3. pointer-callout (Cartões ligados à pessoa)

**O que se vê.** Cartões curtos aparecem parados na tela, um por palavra, cada um ligado por uma linha fina a um ponto da pessoa. A pessoa continua viva e se mexendo: a ponta da linha acompanha o ponto quadro a quadro, a linha estica e balança, o cartão fica onde está. Antes do fim da cena os cartões saem e a imagem volta limpa.

**Para que serve.** Explicar quando a pessoa lista poucas coisas: um cartão por coisa, na palavra dela.

**Do bruto.** A caixa do rosto (e do corpo, quando houver) medida em todos os quadros da cena. Fica melhor quando a pessoa se mexe ou aponta: a linha seguindo é o efeito.

**Dados da cena.** Cada cartão: texto, palavra, ponto do corpo, lado da tela. Palavra da saída.

**Marca.** A mesma família visual do Congela e etiqueta, com ícone opcional da marca no cartão, com brilho.

**Movimento.** O cartão abre na palavra com um crescimento curto; a linha se desenha junto. A ponta segue o ponto com suavização, sem tremer. Todos saem juntos, antes do último quadro.

**Riscos.** *Espaço:* sem espaço livre, os cartões ficam sobre o corpo, nunca sobre a cabeça. *Movimento:* câmera que gira muito tira o espaço; ponto que sai do quadro (uma mão) deixa a linha solta: ancore na cabeça ou no ombro. *Tempo:* cartão sem tempo de leitura não entra.

**Conferir na folha.** Cada cartão ao abrir · todos abertos com a ponta no ponto certo · quadro limpo depois.

## 4. timeline-burn (A linha do tempo pega fogo)

**O que se vê.** Uma linha do tempo de editor de vídeo se monta na frente da pessoa, abaixo do queixo: trilhas, blocos caindo no lugar, rótulos e tempo. Um cursor faz duas edições lentas (corta um bloco, arrasta outro). A linha do tempo esquenta, pega fogo na palavra, queima de uma ponta à outra e se desfaz em brasas que sobem e somem. A imagem volta limpa.

**Para que serve.** Gancho ou virada: "você não precisa mais de X", "X acabou".

**Do bruto.** A caixa do rosto, para ficar abaixo do queixo. É sobreposição de tela: não segue a sala, qualquer câmera.

**Dados da cena.** Palavra da montagem, palavras das duas edições (opcional), palavra do fogo, rótulos das trilhas (o texto da linha do tempo é o efeito, não fala; a legenda continua).

**Marca.** Painel e trilhas em `panel`/`line`, blocos nas cores de `assuntos`, rótulos e tempo na fonte `rotulo`, cursor em `destaque`. O fogo usa o `degrade_destaque` da marca, não fogo de banco.

**Movimento.** Montagem em cascata rápida; edições do cursor com pausa humana; o calor começa um pouco antes da palavra do fogo; a queima atravessa sem parar; as brasas sobem devagar e somem. Escurecimento de fundo, se houver, some com as brasas.

**Riscos.** *Espaço:* pessoa enquadrada baixa não deixa lugar abaixo do queixo. *Tempo:* a cena não pode acabar no fogo; precisa continuar até a última brasa sumir. *Recorte:* não usa; mão que desce até lá fica atrás da linha do tempo, e tudo bem.

**Conferir na folha.** Linha do tempo montada · uma edição · o fogo pegando · meio da queima · quadro limpo.

## 5. before-after (Antes e depois com cortina)

**O que se vê.** O bruto cru toca. Numa palavra de preparo, uma linha vertical com uma alça redonda espia da borda, recua e espera ao lado da cabeça. Na palavra da virada, a linha varre a tela inteira e deixa para trás a versão editada dos mesmos quadros: cor tratada, sombra suave nas bordas, legenda, aproximação lenta e, se quiser, uma palavra atrás da cabeça. Duas etiquetas viajam presas à linha.

**Para que serve.** Prova: "olha o bruto virando edição".

**Do bruto.** Os dois lados são os mesmos quadros, então qualquer câmera. A caixa do rosto diz onde a linha espera. Recorte só para a palavra atrás da cabeça.

**Dados da cena.** Palavra do preparo e da virada; texto das duas etiquetas; o "depois": tratado aqui com a cor e a legenda da marca, ou um render pronto do vídeo editado.

**Marca.** Linha e alça em `destaque` com brilho; etiquetas no estilo de etiqueta da marca; o "depois" com a legenda e a cor da marca do vídeo.

**Movimento.** A espiada é curta e volta com mola. A varredura é um gesto só: acelera no meio e assenta no fim, rápida o bastante para ser um golpe e lenta o bastante para os dois lados serem vistos. A aproximação do "depois" é lenta e contínua.

**Riscos.** *Contraste:* se o bruto já está tratado, o antes e o depois ficam parecidos e o efeito não prova nada; troque de efeito. *Espaço:* a linha espera ao lado da cabeça, nunca sobre ela.

**Conferir na folha.** Bruto cru · linha esperando ao lado da cabeça · meio da varredura (os dois lados à vista) · depois inteiro.

## 6. zoom-through (Mergulho entre dois planos)

**O que se vê.** Um corte seco entre dois planos vira um movimento só de câmera: a câmera mergulha num ponto da pessoa (o peito, a roupa escura), a imagem estica em riscos de borrão que saem do centro, passa pelo escuro da roupa, e o plano seguinte abre a partir do mesmo ponto e freia até parar no lugar. É curto, centrado no corte. O áudio continua um corte seco.

**Para que serve.** Transição: mudança de cenário, de visual, um "assim ó".

**Do bruto.** Dois planos com corte seco, a pessoa nos dois, e um ponto de mergulho escuro e liso no tronco. O corte cai numa pausa entre palavras.

**Dados da cena.** O tempo do corte, o ponto do mergulho no plano A e o de saída no plano B.

**Marca.** Quase nenhuma: é movimento. Opcional: um brilho fino de `destaque` no centro do mergulho.

**Movimento.** Aceleração forte até o corte, borrão radial que cresce com a velocidade, o escuro no quadro do corte, saída que desacelera e assenta sem pulo.

**Riscos.** *Ponto:* pele, mão ou estampa no ponto do mergulho deixam o meio rosa ou com ruído: mude o ponto. *Tempo:* cada plano precisa de imagem dos dois lados do corte para o movimento existir, e o plano B precisa de fala depois para o pouso respirar. *Corte:* corte no meio de palavra briga com o mergulho; mova o corte para a pausa.

**Conferir na folha.** Plano A parado · meio do mergulho · quadro do corte · meio da saída · plano B assentado.

## 7. ui-world (A pessoa na frente da tela do programa)

**O que se vê.** Uma tela de programa desce do topo e ocupa a parte de cima do quadro; a pessoa (recortada) fica na frente dela, com a emenda no meio do peito; embaixo, uma faixa mostra a sala real. A tela trabalha junto com a fala: mensagens entram numa caixa, uma linha é digitada e enviada, chega uma resposta, um passo é marcado, um cartão de resultado aparece ao lado da cabeça. Opcional: no fim, a tela sobe e vai embora.

**Para que serve.** Explicar: "tudo o que você faz é X, depois Y".

**Do bruto.** Um plano contínuo, de frente, cabeça e ombros no quadro, com espaço acima da cabeça (a tela mora ali). Recorte bom em todos os quadros: é o efeito que mais mostra contorno ruim.

**Dados da cena.** Os itens da tela, cada um com a palavra: mensagens, texto digitado, resposta, passos, cartão de resultado. A tela é da marca do cliente (ou a tela real do produto em janela); interface de produto de terceiro: pergunte ao dono uma vez se ele tem autorização, siga a resposta e anote no projeto (sem resposta: "uso de <o quê>: autorização a confirmar por você").

**Marca.** A tela segue a página do cliente: `bg`/`panel`, fontes, raio, ícones com brilho, `destaque` no botão de enviar e no que é marcado.

**Movimento.** A tela desce com peso e assenta sem quicar. Digitação no ritmo da fala. Cada item entra na sua palavra com um crescimento curto.

**Riscos.** *Espaço:* selfie fechada não deixa lugar para a tela nem para a faixa da legenda; cabeça perto do rodapé também não. *Recorte:* roupa da cor do sofá (ombro comido ou pedaço do sofá junto); duas pessoas no quadro. *Movimento:* pessoa que sobe, desce ou anda, e mão acima da cabeça (entra na tela). *Tempo:* sobra de fala depois do último item, para ele ser lido.

**Conferir na folha.** Antes da tela · tela assentada · item do meio · cartão de resultado · saída (se houver). Olhe a linha dos ombros em todos.

## 8. phone-mockup (Celular ao lado da pessoa)

**O que se vê.** Um celular desenhado em 3D (borda de metal, reflexo no vidro, espessura da lateral, sombra suave, flutuando devagar) entra voando ao lado da pessoa e mostra uma tela. Nas palavras, um toque na tela: ponto com ondas, o botão muda de estado, linhas são marcadas. Depois o celular sai.

**Para que serve.** Mostrar a tela de que a pessoa fala sem sair dela.

**Do bruto.** Espaço ao lado da pessoa. Recorte para pôr o celular entre o fundo e a pessoa (cabeça e mão passam na frente); sem recorte, o celular fica por cima, no lado livre. Fundo claro ou poluído ganha um escurecimento suave atrás do celular.

**Dados da cena.** O que vai na tela: captura real (imagem ou vídeo) ou um cartão montado com nome do app, rótulo, título, poucas linhas e um botão, tudo com texto da fala. Cada toque com a palavra e o ponto. Sem captura e sem texto que caiba: o efeito não entra.

**Marca.** O cartão da tela segue a página do cliente; a borda do celular é neutra (grafite) com reflexo bem leve de `destaque`; o ponto de toque em `destaque`.

**Movimento.** Entrada com giro curto e assentamento com mola; flutuação lenta e contínua; toque com onda que se abre e some; saída mais rápida que a entrada.

**Riscos.** *Tempo:* o celular precisa estar assentado antes do primeiro toque e o último toque precisa ser visto antes da saída; se a fala não dá esse tempo, o efeito não entra. *Espaço:* mão parada na frente do ponto de toque; pessoa que atravessa o quadro.

**Conferir na folha.** Celular assentado · cada toque com a onda (até 3) · saída.

---

## As 5 legendas do DNA Editorial

Regras comuns: fonte e cor da marca (fallback do DNA Editorial, só quando a marca não proíbe fonte a mais: Instrument Serif ou Playfair Display + Figtree; marca sem serifa, como o BLACK UNLEASHED, usa a fonte de título dela no lugar da serifa e a manuscrita não entra); uma legenda por vídeo; palavra entra no tempo dela; até 2 linhas; dentro da zona segura, abaixo do queixo ou acima da cabeça conforme o espaço; some onde uma peça já escreve a mesma fala. Palavra-chave = a que o plano de cenas marca (no máximo 1 por frase), **sempre na cor `destaque` ou no `degrade_destaque`** (Brand-Book do BLACK UNLEASHED §6).

| Chave | O que se vê | Fonte e cor | Movimento |
|---|---|---|---|
| `vitrine` | Serifa alta e fina em creme, frase curta; a palavra-chave em itálico, maior | serifa (ou `titulo`) em `ink`; palavra-chave em `destaque` ou no degradê | cada palavra sobe um pouco e acende; a palavra-chave entra um pouco maior e assenta |
| `rotulo-e-peso` | Uma linha pequena em caixa alta bem espaçada e, embaixo, uma palavra só, pesada e grande | `rotulo` em `ink-2` + `titulo` pesado em `ink` | o rótulo digita; a palavra pesada cai com peso e assenta |
| `uma-palavra` | Uma palavra por vez, discreta, creme; nas palavras-chave, a palavra fica enorme ocupando a largura | `apoio` em `ink-2`; a enorme em `titulo`, na cor de destaque | troca seca palavra a palavra; a enorme entra de um pouco maior para o tamanho final |
| `caderno` | Frase normal (não caixa alta), quieta, como legenda de filme de autor | serifa de texto (ou `apoio`) em `ink` | fade curto por frase, sem pular palavra |
| `assinatura` | Caixa alta larga e limpa; nos momentos grandes, uma assinatura manuscrita é escrita por cima de um itálico pesado | `apoio` largo em `ink`; momento grande em `titulo` pesado em `ink` + manuscrita em `destaque` (marca sem manuscrita: a palavra em `titulo` no degradê) | a manuscrita se desenha da esquerda para a direita; o resto em fade curto |

Conferir na folha: uma frase comum e uma frase com palavra-chave de cada legenda, sobre o quadro do bruto.
