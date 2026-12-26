# K5 · agendamento

**O que faz:** o cliente escolhe o dia numa faixa de 7 dias, depois a hora (botões), depois informa nome e telefone. No fim vê uma confirmação com o resumo (serviço, dia, hora, nome, telefone).

**Quando usar:** serviço local (clínica, salão, orçamento, visita técnica).

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `inicio` | `Date` | hoje | Primeiro dia da faixa. |
| `dias` | `number` | `7` | Quantos dias mostrar. |
| `horarios` | `string[]` | 09:00 a 17:00 (7 horários) | Horários de cada dia, formato `"HH:MM"`. |
| `ocupados` | `string[]` | `[]` | Horários indisponíveis, `"AAAA-MM-DD HH:MM"`. |
| `pularDomingos` | `boolean` | `true` | Desabilita domingos. |
| `servico` | `string` | - | Nome do serviço, mostrado no resumo. |
| `titulo` | `string` | - | Título do cartão. |
| `onConfirmar` | `(dados: { data; dataISO; hora; nome; telefone }) => void \| Promise<void>` | | Chamado ao confirmar; erro mantém a tela de dados. |
| `className` | `string` | | |

## Cuidados
- O componente **não consulta agenda real**: quem usa passa `ocupados` vindo do sistema de agenda.
- Telefone precisa de pelo menos 10 dígitos (com DDD).
- Datas e dias da semana saem em português do Brasil, pelo fuso do navegador.

## Decisões
- Sem fim de semana configurável além de domingo; para outras regras, gere `horarios`/`ocupados` fora.
- Trocar o dia limpa a hora escolhida (evita agendar horário de outro dia).
- Em 360 px a faixa de dias rola na horizontal dentro do próprio cartão (a página não rola).
- Com "reduzir movimento": troca de tela sem animação.
