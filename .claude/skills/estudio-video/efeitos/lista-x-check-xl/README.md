<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# lista-x-check-xl · Lista dor ✕ / alívio ✓ (versão ampliada, 2x maior)

## O que faz
Uma linha vertical de luz (cor de destaque) se acende à esquerda. Cada item sai de trás dela na sua palavra, revelado pela
borda, sem mola, e o ícone é desenhado traço a traço: o ✕ em tom apagado (`dim`, item em `ink2`, riscado de leve) é a dor;
o ✓ em `bg` sobre um disco de destaque (item em `ink`) é o alívio. Na saída, os itens voltam para trás da linha, de baixo
para cima, e a linha se apaga por último: a caixa sai junto.

## Quando usar
Dor e alívio, antes e depois em lista, "sem isso / com isso". De 3 a 6 itens curtos.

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
python3 <efeitos>/_base/montar.py lista-x-check --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 2 --so lista-x-check --folha`.

## Som sugerido (o Editor põe na montagem)
risco de caneta em cada ✕; tique (ou pop) em cada ✓; whoosh baixo na saída.

## Conferir na folha
o 1º item saindo de trás da linha com o ✕ sendo desenhado, a lista no meio (✕ e ✓ juntos), tudo montado, os itens voltando.
