<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# tela-atras · O assunto vira o fundo

**Saída:** cena cheia 1080 × 1920 com o bruto e o recorte dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo.

## Quando usar
Prova e comentário sobre algo real: "olha essa notícia", "essa é a página".

## O que faz
Na palavra `entra` o quadro inteiro atrás da pessoa vira o que ela mostra (print, página, notícia ou vídeo: real, fornecido). O fundo troca com a pessoa ainda inteira na frente (sem fantasma do bruto) e só então ela desce e encolhe para a parte de baixo, com assentamento suave e sombra por baixo. Em `destaca` (opcional) um fio na cor de destaque contorna o trecho que importa. Página mais alta que o quadro rola devagar **depois** de o destaque ser lido (`ritmo.segura`). Na palavra `sai` a pessoa volta ao tamanho e depois o fundo normal volta.

## O que precisa do bruto
Recorte da pessoa na janela da cena: `$PY scripts/recorte_cena.py $P --cena <id>` (MediaPipe, Apache 2.0) grava `$P/pecas/recorte/<id>/pessoa.webm` com alfa. **Nunca o `recorte_janela.py` (RVM)**: licença em conferência. Caixa do rosto da cena (`rosto.json`). Do peito para cima basta. A imagem ou o vídeo do fundo vem do cliente (`midia.tela` ou `midia.tela_video`).

## Marca
Fio do destaque em `destaque` com brilho; tampas em `panel`; sombra em `bg`. Trocar o `marca.json` troca tudo. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC, viraram o bloco `precisa`)
- **Espaço:** a pessoa ocupa o lugar da legenda. A legenda da cena sobe para acima da cabeça encolhida: o y está em `data-legenda-ate` da cena (o Editor usa).
- **Texto:** print de terceiro com dado pessoal (nome, foto, telefone): pergunte ao dono uma vez se ele tem autorização para mostrar e anote a resposta no projeto; sem autorização, tampe com `tampas`; sem resposta, entregue com "uso do print de <quem>: autorização a confirmar por você".
- **Fundo:** só material real e fornecido; nada inventado.

`checa-bruto`: médio, close e aberto = ENTRA · colado = OLHAR · câmera andando = OLHAR.

## Som sugerido (o Editor põe na montagem)
whoosh na troca do fundo; "swish" suave na pessoa descendo; marcador (traço) no destaque; whoosh de volta.

## Conferir na folha
entrada · meio com o destaque · saída. Na folha de ensaio a página rola só depois do destaque. A borda do recorte se confere no zoom 2x (`_base/teste_v2lote2.py --folha` grava `folha/zoom-vNNN.jpg` ao lado da folha).

## Ritmo
`fundo`, `desce`, `fio`, `segura`, `volta`, `some`. Os tempos são do Dev (não vêm do original) e ficam no objeto `RITMO` do `efeito.html`; a cena ajusta com `ritmo` depois de medir na folha. Texto sem tempo de leitura gera aviso no console.

## Como montar

```bash
$PY scripts/recorte_cena.py $P --cena <C07>
python3 $S/efeitos/_base/montar.py tela-atras --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C07> [--de <início da cena>]
```

Copie o `parametros.json`, troque os textos de ensaio pelos da fala ou da copy aprovada (o bloco `_como_preencher` explica cada campo), cole o `rosto` da cena e aponte `midia.recorte` para o `pessoa.webm`. Ensaio: `$PY _base/teste_v2lote2.py --folha`.

## Como desligar
É uma cena: tire a linha `efeito:tela-atras` do plano de cenas (ou apague a pasta `compositions/<id>/` do projeto e refaça o `index.html` com o montador). Nada fica ligado fora da cena.

## Volta 1 do Revisor (OPR-151, 08/11)
- **Ombro cortado reto com a pessoa encolhida.** O recorte vai até a borda do quadro original. Encolhida para baixo, essa borda virava uma linha reta no meio da tela, no ombro e no braço. Agora uma máscara apaga os lados da pessoa em degradê, **na medida em que ela encolhe** (0 % inteira, `borda` %, padrão 24, encolhida). Assim o primeiro e o último quadro continuam iguais ao bruto. O pé do quadro não precisa: ele continua colado no pé da tela. Zoom 2x do ombro em `_teste/v2lote2-prumo/folha/zoom-v003.jpg` ("tela_medio ombro").
- Campo novo: `borda` (0 a 40, % da largura que se apaga de cada lado). Pessoa muito larga, de braços abertos, pede mais.
