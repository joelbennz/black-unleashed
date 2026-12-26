<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# medidor · Barra de uso / barras comparativas

## O que faz
O painel abre de uma linha. Em cada barra, o trilho é desenhado primeiro, como uma linha na cor `destaque` que cresce da esquerda; só então o trilho ganha corpo e o líquido (degradê de destaque da marca) enche até o valor, com o número contando de 0 até ele na cor `numero`. No modo `barra`, é uma barra só, com o número gigante (fonte de título). No modo `comparativo`, cada barra entra na sua palavra. Na saída, o líquido escoa e o painel recolhe numa linha, tudo junto.

## Quando usar
Consumo, progresso, "quanto tempo você gasta", comparação entre 2 a 4 caminhos. Só número verdadeiro: o valor é o que foi dito.

## Entrada e saída padrão
Sobreposição com alfa, 1080 × 1920, 30 fps, muda. Primeiro e último quadro 100% transparentes (conferido na folha).
Cada momento entra até 2 quadros antes da palavra (`const T`, tempos relativos ao início da peça). Os tempos dos
movimentos ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json`.

## Lugar na tela
**Uso normal = `area` do layout dividido.** Sem `area`, a peça se encaixa sozinha no maior lugar livre fora do rosto,
dentro da zona segura (x 140 a 940, y 230 a 1530) e nunca abaixo de y 1410 (a legenda mora em 1430 a 1580). Ela só
encolhe, nunca cresce, e não fica abaixo de `escala_min` (0,72): sem lugar nessa escala, vai sobre o tronco, abaixo do
queixo, nunca sobre a cabeça.

## Marca
Cor, fonte, raio, fio e brilho saem do `marca.json` (variáveis CSS do `montar.py`). Trocar a marca troca a peça inteira.

## Como montar
```bash
python3 <efeitos>/_base/montar.py medidor --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 2 --so medidor --folha`.

## Som sugerido (o Editor põe na montagem)
risco curto (caneta) no fio; enchimento subindo (riser curto, 0,8 s) no líquido; tique seco quando o número para.

## Conferir na folha
o fio sendo desenhado antes do líquido, a 2ª barra contando, todas cheias com os números certos, o painel recolhendo.
