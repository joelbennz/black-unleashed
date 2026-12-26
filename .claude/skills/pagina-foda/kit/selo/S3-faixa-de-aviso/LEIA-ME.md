# S3 · faixa de aviso

**O que faz:** faixa fina no topo com um brilho que passa de tempos em tempos, um link e um botão de fechar.

**Quando usar:** avisar de prazo, bônus ou vagas. Uma por página.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `texto` | `string` | obrigatório | A mensagem. |
| `linkTexto`, `href` | `string` | | Link ao lado da mensagem (os dois juntos). |
| `onFechar` | `() => void` | | Chamado ao fechar (ex.: gravar no navegador para não reaparecer). |
| `className` | `string` | | |

## Cuidados
- Mensagem curta: no celular quebra em duas linhas.
- A faixa não é fixa; para prender ao topo, passe `className="sticky top-0 z-50"`.
- Não lembra que foi fechada ao recarregar; use `onFechar`.

## Decisões
- Brilho de ~1,8 s a cada ~4,3 s. Com "reduzir movimento" não há brilho.
- Fechar remove a faixa do DOM.
