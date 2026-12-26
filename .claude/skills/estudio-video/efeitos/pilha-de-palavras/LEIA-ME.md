<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# pilha-de-palavras · As coisas que você citou caem com peso

**Saída:** sobreposição 1080 × 1920 com alfa (primeiro e último quadro transparentes), 30 fps. Mudo. Sem recorte (Via B: física nossa).

## Quando usar
Ancoragem e lista do que o cliente não precisa mais ("editor, designer, gestor, copywriter…"). Só os nomes ditos na fala (1 a 8).

## O que faz
Cada coisa citada cai do alto, na sua palavra, como um bloco sólido com a palavra escrita; bate de raspão na cabeça, quica pouco e escorrega para o lado até assentar na linha dos ombros, em pilha. Na palavra `sopro`, todos são soprados para o lado (`sopro_lado`) e saem do quadro. Blocos em `panel` e `destaque` alternados (texto em `ink` no panel e em `bg` no destaque), raio e fio da marca, letra na fonte de título.

## Outra via (como cai)
`_base/pilha_fisica.py` simula **antes do render**, escrita por nós, só com a biblioteca padrão do Python (PIL só para medir a largura do texto): gravidade, colisão de caixas, atrito, quique baixo (zero nas batidas fracas), paredes na zona segura; a cabeça é um obstáculo redondo vindo do rastro do rosto quadro a quadro (posição e velocidade); o chão é a linha dos ombros (queixo + 0,45 × largura do rosto). A inclinação é só visual. **Semente fixa** (`semente`, padrão 7): a mesma entrada dá os mesmos números em qualquer rodada (o ensaio confere em duas rodadas e no arquivo montado). O resultado vai em `P.simulacao` (posição e giro de cada bloco por quadro); o HyperFrames só lê. O `montar.py` roda a física sozinho e refaz se mudar tempo, texto, rastro, semente ou fonte (assinatura em `simulacao.assinatura`). Para rodar à mão: `$PY _base/pilha_fisica.py <cena>.json --marca $P/marca.json > <cena-com-simulacao>.json`. Sem pacote novo.

```bash
$PY efeitos/_base/rastreio.py $P/corte.mp4 --de <início da cena> --dur <duracao> > rastro.json   # cole em P.rastro
python3 $S/efeitos/_base/montar.py pilha-de-palavras --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```

## O que precisa do bruto
Rosto visível a cena toda e **espaço livre dos dois lados da cabeça** (plano aberto). Câmera parada ou balançando pouco (a linha dos ombros vem do rastro; câmera andando solta o chão).

## Marca
Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC §36, viraram o bloco `precisa`)
- **Espaço:** queixo tão baixo que a linha dos ombros passa da faixa livre (y 1410): **erro, não entra**. Lado livre estreito demais para o menor corpo legível (24 px) ou pilha alta demais: **erro, não entra** (no ensaio, o plano médio c03, cabeça de 441 px, não entra; o c09, plano aberto, entra). O corpo da letra é o maior que cabe (até 56 px, ou `tamanho`).
- Avisa se algum bloco assenta sobre olhos e boca, fora da zona segura, ou se o sopro não leva todos para fora antes do fim (o resto esmaece).
- **Decisões conservadoras (o ESPEC não diz):** o chão é a linha dos ombros, então os blocos assentam **ao lado** da cabeça, nunca sobre ela; sem recorte, os blocos ficam por cima do corpo (sobreposição), não atrás dele.

## Som sugerido (o Editor põe na montagem)
Impacto seco e pesado em cada batida no chão (um por bloco); whoosh no sopro.

## Conferir na folha
primeiro bloco batendo · pilha completa · sopro.

## Como desligar
É uma cena: tire a linha `efeito:pilha-de-palavras` do plano de cenas (ou mova `compositions/<id>/` para `_backup/` e refaça o `index.html` com o montador).
