<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# paineis-de-vidro · Três vidros em profundidade, um por passo

**Saída:** cena cheia 1080 × 1920 com o bruto e o recorte dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo. Com recorte.

## Quando usar
Mecanismo em 3 passos com a pessoa no quadro (o `metodo-no-cartao` tira a pessoa; este a mantém).

## O que faz
Painéis de vidro fosco (desfocam e clareiam o que está atrás) flutuam em alturas e profundidades diferentes em volta da pessoa. Cada um entra na palavra do seu passo, com número e frase curta, vindo de um pouco mais longe (menor, desfocado, deslocado para fora) e assentando sem quicar; depois flutua devagar. Na palavra `sai` saem juntos. Os da frente ficam no lado com mais parede (acima da cabeça e abaixo do queixo); o painel 2 fica **atrás** da pessoa, no lugar em que mais dele fica à vista (ao lado da cabeça ou acima dela), e a pessoa passa na frente. Em close, só 2 painéis menores.

## O que precisa do bruto
O recorte da cena (`$PY scripts/recorte_cena.py $P --cena <id>` → `pessoa.webm`) e a caixa do rosto (`rosto.json`). Câmera parada ou balançando pouco. Parede livre de pelo menos um lado.

## Marca
Vidro com o raio e o fio da marca (`line2`), brilho em `ink` com transparência, número em `destaque` na fonte de título, frase em `ink` na fonte de apoio. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC §25, viraram o bloco `precisa`)
- **Espaço:** rosto enchendo a tela sem parede: não entra. Aviso no console quando menos de 50% do painel de trás fica à vista ("pouca parede livre") e quando dois painéis se cruzam. `checa-bruto`: aberto e médio = ENTRA · close = OLHAR · colado = FORA; sem parede ao lado = OLHAR.
- **Movimento:** câmera girando ou andando faz o painel cruzar o rosto: FORA.
- **Recorte:** a borda da pessoa na frente do painel de trás é o ponto a olhar (recorte tremido = OLHAR).
- Painel da frente nunca sobre olhos e boca (sobe ou desce; aviso se não der). Aviso se o passo fica menos que o tempo de leitura.

## Som sugerido (o Editor põe na montagem)
um "glass whoosh" curto em cada painel; um "pop" de vidro bem leve quando assenta; um whoosh suave na saída.

## Conferir na folha
primeiro painel · os três · borda da pessoa na frente do painel de trás.

## Ritmo
Os tempos são do Dev (não vêm do original) e ficam no objeto `RITMO` (`entra`, `sai`, `boia`, `periodo`, `longe`). A cena ajusta com `ritmo`.

## Como montar

```bash
$PY scripts/recorte_cena.py $P --cena <C04>
python3 $S/efeitos/_base/montar.py paineis-de-vidro --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C04> [--de <início da cena>]
```

Ensaio: `$PY _base/teste_lote4.py --so paineis-de-vidro --folha`.

## Como desligar
É uma cena: tire a linha `efeito:paineis-de-vidro` do plano de cenas (ou tire a pasta `compositions/<id>/` do projeto, movendo para `_backup/`, e refaça o `index.html` com o montador).
