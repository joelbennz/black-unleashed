<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# codigo-na-tela · A imagem vira código

**Saída:** cena cheia 1080 × 1920 com o bruto dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo. Via B: o pesado é pré-renderizado em Python (`_base/prerender.py`).

## Quando usar
Gancho e "é assim que funciona" em nicho de IA, tecnologia e automação.

## O que faz
Na palavra `entra`, a imagem se resolve em caracteres de código, numa onda de cima para baixo (com uma linha de luz na borda da onda). A pessoa fica como uma figura mais clara no meio (máscara do recorte). Nas palavras `l1` e `l2`, um terminal pequeno digita duas linhas (da fala ou da copy aprovada). Na palavra `sai`, a imagem volta ao normal pelo mesmo caminho (de baixo para cima).

## Pré-render (obrigatório antes de montar)
```bash
$PY efeitos/_base/prerender.py codigo-na-tela --bruto <corte.mp4> --recorte $P/pecas/recorte/<id>/pessoa.webm \
    --de <início da cena no corte> --de-recorte 0 --dur <duracao> --marca $P/marca.json --saida $P/pecas/codigo/<id>/codigo.mp4
```
Grade de 72 × 80 caracteres (JetBrains Mono, OFL); o brilho de cada célula vem do quadro, a pessoa entra com glifos mais densos em `ink` sobre célula levemente mais clara, o resto em `destaque` sobre `bg`. Sem `--recorte`, a imagem inteira vira código e a pessoa some (só para locução). **Determinístico**: sem acaso fora de semente fixa (34); duas rodadas dão quadros idênticos (conferido por hash em `teste_v3lote5_prerender.py --determinismo`). Cores da marca entram no pré-render: trocou a marca, refaz o pré-render.

## O que precisa do bruto
O recorte da cena (`pessoa.webm`, `recorte_cena.py`), salvo para locução. A caixa do rosto, para pôr o terminal fora da cabeça (acima; se não couber, embaixo). Cena com pelo menos 4 s entre `entra` e `sai`.

## Marca
Caracteres em `destaque` sobre `bg`; pessoa em `ink`; terminal em `panel` com `line2` e o raio da marca; fonte mono: JetBrains Mono (OFL, já em `licencas/`, pedida por `fontes_estilo`). Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC §34, viraram o bloco `precisa`)
- **Tempo:** cena curta demais para ler o terminal: não entra. O efeito avisa se o terminal fica menos de 0,8 s inteiro antes da volta, ou se a volta não termina antes do fim.
- **Movimento:** zoom dentro da cena ou câmera andando: o código troca de letra o tempo todo e a figura trepida; não entra (`checa-bruto`: anda = FORA).
- **Rosto:** terminal nunca sobre o rosto. `lugar` força `alto` ou `baixo`. Em plano médio o terminal cai embaixo, sobre o peito (a legenda tem de subir ou sair nessa janela).
- Linhas com mais de 34 caracteres: aviso (o terminal fica largo).
- Dependências: numpy, OpenCV (cv2), Pillow, todas já no `$PY` do motor (BSD / Apache 2.0 / HPND). Nenhum pacote novo.

## Som sugerido (o Editor põe na montagem)
Varredura digital curta na onda; teclado mecânico (tique) por linha; "ping" ao terminar a segunda linha; varredura inversa na volta.

## Conferir na folha
Meio da onda · tudo em código com a pessoa clara · terminal · volta.

## Ritmo
Objeto `RITMO` (`onda` 0,9 s, `tecla` 0,05 s/caractere, `pop`, `some`); ajuste por cena com `ritmo`.

## Como montar
```bash
python3 $S/efeitos/_base/montar.py codigo-na-tela --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C04> [--de <início>]
```
Ensaio: `$PY _base/teste_v3lote5_prerender.py --so codigo-na-tela --folha --determinismo`.

## Como desligar
É uma cena: tire a linha `efeito:codigo-na-tela` do plano de cenas (ou mova `compositions/<id>/` para `_backup/` e refaça o `index.html` com o montador). O `codigo.mp4` pode ser apagado à mão: só o pré-render o usa.
