# Q1 · nós × outros

**O que faz:** tabela de duas colunas comparando "nós" e "outros", com ✓ e ✗. A coluna "nós" tem fundo e cabeçalho de destaque.

**Quando usar:** quando a pessoa está comparando você com a concorrência ou com "fazer sozinho". Use critérios verdadeiros e verificáveis.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `linhas` | `{ criterio: string; nos: boolean \| string; outros: boolean \| string }[]` | obrigatório | `true` = ✓, `false` = ✗, texto = mostra o texto. |
| `nomeNos` | `string` | obrigatório | Título da coluna destacada. |
| `nomeOutros` | `string` | obrigatório | Título da outra coluna. |
| `nomeCriterio` | `string` | vazio | Título da primeira coluna. |
| `legenda` | `string` | | Descrição da tabela para leitor de tela. |

## Cuidados
- Evite nomear concorrente específico sem prova; "agências comuns" ou "fazer sozinho" é mais seguro.
- Critério curto (uma linha ou duas em 360 px). Textos longos viram coluna estreita.
- Não precisa de "use client": não tem estado.

## Decisões
- É uma tabela de verdade (`table`, `th scope`), não uma grade de divs, para leitor de tela entender linha e coluna. ✓/✗ levam texto escondido "Sim"/"Não".
- Colunas de largura fixa (44/28/28) para caber em 360 px sem rolagem horizontal.
- Sem movimento nenhum, então "reduzir movimento" não muda nada.
- O ✓ da coluna "nós" é cheio com a cor de destaque; o ✓ dos outros é neutro, para o olho ir à nossa coluna.
