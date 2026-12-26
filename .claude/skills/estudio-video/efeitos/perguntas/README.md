<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# perguntas · Pergunta e resposta

## O que faz
Na palavra da pergunta, o balão claro (`paper` com tinta `paper_ink`) infla a partir da ponta do rabicho, com mola. Na
palavra da resposta, o balão escuro aparece do lado oposto com três pontinhos pulando e logo vira o texto. Na palavra do
destaque, um marca-texto na cor de destaque passa por baixo do trecho e o texto do trecho troca para a cor do fundo (nunca
`ink` sobre destaque). Na saída, os dois balões murcham de volta para os seus rabichos.

## Quando usar
Objeções e dúvidas ("preciso saber programar?"). Uma pergunta por peça; para várias, uma peça por pergunta, em sequência.

## Entrada e saída padrão
Sobreposição com alfa, 1080 × 1920, 30 fps, muda. Primeiro e último quadro 100% transparentes (conferido na folha).
Cada momento entra até 2 quadros antes da palavra (`const T`, tempos relativos ao início da peça). Os tempos dos
movimentos ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json`.

## Lugar na tela
**Uso normal = `area` do layout dividido** (ex. `[60, 140, 1020, 940]`). Sem `area`, a peça se encaixa sozinha no maior
lugar livre fora do rosto, dentro da zona segura (x 140 a 940, y 230 a 1530) e nunca abaixo de y 1410 (a legenda mora em
1430 a 1580). Ela só encolhe, nunca cresce, e não desce de escala 0,72 (`escala_min`): sem lugar livre nessa escala, vai
sobre o tronco, abaixo do queixo. O console avisa quando fica abaixo da mínima ou quando toca olhos e boca.

## Marca
Cor, fonte, raio, fio e brilho saem do `marca.json` (variáveis CSS do `montar.py`). Trocar a marca troca a peça inteira.

## Como montar
```bash
python3 <efeitos>/_base/montar.py perguntas --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 2 --so perguntas --folha`.

## Som sugerido (o Editor põe na montagem)
pop de bolha na pergunta; três tiques suaves nos pontinhos; risco de marca-texto no destaque.

## Conferir na folha
o balão da pergunta inflando, os pontinhos, a resposta com o marca-texto, os balões murchando. Conferir a grafia do destaque: tem de ser o trecho exato do texto.
