<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# orbita · Roda de ícones em volta de um centro

## O que faz
O centro (ícone ou palavra curta, disco `panel` com aro e brilho `destaque`) acende com um anel de onda que se expande até a órbita, e o trilho tracejado se abre. Na palavra, os itens saem do centro em espiral até o seu lugar na roda, um logo depois do outro, e a roda passa a girar devagar. Os ícones e rótulos ficam sempre de pé. Na saída, os itens voltam em espiral para o centro, o trilho fecha e o centro apaga.

## Quando usar
Time, ecossistema, "tudo gira em volta de", várias ferramentas ligadas a uma coisa só. 4 a 10 itens.

## Entrada e saída padrão
Sobreposição com alfa, 1080 × 1920, 30 fps, muda. Primeiro e último quadro 100% transparentes (conferido na folha).
Cada momento entra até 2 quadros antes da palavra (`const T`, tempos relativos ao início da peça). O giro é uma volta
contada (graus = tempo ÷ `giro` × 360) do momento da entrada até o fim, sem repetição infinita. Os tempos dos
movimentos ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json`.

## Lugar na tela
**Uso normal = `area` do layout dividido.** Sem `area`, a peça se encaixa sozinha no maior lugar livre fora do rosto,
dentro da zona segura (x 140 a 940, y 230 a 1530) e nunca abaixo de y 1410 (a legenda mora em 1430 a 1580). Ela só
encolhe, nunca cresce, e não fica abaixo de `escala_min` (0,72): sem lugar nessa escala, vai sobre o tronco, abaixo do
queixo, nunca sobre a cabeça. A roda é grande (cerca de 750 × 700): no encaixe automático com o rosto no meio, prefira `area`.

## Marca
Cor, fonte, raio, fio e brilho saem do `marca.json` (variáveis CSS do `montar.py`). Trocar a marca troca a peça inteira.
Cada item pode ter a sua `cor` (chave de cor ou de assunto da marca).

## Como montar
```bash
python3 <efeitos>/_base/montar.py orbita --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 2 --so orbita --folha`.

## Som sugerido (o Editor põe na montagem)
pulso grave (boom suave) no centro; whoosh em espiral na saída dos itens; nada no giro.

## Conferir na folha
a onda saindo do centro, os itens a meio caminho da espiral, a roda montada e girando (ícones de pé), os itens voltando.
