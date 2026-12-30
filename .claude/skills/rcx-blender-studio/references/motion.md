# Motion em 3D

Para palavra que entra com impacto, celular com cartões, gráfico que cresce, mascote em desenho, fundo em laço e peça que pousa em cima de um vídeo. Os seis modelos já estão prontos: na maioria dos pedidos, trocar texto, cor e número resolve, sem escrever cena nova.

## Escolher o modelo

| A pessoa quer | Modelo | Código no Edit Unleashed | O que se troca com `--set` |
|---|---|---|---|
| palavra de impacto, abertura, promoção | `motion_letters.py` | `video:motion-3d:letras` | `texto`, `texto2`, `apoio`, `fundo`, `cor1` a `cor4` |
| mostrar aplicativo, loja, pedido, agendamento | `motion_phone.py` | `video:motion-3d:celular` | `aviso`, `aviso2`, `botao`, `barras`, `tela` (print da pessoa), `fundo`, `cor1` a `cor3` |
| resultado, comparação, pesquisa | `motion_chart.py` | `video:motion-3d:grafico` | `titulo`, `valores`, `nomes`, `antes`, `depois`, `destaque`, `numeros`, `confete`, `fundo`, `cor1`, `cor2` |
| personagem simpático, estilo anime | `motion_mascot.py` | `video:motion-3d:mascote` | `texto`, `cor`, `recheio`, `alca`, `fundo`, `sol` |
| fundo atrás de texto, produto ou pessoa recortada | `motion_loop.py` | `video:motion-3d:fundo` | `cores`, `fundo`, `volta` |
| palavra por cima de um vídeo já gravado | `motion_badge.py` | `video:motion-3d:selo` | `texto`, `forma`, `altura`, `cor1` a `cor3` |

O topo de cada arquivo traz as opções com exemplo. Todos aceitam `formato=9x16|4x5|1x1|16x9`, `fonte=` e `fonte2=` (o arquivo `.ttf` ou `.otf` da marca). Os quatro com câmera em movimento (letras, celular, gráfico, mascote) aceitam também `dur=` (segundos da câmera; o movimento das peças não muda). O selo aceita `fica=` (segundos na tela, com a saída incluída; no mínimo 3).

**Trocou o texto principal? Olhe os outros.** `texto2` e `apoio` (letras), `aviso2` e `botao` (celular) guardam as palavras do exemplo até você trocar ou esvaziar (`--set 'texto2='`). O comando avisa quando sobra: "ficou texto do exemplo".

**Como escrever o `--set`:** um `--set` por opção, sempre entre **aspas simples**: `--set 'texto=SÓ R$97'`. Com aspas duplas o terminal come o `$`; sem aspas, também o `#`. O preço ou a cor saem errados sem aviso nenhum. Texto com apóstrofo (`PÃO D'ÁGUA`): escreva direto no arquivo da cena.

**Números do gráfico:** lista separada por vírgula (`10,14,12`). Com casas decimais, separe por **ponto e vírgula**: `12,5;14;20`. O comando repete os "valores entendidos": confira. Sem `titulo` e sem `nomes`, o gráfico sai sem eles.

**Pergunte só o que falta:** o texto, a cor da marca e onde vai ser usado. No gráfico, os números. Se a pessoa já disse tudo, não pergunte nada.

## Fazer

1. Copie o modelo para a pasta da peça.
2. Prove com o conteúdo da pessoa, em quatro momentos:
   ```
   python scripts/blend.py stills motion_letters.py --frames '0.5s,1.2s,2s,3.3s' --set 'texto=LIQUIDAÇÃO' --set 'texto2=DE NATAL' --set 'apoio=só até domingo' --set 'fundo=#0E3B2E'
   ```
3. Aprovado o visual, grave os valores no arquivo da cena (troque os padrões em `opt(...)` e `color(...)`; no gráfico, as três linhas `VALORES`, `NOMES` e `TITULO`), em vez de repetir oito `--set` em cada comando. Assim o final sai igual à prova.
4. `preview` para o movimento, `ready` para a conferência, `estimate`, `final`. Duração: letras, celular e mascote `--range 0s-3.4s`; gráfico `0s-3.8s`; selo `0s-3.6s` (ou o valor de `fica`); fundo em laço, a volta inteira, `0s-4s`. Nas letras o primeiro quadro ainda não tem palavra: se ele for a abertura ou a capa do vídeo, comece em `0.3s`.
5. Olhe a prévia em sequência. **Quadro parado não mostra defeito de movimento:** rosto que descola, letra que atravessa outra no meio do caminho, confete na frente do título.

**Tempo do final**, estimado pelo `estimate` num notebook de placa integrada, vertical, 3 a 4 segundos, uma cena por vez: selo 1 min, mascote 3 min, letras e celular 6 min, gráfico 8 min, fundo 9 min. Renderize uma cena por vez: juntas elas disputam a placa e, nos testes, ficaram até três vezes mais lentas. Outro computador, outro número: use `estimate`. Para uma volta rápida, `--set pct=50 --set samples=32` cada uma fica entre 1 e 2 minutos, com menos nitidez.

## Pôr em cima de um vídeo pronto

O selo tem fundo transparente e o final dele sai em `final.mov`. Para pousar no vídeo da pessoa, nos segundos 2 e 9,5:

```
python scripts/film.py over "video.mp4" --clip "render/motion_badge/final.mov" --at '2,9.5' --out "video-com-selo.mp4"
```

- O som do vídeo continua igual e o original não é tocado. Se a peça também tiver som, ele fica de fora, e o comando avisa.
- O comando diz se a peça tem fundo transparente. Recorte vindo de outro programa: peça `.mov` ProRes 4444. Se aparecer "SEM fundo transparente", pare: ele cobriria a imagem inteira.
- **Use na peça o mesmo formato do vídeo** (`--set formato=16x9` num vídeo deitado). Formato diferente deixa o selo minúsculo e corta a peça de tela cheia; o comando avisa.
- **Em `--at`, a vírgula separa e o ponto é decimal:** `2.9` é um segundo só; `2,9` são duas entradas, em 2 e em 9.
- O selo já sai encolhendo no fim. Para durar uma frase inteira, `--set fica=5` com `--range 0s-5s`.
- Peça de tela cheia (`final.mp4` de letras, gráfico, celular) **cobre a imagem** enquanto dura, e a fala segue por baixo: é o jeito de cortar para um motion no meio de um vídeo falado.
- Qualquer cena vira transparente com `transparent(S)`. Tire então a parede e o chão, ou eles aparecem.
- Vídeo HDR (celular novo) é recusado, porque as cores mudariam: converta antes.
- O selo entra no meio do rosto? Mude `altura` (2.8 em cima, 0 no meio, -1.9 embaixo). As formas passam sobre os olhos? `--set forma=nenhuma`.

## Pôr texto ou pessoa por cima do fundo em laço

O fundo é o contrário do selo: ele fica **embaixo**.

- **Repetir e escrever por cima:** num `filme.json` (`film.md`), ponha a mesma pasta de quadros várias vezes em `shots`, uma a cada volta (`at` 0, 4, 8), sem `fade`, e as palavras em `text`. A emenda não aparece.
- **Pessoa ou produto recortado:** precisa ser um vídeo com fundo transparente. O fundo entra como vídeo e o recorte como peça: `film.py over "fundo.mp4" --clip "recorte.mov" --at 0 --out "pronto.mp4"`. O fundo precisa durar tanto quanto o recorte: repita antes, como acima. Fundo sem som, ou com a faixa muda que o `film.py render` grava, fica com o som do recorte. Esta skill não recorta pessoa: o recorte vem de outro programa ou skill.
- **Produto em 3D:** ponha `transparent(S)` na cena do produto e use o `final.mov` dela como recorte.

Vídeo com várias cenas, trilha e palavras: `film.md`.

## Regras que evitam motion com cara de amador

- **Número é da pessoa.** Os do gráfico de exemplo são inventados: nunca entregue com eles, nem complete dado que ela não deu. O mesmo vale para o celular: o cartão "Pedido novo" e as barras, que desenham um crescimento inventado (`--set 'barras='` tira). Os comandos avisam quando a prova está com conteúdo de exemplo.
- **Uma palavra por linha, duas no máximo.** O texto diminui sozinho para caber; frase comprida fica pequena. Mais de 12 letras por linha: quebre ou resuma.
- **Cor da marca primeiro.** O fundo é a cor principal, o texto é o contraste. `flat()` mantém a cor fiel; sem ela, o Blender muda o tom.
- **Não ponha todos os efeitos no mesmo vídeo.** Um motion forte por ideia.
- **Letra da marca:** passe o arquivo em `fonte=`. Sem ele, entra a mais grossa que o computador tiver, e ela muda de um sistema para outro. Não mande o arquivo da fonte junto com o vídeo: muitas não podem ser repassadas.
- **Texto dentro da área livre:** no vertical, os modelos já seguram o texto entre os botões da rede. Se aumentar a letra ou a largura, o `ready` mede e avisa.
- **Print de tela:** confira se aparece nome, telefone ou valor de cliente antes de usar em `tela=`.

## Escrever um motion novo

Parta do modelo mais próximo. `scripts/motion.py` traz:

| Função | Para quê |
|---|---|
| `spring(peca, 'location', segundo, de, para)` · `pop(peca, segundo)` | entra com mola, passa do ponto e volta; é o que dá vida |
| `letters('PALAVRA', tamanho, material, largura)` | uma peça por letra; anime o pivô de cada uma, com 0,06 s entre elas. Com `outline`, dê folga: `air=.10` |
| `label(...)` | texto inteiro, com largura máxima |
| `card`, `slab`, `ball`, `ring`, `heart`, `star` | peças; `slab` faz qualquer contorno |
| `picture(arquivo, largura, altura)` | imagem da pessoa numa placa, com a cor fiel |
| `flat`, `wall`, `sweep` | fundo em degradê, parede, chão e parede sem linha de horizonte |
| `toon`, `outline`, `on_twos` | desenho: duas cores, contorno e pose a cada dois quadros. Só no Eevee |
| `transparent(cena)` | fundo transparente |
| `opt`, `color`, `colors`, `number`, `br` | lê as opções do `--set`; `br` escreve número com vírgula |

**Mascote próprio:** troque o perfil `CORPO` em `motion_mascot.py` (pares de raio e altura) e mantenha salto, piscada e contorno. O rosto só acompanha a parede do exemplo; corpo de outra largura pede ajuste em `disc`. Não testado: personagem com braços e pernas, boca sincronizada com voz.

## Quando não é aqui

- Texto e gráfico chapados, sem volume, ou peça que precisa sair em segundos: a skill de motion 2D que a pessoa tiver (no BLACK UNLEASHED, `editor-animacao`).
- Anime de verdade, com personagem humano desenhado: este caminho faz objeto simpático em estilo de desenho, não gente. Diga isso antes de começar.
- Computador sem Blender: `install.md`.

---
*v0.1 · sábado 26/12/2027 · os seis modelos, provados com textos, números, cores e formatos diferentes; `film.py over` testado em vídeo vertical, girado, horizontal e sem som. Só no Windows.*
*v0.2 · sábado 26/12/2027 · revisão independente e três conversas como aluno: aspas simples, área livre, saída do selo, fundo por baixo, dado de exemplo com aviso.*
*v0.3 · sábado 26/12/2027 · segunda passada do revisor: som do recorte sobre fundo mudo, aviso de peça sem transparência, nomes do gráfico dentro da área livre, uma cena por vez.*
*v0.4 · domingo 27/12/2027 · teste no Mac: `ready` antes do final, texto do exemplo que sobra, folga entre letras com contorno; corrigida depois de revisão independente.*
