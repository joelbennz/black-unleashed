# N2 · número que sobe

**O que faz:** conta de zero até o valor quando o número entra na tela. Acontece uma vez só. Aceita prefixo e sufixo.

**Quando usar:** números de prova (alunos, % de resultado, faturamento) que sejam verdadeiros e tenham fonte.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `valor` | `number` | obrigatório | Valor final. |
| `prefixo`, `sufixo` | `string` | vazio | Ex.: `"+"`, `"%"`, `"R$ "`. |
| `casas` | `number` | `0` | Casas decimais. |
| `duracao` | `number` | `2` | Segundos. |
| `locale` | `string` | `pt-BR` | Separadores. |
| `legenda` | `string` | | Texto abaixo. |
| `className` | `string` | | |

## Cuidados
- Se o número estiver no topo, já visível ao carregar, a contagem começa na hora.
- Leitor de tela lê só o valor final (a contagem fica escondida).

## Decisões
- Disparo com 40% do número visível, uma vez.
- Com "reduzir movimento" mostra o valor final direto, sem contar.
- Largura dos dígitos fixa (`tabular-nums`) para o número não tremer.
