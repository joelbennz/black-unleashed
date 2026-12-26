# B3 · bento

**O que faz:** grade de blocos de tamanhos diferentes. Receita: 1 grande, 2 médios e 4 pequenos. Cada bloco tem título, frase e um ícone ou mini ilustração.

**Quando usar:** mostrar vários benefícios com hierarquia, destacando um deles.

## Props
| Prop | Tipo | Descrição |
|---|---|---|
| `itens` | `BentoItem[]` | Blocos, na ordem de leitura. |
| `itens[].titulo` / `texto` | `string` | Texto do bloco. |
| `itens[].tamanho` | `"grande" \| "medio" \| "pequeno"` | Padrão `"pequeno"`. |
| `itens[].icone` | `ReactNode` | Ícone pequeno no canto superior. |
| `itens[].ilustracao` | `ReactNode` | Mini ilustração (svg, imagem, gradiente). Só aparece nos blocos grande e médio. |
| `titulo`, `subtitulo`, `className` | | Opcionais. |

## Cuidados
- Ordem para fechar a grade de 4 colunas: grande, médio, médio, depois os 4 pequenos.
- Com outra quantidade, a grade se acomoda sozinha, mas pode sobrar espaço vazio.
- Ilustração deve ter cor por variáveis do tema (`bg-primary/70` etc.).

## Decisões
- No tablet (2 colunas) grande e médio ocupam a linha toda; no celular tudo vira 1 coluna.
- Sem movimento: o kit não pede animação neste padrão.
