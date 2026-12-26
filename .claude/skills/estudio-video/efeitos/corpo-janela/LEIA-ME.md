<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# corpo-janela · O corpo vira janela

**Saída:** cena cheia 1080 × 1920 com o bruto e o recorte dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo. Com recorte.

## Quando usar
Mecanismo e identidade ("isso está dentro de mim", "eu vivo disso").

## O que faz
Na palavra `entra` o corpo da pessoa vira uma janela: dentro do contorno dela passa o b-roll (ou a imagem) do cliente, abrindo de dentro para fora a partir do peito, com uma linha fina de `destaque` no contorno; a sala continua em volta. Na palavra `inverte` (corte seco) a pessoa volta sólida e o b-roll vira a sala atrás dela. Na palavra `volta` (corte seco) tudo volta ao bruto.

## O que precisa do bruto
O recorte quadro a quadro (`pessoa.webm`: a máscara é a própria pessoa) e a caixa do rosto. O peito tem de estar no quadro. Câmera parada ou balançando pouco. Um b-roll ou imagem do **próprio** cliente.

A janela vem pronta do montador: em `midia.janela` ponha `"mascara": "recorte"` e o `_base/montar.py` grava o b-roll só dentro do contorno do recorte (ffmpeg, `.webm` com alfa). Para a inversão, o mesmo b-roll em `midia.fundo` (ou `fundo_img`, se for imagem).

## Marca
Só a linha do contorno, em `destaque`, durante a fase janela. O resto é o material do cliente. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC §30, viraram o bloco `precisa`)
- **Recorte:** contorno que treme vira chiado na janela: OLHAR no `checa-bruto`; confirmado na folha, não entra.
- **Movimento:** zoom ou câmera andando: FORA.
- **Material:** sem b-roll do cliente, não entra (erro). Nunca material de outra pessoa.
- **Espaço:** só o rosto no quadro (colado): FORA; close = OLHAR (confira se sobra peito).
- Erro se as palavras não vierem na ordem entra < inverte < volta; aviso se uma fase dura menos de 0,8 s.

## Som sugerido (o Editor põe na montagem)
um "whoosh" que abre na entrada da janela; um impacto seco (ou "riser" cortado) na inversão; outro corte seco na volta.

## Conferir na folha
janela aberta · inversão · volta.

## Ritmo
Os tempos são do Dev e ficam no objeto `RITMO` (`abre`). A inversão e a volta são cortes secos, presos à palavra.

## Como montar

```bash
$PY scripts/recorte_cena.py $P --cena <C08>
python3 $S/efeitos/_base/montar.py corpo-janela --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C08> [--de <início da cena>]
```

Ensaio: `$PY _base/teste_lote4.py --so corpo-janela --folha` (o b-roll de ensaio é outro bruto de teste, espelhado).

## Como desligar
É uma cena: tire a linha `efeito:corpo-janela` do plano de cenas (ou mova a pasta `compositions/<id>/` para `_backup/` e refaça o `index.html` com o montador).
