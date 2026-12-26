# P5 · pilha de valor

**O que faz.** Lista de itens que entram um por um ao rolar a página. Um total riscado soma o valor de cada item, e no fim aparece o preço final, bem menor, com botão.

**Quando usar.** Oferta com bônus, para mostrar o quanto se recebe antes de revelar o preço.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `itens` | lista de `{ nome, valor }` | sim | o que está incluso; `valor` é número (para somar) |
| `precoFinal` | número | sim | preço final |
| `rotuloTotal` | string | sim | texto da linha do total somado |
| `rotuloPreco` | string | sim | texto acima do preço final |
| `cta` | `{ texto, href }` | não | botão final |
| `formatar` | função `(n) => string` | não | formata os números; padrão: reais em pt-BR sem centavos |
| `className` | string | não | ajustes de espaço |

## Cuidados
- Reduzir movimento: itens e preço final aparecem de uma vez, sem contagem.
- O preço final só aparece depois que todos os itens foram vistos (ou direto, se reduzir movimento estiver ligado).
- O total fica colado na base da tela (`sticky`) e é `aria-live`; o valor lido por leitor de tela é o certo, não a contagem.
- Foco: o botão final tem contorno visível.
- 360 px: coluna única de até 36rem; o total fica ao alcance do polegar.
- O total precisa ser mesmo a soma dos valores: ele é calculado, não digitado.

## Decisões
- O total é calculado dos itens, para nunca ficar errado.
- Cada item entra uma vez só (`once`); rolar para cima não apaga o que já foi mostrado.
