<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# gancho-espalhado · Palavras do gancho em profundidade

**Saída:** sobreposição com alfa, 1080 × 1920, 30 fps. Mudo. Sem recorte. Primeiro e último quadro transparentes.

## Quando usar
Gancho: segurar o primeiro segundo do anúncio com a frase de abertura.

## O que faz
Cada palavra forte da frase (3 a 6; as de ligação ficam fora) cai sozinha na sua palavra, num ponto diferente da zona livre (acima da cabeça, abaixo do queixo, ao lado do rosto, alternando) e num tamanho diferente, entrando de um pouco maior para o tamanho, seca. Quando a próxima chega, as anteriores desfocam, escurecem e encolhem um degrau, aos poucos, como se recuassem no espaço. A palavra maior (no máximo 1) ocupa a largura toda em `destaque` (ou no degradê). Na última palavra o conjunto fica como um cartaz e some de uma vez, rápido. Posições com semente (iguais em todo render) e nunca sobre olhos e boca.

## O que precisa do bruto
Caixa do rosto (`rosto.json`). Sem recorte. Quadro poluído atrás das palavras: `escurece: true` (escurecimento suave do quadro).

## Marca
Palavras na fonte `titulo` em `ink`; a maior em `destaque` ou no degradê da marca. Trocar o `marca.json` troca tudo. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC §10, viraram o bloco `precisa`)
- **Espaço:** quadro poluído pede `escurece`; close sobra pouco lugar fora do rosto e as palavras ficam menores. `checa-bruto`: médio e aberto = ENTRA · close = OLHAR · colado = FORA.
- **Tempo:** frase rápida demais = menos palavras (aviso quando duas caem a menos de 0,2 s ou quando o cartaz completo fica menos de 0,6 s).

## Som sugerido (o Editor põe na montagem)
um "thump" grave e seco por palavra (a maior um pouco mais forte); whoosh curto na saída.

## Conferir na folha
primeira palavra · meio · conjunto completo · saída.

## Ritmo
Os tempos de cada movimento são do Dev (não vêm do original) e ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json` depois de medir na folha. Critério do ESPEC: dá para ler, assenta sem quicar, entra na palavra. Texto sem tempo de leitura gera aviso no console.

## Como montar

```bash
python3 $S/efeitos/_base/montar.py gancho-espalhado --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C07> [--de <início da cena>]
```

Copie o `parametros.json`, troque o texto de ensaio pelo da fala (o bloco `_como_preencher` explica cada campo), cole o `rosto` da cena e monte. No vídeo final entra no `direcao.py` com `clipe(..., alfa=True)`. Ensaio: `$PY _base/teste_v2lote1.py --so gancho-espalhado --folha`.

## Como desligar
É uma cena: tire a linha `efeito:gancho-espalhado` do plano de cenas (ou apague a pasta `compositions/<id>/` do projeto e refaça o `index.html` com o montador). Nada fica ligado fora da cena.
