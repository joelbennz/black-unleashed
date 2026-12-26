<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# comparacao-riscada · Custos riscados + carimbo

## O que faz
Cada linha (o que a pessoa pagaria por outro caminho) é revelada por uma máscara que corre da esquerda para a direita, na sua palavra: rótulo em `ink2`, valor grande na fonte de título. Na palavra do risco, um traço na cor `numero` cresce sobre cada valor, em escada (só sobre o valor, nunca sobre o rótulo), e o valor apaga um pouco. O carimbo bate na sua palavra, inclinado, na cor de destaque, numa **faixa reservada abaixo das linhas** que fica vazia até ele chegar. Na saída, a máscara corre de novo e leva tudo junto (caixa, linhas e carimbo).

## Quando usar
Ancoragem de preço: "uma agência custaria…, uma equipe…, e você não vai pagar nem perto disso". Antes do `preco-cta`. Só valores verdadeiros, escritos como foram ditos.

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
Cor, fonte, raio, fio e brilho saem do `marca.json` (variáveis CSS do `montar.py`). Risco em `numero`, carimbo em
`destaque` sobre o fundo escuro da marca (nunca `ink` sobre `destaque`). Trocar a marca troca a peça inteira.

## Como montar
```bash
python3 <efeitos>/_base/montar.py comparacao-riscada --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 2 --so comparacao-riscada --folha`.

## Som sugerido (o Editor põe na montagem)
whoosh curto em cada linha; risco de caneta (marcador) nos riscos; carimbo seco no carimbo.

## Conferir na folha
a 1ª linha meio revelada, as três linhas, os riscos sobre os valores (nunca sobre o rótulo), o carimbo na faixa de baixo
sem tocar em nenhum texto, a máscara levando tudo na saída.
