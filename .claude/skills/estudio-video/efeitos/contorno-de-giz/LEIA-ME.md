<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# contorno-de-giz · Um contorno de giz que ferve

**Saída:** cena cheia 1080 × 1920 com o bruto dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo. Com recorte (só no pré-render).

## Quando usar
Explicação, aula, conteúdo leve: marca a palavra sem cobrir a pessoa.

## O que faz
Na palavra `contorna` um traço de giz se desenha uma vez em volta da pessoa e então ferve (o traço treme de leve e acompanha a pessoa, trocando a cada 3 quadros, como animação desenhada). Em cada palavra escolhida, um rabisco de giz se desenha num traço em espaço livre, fora da pessoa, e também ferve (3 versões, com tremor diferente). Na palavra `some` contorno e rabiscos somem.

## Rabiscos (biblioteca nossa, SVG, 14)
`seta` · `seta-curva` · `estrela` · `coracao` · `lampada` · `cifrao` · `circulo` · `raio` · `check` · `x` · `espiral` · `sublinhado` · `exclamacao` · `interrogacao`. Só vale o rabisco que a palavra dita pede (cifrão para dinheiro, lâmpada para ideia).

## O que precisa do bruto
O recorte da cena (`pessoa.webm`, MediaPipe) e a caixa do rosto. Câmera parada ou balançando pouco. Espaço livre ao lado ou acima da pessoa (sem espaço, só o contorno entra).

## Como se faz (pré-render + cena)
O pesado é pré-renderizado: `_base/giz_prerender.py` lê o recorte, acha o contorno a cada 3 quadros (OpenCV, `cv2.findContours`; BSD/Apache), tira os trechos que correm pela borda do quadro (a pessoa cortada pelo quadro não ganha giz na borda), reamostra, suaviza, aplica o tremor com semente fixa e grava `giz.json` (um traço SVG por passo e a faixa ocupada pela pessoa). O `efeito.html` só lê esse arquivo: o render final dá igual em duas rodadas (mesmo `giz.json` byte a byte, conferido).

Dependências: `opencv-python` (Apache 2.0) e `numpy` (BSD), as mesmas do motor; nada novo.

## Marca
Contorno em `ink`, rabiscos em `destaque` (alternam; `cor` e `rabiscos[].cor` mudam). Textura de giz nossa: filtro SVG (granulado + borda áspera), sem imagem de terceiro. Sem fonte, sem texto.

## Riscos (ESPEC §37, viraram o bloco `precisa`)
- **Espaço:** o espaço livre vem da máscara da pessoa em todos os quadros da cena (margem de 60 px). Rabisco sem lugar de pelo menos 150 px cai fora, com aviso no console (`sem espaço livre para o rabisco`). Em close, quase todos caem; o contorno fica. `checa-bruto`: sem espaço = FORA; close = OLHAR.
- **Recorte:** contorno que pula entre quadros não entra. O pré-render avisa `pula` quando a área da pessoa muda mais de 30% entre dois passos, e `recorte sem pessoa` quando falta pessoa em mais de 20% dos passos. Cabelo solto e mão passando em frente são o ponto a olhar no zoom 2x.
- **Movimento:** câmera andando faz o recorte tremer: não entra.
- Os rabiscos ficam prontos por menos de 0,6 s → aviso. Contorno fervendo por menos de 0,8 s → aviso.

## Som sugerido (o Editor põe na montagem)
Um "rabisco de giz" curto ao desenhar o contorno e a cada rabisco; um "tique" seco ao sumir.

## Conferir na folha
contorno (desenhando e pronto) · rabisco desenhando · rabisco pronto · borda da pessoa a 2x.

## Ritmo
Do Dev, no objeto `RITMO`: `desenha` (1,4 s), `rabisco` (0,55 s), `fervura` (troca de versão do rabisco, 0,13 s), `some`, `larg_contorno`, `larg_rabisco`. A cena ajusta com `ritmo`. O tremor do contorno (`--amp`, `--passo`, `--semente`) é do pré-render.

## Como montar

```bash
$PY scripts/recorte_cena.py $P --cena <C06>
$PY $S/efeitos/_base/giz_prerender.py $P/pecas/recorte/<C06>/pessoa.webm --saida $P/pecas/contorno/<C06>/giz.json --dur <duração da cena>
python3 $S/efeitos/_base/montar.py contorno-de-giz --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C06> [--de <início da cena>]
```
(`incluir_json.giz` no `parametros.json` aponta para o `giz.json`; o montador cola o conteúdo em `P.giz`.)

Ensaio: `$PY _base/teste_v3lote5_giz.py --so contorno-de-giz --folha`.

## Como desligar
É uma cena: tire a linha `efeito:contorno-de-giz` do plano de cenas (ou mova `compositions/<id>/` para `_backup/` e refaça o `index.html` com o montador).
