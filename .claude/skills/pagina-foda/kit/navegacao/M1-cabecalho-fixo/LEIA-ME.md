# M1 · cabeçalho fixo

**O que faz:** barra no topo com logo, links e botão. Começa transparente; ao rolar ganha fundo desfocado e uma linha embaixo. No celular os links viram um botão de menu (hambúrguer) que abre um painel.

**Quando usar:** páginas longas com mais de uma seção navegável.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `logo` | `ReactNode` | obrigatório | Texto ou imagem da marca. |
| `logoHref` | `string` | `"#"` | Destino do logo. |
| `links` | `{ rotulo; href }[]` | obrigatório | Links do menu. |
| `cta` | `{ texto; href }` | — | Botão principal (opcional). |
| `limite` | `number` | `8` | Rolagem em px para ganhar o fundo. |

## Cuidados
- O cabeçalho é `fixed` e tem 64 px de altura: dê `padding-top` (ou âncoras com `scroll-margin-top`) ao conteúdo.
- Esc fecha o painel e devolve o foco ao botão; tocar num link também fecha.

## Decisões
- Abaixo de 768 px o botão do cabeçalho some e o CTA aparece dentro do painel (e no cabeçalho a partir de 640 px).
- Painel usa o atributo `hidden` (não recebe foco quando fechado); o botão tem `aria-expanded` e `aria-controls`.
- Com "reduzir movimento" o fundo muda sem transição.
