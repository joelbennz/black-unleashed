<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# contador-de-itens · Bolinhas ou pílulas da lista

**Saída:** sobreposição com alfa, 1080 × 1920, 30 fps. Mudo. Sem recorte. Primeiro e último quadro transparentes.

## Quando usar
Lista e passo a passo: quem assiste sabe quanto falta e fica até o fim.

## O que faz
Na palavra `lista` ("são 3 coisas") entra uma fileira de marcadores vazios, em sequência rápida, logo **acima da faixa da legenda** (sem escondê-la). A cada item dito o marcador da vez enche na cor de destaque com o brilho da marca e um pulso curto. Modo `pilula`: cada marcador é uma pílula com o nome curto do item (até 2 palavras), que aparece quando o item é dito. Mais de 5 pílulas, ou pílulas que não cabem na largura, viram bolinha (com aviso). Se a fileira encostar na boca, desce para baixo da legenda.

## O que precisa do bruto
Nada além da caixa do rosto (só para não encostar na boca). Funciona em qualquer enquadramento e câmera.

## Marca
Marcador vazio em fio `line` (com halo leve para aparecer sobre roupa escura), cheio em `destaque` com o brilho da marca; pílulas com fio `destaque` e texto na fonte `apoio`. Trocar o `marca.json` troca tudo. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC §12, viraram o bloco `precisa`)
- **Texto:** o número de itens tem que bater com o que a pessoa lista de fato (`quantos` = o número dito; aviso se não bate).
- **Espaço:** mais de 5 pílulas não cabem: vira bolinha.

## Som sugerido (o Editor põe na montagem)
tiques rápidos na entrada da fileira; um "pop" curto a cada marcador cheio.

## Conferir na folha
fileira vazia · item do meio · todos cheios.

## Ritmo
Os tempos de cada movimento são do Dev (não vêm do original) e ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json` depois de medir na folha. Critério do ESPEC: dá para ler, assenta sem quicar, entra na palavra. Texto sem tempo de leitura gera aviso no console.

## Como montar

```bash
python3 $S/efeitos/_base/montar.py contador-de-itens --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C07> [--de <início da cena>]
```

Copie o `parametros.json`, troque o texto de ensaio pelo da fala (o bloco `_como_preencher` explica cada campo), cole o `rosto` da cena e monte. No vídeo final entra no `direcao.py` com `clipe(..., alfa=True)`. Ensaio: `$PY _base/teste_v2lote1.py --so contador-de-itens --folha`.

## Como desligar
É uma cena: tire a linha `efeito:contador-de-itens` do plano de cenas (ou apague a pasta `compositions/<id>/` do projeto e refaça o `index.html` com o montador). Nada fica ligado fora da cena.
