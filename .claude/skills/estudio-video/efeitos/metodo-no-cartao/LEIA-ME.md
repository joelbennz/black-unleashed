<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# metodo-no-cartao · O método se desenhando

**Saída:** sobreposição com alfa que cobre a tela cheia, 1080 × 1920, 30 fps. Mudo. Sem recorte. Primeiro e último quadro transparentes.

## Quando usar
Mecanismo e método: mostrar que existe um caminho com nome.

## O que faz
Na palavra `entra` o vídeo dá lugar, com fade curto, a um cartão de tela cheia no fundo da marca (a voz continua). De cima para baixo, os passos (3 a 5) entram um a um, subindo um pouco, cada um na sua palavra, com o número do passo em cima. O nome de cada passo alterna entre itálico de serifa e peso forte. Antes de cada passo novo, uma linha fina se desenha do passo de cima até ele, com um nó na ponta. No fim, o nome do método (opcional) aparece embaixo em `destaque` e o cartão dá lugar ao vídeo de novo.

## O que precisa do bruto
Nada do quadro. Precisa da fala do método inteira dentro da cena.

## Marca
Cartão em `bg`/`bg2`; passos alternando a serifa da marca em itálico (marca sem serifa: a fonte de título em itálico, ou a serifa de reserva com `fonte_extra_permitida`) e `titulo` pesado em `ink`; linhas em `line`; nome do método em `destaque`. Trocar o `marca.json` troca tudo. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC §13, viraram o bloco `precisa`)
- **Tempo:** a pessoa some da tela; mais que alguns segundos cansa. O efeito avisa acima de 7 s (`limite_s`); corte passos.
- **Texto:** passo ou nome de método que não foi dito (ou não é da copy) não entra.

## Som sugerido (o Editor põe na montagem)
whoosh suave na entrada do cartão; um "tique" de lápis em cada linha; um impacto leve no nome do método; whoosh de volta.

## Conferir na folha
primeiro passo · linha se desenhando · último passo + nome.

## Ritmo
Os tempos de cada movimento são do Dev (não vêm do original) e ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json` depois de medir na folha. Critério do ESPEC: dá para ler, assenta sem quicar, entra na palavra. Texto sem tempo de leitura gera aviso no console.

## Como montar

```bash
python3 $S/efeitos/_base/montar.py metodo-no-cartao --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C07> [--de <início da cena>]
```

Copie o `parametros.json`, troque o texto de ensaio pelo da fala (o bloco `_como_preencher` explica cada campo), cole o `rosto` da cena e monte. No vídeo final entra no `direcao.py` com `clipe(..., alfa=True)`. Ensaio: `$PY _base/teste_v2lote1.py --so metodo-no-cartao --folha`.

## Como desligar
É uma cena: tire a linha `efeito:metodo-no-cartao` do plano de cenas (ou apague a pasta `compositions/<id>/` do projeto e refaça o `index.html` com o montador). Nada fica ligado fora da cena.
