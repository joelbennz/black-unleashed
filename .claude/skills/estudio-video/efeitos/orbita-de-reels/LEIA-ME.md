<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# orbita-de-reels · Os reels do cliente girando em volta

**Saída:** cena cheia 1080 × 1920 com o bruto e o recorte dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo. Com recorte. Evolução da `orbita` (ícones), que continua para quando não há capas do cliente.

## Quando usar
Autoridade e prova social ("já fiz mais de 300 vídeos").

## O que faz
As capas dos reels do próprio cliente giram num anel inclinado em volta da cabeça. Na palavra `entra` o anel abre (as capas crescem e se afastam até o lugar); gira sem parar; na palavra `sai` fecha e some. A metade de trás passa em cima, **atrás** da pessoa (o recorte por cima), menor, mais escura e um pouco desfocada; a metade da frente passa embaixo, abaixo do queixo, maior e nítida. Cada capa troca de camada sozinha quando cruza a pessoa. Número de visualizações (com o ícone de play) só nas capas em que o cliente deu o número.

## O que precisa do bruto
O recorte da cena (`pessoa.webm`) e a caixa do rosto. Plano aberto ou médio, pessoa no centro, câmera parada ou balançando pouco. De 4 a 8 capas do cliente (6 enchem o anel).

## Marca
Capas com o raio e o fio da marca e sombra em `bg`; número em `destaque` na fonte de título, sobre um degradê de `bg`. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC §26, viraram o bloco `precisa`)
- **Espaço:** close de selfie, pessoa fora do centro ou ocupando a largura: o anel não cabe. O efeito encolhe a capa para caber ao lado da cabeça dentro da zona segura, desce a frente do anel se a capa tocar olhos ou boca, e avisa no console (capa < 120 px, frente sobre o rosto, frente fora da zona, pessoa fora do centro). `checa-bruto`: aberto e médio = ENTRA · close e colado = FORA.
- **Recorte:** mão acima da cabeça corta o anel; recorte tremido = OLHAR.
- **Movimento:** câmera andando: FORA.
- **Material:** sem capas do cliente, não entra (erro); menos de 4, aviso. Número só o que o cliente deu, nunca arredondado para cima.

## Som sugerido (o Editor põe na montagem)
um whoosh circular na abertura; um "tick" baixo bem leve em loop enquanto gira (opcional); um whoosh curto ao fechar.

## Conferir na folha
capa atrás · capa na frente · o anel inteiro.

## Ritmo
Os tempos são do Dev e ficam no objeto `RITMO` (`abre`, `fecha`, `volta` = segundos de uma volta, `fundo` = escala atrás, `escuro` = brilho atrás). A cena ajusta com `ritmo`; a largura da capa com `largura_capa`.

## Como montar

```bash
$PY scripts/recorte_cena.py $P --cena <C05>
python3 $S/efeitos/_base/montar.py orbita-de-reels --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C05> [--de <início da cena>]
```

Ensaio: `$PY _base/teste_lote4.py --so orbita-de-reels --folha` (as capas de ensaio são quadros dos outros brutos de teste).

## Como desligar
É uma cena: tire a linha `efeito:orbita-de-reels` do plano de cenas (ou mova a pasta `compositions/<id>/` para `_backup/` e refaça o `index.html` com o montador).
