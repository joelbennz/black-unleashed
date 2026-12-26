# S2 · etiquetas

**O que faz:** pílulas pequenas com degradê e ícone opcional ("Mais vendido", "Novo").

**Quando usar:** em cartões de plano, depoimento ou produto, para chamar o olho para um atributo.

## Props
`Etiqueta` (uma) e `Etiquetas` (grupo).
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `texto` | `string` | obrigatório | Texto da etiqueta. |
| `icone` | `ReactNode` | | Ícone (ex.: do lucide-react). Decorativo. |
| `tom` | `"primary" \| "accent" \| "muted"` | `primary` | Cor do degradê. |
| `itens` (só `Etiquetas`) | lista dos campos acima | obrigatório | |

## Cuidados
- Poucas por tela; se tudo é destaque, nada é.
- O ícone é escondido do leitor de tela; o texto basta.

## Decisões
- Sem movimento nenhum, então não há ajuste para "reduzir movimento".
- Três tons só, todos por variáveis do tema.
