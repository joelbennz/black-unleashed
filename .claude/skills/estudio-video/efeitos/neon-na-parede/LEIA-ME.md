<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# neon-na-parede · A frase em neon na parede

**Saída:** cena cheia 1080 × 1920 com o bruto e o recorte dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo. Com recorte.

## Quando usar
Frase-marca, gancho, virada ("isso muda tudo").

## O que faz
A frase vira um tubo de neon na parede ao lado, acima ou no canto da pessoa. Na palavra `acende` aparece o vidro apagado, o tubo pisca irregular, falha e acende de vez; aceso, a sala escurece um pouco e a luz do neon tinge a parede em volta. A pessoa (recorte) fica na frente: nem o tubo nem o brilho passam por cima dela, e ela não escurece. Na palavra `apaga` morre rápido, com um último piscar, e a sala volta.

## O que precisa do bruto
O recorte da cena (`pessoa.webm`) e a caixa do rosto. Câmera parada (ou balançando muito pouco). Parede lisa ao lado ou acima, livre a cena toda.

## Marca
Tubo na cor `destaque`: miolo claro (destaque misturado com `ink`), vidro em `destaque` e halo em camadas (luz, não tinta chapada). Letra = a fonte de apoio da marca em peso leve (traço fino, cara de tubo; `peso` muda). Sala escurece para `bg`. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC §28, viraram o bloco `precisa`)
- **Espaço:** sem parede livre o efeito tenta ao lado, acima, nos cantos, em 1 ou 2 linhas, e fica com o lugar em que a frase sai maior. Abaixo de 64 px de corpo avisa que não deveria entrar; sem lugar nenhum, erro. `checa-bruto`: sem parede = FORA; close = OLHAR.
- **Movimento:** zoom ou câmera andando solta o neon da parede: FORA; na mão = OLHAR.
- **Visual:** o brilho fica por baixo do recorte, nunca sobre a pessoa. A borda da pessoa contra o brilho é o ponto a olhar.
- Até 4 palavras (aviso se passar). Aviso se fica aceso menos que o tempo de leitura.
- Esta versão não detecta a parede: estima o corpo pela caixa do rosto. Se a folha mostrar o neon sobre um objeto, passe `lugar` ou `area`.

## Som sugerido (o Editor põe na montagem)
"buzz" elétrico curto em cada piscar; um "clunk" de relé quando firma; zumbido baixo de neon enquanto aceso (opcional); "pop" curto ao apagar.

## Conferir na folha
piscando · aceso · a borda da pessoa contra o brilho.

## Ritmo
Os tempos são do Dev e ficam no objeto `RITMO` (`pisca` = lista aceso/apagado, `firma`, `escurece`, `morre`, `some`). A cena ajusta com `ritmo`; o escurecimento com `escurece`.

## Como montar

```bash
$PY scripts/recorte_cena.py $P --cena <C06>
python3 $S/efeitos/_base/montar.py neon-na-parede --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C06> [--de <início da cena>]
```

Ensaio: `$PY _base/teste_lote4.py --so neon-na-parede --folha`.

## Como desligar
É uma cena: tire a linha `efeito:neon-na-parede` do plano de cenas (ou mova a pasta `compositions/<id>/` para `_backup/` e refaça o `index.html` com o montador).
