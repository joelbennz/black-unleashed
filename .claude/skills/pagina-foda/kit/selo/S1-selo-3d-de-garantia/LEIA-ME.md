# S1 · selo 3D de garantia

**O que faz:** selo redondo com texto em volta e um número no centro. Inclina em 3D seguindo o mouse e ganha um brilho que acompanha. No celular (ou sem mouse sobre ele) balança de leve sozinho.

**Quando usar:** perto do botão de compra ou do preço, para reforçar a garantia.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `textoAnel` | `string` | obrigatório | Texto que corre em volta (repetido para fechar o círculo). |
| `destaque` | `string` | obrigatório | Valor no centro ("7", "100%"). |
| `legenda` | `string` | | Linha abaixo ("dias"). |
| `tamanho` | `number` | `220` | Lado em px. |
| `className` | `string` | | |

## Cuidados
- Texto do anel curto (2 a 3 palavras) para ficar legível; ele é esticado para fechar o círculo.
- Leitor de tela recebe um rótulo único (`role="img"`).

## Decisões
- Texto em volta feito com `textPath` do SVG, sem biblioteca.
- Toque não inclina (ponteiro `touch` é ignorado); o balanço automático faz o papel.
- Com "reduzir movimento" o selo fica reto e parado.
- Cores: degradê `primary` para `accent`; brilho com `color-mix`.
