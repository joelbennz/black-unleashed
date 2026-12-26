<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# manchetes-na-parede · A parede cheia de notícia

**Saída:** cena cheia 1080 × 1920 com o bruto e o recorte dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo.

## Quando usar
Prova social e tendência: "todo mundo está falando de X".

## O que faz
A parede ao lado da pessoa vai se enchendo de cartões de manchete e de post, um por palavra (`m1`..`m6`), um pouco tortos e sobrepostos: cada um entra girando um pouco e assenta com sombra, com a palavra-chave marcada. Na palavra `aproxima` os cartões ficam e a câmera aproxima devagar (bruto, cartões e recorte juntos: nada se desalinha). Na palavra `sai` os cartões somem e a câmera volta.

## O que precisa do bruto
Recorte da pessoa na janela da cena: `$PY scripts/recorte_cena.py $P --cena <id>` (MediaPipe, Apache 2.0) grava `$P/pecas/recorte/<id>/pessoa.webm` com alfa. **Nunca o `recorte_janela.py` (RVM)**: licença em conferência. Caixa do rosto da cena (`rosto.json`). Câmera parada; parede livre ao lado.

## Marca
Cartões em `paper` com texto em `apoio` (`paper_ink`); fonte da manchete (só se real) em `rotulo`; palavra marcada com fundo `destaque`; raio da marca. Trocar o `marca.json` troca tudo. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC, viraram o bloco `precisa`)
- **Texto:** manchete inventada com nome de veículo real é proibida. Use manchetes reais fornecidas pelo cliente (com `fonte`) ou genéricas sem veículo.
- **Espaço:** sem parede livre ao lado (menos de 280 px), o efeito para com erro (não entra). Pouca altura = cartões mais sobrepostos (aviso).

`checa-bruto`: aberto e médio = ENTRA · close = OLHAR · colado = FORA · sem parede ao lado = FORA.

## Som sugerido (o Editor põe na montagem)
"paper flick" em cada cartão; um "rise" baixo na aproximação; whoosh de volta.

## Conferir na folha
primeiro cartão · parede cheia · aproximação · borda da pessoa. A borda do recorte se confere no zoom 2x (`_base/teste_v2lote2.py --folha` grava `folha/zoom-vNNN.jpg` ao lado da folha).

## Ritmo
`entra`, `zoom` (quanto aproxima), `volta`, `some`. Os tempos são do Dev (não vêm do original) e ficam no objeto `RITMO` do `efeito.html`; a cena ajusta com `ritmo` depois de medir na folha. Texto sem tempo de leitura gera aviso no console.

## Como montar

```bash
$PY scripts/recorte_cena.py $P --cena <C07>
python3 $S/efeitos/_base/montar.py manchetes-na-parede --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C07> [--de <início da cena>]
```

Copie o `parametros.json`, troque os textos de ensaio pelos da fala ou da copy aprovada (o bloco `_como_preencher` explica cada campo), cole o `rosto` da cena e aponte `midia.recorte` para o `pessoa.webm`. Ensaio: `$PY _base/teste_v2lote2.py --folha`.

## Como desligar
É uma cena: tire a linha `efeito:manchetes-na-parede` do plano de cenas (ou apague a pasta `compositions/<id>/` do projeto e refaça o `index.html` com o montador). Nada fica ligado fora da cena.
