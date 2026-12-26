<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# vertigem · A sala estica, a pessoa fica

**Saída:** cena cheia 1080 × 1920 com o bruto e o recorte dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo. Com recorte. Via B: a sala limpa é pré-renderizada em Python (`_base/prerender.py`).

## Quando usar
Choque, "caiu a ficha". Câmera parada, plano aberto, sala com linhas ou objetos.

## O que faz
Na palavra `estica`, uma imagem da sala SEM a pessoa funde por trás do recorte e cresce a partir do ponto onde a pessoa está, contínua e acelerando (um pouco mais na vertical), com desfoque e vinheta leves na cor `bg`; a pessoa (recorte) fica fixa e do mesmo tamanho na frente. Na palavra `volta`, tudo some de uma vez e o bruto reaparece.

## Pré-render (obrigatório antes de montar)
```bash
$PY efeitos/_base/prerender.py vertigem --bruto <corte.mp4> --recorte $P/pecas/recorte/<id>/pessoa.webm \
    --de <início da cena no corte> --de-recorte 0 --dur <duracao> --saida $P/pecas/vertigem/<id>/fundo.png
```
Mediana, por pixel, de até 25 quadros da cena em que a pessoa (recorte + franja de ~15 px) NÃO cobre o pixel; o que nenhum quadro mostra é preenchido com `cv2.inpaint` (OpenCV, Apache 2.0) em baixa resolução, ampliado e colado só dentro do buraco. Grava `fundo.png` e `fundo.json` (`buraco_pct`, `caixa_buraco`); cole o JSON em `P.sala`. **Recusa o bruto** (código de saída 2) se a pessoa esconde mais de 12% da imagem em todos os quadros (`--limite`; `--forcar` só para ver a folha). Determinístico: duas rodadas dão o mesmo PNG (conferido por hash em `teste_v3lote5_prerender.py --determinismo`).

## O que precisa do bruto
Recorte da cena. Câmera parada (com câmera na mão a sala limpa borra e o estique é menor). Plano aberto, com a pessoa pequena no quadro. Sala com linhas ou objetos ao lado ou acima (parede lisa não mostra o efeito).

## Marca
Nenhuma cor: só a vinheta leve em `bg`.

## Riscos (ESPEC §38, viraram o bloco `precisa`)
- **Visual (o principal):** o preenchimento atrás da pessoa cresce junto com a sala e aparece como um contorno ou halo borrado em volta dela. Medido no ensaio: no bruto `aberto` (8% de buraco) o halo é visível a 2x contra montanha e grade; some contra céu liso. Se a folha mostrar mancha, não entra. Por isso o estique padrão é curto (1,3 = 30%) e há desfoque no fim (`ritmo.estique`, `ritmo.desfoque`).
- **Espaço:** nos brutos reais de ensaio (c03, close/médio) a pessoa esconde ~62% da sala: o pré-render recusa. Só entra em plano aberto. Parede lisa: não entra.
- **Câmera:** `anda` = FORA; `balanca` = OLHAR.
- **Fusão:** a sala limpa é imagem parada; a fusão de 0,14 s (`ritmo.entra`) esconde a diferença com o fundo vivo. Se o fundo tem movimento próprio (folhas, gente), a diferença aparece.

## Som sugerido (o Editor põe na montagem)
Sub-grave que sobe durante o estique (riser grave); estalo seco na volta.

## Conferir na folha
Começo · estique máximo · borda da pessoa (zoom 2x, `folha/zoom-vNNN.jpg`) · volta.

## Ritmo
Objeto `RITMO` (`entra` 0,14 s, `estique` 1,3, `vertical` 1,3, `desfoque` 7 px, `vinheta` 1); ajuste por cena com `ritmo`. O estique vai de `estica` até `volta` (pelo menos 0,8 s, senão aviso).

## Como montar
```bash
python3 $S/efeitos/_base/montar.py vertigem --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C05> [--de <início>]
```
Ensaio: `$PY _base/teste_v3lote5_prerender.py --so vertigem --folha --determinismo [--mostrar-fora]`.

## Como desligar
É uma cena: tire a linha `efeito:vertigem` do plano de cenas (ou mova `compositions/<id>/` para `_backup/` e refaça o `index.html`). `fundo.png` só serve a esta cena.
