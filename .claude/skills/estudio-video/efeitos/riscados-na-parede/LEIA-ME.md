<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# riscados-na-parede · Os nomes que você não precisa mais

**Saída:** cena cheia 1080 × 1920 com o bruto e o recorte dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo.

## Quando usar
Ancoragem e oferta: o que o produto substitui ("agência", "editor", "copywriter") e quanto isso custaria.

## O que faz
A cada nome dito (`b1`..`b5`) um bloco com o nome bate na parede ao lado da pessoa, chegando de perto e assentando seco, com um tremor curto. Na palavra seguinte (`r1`..`r5`) um risco na cor de destaque atravessa o bloco e ele cai girando um pouco para fora do quadro. Cada bloco tem o seu lugar (de cima para baixo): um nome novo antes do risco do anterior não sobrepõe. Opcional, em `recibos`: recibos pequenos empilham no mesmo lugar e o total conta e desacelera, **sem passar do valor**. Na palavra `sai` o que sobrou some.

## O que precisa do bruto
Recorte da pessoa na janela da cena: `$PY scripts/recorte_cena.py $P --cena <id>` (MediaPipe, Apache 2.0) grava `$P/pecas/recorte/<id>/pessoa.webm` com alfa. **Nunca o `recorte_janela.py` (RVM)**: licença em conferência. Caixa do rosto da cena (`rosto.json`). Câmera parada; parede livre ao lado da pessoa (o lado maior; sem lado, acima da cabeça).

## Marca
Blocos em `panel` com fio `line2` e texto em `titulo`; risco em `destaque`; recibos em `paper` com `rotulo` em `paper_ink`; total na cor `numero`. Trocar o `marca.json` troca tudo. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC, viraram o bloco `precisa`)
- **Espaço:** sem parede livre ao lado nem acima, o efeito para com erro (não entra).
- **Texto:** só nomes ditos e valores da copy aprovada. Preço inventado é proibido.
- **Movimento:** câmera andando solta os blocos da parede.

`checa-bruto`: aberto e médio = ENTRA · close = OLHAR · colado = FORA · sem parede ao lado = FORA.

## Som sugerido (o Editor põe na montagem)
impacto curto em cada bloco; "scratch" de caneta no risco; whoosh grave na queda; tique de caixa registradora no total.

## Conferir na folha
segundo bloco batido · risco · queda · recibos com total. A borda do recorte se confere no zoom 2x (`_base/teste_v2lote2.py --folha` grava `folha/zoom-vNNN.jpg` ao lado da folha).

## Ritmo
`bate`, `treme`, `risca`, `espera`, `cai`, `recibo`, `conta`, `some`. Os tempos são do Dev (não vêm do original) e ficam no objeto `RITMO` do `efeito.html`; a cena ajusta com `ritmo` depois de medir na folha. Texto sem tempo de leitura gera aviso no console.

## Como montar

```bash
$PY scripts/recorte_cena.py $P --cena <C07>
python3 $S/efeitos/_base/montar.py riscados-na-parede --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C07> [--de <início da cena>]
```

Copie o `parametros.json`, troque os textos de ensaio pelos da fala ou da copy aprovada (o bloco `_como_preencher` explica cada campo), cole o `rosto` da cena e aponte `midia.recorte` para o `pessoa.webm`. Ensaio: `$PY _base/teste_v2lote2.py --folha`.

## Como desligar
É uma cena: tire a linha `efeito:riscados-na-parede` do plano de cenas (ou apague a pasta `compositions/<id>/` do projeto e refaça o `index.html` com o montador). Nada fica ligado fora da cena.
