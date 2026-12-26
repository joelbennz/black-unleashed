<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# grafico-sobe · A linha que dispara

**Saída:** cena cheia 1080 × 1920 com o bruto e o recorte dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo.

## Quando usar
Resultado e promessa de crescimento, com resultado real do cliente ou promessa clara na fala.

## O que faz
Na palavra `inicio` a parede escurece um pouco, uma grade fina aparece e uma linha de gráfico se desenha devagar da esquerda para a direita, quase plana, atrás da pessoa. Na palavra `dispara` a linha sobe rápido e assenta; um ponto brilha na ponta e pulsa algumas vezes; um rótulo curto aparece no alto. Na palavra `sai` tudo some.

## O que precisa do bruto
Recorte da pessoa na janela da cena: `$PY scripts/recorte_cena.py $P --cena <id>` (MediaPipe, Apache 2.0) grava `$P/pecas/recorte/<id>/pessoa.webm` com alfa. **Nunca o `recorte_janela.py` (RVM)**: licença em conferência. Caixa do rosto da cena (`rosto.json`). Câmera parada; espaço dos dois lados da pessoa (a linha passa atrás dela).

## Marca
Linha e ponto em `destaque` com brilho; área sob a linha em degradê de `destaque`; grade em `line`; rótulo em `rotulo` sobre `panel`; eixo em `rotulo`/`dim`. Trocar o `marca.json` troca tudo. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC, viraram o bloco `precisa`)
- **Texto:** números do eixo **só se reais** (`eixo`); sem número real, sem eixo numérico. Curva que sugere resultado que o cliente não tem: não entra.
- **Espaço:** em plano médio a pessoa tampa a parte plana e só a subida aparece; com a cabeça no caminho da subida o efeito avisa no console.

`checa-bruto`: aberto = ENTRA · médio = ENTRA com 2 lados livres, senão OLHAR · close = OLHAR · colado = FORA.

## Som sugerido (o Editor põe na montagem)
"rise" curto durante o desenho plano; impacto com brilho ("shimmer") no disparo; pop leve no rótulo.

## Conferir na folha
linha plana · disparo · final com rótulo. A borda do recorte se confere no zoom 2x (`_base/teste_v2lote2.py --folha` grava `folha/zoom-vNNN.jpg` ao lado da folha).

## Ritmo
`grade`, `sobe`, `pulsos`, `pulso`, `rotulo`, `some`. Os tempos são do Dev (não vêm do original) e ficam no objeto `RITMO` do `efeito.html`; a cena ajusta com `ritmo` depois de medir na folha. Texto sem tempo de leitura gera aviso no console.

## Como montar

```bash
$PY scripts/recorte_cena.py $P --cena <C07>
python3 $S/efeitos/_base/montar.py grafico-sobe --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C07> [--de <início da cena>]
```

Copie o `parametros.json`, troque os textos de ensaio pelos da fala ou da copy aprovada (o bloco `_como_preencher` explica cada campo), cole o `rosto` da cena e aponte `midia.recorte` para o `pessoa.webm`. Ensaio: `$PY _base/teste_v2lote2.py --folha`.

## Como desligar
É uma cena: tire a linha `efeito:grafico-sobe` do plano de cenas (ou apague a pasta `compositions/<id>/` do projeto e refaça o `index.html` com o montador). Nada fica ligado fora da cena.
