# P3 · preço em janela

**O que faz.** Um botão que abre uma janela com o preço: nome, de/por, parcelas, itens, botão de compra e garantia.

**Quando usar.** Quando a página é curta ou o preço não deve aparecer logo de cara. Também para repetir o acesso ao preço em vários pontos.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `textoBotao` | string | sim | texto do botão que abre a janela |
| `plano` | `{ nome, de?, por, parcelas?, itens, cta, garantia? }` | sim | conteúdo da janela; `nome`, `por`, `itens` e `cta` são obrigatórios |
| `className` | string | não | ajustes de espaço no botão |

## Cuidados
- Usa o `<dialog>` nativo: o foco fica preso na janela, Esc fecha e o clique fora fecha.
- Ao abrir, a rolagem da página trava; ao fechar (por qualquer caminho), volta.
- Reduzir movimento: não há animação a desligar.
- O botão de fechar tem nome acessível "Fechar" e a janela é nomeada pelo título.
- 360 px: a janela tem 100% menos 2rem de largura e rola por dentro se for alta (máx. 90% da altura da tela).

## Decisões
- Só a janela do plano é tratada; mais de um plano pede outro padrão (P2 ou P4).
- Os preços entram como texto já formatado.
