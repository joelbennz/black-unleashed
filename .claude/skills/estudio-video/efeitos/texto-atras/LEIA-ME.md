<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# texto-atras · Palavras gigantes atrás da pessoa

**Saída:** cena cheia 1080 × 1920 com o bruto e o recorte dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo.

## Quando usar
Gancho e virada com cara de produção cara: 1 a 4 palavras ou frases curtas que a pessoa diz.

## O que faz
Na palavra `p1` a parede se enche de linhas de caixa alta enorme, que andam devagar de lado em direções alternadas. A linha logo acima da cabeça (a que a pessoa não tampa) vai na cor de destaque; as outras em `ink` com transparência. Em `p2`, `p3`, `p4` o texto troca com **corte seco**; as linhas não param de andar na troca. Na palavra `sai` some tudo de uma vez (ou com fade curto, `ritmo.sai`). A pessoa (recorte) fica sempre na frente.

## O que precisa do bruto
Recorte da pessoa na janela da cena: `$PY scripts/recorte_cena.py $P --cena <id>` (MediaPipe, Apache 2.0) grava `$P/pecas/recorte/<id>/pessoa.webm` com alfa. **Nunca o `recorte_janela.py` (RVM)**: licença em conferência. Caixa do rosto da cena (`rosto.json`). Câmera parada; parede com espaço acima da cabeça.

## Marca
Linhas em `titulo` (fonte e peso da marca), `ink` com transparência (`transparencia`), uma linha em `destaque`; parede escurecida com `bg` (`escurece`). Trocar o `marca.json` troca tudo. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC, viraram o bloco `precisa`)
- **Recorte:** cabelo solto e fundo da cor da roupa deixam borda. Se a borda aparece no zoom da folha, não entra.
- **Movimento:** câmera andando = não entra (o texto solta da parede).
- **Espaço:** close sem parede acima da cabeça: a linha de destaque fica tampada e o efeito avisa no console.

`checa-bruto`: aberto e médio = ENTRA · close = OLHAR · colado = FORA · câmera na mão = OLHAR, andando = FORA.

## Som sugerido (o Editor põe na montagem)
impacto curto na 1ª palavra; um corte seco ("tique" grave) em cada troca; whoosh curto na saída.

## Conferir na folha
primeiro texto (`p1`) · troca (`p2`) · borda do cabelo em zoom. A borda do recorte se confere no zoom 2x (`_base/teste_v2lote2.py --folha` grava `folha/zoom-vNNN.jpg` ao lado da folha).

## Ritmo
`anda` (px por segundo de cada linha), `sai` (0 = corte seco). Os tempos são do Dev (não vêm do original) e ficam no objeto `RITMO` do `efeito.html`; a cena ajusta com `ritmo` depois de medir na folha. Texto sem tempo de leitura gera aviso no console.

## Como montar

```bash
$PY scripts/recorte_cena.py $P --cena <C07>
python3 $S/efeitos/_base/montar.py texto-atras --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C07> [--de <início da cena>]
```

Copie o `parametros.json`, troque os textos de ensaio pelos da fala ou da copy aprovada (o bloco `_como_preencher` explica cada campo), cole o `rosto` da cena e aponte `midia.recorte` para o `pessoa.webm`. Ensaio: `$PY _base/teste_v2lote2.py --folha`.

## Como desligar
É uma cena: tire a linha `efeito:texto-atras` do plano de cenas (ou apague a pasta `compositions/<id>/` do projeto e refaça o `index.html` com o montador). Nada fica ligado fora da cena.

## Volta 1 do Revisor (OPR-151, 08/11)
- **Linhas que se atropelavam ("ESM AGÊNCIA", "SÉTODO").** Na folha antiga, os quadros ficavam colados e o fim de uma linha emendava no começo do quadro vizinho. Mas o defeito era real: nenhuma linha mostrava a palavra inteira, porque a borda do quadro e a pessoa cortavam todas. Agora a **linha de destaque traz a frase inteira, uma vez, centrada**, cabendo em x 140 a 940 (o corpo diminui para caber, até `tamanho`). É ela que se lê. As outras linhas ficam abaixo dela como **textura** da parede (`transparencia_textura`, padrão 0,38), andando de lado; a pessoa tampa boa parte delas e elas não são para ler. A folha (`_base/folha.py`) ganhou um vão de 10 px entre os quadros.
- **Zona segura.** A linha de destaque começa em y 230 (`topo` nunca vale menos que 230) e nenhuma linha fica acima dela. A base da letra não passa de 60 px abaixo do topo da cabeça. Se a frase só cabe com menos de 96 px de corpo, o console avisa: é close sem parede e o efeito não entra (§14, Espaço).
- Campos novos: `tamanho_textura` (corpo da textura, padrão o menor entre `tamanho` e 230), `transparencia_textura`, `largura_letra` (largura média da letra em corpos, padrão 0,56, para fonte de título condensada; aumente para fonte larga).

## Modo `papel-de-parede` (ESPEC §32, OPR-153, acréscimo ao efeito)
Com `"modo": "papel-de-parede"` uma palavra (`padrao`, em `line`) se repete em faixas pela parede atrás da pessoa, como estampa; em `g1` e `g2` caem as duas palavras grandes (`grandes`: a 1ª em `ink`, a 2ª em `destaque`, fonte de título); em `sai` volta o bruto. Tempos: `imprime`, `g1`, `g2`, `sai`. Sem `modo`, o efeito segue como antes (frases andando).
