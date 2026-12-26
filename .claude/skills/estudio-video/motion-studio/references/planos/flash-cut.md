# Flash cut, três disparos (beat-cut-moves · paparazzi-flash)

**Ideia.** O corte seco vira instrumento de percussão. Três flashes brancos; em cada um, corte seco para um enquadramento mais fechado **do mesmo quadro** (geral → cartão → detalhe). Lê como câmera de fotógrafo disparando: o momento foi "fotografado". É a batida mais forte do vídeo: **no máximo uma vez por vídeo**.

**Quando usar.** Coroar o número-chave, o resultado ou a frase da promessa. Os três enquadramentos têm de ser o mesmo quadro se aproximando; nunca três telas diferentes.

## Tempo (30 fps, 140 quadros = 4,67 s)
| Trecho | Quadros | Segundos | O que acontece |
|---|---|---|---|
| Vivo | 0–30 | 0–1,0 | Quadro geral com vida: push lento e 6 flashes pequenos de "outras câmeras" ao fundo (3 quadros cada, estrela de 4 pontas + brilho) |
| Flash 1 | 30 | 1,00 | Corte para o geral congelado (zoom 1,0) |
| Flash 2 | 52 | 1,73 | Corte para o cartão (zoom 1,6) · intervalo 22 → |
| Flash 3 | 70 | 2,33 | Corte para o detalhe (zoom 2,8) · intervalo 18 (aperta) |
| Segura | 70–140 | 2,33–4,67 | Detalhe parado, push quase nada (1 → 1,015) e um selo "SALVO" entra a partir de 2,8 s |

## Peças
- **Camada branca:** a cada flash, `opacity .95 → 0` em 4 quadros (0,133 s) `ease-out`. Mais de 6 quadros vira fusão e perde o clique. No quadro do flash, tremor de ±2 px em tela cheia (hash com semente, sem `Math.random`).
- **Assentamento:** a vista que entra faz `scale 1.03 → 1` e `y −16px → 0` em 6 quadros (0,2 s) `ease-out`. Sem isso parece troca de slide.
- **Mira de foco (a "preparação"):** 8 quadros antes de cada flash, um retângulo de foco encolhe de 1,3× até a área do próximo enquadramento; 3 quadros antes fica dourado (trava). O público sabe onde vai o próximo clique.
- **Corte seco de verdade:** cada vista é um estado; troque com `tl.set` no quadro exato. **Nenhum** quadro de fusão (2 quadros de crossfade já borram a batida).
- **Depois dos flashes**, cada foto é morta: dessature um pouco e suba o contraste (contraste vivo/morto).
- **Som:** sem som é só imagem pulando. Um clique de obturador por flash, no quadro do flash.
- **Segurar depois:** 70 quadros é o mínimo, não sugestão. Quanto mais forte o corte, mais longo o respiro.

## HyperFrames
Monte o quadro uma vez num `div.cena` de tamanho fixo e faça os enquadramentos com `transform: scale(z) translate(...)` centrado no alvo. Timeline: `tl.set('.cena', {scale:1.6, x:..., y:...}, 52/30)` etc.; a camada branca com `tl.fromTo('.flash', {opacity:.95}, {opacity:0, duration:4/30, ease:'power2.out'}, 52/30)`. O HUD da câmera (cantos, contador de fotos 1/3 → 3/3, luz de carga) fica fora da `.cena` para não dar zoom.

## No 9:16 (aprendido no teste)
- Zoom 2,8 numa tela de 1080 de largura deixa ~386 px visíveis e corta o texto ao lado do número. Use **2,2** ou monte o detalhe para caber; recentralize cada enquadramento.
- No geral cheio não há área menor para mirar: a mira do flash 1 vai no cartão.
- O HUD de câmera (contador de fotos, luz de carga) é texto de canto: no nosso padrão, corte. Fique com a mira e o selo. O selo diz a frase da marca (ex.: "NO SEU COMPUTADOR"), não "SALVO".
- **Dois wrappers:** um para a vista (`transform-origin: 0 0`, zoom e posição) e outro para o assentamento (`transform-origin: center`, 1,03 → 1). No mesmo elemento os tweens brigam pelo `transform`.
- O clarão branco em tela cheia incomoda no celular (júri). Baixe para `opacity .8` ou use creme da marca (`#F5EDE4`) no lugar do branco puro.
- O que vem depois tem de entrar já montado: o logo não pode aparecer com o nome pela metade ("AGE…").
