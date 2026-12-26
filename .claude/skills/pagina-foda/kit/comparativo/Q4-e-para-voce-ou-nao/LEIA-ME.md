# Q4 · é para você / não é

**O que faz:** duas listas lado a lado. A da esquerda ("é para você se") com ✓ e borda de destaque; a da direita ("não é para você se") com ✗, mais apagada. No celular, uma em cima da outra.

**Quando usar:** filtrar o público antes da oferta, reduzindo pedido de reembolso e aumentando a confiança.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `tituloSim`, `tituloNao` | `string` | obrigatório | Títulos das colunas. |
| `sim`, `nao` | `string[]` | obrigatório | Os itens. |
| `titulo`, `subtitulo`, `className` | | | Opcionais. |

## Cuidados
- Frases curtas, de uma a duas linhas. 3 a 5 itens por lado.
- Os ícones têm nome para leitor de tela ("Sim", "Não").

## Decisões
- Sem movimento nenhum: o padrão é estático, então "reduzir movimento" não muda nada.
- Coluna "sim" ganha a cor primária e a "não" fica neutra, para o olho ir primeiro no que vale para o cliente.
