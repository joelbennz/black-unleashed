# P4 · tabela de planos

**O que faz.** Tabela que compara planos linha a linha (✓, ✗ ou texto). A coluna recomendada ganha borda e selo. No celular vira abas, uma por plano.

**Quando usar.** Quando os planos diferem em vários recursos e a pessoa precisa comparar.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `planos` | lista de `{ nome, preco?, recomendado?, cta? }` | sim | as colunas; `preco` é texto já formatado |
| `recursos` | lista de `{ nome, valores }` | sim | as linhas; `valores` tem um item por plano, na mesma ordem: `true` = ✓, `false` = ✗, texto = o texto |
| `seloRecomendado` | string | não | selo da coluna recomendada |
| `className` | string | não | ajustes de espaço |

## Cuidados
- Reduzir movimento: não há animação.
- A tabela usa cabeçalhos reais (`th` com `scope`). ✓ e ✗ têm texto escondido ("Incluído" / "Não incluído") para leitor de tela.
- As abas do celular seguem o padrão do teclado: setas, Home e End, e só a aba ativa recebe Tab.
- 360 px: tabela escondida, abas visíveis; começa na aba do plano recomendado.
- `valores` com menos itens que `planos` deixa células vazias; confira a ordem.

## Decisões
- O mesmo conteúdo vira duas vistas (tabela e abas), escolhidas pela largura (`md`).
- Sem `recomendado`, a primeira aba abre no começo.
