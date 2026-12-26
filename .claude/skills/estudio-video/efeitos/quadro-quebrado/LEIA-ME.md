<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# quadro-quebrado · A pessoa sai do quadro (opcional)

**Saída:** cena cheia 1080 × 1920 com o bruto e o recorte dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo. Com recorte.

## Quando usar
Gancho visual e virada.

## O que faz
Na palavra `entra` o vídeo encolhe, com uma mola, para um cartão de cantos arredondados no meio da tela, sobre o fundo da marca. Dentro do cartão a imagem fica um pouco maior (ancorada embaixo) e a cabeça da pessoa (e as mãos, se estiverem altas) passa por cima da borda de cima, para fora do cartão. Na palavra `volta` o cartão cresce de volta pela mesma curva.

## O que precisa do bruto
O recorte quadro a quadro (`pessoa.webm`) e a caixa do rosto (a altura da cabeça decide o quanto a imagem cresce dentro do cartão). Câmera parada, pessoa centralizada, com espaço acima da cabeça.

## Marca
Fundo em `bg`; borda do cartão em `line` (o dobro do `fio`); raio do cartão = o dobro do `raio` da marca; sombra escura funda. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC §22, viraram o bloco `precisa`)
- **Recorte:** dedos e cabelo na borda do cartão são o ponto mais frágil. Se aparece franja na folha, **não entra**. Confira no zoom 2x da borda.
- **Movimento:** câmera andando ou pessoa fora do centro: FORA (a pessoa seria cortada pelo cartão).
- **Espaço:** close e aberto = OLHAR (close: a cabeça precisa de espaço acima; aberto: a pessoa é pequena e a cabeça pode não chegar à borda, aviso no console); só o rosto no quadro (colado): FORA. Aviso no console se a cabeça sobe acima da zona segura.
- **Tempo:** erro se `entra` e `volta` ficam a menos de 0,75 s uma da outra ou se a cena acaba antes do cartão voltar.

## Som sugerido (o Editor põe na montagem)
um "whoosh" curto com impacto na hora em que o cartão assenta; o mesmo whoosh ao contrário na volta.

## Conferir na folha
cartão com a cabeça para fora · borda em zoom · volta.

## Ritmo
Os tempos são do Dev e ficam no objeto `RITMO` (`encolhe`, `cresce`).

## Como montar

```bash
$PY scripts/recorte_cena.py $P --cena <C06>
python3 $S/efeitos/_base/montar.py quadro-quebrado --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C06> [--de <início da cena>]
```

Ensaio: `$PY _base/teste_v2opcionais.py --so quadro-quebrado --folha`.

## Como desligar
É uma cena: tire a linha `efeito:quadro-quebrado` do plano de cenas (ou mova a pasta `compositions/<id>/` para `_backup/` e refaça o `index.html` com o montador).
