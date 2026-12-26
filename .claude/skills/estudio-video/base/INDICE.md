# Base de conhecimento do estudio-video (índice)

> Consulta sob demanda, como a base de copy do copy-unleashed: abra só o item que o passo pede. Nunca invente nome de peça, som, efeito ou arquivo: ache aqui.

## Peças e cenas (o que existe para pôr no vídeo)

| Preciso de... | Onde |
|---|---|
| Escolher a peça do falado pela frase de gatilho (`quando_usar`) | `cenas/catalogo-pecas.json` |
| Campos de cada tipo de cena do `plano.json` | `formatos/falado.md`, seção Plano |
| Peças extras (HUD, palavra gigante, chat IA, cartões 3D, carimbo, preço, objeto) e `efeito` premium | `cenas/pecas-hud.js` + `reference/pecas-extras.md` |
| Peças de vitrine | `cenas/pecas-vitrine.js` |
| Estilo padrão (cores, fontes, zona segura, legenda) | `cenas/estilo-padrao.json` + `reference/estilo.md` |
| Densidade de direção (números da régua) | `cenas/preset-densidade.json` + `reference/densidade.md` |
| Planos padrão do lote | `cenas/plano-padrao-reels-15.json`, `-reels-30.json`, `-criativo-longo.json` |
| Biblioteca de direção (primitivas `D.*`) | `scripts/direcao.py` · direção automática do lote: `scripts/direcao_auto.py` |
| Ícones de traço, 3D, objetos 3D, b-roll, trilhas e efeitos da skill | `acervo/catalogo.json` (créditos em `acervo/CREDITOS.md`) |
| Sons, trilhas, ícones 3D e objetos do banco | `<banco>/catalogo/sons.json`, `trilhas.json`, `3d.json`, `objetos.json` (`reference/maquina-bancos.md`) |
| Sons, transições, overlays, texturas, molduras e LUTs premium | `<premium>/catalogo/sons.json`, `efeitos.json`, `luts.json` |

## Animado (Motion Studio)

| Preciso de... | Onde |
|---|---|
| Regras e kit do Motion Studio | `motion-studio/SKILL.md` |
| Roteador de pedidos, catálogo de 60 cenas, nichos, rubrica, som, 120 ideias | `motion-studio/references/inteligencia/` |
| Desenhos prontos (`eyeG`, `lockG`, `gearD`, `starD`) e tokens de cor | `animado/sistema.js` |
| `telas.js` completo de referência (vídeo aprovado "HyperFrames · animado", 21/10) | `animado/exemplos/hyperframes/telas.js` |

## Cortes e Shorts

| Preciso de... | Onde |
|---|---|
| Rubrica de 5 dimensões para nota de corte | `shorts/rubrica.md` |

## Peças aprovadas (régua)

A régua é o criativo de referência que você escolhe no briefing (protocolo, parada 1: `protocolo.py $P --regua`). Guarde os seus aprovados em `03-Validados/Criativos/` e eles passam a ser a régua.

`05-Midia/` é o nome lógico: o caminho real sai de `python3 $S/scripts/caminhos.py 05-Midia/...` (`reference/ambiente.md`).
