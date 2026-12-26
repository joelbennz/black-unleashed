<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# frutos-icone · Ícones nascendo como frutos no b-roll

## O que faz
O b-roll real da árvore (imagem ou vídeo) sobe do chão por cima do bruto numa cortina inclinada. Em cada palavra, um ícone nasce pendurado num cabinho, no ponto do galho: cresce do zero a partir do ponto de cima (disco `panel` com aro e brilho `destaque`, com um halo que se abre) e balança como pêndulo até parar, cada um para um lado. Na saída, a mesma cortina continua subindo e leva o b-roll e os frutos juntos; o bruto volta por baixo.

## Quando usar
Revelação do produto, "tudo nasce de uma coisa só", colheita de resultados. O b-roll tem de ser real (gravado ou de banco licenciado); a peça não desenha árvore.

## Entrada e saída padrão
Cena cheia sobre b-roll, 1080 × 1920, 30 fps, muda, **com alfa nas bordas**: o primeiro e o último quadro são 100% transparentes (antes e depois da cortina, aparece o bruto), conferido na folha. No meio, o b-roll cobre o quadro inteiro, inclusive a faixa da legenda (a legenda do Editor fica por cima).
Cada momento entra até 2 quadros antes da palavra (`const T`, tempos relativos ao início da peça). Os tempos dos
movimentos ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json`.

## Lugar na tela
Os frutos ficam onde a cena manda (`x`, `y` em fração do quadro, no galho do b-roll). Nenhum fruto deve descer abaixo de
y 1410 (a legenda mora em 1430 a 1580): o console avisa quando desce. Sem rosto na cena (é b-roll), não há encaixe.

## Marca
Cor, fonte, raio, fio e brilho saem do `marca.json` (variáveis CSS do `montar.py`). Trocar a marca troca a peça inteira.

## Como montar
```bash
python3 <efeitos>/_base/montar.py frutos-icone --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```
Copie o `parametros.json` desta pasta, preencha pelo `_como_preencher` e monte. Ensaio nas 3 marcas de `exemplos/`:
`python3 _base/teste.py --lote 2 --so frutos-icone --folha`.

## Som sugerido (o Editor põe na montagem)
whoosh grave subindo na cortina; "plim" (sino curto) em cada fruto, com o tom subindo um pouco a cada um; whoosh na saída.

## Conferir na folha
a cortina subindo com o b-roll, o 3º fruto ainda balançando, todos pendurados nos galhos, a cortina levando tudo.
