# G3 · linhas fluindo

**O que faz:** curvas finas que se movem devagar pelo fundo, em duas profundidades: a de trás é fraca, desfocada e lenta; a da frente é mais nítida e mais rápida.

**Quando usar:** seções que pedem movimento discreto, sem competir com o texto.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `children` | `ReactNode` | | Conteúdo que fica por cima do fundo. |
| `className` | `string` | | Classes extras (use para definir a altura). |
| `velocidade` | `number` | `40` | Segundos para a camada de trás dar um ciclo (a da frente leva 55% disso). |

## Cuidados
- O fundo é `pointer-events-none` e `aria-hidden`.
- Cores vêm de `--primary` (trás) e `--accent` (frente).
- Só SVG, sem WebGL. Testado em 360 e 1440 px.

## Decisões
- As curvas se repetem a cada 600 unidades do SVG, então o laço não tem emenda visível.
- O SVG estica ao tamanho do bloco (`preserveAspectRatio="none"`) com traço de espessura fixa (`non-scaling-stroke`).
- As bordas laterais esmaecem para o fundo, para o texto não brigar com as linhas.
- Com "reduzir movimento" as linhas ficam paradas.
