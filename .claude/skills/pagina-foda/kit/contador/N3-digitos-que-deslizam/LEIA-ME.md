# N3 · dígitos que deslizam

**O que faz:** mostra um número em que cada dígito rola como um hodômetro quando o valor muda. Sobe se o dígito aumenta, desce se diminui.

**Quando usar:** preço que muda com o plano ou o lote, porcentagem de desconto, contagem de vagas, qualquer valor que a pessoa vê mudar.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `valor` | `number` | obrigatório | Valor atual. Mudou, anima. |
| `casas` | `number` | `0` | Casas decimais (use 2 para preço com centavos). |
| `prefixo`, `sufixo` | `string` | | Ex.: `R$`, `%`. |
| `locale` | `string` | `pt-BR` | Formato do número (ponto de milhar, vírgula decimal). |
| `duracao` | `number` | `600` | Duração do deslize em ms. |
| `className` | `string` | | Defina aqui o tamanho e a cor do texto. |

## Cuidados
- O tamanho vem da fonte do pai (`text-5xl` etc.); tudo é medido em `em`.
- Os dígitos usam largura fixa (`tabular-nums` + `1ch`), então o número não "pula" de lado.
- Leitor de tela lê só o valor final, não a rolagem dos dígitos.

## Decisões
- Cada dígito é uma tira 0 a 9 que se desloca; ir de 9 para 0 rola de volta passando pelos números (simples e previsível), sem truque de "dar a volta".
- Quando o número ganha uma casa (999 para 1.000), os dígitos são casados pela direita, então as unidades continuam a mesma coluna.
- Com "reduzir movimento" o valor troca na hora, sem deslizar.
