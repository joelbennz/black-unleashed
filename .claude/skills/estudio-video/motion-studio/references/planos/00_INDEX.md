# Planos (cartões de plano) · portados do Shot Unleashed para HyperFrames

Origem: https://github.com/Vincentwei1021/video-shotcraft (Apache-2.0, commit `43bd349`). Os cartões originais são Remotion (React, quadro a quadro). Aqui estão reescritos em pt-br para HyperFrames (HTML + GSAP numa timeline pausada; o render busca o tempo). Os números vêm dos cartões e das demos originais; a receita é nossa.

Regra de conversão: o original conta em quadros a 30 fps. Aqui: `segundos = quadros / 30`. Tudo que o Remotion calcula por quadro (`interpolate`) vira um objeto proxy tweenado pelo GSAP com `onUpdate` que escreve o estilo, ou uma função `render(t)` chamada no `onUpdate` da timeline mestre. Nada de `requestAnimationFrame`, nada de `Math.random()` (use hash com semente): o render precisa ser determinístico.

| Plano | Para quê | Energia | Duração típica |
|---|---|---|---|
| `pagina-2-5d.md` | Mostrar a página/produto inteiro como uma parede em perspectiva que desliza por um câmera fixa | média-alta | 3–4 s |
| `flash-cut.md` | Três flashes brancos com corte seco em zoom progressivo do mesmo quadro: coroar o número ou a frase principal | alta (1× por vídeo) | ~4,7 s |
| `rolagem-de-digito.md` | Número que rola como hodômetro e para no valor | média | 0,7–1 s por número |

Licença: Apache-2.0 (ver `LICENSE-Apache-2.0-Shot Unleashed`). Áudio do repo não incluído (6 arquivos sem origem no `ATTRIBUTION.md`). Remotion não é usado.
