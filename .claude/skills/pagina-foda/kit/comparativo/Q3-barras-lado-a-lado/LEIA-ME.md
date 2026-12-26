# Q3 · barras lado a lado

**O que faz:** para cada critério, duas barras horizontais (a nossa e a do concorrente) que crescem uma vez, quando a seção entra na tela. Número ou texto curto ao lado de cada barra.

**Quando usar:** comparar números reais com a concorrência (renovação, prazo, retorno, tempo de resposta). Só com dados que você possa comprovar.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `criterios` | `{ nome; nos; outro; rotuloNos?; rotuloOutro? }[]` | obrigatório | Um item por critério. `rotulo*` troca o número por texto (ex.: "2 h"). |
| `nomeNos`, `nomeOutro` | `string` | obrigatório | Nomes na legenda. |
| `maximo` | `number` | maior valor da lista | Valor que enche a barra por inteiro. |
| `sufixo` | `string` | `""` | Ex.: `"%"`. |
| `titulo`, `subtitulo`, `className` | | | Opcionais. |

## Cuidados
- Todos os critérios usam a mesma escala (`maximo`). Misturar "%" com "dias" distorce as barras: use `rotulo*` e valores já normalizados (0 a 100) nesses casos.
- Cada barra tem nome acessível ("Nossa agência: 92%").

## Decisões
- Crescimento por transição de largura em CSS, disparado por `useInView` (uma vez, 15% visível); critérios entram com 120 ms de intervalo.
- Com "reduzir movimento" as barras já nascem cheias, sem transição.
- A barra do concorrente é cinza neutro (`muted-foreground`), a nossa usa a cor primária.
