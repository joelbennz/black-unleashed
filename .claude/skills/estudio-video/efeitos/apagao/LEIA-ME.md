<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# apagao · A sala apaga, a pessoa fica

**Saída:** cena cheia 1080 × 1920 com o bruto e o recorte dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo.

## Quando usar
Virada: "a verdade é…", "e aí tudo mudou". No máximo uma ou duas vezes por vídeo.

## O que faz
Na palavra `apaga` o fundo escurece e desfoca **de uma vez**, com um leve tranco de câmera; só a pessoa (recorte) continua com luz. **Modo `palavra`:** uma palavra-soco grande atrás da cabeça (a cabeça tampa a base das letras), com o brilho da marca. **Modo `foco`:** a luz fica num círculo suave em volta da pessoa e de 1 a 3 palavras-chave entram grandes, cada uma na sua palavra (`k1`..`k3`); a última dita vai em destaque. Na palavra `volta` a luz volta seca, com um flash curto e suave.

## O que precisa do bruto
Recorte da pessoa na janela da cena: `$PY scripts/recorte_cena.py $P --cena <id>` (MediaPipe, Apache 2.0) grava `$P/pecas/recorte/<id>/pessoa.webm` com alfa. **Nunca o `recorte_janela.py` (RVM)**: licença em conferência. Caixa do rosto da cena (`rosto.json`). Qualquer câmera (o escuro cobre o fundo inteiro).

## Marca
Palavra em `titulo` pesado na cor `destaque` (ou `ink`, com `cor`), brilho de `forma.brilho`; escuro em `bg`; flash em `ink`. Trocar o `marca.json` troca tudo. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC, viraram o bloco `precisa`)
- **Recorte:** a borda acende contra o escuro; confira no zoom. No modo foco o fundo desfocado deixa um halo leve em volta da cabeça (lê como luz de contorno).
- **Bordas da cena:** primeiro e último quadro iguais ao bruto (o flash termina antes do fim; o efeito avisa se não termina).
- **Espaço:** rosto colado no topo deixa a palavra pequena (aviso abaixo de `corpo_minimo`).

`checa-bruto`: aberto, médio e close = ENTRA (qualquer câmera) · colado = OLHAR.

## Som sugerido (o Editor põe na montagem)
impacto grave + "sub drop" no apagão; pop seco em cada palavra-chave; whoosh claro curto no flash da volta.

## Conferir na folha
antes · escuro com a palavra (modo palavra e modo foco) · volta com o flash. A borda do recorte se confere no zoom 2x (`_base/teste_v2lote2.py --folha` grava `folha/zoom-vNNN.jpg` ao lado da folha).

## Ritmo
`tranco` ([zoom, s]), `flash` ([opacidade, s]), `entra`, `desfoque` (px), `brilho` (do fundo apagado). Os tempos são do Dev (não vêm do original) e ficam no objeto `RITMO` do `efeito.html`; a cena ajusta com `ritmo` depois de medir na folha. Texto sem tempo de leitura gera aviso no console.

## Como montar

```bash
$PY scripts/recorte_cena.py $P --cena <C07>
python3 $S/efeitos/_base/montar.py apagao --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C07> [--de <início da cena>]
```

Copie o `parametros.json`, troque os textos de ensaio pelos da fala ou da copy aprovada (o bloco `_como_preencher` explica cada campo), cole o `rosto` da cena e aponte `midia.recorte` para o `pessoa.webm`. Ensaio: `$PY _base/teste_v2lote2.py --folha`.

## Como desligar
É uma cena: tire a linha `efeito:apagao` do plano de cenas (ou apague a pasta `compositions/<id>/` do projeto e refaça o `index.html` com o montador). Nada fica ligado fora da cena.

## Modo `raios` (ESPEC §31, OPR-153, acréscimo ao efeito)
Com `"modo": "raios"` a sala apaga como no efeito original e raios de luz na cor de destaque saem de trás da cabeça, girando devagar, com 1 a 3 linhas de texto (`linhas`) sobre a pessoa. Mesmo bloco `precisa` do apagão (rosto, câmera parada ou leve, recorte). Volta seca com flash, primeiro e último quadro = bruto. Os modos `palavra` e `foco` não mudaram.
