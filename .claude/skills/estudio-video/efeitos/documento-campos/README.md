<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# documento-campos · Documento campo a campo

## O que faz
A folha (cor `paper`, tinta `paper_ink`) chega voando de lado, girando, e assenta como papel jogado na mesa, já com os rótulos dos campos e as linhas vazias. Cada valor é escrito no seu campo na sua palavra (o texto corre da esquerda para a direita). O selo de aprovação mora no rodapé da folha, num lugar reservado só para ele, ao lado da linha de assinatura: **nunca cobre texto**. Primeiro o contorno do selo se desenha, depois ele enche de cor (`destaque_no_claro`, ou a tinta do papel) e dá uma batida. Na saída, a folha inteira é puxada para o outro lado, girando.

## Quando usar
Copy, briefing, plano, entregável que "sai pronto". O selo fecha o momento de aprovação.

## Entrada e saída padrão
Sobreposição com alfa, 1080 × 1920, 30 fps, muda. Primeiro e último quadro 100% transparentes (conferido na folha).
Cada momento entra até 2 quadros antes da palavra (`const T`, tempos relativos ao início da peça). Os tempos dos
movimentos ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json`.

Valores longos quebram em até 2 linhas (~70 caracteres). Até 8 campos.

## Lugar na tela
A peça se encaixa sozinha no maior lugar livre fora do rosto (acima da cabeça, abaixo do queixo, à esquerda ou à
direita), dentro da zona segura (x 140 a 940, y 230 a 1530) e nunca abaixo de y 1410 (a legenda mora em 1430 a 1580).
Ela só encolhe, nunca cresce, e não fica abaixo de `escala_min` (padrão 0,72): sem lugar nessa escala, vai sobre o
tronco, abaixo do queixo, nunca sobre a cabeça. **Uso normal = `area` do layout dividido** (`area: [x0, y0, x1, y1]`).
O console avisa quando a escala fica abaixo da mínima ou quando a peça toca olhos e boca.

## Marca
Cor, fonte, raio, fio e brilho saem do `marca.json` (variáveis CSS do `montar.py`). Trocar a marca troca a peça inteira.
Texto sobre a cor de destaque usa `bg` (nunca `ink`, por causa da Prumo).

## Como montar
```bash
python3 <efeitos>/_base/montar.py documento-campos --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 2 --so documento-campos --folha`.

## Som sugerido (o Editor põe na montagem)
papel deslizando (whoosh curto de papel) na chegada; caneta/teclado curto em cada campo; carimbo seco no selo.

## Conferir na folha
a folha voando, o 2º campo sendo escrito, o último campo, o selo cheio (sem cobrir nada), a folha saindo.
