<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# selo-garantia · Selo de garantia girando

## O que faz
Na palavra, o selo entra dando uma volta inteira enquanto cresce (de 20% para 100%, com mola curta). O anel é um degradê
cônico entre `destaque` e `numero`; o miolo é um disco `panel`. O número (fonte de título, `ink`) aparece no meio e a
unidade embaixo, em caixa alta na cor de destaque. O texto em volta do anel (`texto_volta`, em `bg` sobre o anel, nunca
`ink` sobre destaque) gira devagar até o fim da peça: a volta é contada pela duração (`giro` segundos por volta), sem
repetição infinita. O `texto_lado` entra na sua palavra **fora do selo** (abaixo ou à direita, nunca por cima). Na saída,
o selo sai girando e encolhendo, e o texto vai junto.

## Quando usar
Garantia ("7 dias ou seu dinheiro de volta"), logo depois do preço. Só o prazo verdadeiro da oferta.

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
python3 <efeitos>/_base/montar.py selo-garantia --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 2 --so selo-garantia --folha`.

## Som sugerido (o Editor põe na montagem)
um "vush" giratório na entrada do selo; sino leve (ding) quando o número aparece.

## Conferir na folha
o selo no meio da volta, o número e a unidade, o texto ao lado sem tocar no selo, o anel já girado (a volta anda), o selo saindo.
