<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# etiqueta-que-segue · Etiqueta colada no boné ou no peito

**Saída:** sobreposição 1080 × 1920 com alfa (primeiro e último quadro transparentes), 30 fps. Mudo. Sem recorte (Via B: rastreio do rosto).

## Quando usar
Apresentação ("eu sou a Ana, gestora de tráfego"), humor, rótulo curto.

## O que faz
Uma etiqueta curta entra com um pop na palavra `entra` e depois só segue a pessoa: anda, inclina e cresce junto com o rosto. Sai com um fade curto em `sai` (ou pouco antes do fim da cena). Três lugares:
- `bone`: sobre a cabeça, acima da testa, na direção da inclinação da cabeça;
- `peito`: abaixo do queixo, pela largura do rosto (o ombro é calculado a partir dela), inclina metade do que a cabeça inclina;
- `ao-lado`: ao lado do rosto, no lado com mais parede (ou o de `lado`).

## O que precisa do bruto
Rosto visível a cena toda. Câmera parada ou na mão (a suavização segura o balanço). `bone` e `peito` pedem plano médio ou close; `ao-lado` pede espaço ao lado da cabeça.

## Outra via (como segue)
`_base/rastreio.py` mede o rosto em **todo quadro** (mesmo detector do `scripts/rosto.py`, YuNet MIT), liga os quadros sem rosto, tira o ponto fora da curva (mediana de 5) e suaviza com filtro gaussiano de fase zero (não atrasa e não treme). A inclinação sai da linha dos olhos. O resultado vai em `P.rastro` (lista de posições por quadro); o HyperFrames só lê a lista e põe `x, y, rotation, scale` da etiqueta a cada quadro. Sem pacote novo: só `cv2` e `numpy` do motor.

```bash
$PY efeitos/_base/rastreio.py $P/corte.mp4 --de <início da cena> --dur <duracao> > rastro.json   # cole em P.rastro
python3 $S/efeitos/_base/montar.py etiqueta-que-segue --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <início da cena>]
```

## Marca
Etiqueta em `destaque` (texto na cor `bg`, nunca `ink` sobre `destaque`) ou em `panel` (`fundo`), raio e fio da marca, letra na fonte de apoio. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC §33, viraram o bloco `precisa`)
- **Rastreio:** mão na cabeça, capuz, cabelo cobrindo o pescoço, segunda pessoa ou cabeça virando muito: a etiqueta pula. O efeito avisa se o rosto foi achado em menos de 80% dos quadros ou há buraco acima de 0,4 s. Não entra nesses casos.
- **Espaço:** `bone` com a cabeça perto do topo (a etiqueta passaria de y 230): o efeito **dá erro** e pede `peito`. `peito` com o queixo tão baixo que a etiqueta passe da faixa da legenda: erro. `ao-lado` sem lado que caiba na zona segura: erro.
- Avisa se a etiqueta toca olhos e boca em algum quadro, se passa de 40 letras ou se fica menos tempo que o de leitura.
- **Decisão conservadora (ESPEC não diz):** o peito é estimado pela largura do rosto (queixo + 0,45 × largura), sem recorte. Se a folha mostrar a etiqueta fora do corpo, use `bone` ou `ao-lado`.

## Som sugerido (o Editor põe na montagem)
"pop" curto na entrada; nada enquanto segue.

## Conferir na folha
etiqueta parada · com a cabeça inclinada · com a pessoa mais perto. (A folha tira quadros em `entra` + 0,3 s e nos meios; para ver inclinação e aproximação, ensaie com brutos que tenham esse movimento.)

## Ritmo
Os tempos são do Dev e ficam no objeto `RITMO` (`pop`, `sai`, `folga`). Ajuste por cena com `ritmo`.

## Como desligar
É uma cena: tire a linha `efeito:etiqueta-que-segue` do plano de cenas (ou mova `compositions/<id>/` para `_backup/` e refaça o `index.html` com o montador).
