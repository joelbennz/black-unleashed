# M3 · abas deslizantes

**O que faz:** abas em linha com uma pílula colorida que desliza até a aba sob o mouse ou o foco do teclado, e volta para a aba selecionada quando o mouse sai. Clicar (ou tocar) seleciona.

**Quando usar:** alternar entre poucas visões (visão geral, módulos, bônus) ou como menu de seção.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `abas` | `{ id; rotulo; conteudo? }[]` | obrigatório | `conteudo` (opcional) aparece num painel abaixo da barra. |
| `inicial` | `string` | primeira aba | `id` selecionado no início. |
| `onChange` | `(id) => void` | — | Chamado ao selecionar. |
| `rotulo` | `string` | `"Abas"` | Nome da lista para leitor de tela. |
| `className` | `string` | | Opcional. |

## Cuidados
- No celular não há hover: a pílula fica na aba selecionada e muda ao tocar. Se houver muitas abas, a barra rola na horizontal dentro dela mesma (a página não rola).
- Sem `conteudo` em nenhuma aba, use só como navegação e reaja no `onChange`.

## Decisões
- Setas, Home e End movem o foco (e a pílula); Enter ou Espaço seleciona (ativação manual).
- Só a aba selecionada fica na ordem de Tab (roving tabindex).
- A pílula é medida pelo tamanho real das abas e se reajusta ao redimensionar a janela.
- Com "reduzir movimento" a pílula pula direto, sem deslizar.
