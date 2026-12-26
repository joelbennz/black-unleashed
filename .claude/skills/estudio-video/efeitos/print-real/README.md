<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# print-real · Print de verdade em destaque

## O que faz
O print real que a cena manda entra num painel que tomba de pé (deitado para trás, em pé com leve passada do ponto). Tampas cobrem o que não pode aparecer, na cor do próprio print (amostrada ao lado da tampa) ou numa cor da marca. Em cada palavra, um contorno corre em volta de um trecho do print, o resto escurece e uma etiqueta aparece; opcionalmente a câmera aproxima do destaque, sem passar das bordas. Sai tombando para trás.

## Quando usar
Prova: faturamento, depoimento, resultado, conversa real. Só com print verdadeiro; sem ele a peça não monta (erro alto, nada de placeholder).

`destaques[].caixa` em px do print original. Dado de terceiro (nome, e-mail, telefone) vai em `tampas`.

## Entrada e saída padrão
Sobreposição com alfa, 1080 × 1920, 30 fps, muda. Primeiro e último quadro 100% transparentes (conferido na folha).
Cada momento entra até 2 quadros antes da palavra (`const T`, tempos relativos ao início da peça). Os tempos dos
movimentos ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json`.

## Lugar na tela
**Uso normal = `area` do layout dividido** (`area: [x0, y0, x1, y1]`, ex. `[60, 140, 1020, 940]` com a pessoa na metade de baixo).
Sem `area`, a peça nunca fica abaixo de `escala_min` (padrão 0,72, legível no celular): sem lugar livre nessa escala, ela vai sobre o tronco (abaixo do queixo, acima da legenda), nunca sobre a cabeça.
A peça se encaixa sozinha no maior lugar livre fora do rosto (acima da cabeça, abaixo do queixo, à esquerda ou à
direita), dentro da zona segura (x 140 a 940, y 230 a 1530) e nunca abaixo de y 1410 (a legenda mora em 1430 a 1580).
Ela só encolhe, nunca cresce. O console avisa quando a escala fica abaixo da mínima ou quando a peça toca olhos e boca.

Sem lugar para o print inteiro na escala mínima, a peça vira uma **janela** na largura toda (o print legível) que corre até cada destaque antes da palavra (`janela: true/false` força).

## Marca
Cor, fonte, raio, fio e brilho saem do `marca.json` (variáveis CSS do `montar.py`). Trocar a marca troca a peça inteira.

## Como montar
```bash
python3 <efeitos>/_base/montar.py print-real --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 1 --so print-real --folha`.

## Som sugerido (o Editor põe na montagem)
papel ou whoosh na entrada; risco de caneta (marcador) em cada contorno; zoom suave (riser curto) no zoom.

## Conferir na folha
o painel tombando, cada destaque com o contorno fechado e o resto escuro, o zoom, a saída. Conferir que as tampas cobrem o dado e que o print é o real da cena.
