# P2 · planos com seletor

**O que faz.** Cartões de planos lado a lado, com um seletor mensal/anual no topo. Ao trocar, os preços mudam com uma contagem curta. Um plano pode ficar em destaque, maior e com selo.

**Quando usar.** Assinatura com mais de um plano e desconto no ciclo anual.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `planos` | lista de `{ nome, mensal, anual, itens, destaque?, cta? }` | sim | os planos; `mensal` e `anual` são números (preço por mês em cada ciclo) |
| `cta` | `{ texto, href }` | sim | botão padrão dos planos que não trazem o seu |
| `rotuloMensal` | string | sim | texto da opção mensal |
| `rotuloAnual` | string | sim | texto da opção anual |
| `notaAnual` | string | não | nota pequena sob o seletor (ex.: economia) |
| `seloDestaque` | string | não | selo do plano em destaque |
| `moeda` | string | não | prefixo do preço; padrão "R$" |
| `periodo` | string | não | texto após o preço; padrão "/mês" |
| `className` | string | não | ajustes de espaço |

## Cuidados
- Reduzir movimento: o preço troca na hora, sem contagem.
- O seletor é um grupo de rádio (`role="radio"`) com foco visível.
- Leitor de tela lê o preço final inteiro (a contagem é `aria-hidden`), não os números passando.
- Preços sem centavos: o valor é arredondado e escrito no padrão brasileiro.
- 360 px: os cartões empilham em uma coluna; o destaque só cresce a partir de `md`.

## Decisões
- A tela inicia no ciclo mensal.
- Cada plano pode ter botão próprio; sem ele, usa o `cta` geral.
