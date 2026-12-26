<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# janela-chat · Conversa numa janela

## O que faz
A barra de título (ícone da marca + título) aparece primeiro e o corpo da janela desce dela, abrindo. Cada mensagem entra na sua palavra: a da pessoa à direita (cor `paper`), a do assistente à esquerda (painel com borda de destaque), com três pontos de "digitando" antes da resposta quando há tempo. Uma mensagem pode ser escrita palavra a palavra até a chave `fim`. Quando a conversa passa da altura, a janela rola sozinha até a última. Na saída, o corpo fecha de volta na barra e a barra some.

## Quando usar
Mostrar a conversa com um assistente, uma pergunta e a resposta, um briefing. Ícone da marca ou da biblioteca; logo de produto de terceiro: pergunte ao dono uma vez se ele tem autorização, siga a resposta e anote no projeto (sem resposta: "uso de <o quê>: autorização a confirmar por você").

Mensagem longa: prefira `inteira`; palavra a palavra só com a fala acompanhando.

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

Sem lugar, a janela encurta (até 420) e a rolagem automática mostra a conversa toda.

## Marca
Cor, fonte, raio, fio e brilho saem do `marca.json` (variáveis CSS do `montar.py`). Trocar a marca troca a peça inteira.

## Como montar
```bash
python3 <efeitos>/_base/montar.py janela-chat --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 1 --so janela-chat --folha`.

## Som sugerido (o Editor põe na montagem)
pop de mensagem (bolha) em cada uma; teclado baixinho no palavra a palavra; whoosh curto na abertura e no fechamento.

## Conferir na folha
a janela abrindo, a 1ª mensagem escrita, a rolagem depois da 3ª, tudo montado, a janela fechando.
