# G4 · grade com pulso

**O que faz:** grade fina que esmaece nas bordas; a cada 4 s um círculo de luz sai do centro, se expande e some, como um sonar.

**Quando usar:** hero com clima técnico (software, dados, tecnologia).

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `children` | `ReactNode` | | Conteúdo que fica por cima do fundo. |
| `className` | `string` | | Classes extras (use para definir a altura). |
| `intervalo` | `number` | `4` | Segundos entre pulsos. |
| `celula` | `number` | `40` | Tamanho da célula da grade, em px. |

## Cuidados
- O fundo é `pointer-events-none` e `aria-hidden`.
- Cores vêm de `--foreground` (grade) e `--primary` (pulso).
- Só CSS, sem WebGL. Testado em 360 e 1440 px.

## Decisões
- O pulso dura 75% do intervalo e fica parado no resto, para a cadência ser de 4 s.
- O círculo é cortado pelas bordas do bloco (overflow escondido): é proposital, passa a ideia de onda maior que a seção.
- Com "reduzir movimento" não há pulso: ficam a grade e um anel fraco e estático no centro.
