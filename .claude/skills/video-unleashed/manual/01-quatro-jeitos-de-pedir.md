# Os quatro jeitos de pedir (e como ajustar)

Tudo começa com o vídeo na pasta de mídia ou arrastado para a conversa. O que muda é quanto a pessoa decide antes.

| Jeito | O que a pessoa dá | O que sai | Quando usar |
|---|---|---|---|
| **1 · Automático** | Só o ficheiro | O editor escolhe skill, DNA, peças e ritmo | Pressa, teste rápido. Sai genérico mais vezes |
| **2 · Dirigido** (recomendado) | Skill + DNA + "traz o plano primeiro" | Plano de direção para aprovar; depois o vídeo | Quase sempre; é o jeito que poupa dinheiro e raiva |
| **3 · Peça a peça** | Códigos da `BANCADA BLACK` e a frase de cada um | Edição com as peças marcadas | A pessoa já sabe o que quer na tela |
| **4 · Misto** | Skill definida, DNA deixado ao editor, um ou dois códigos | Plano de direção com as peças obrigatórias | Onde importa, manda a pessoa; no resto, confia |

## Frases para copiar

Troca só o que está entre `< >`.

### Reels ou anúncio que para o dedo
> Chama o agente de vídeo. Edita este vídeo com a `video-reels-unleashed` no DNA Impacto: `<ficheiro>`. É um anúncio de `<duração>` segundos. Antes de editar, traz-me o plano de direção: o que entra na tela em cada frase, que peça da bancada e que som. Eu aprovo e só depois editas.

### Anúncio elegante, marca premium
> Chama o agente de vídeo. Edita este vídeo com a `video-reels-unleashed` no DNA Editorial: `<ficheiro>`. Quero poucos efeitos, mas fortes, e títulos em serifada. Traz o plano de direção antes de editar.

### VSL de venda que prende do começo ao fim
> Chama o agente de vídeo. Edita esta VSL com a `video-reels-unleashed` no DNA Impacto: `<ficheiro>`. Quero algo novo na tela a cada 2 a 3 segundos. Traz o plano de direção antes de editar.

### Limpar uma aula, podcast ou live
> Chama o agente de vídeo. Edita este vídeo com a `video-cortes-unleashed`: `<ficheiro>`. Corta as pausas e respirações, legenda limpa, poucas peças, sem música e sem efeitos sonoros.

### Tirar os melhores cortes de um vídeo longo
> Chama o agente de vídeo. Tira os melhores cortes deste vídeo com a `video-cortes-unleashed`: `<ficheiro>`. Mostra-me os trechos com nota e o motivo antes de editar. Quero `<quantidade>` cortes em 9:16.

### Vídeo 100% animado, sem aparecer
> Chama o agente de vídeo. Faz um vídeo 100% animado com a `video-animacao-unleashed`, DNA Padrão, usando só o áudio deste vídeo: `<ficheiro>`. Traz o plano antes.

### Vídeo animado com o meu boneco
> Chama o agente de vídeo. Faz um vídeo 100% animado com a `video-animacao-unleashed`, DNA Mascote, com o áudio deste vídeo: `<ficheiro>`. Antes de animar, traz o plano: cor de fundo e pose do boneco em cada frase, e quais poses novas são precisas.

### Uma cena com o meu clone que eu não gravei
> … e usa a `video-cena-unleashed` no Higgsfield para criar uma cena com o meu clone na frase "<frase>": <a cena>. Teto: US$ `<valor>`. Mostra primeiro a foto para eu aprovar.

### Fundo, B-roll ou efeito sobre o meu take
> … e usa a `video-cena-unleashed` no Magnific para <o efeito ou a cena> na frase "<frase>". Teto: US$ `<valor>`.

### B-roll grátis
> … e nas frases <números>, busca B-roll em banco grátis com a `video-cena-unleashed`. Traz 3 opções com o recibo de onde veio.

### Um efeito específico no meio do vídeo
> … e na frase "<frase>", usa `bancada:efeito:<slug>`.

### Gravação de tela
> Chama o agente de vídeo. Edita esta gravação de tela com a `video-tela-unleashed`: `<ficheiro>`. Quero zoom no clique, legendas curtas e um título no começo.

### Desmontar um anúncio de referência
> Usa a `video-desmonte-unleashed` neste anúncio: `<ficheiro>`. Quero os números de ritmo, a fala em tabela, o esqueleto plano a plano e o que não copiar.

### Ler um vídeo
> Usa a `video-leitura-unleashed` neste vídeo: `<ficheiro>`. Quero a transcrição com tempos, a folha de quadros e o texto que aparece na tela.

## A BANCADA BLACK v2.0 (escolher peça a peça sem decorar códigos)

1. Abre `video-bancada-unleashed/bancada.html` no navegador (duplo clique; funciona sem internet).
2. Escolhe o **DNA** no filtro (Impacto, Editorial ou Limpo) ou deixa "Todos os DNA". O que não entra no DNA escolhido desaparece da grelha.
3. Clica numa peça para a ver no **palco 9:16**. O palco mostra a peça a mexer, diz se entra no DNA e tem "Ouvir som" nas cinco peças de som.
4. Clica **Adicionar ao pedido**. A frase de exemplo preenche-se sozinha; escreve a tua frase dita ou aceita a de exemplo. Se juntares uma peça de outro DNA, o pedido avisa e limpa as peças incompatíveis (um vídeo, um DNA).
5. Copia o **Pedido pronto** e cola no chat. Sai uma frase como: "Chama o agente de vídeo. Edita este vídeo com a BLACK VIDEO no DNA Impacto: `<caminho>`. Na frase «…», usa: `bancada:legenda:magma`, `bancada:efeito:palavra-martelo`."
6. No terminal, a mesma bancada lê-se com `bv.py pecas --tipo som` ou `bv.py pecas --estilo editorial` (22 peças, filtros por tipo, DNA e busca).

## Como a pessoa recebe o plano de direção

O plano traz uma linha por frase dita:

| Tempo | Frase dita | Texto na tela | Peça | Som | Porquê |
|---|---|---|---|---|---|
| 0,0–2,4 s | «…» | PALAVRA-CHAVE | `bancada:legenda:magma` | pulso | É a promessa |

Regras do plano: a coluna "texto na tela" só usa palavras ditas ou a marca; "peça" é código da BANCADA ou `motor:legenda`; "porquê" diz em 3 palavras o que a peça reforça. A pessoa pode responder "aprovado" ou corrigir linhas soltas ("linha 4: troca o carimbo por nada"). Só depois do ok o render corre.

## Ajustes em uma frase

Cada ajuste muda uma camada só.

| Desejo | Frase pronta | Camada |
|---|---|---|
| Legenda pequena ou em cima do microfone | "A legenda está pequena e em cima do microfone. Aumenta e põe num lugar livre." | Legenda |
| Música que não foi pedida | "Tira a música, quero só a minha voz." | Som |
| Título partido feio | "O título do meio partiu feio. Deixa a palavra forte junta na mesma linha." | Texto |
| Cara de genérico | "Ficou genérico: palavras soltas, gráfico do nada, cor que não é da minha marca. Quero que o que aparece na tela diga o que eu falo." | Plano |
| Luz a cobrir o rosto | "No segundo `<x>`, a luz cobre o rosto. Deixa-a mais rápida." | Peça |
| Zoom a fugir para o lado | "O zoom está a ir para o lado. Faz o zoom no centro, mais perto do rosto." | Câmara |
| Legenda a saltar de sítio | "A legenda fica a saltar de cima para baixo. Deixa-a fixa em baixo." | Legenda |
| Frase repetida em cima e em baixo | "Está a mesma coisa em cima e em baixo. Tira uma." | Texto |
| Trocar um efeito por outro | "Na frase «`<frase>`», troca o efeito por `bancada:efeito:<slug>`." | Peça |
| Cena que não combina com a frase | "Na frase «`<frase>`», quero ver `<cena>`. Mostra-me 2 fotos antes de virar vídeo." | Cena |
| A boca para na transformação | "Na transformação a boca parou de falar. Refaz com a boca a acompanhar." | Cena |
| Desenho que não se entende | "Na parte «`<frase>`» aparece um quadrado vazio. Troca por um desenho que mostre o que eu falo." | Animação |
| Apareceu coisa que não falei | "Só pode aparecer o que eu falei. Tira esse horário e esse site." | Texto |
| Vídeo apagado no mascote | "Ficou apagado. Usa fundo claro e uma cor viva de destaque, e alterna a cor a cada cena." | Cor |
| Borda do boneco grossa | "A borda branca do boneco está grossa. Deixa fininha." | Mascote |
| Fala lenta | "A fala está lenta. Corta as pausas e os respiros antes de animar." | Corte |
| Pose não combina | "Na frase «`<frase>`», o boneco tem de estar `<acção>`. Cria essa pose." | Mascote |
| Quero música | "Põe esta trilha por baixo, bem baixinho: `<ficheiro>`." | Som |

**Como se aplica:** abre o relatório/plano, muda a linha, re-renderiza mantendo a versão anterior em `trabalho/`. Não se refaz do zero o que só precisava de uma linha.
