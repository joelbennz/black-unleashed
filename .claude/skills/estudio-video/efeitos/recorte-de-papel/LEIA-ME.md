<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# recorte-de-papel · A sala vira colagem de papel

**Saída:** cena cheia 1080 × 1920 com o bruto e o recorte dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo. Com recorte.

## Quando usar
Gancho e virada com cara artesanal; quebra de padrão no meio do vídeo.

## O que faz
Na palavra `rasga` a sala rasga: uma borda irregular (desenho nosso, com a fibra branca do papel na ponta) atravessa a tela na diagonal e deixa no lugar uma colagem de papéis rasgados nas cores da marca, com textura de papel. A pessoa continua viva, falando, com uma borda de papel recortado em volta. Na palavra `frase` (ou logo depois do rasgo) a frase entra em letras recortadas de papel, uma a uma, cada uma num papel, fonte e tamanho levemente diferentes, com um giro leve. Na palavra `volta` o mesmo rasgo corre ao contrário e a sala reaparece. Colagem, rasgo e letras saem de uma semente: o desenho é igual em toda rodada (`semente` muda).

## O que precisa do bruto
O recorte da cena (`pessoa.webm`) e a caixa do rosto. Câmera parada ou balançando pouco. Recorte limpo: a borda de papel deixa o recorte à mostra.

## Marca
Colagem em `bg`, `bg2`, `panel`, `panel2`, `line`, `paper` e um rasgo de `destaque`. Letras em papel `paper`, `destaque`, `panel2` ou `bg`, sempre com a tinta de contraste da marca (nunca `ink` sobre `destaque`), nas fontes de título e de apoio da marca, com sombra curta de papel. Borda da pessoa em `paper`. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC §29, viraram o bloco `precisa`)
- **Espaço:** a frase vai para a faixa fora do rosto (acima, abaixo ou ao lado) em que as letras saem maiores; abaixo de 64 px avisa. Rosto enchendo a tela nos dois sentidos: não entra. `checa-bruto`: close = OLHAR · colado = FORA.
- **Movimento:** zoom ou câmera andando: FORA.
- **Recorte:** se o recorte treme, a borda branca mostra: OLHAR (e, confirmado na folha, não entra).
- Até 5 palavras (aviso se passar). Aviso se a frase completa fica menos que o tempo de leitura.

## Som sugerido (o Editor põe na montagem)
som de papel rasgando no rasgo e na volta; um "tap" seco de papel colado em cada letra (ou em grupos de 2 ou 3).

## Conferir na folha
rasgo · colagem com a frase · borda branca em zoom · volta.

## Ritmo
Os tempos são do Dev e ficam no objeto `RITMO` (`rasga`, `volta`, `letra` = intervalo entre letras, `bate`). A cena ajusta com `ritmo`.

## Como montar

```bash
$PY scripts/recorte_cena.py $P --cena <C07>
python3 $S/efeitos/_base/montar.py recorte-de-papel --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C07> [--de <início da cena>]
```

Ensaio: `$PY _base/teste_lote4.py --so recorte-de-papel --folha`.

## Como desligar
É uma cena: tire a linha `efeito:recorte-de-papel` do plano de cenas (ou mova a pasta `compositions/<id>/` para `_backup/` e refaça o `index.html` com o montador).
