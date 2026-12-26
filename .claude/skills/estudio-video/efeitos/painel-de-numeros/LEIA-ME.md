<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# painel-de-numeros · Cartões com barras que correm

**Saída:** cena cheia 1080 × 1920 com o bruto dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo. Sem recorte.

## Quando usar
Prova com mais de um número ("CPL caiu, ROAS subiu, vendas dobraram"). Para um número só, use o `numero-gigante`. Este serve para comparar.

## O que faz
Na palavra `encolhe` a imagem vira uma janela de cantos arredondados embaixo, que segue a cabeça (trilha do rosto). A parte de cima vira painel no fundo da marca. De 1 a 3 cartões entram de cima, curtos, cada um **na palavra que diz o seu número**: título, rótulo e uma barra que corre junto com o número e freia no fim. O contador **nunca passa do valor e nunca arredonda para cima**: corta as casas no caminho e termina no número exato. Na palavra `volta` os cartões saem e a janela volta à tela cheia.

## O que precisa do bruto
Caixa do rosto da cena (`rosto.json`) e a trilha do rosto (`_base/trilha.py`). Sem recorte. Funciona com câmera na mão e com a câmera andando: a janela segue a cabeça.

## Marca
Cartões em `panel` com fio em `line`, barra em `destaque` (ou no degradê com `barra_degrade`), número em fonte de conta (`fx-num`, cor `numero`), título em `titulo`, rótulo em `apoio` na cor `dim`, fundo `bg`/`bg2`, raio e fio da marca. Trocar o `marca.json` troca tudo. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC §23, viraram o bloco `precisa`)
- **Espaço:** em close fechado a janela precisa ser alta e cabem menos cartões. O efeito corta os que não cabem e avisa no console (`cabem 2 de 3 cartões`). Na folha: plano médio = 3 cartões, close = 2.
- **Movimento:** em plano aberto a pessoa **não é ampliada** (ficaria mole). A janela é que fica menor.
- **Texto:** só números reais do cliente; nada arredondado para cima. Sem número, o efeito não entra.

`checa-bruto`: médio = ENTRA · close e aberto = OLHAR · colado = FORA.

## Som sugerido (o Editor põe na montagem)
whoosh curto na janela descendo; tique em cada cartão; um "rise" curto enquanto a barra corre; whoosh de volta.

## Conferir na folha
primeiro cartão correndo · todos cheios · volta da janela (`_base/folha.py` já tem esses momentos).

## Ritmo
Os tempos de cada movimento são do Dev (não vêm do original) e ficam no objeto `RITMO` (`encolhe`, `entra`, `corre`, `sai`, `volta`). A cena ajusta com `ritmo` depois de medir na folha. Cartão sem tempo de leitura até a volta gera aviso no console.

## Como montar

```bash
python3 $S/efeitos/_base/montar.py painel-de-numeros --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C07> [--de <início da cena>]
```

Copie o `parametros.json`, troque os números de ensaio pelos reais (o bloco `_como_preencher` explica cada campo), cole o `rosto` e a `trilha_rosto` da cena e monte. Ensaio: `$PY _base/teste_lote3.py --folha`.

## Como desligar
É uma cena: tire a linha `efeito:painel-de-numeros` do plano de cenas (ou apague a pasta `compositions/<id>/` do projeto e refaça o `index.html` com o montador). Nada fica ligado fora da cena.
