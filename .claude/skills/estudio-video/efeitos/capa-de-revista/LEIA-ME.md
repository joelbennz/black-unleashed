<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# capa-de-revista · A cena vira capa

**Saída:** cena cheia 1080 × 1920 com o bruto e o recorte dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo.

## Quando usar
Autoridade: apresentar o especialista ou o caso.

## O que faz
Na palavra `entra` o quadro vira capa: o nome da revista desce e assenta em serifa enorme no topo, **atrás da cabeça** (o recorte fica na frente); um filete fino se desenha em volta da página; 2 a 3 etiquetas pequenas aparecem nos cantos (a que tocaria olhos ou boca pula para o próximo canto); uma chamada em itálico entra embaixo (em `chamada`, opcional), com uma palavra na cor de destaque. Um degradê suave de `bg` no topo e embaixo dá leitura. Na palavra `sai` tudo sai junto.

## O que precisa do bruto
Recorte da pessoa na janela da cena: `$PY scripts/recorte_cena.py $P --cena <id>` (MediaPipe, Apache 2.0) grava `$P/pecas/recorte/<id>/pessoa.webm` com alfa. **Nunca o `recorte_janela.py` (RVM)**: licença em conferência. Caixa do rosto da cena (`rosto.json`). Espaço acima da cabeça.

## Marca
Nome na `serifa` da marca (sem serifa, no `titulo`) em `ink`; filete e etiquetas em `ink2`; chamada em itálico com uma palavra em `destaque`. Trocar o `marca.json` troca tudo. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC, viraram o bloco `precisa`)
- **Espaço:** cabeça encostada no topo esconde o nome; acima de 55% tampado o efeito avisa que não entra.
- **Texto:** parecer capa real é proibido: nome, logo e data de revista real não entram (o nome é da marca do cliente ou genérico; nada de data).

`checa-bruto`: médio e aberto = ENTRA · close = OLHAR · colado = FORA · câmera andando = OLHAR.

## Som sugerido (o Editor põe na montagem)
"swoosh" de papel no nome descendo; traço de lápis no filete; pop suave nas etiquetas; whoosh na saída.

## Conferir na folha
capa montada · borda do cabelo sobre o nome (zoom). A borda do recorte se confere no zoom 2x (`_base/teste_v2lote2.py --folha` grava `folha/zoom-vNNN.jpg` ao lado da folha).

## Ritmo
`desce`, `filete`, `etiquetas`, `chamada`, `some`. Os tempos são do Dev (não vêm do original) e ficam no objeto `RITMO` do `efeito.html`; a cena ajusta com `ritmo` depois de medir na folha. Texto sem tempo de leitura gera aviso no console.

## Como montar

```bash
$PY scripts/recorte_cena.py $P --cena <C07>
python3 $S/efeitos/_base/montar.py capa-de-revista --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C07> [--de <início da cena>]
```

Copie o `parametros.json`, troque os textos de ensaio pelos da fala ou da copy aprovada (o bloco `_como_preencher` explica cada campo), cole o `rosto` da cena e aponte `midia.recorte` para o `pessoa.webm`. Ensaio: `$PY _base/teste_v2lote2.py --folha`.

## Como desligar
É uma cena: tire a linha `efeito:capa-de-revista` do plano de cenas (ou apague a pasta `compositions/<id>/` do projeto e refaça o `index.html` com o montador). Nada fica ligado fora da cena.
