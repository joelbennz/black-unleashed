# M2 · pílula flutuante

**O que faz:** menu em forma de pílula, centralizado e flutuando sobre o conteúdo. Ao rolar, a pílula encolhe (mais estreita e com menos espaço interno). No celular, o botão abre os links em coluna dentro da própria pílula, que vira um cartão arredondado.

**Quando usar:** páginas de visual mais leve e moderno, com poucos links (até 5).

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `logo` | `ReactNode` | obrigatório | Texto ou imagem da marca. |
| `logoHref` | `string` | `"#"` | Destino do logo. |
| `links` | `{ rotulo; href }[]` | obrigatório | Links. |
| `cta` | `{ texto; href }` | — | Botão (opcional). |
| `limite` | `number` | `40` | Rolagem em px para encolher. |

## Cuidados
- É `fixed` a 12 px do topo: reserve espaço no começo da página.
- Esc fecha o menu no celular e devolve o foco ao botão.

## Decisões
- "Encolhe" foi lido como: largura máxima de 64 rem para 42 rem e espaçamento interno menor; texto e botões mantêm o tamanho (continuam tocáveis).
- Fundo da pílula sempre com desfoque, para ler sobre qualquer conteúdo.
- Com "reduzir movimento" a pílula muda de tamanho sem animar.
