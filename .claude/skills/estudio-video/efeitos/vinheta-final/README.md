<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# vinheta-final · Vinheta de fim

## O que faz
O quadro escurece até a cor de fundo `bg` da marca (nunca preto puro). Na palavra, o logo da marca acende: aparece com um halo na cor de destaque, um brilho em volta, e uma faixa de luz passa por ele uma vez. A frase opcional entra embaixo. No fim, o logo e a frase somem e o vídeo termina no fundo da marca.

## Quando usar
Só no fim do vídeo (VSL, reel), depois do último CTA.

## Entrada e saída padrão
Cena cheia, 1080 × 1920, 30 fps, muda. **O primeiro quadro é transparente (o bruto aparece) e o último é o fundo `bg` cheio, de propósito:** é o fim do vídeo, não volta para o bruto. Por isso `saida.borda_final: "bg"` no `parametros.json`: o conferidor de bordas espera transparência só no primeiro quadro.
Cada momento entra até 2 quadros antes da palavra (`const T`). Os tempos ficam no objeto `RITMO`; a cena ajusta com `ritmo`.

## O logo
`midia.logo` = SVG ou PNG da marca, de uma cor só e fundo transparente. Ele vira máscara e é pintado na cor `ink` da marca, então o mesmo arquivo serve em qualquer fundo. Logo colorido: `logo_cor_original: true` (entra com as cores dele). Caixa do logo: 700 × 300 px, centrada em y 860; o logo cabe nela sem distorcer.

## Lugar na tela
Logo em x 190 a 890, y 710 a 1010; frase em y 1080, dentro de x 140 a 940. Nada abaixo de y 1410.

## Marca
Fundo `bg`, logo `ink`, halo, brilho e faixa de luz em `destaque`, frase em `ink2` (fonte `apoio`).

## Como montar
```bash
python3 <efeitos>/_base/montar.py vinheta-final --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C99> [--de <início da cena>]
```

## Som sugerido (o Editor põe na montagem)
a trilha desce no escurecer; um "shimmer" ou sino suave quando a faixa de luz passa; silêncio no fim.

## Conferir na folha
o meio do escurecer (bruto ainda aparece), o logo acendendo com a faixa no meio, o logo montado com a frase, o último quadro só com o fundo da marca.
