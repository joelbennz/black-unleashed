# N1 · contagem regressiva

**O que faz:** mostra dias, horas, minutos e segundos até uma data. Ao zerar, troca os números por um texto final (nunca mostra negativo).

**Quando usar:** só com prazo **real** (fim de turma, lote ou bônus). Não use data inventada que reinicia a cada visita.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `ate` | `string \| Date` | obrigatório | Data real do fim (ISO com fuso, ex.: `2027-12-01T23:59:00-03:00`). |
| `textoFinal` | `string` | obrigatório | Texto quando a data passou. |
| `rotulos` | `{dias,horas,minutos,segundos}` | Dias/Horas/Min/Seg | Textos das caixas. |
| `onFim` | `() => void` | | Chamado uma vez ao zerar. |
| `className` | `string` | | |

## Cuidados
- Passe o fuso na data; sem fuso, cada visitante vê um fim diferente.
- Data inválida mostra o texto final.
- Se a data vier a mudar com o tempo (ex.: `Date.now()` direto no render), memorize antes de passar.

## Decisões
- Antes de montar mostra `--` (evita erro de hidratação no Next).
- Os números atualizam a cada segundo mesmo com "reduzir movimento": é informação, não animação. Não há animação nas trocas.
- Leitor de tela lê uma frase só ("Faltam 3 dias, ...") e os blocos visuais ficam escondidos.
