# Tipo de produção e teto de custo (passo 0 do briefing)

> Camada de `reference/`. Ideias vistas no Montage Unleashed, reescritas por nós; nada do código dele (AGPL) entra aqui.

## 1. Escolher o tipo de produção primeiro

O briefing **começa** pelo tipo de produção, porque ele decide as etapas, os portões e o custo:

| Tipo | Módulo | Custo típico |
|---|---|---|
| Falado (criativo, VSL, aula) | `formatos/falado.md` / `lote.md` | R$ 0 |
| Animado de narração (telas no ritmo da fala) | `formatos/animado.md` | R$ 0 (voz gerada: centavos) |
| Filme animado (história, personagem, estilo) | `formatos/filme-animado.md` | R$ 0 local |
| Cortes de vídeo longo | `formatos/cortes.md` | R$ 0 |
| Cena gerada (cinema, b-roll, produto) | `formatos/gerado.md` | **pago** |
| Vinheta / logo sem narração | `motion-studio` | R$ 0 |

Pergunte só se o pedido não deixar claro. Diga ao usuário qual tipo escolheu e por quê, em uma linha.

## 2. Teto de custo antes de gerar

Se alguma etapa custa dinheiro (vídeo gerado, voz paga, upscale, Magnific, Higgsfield), monte o orçamento **antes** de gerar e mostre ao usuário:

```
ferramenta      · operação          · qtd · R$
gerar-video     · clipe 5 s 1080p   · 3   · 12,60
voz (Gemini)    · narração 30 s     · 1   ·  0,05
---------------------------------------------
total R$ 12,65 · teto R$ 20,00 · veredito: DENTRO   (dentro | perto: ≥ 80% | acima)
```

E quatro caminhos com preço, para o usuário escolher:
- **premium** (melhor modelo, mais tomadas);
- **padrão** (o recomendado);
- **econômico** (menos clipes, resolução menor);
- **grátis** (só local: animado, filme animado, acervo do Banco-Premium/Banco-Estudio).

## 3. Modo do teto

No `$P/custo.json`: `{"modo": "avisar", "teto": 20, "pede_ok_acima_de": 5}`.
- `observar`: só registra o gasto.
- `avisar`: avisa quando passa de 80% do teto.
- `travar`: não roda a etapa que estoura o teto.

Qualquer gasto continua sendo **portão do dono** (regra 3 da fábrica): o teto organiza a conversa, não substitui o ok. O `pede_ok_acima_de` só vale para um lote que o dono já aprovou com esse teto; fora disso, toda geração paga pede o ok, como manda `gerar-video/conectores/regra-de-custo.md`.
