# Moldes de projeto

Os moldes do cofre. **Ninguém trabalha aqui.** O `/novo-projeto` copia o molde certo, pergunta o que falta e preenche.

| Molde | Vira | Quando |
|---|---|---|
| `Negocio/` | `02-Projetos/<Negocio>/` | um negócio novo (o seu ou de um cliente) |
| `Oferta/` | `02-Projetos/<Negocio>/P.OF-<projeto>/` | vender algo (produto, serviço, lançamento) |
| `Conteudo/` | `02-Projetos/<Negocio>/P.CT-<voz>/` | uma voz que publica (um perfil, uma marca), em qualquer rede |
| `Produto/` | `02-Projetos/<Negocio>/P.PD-<produto>/` | construir algo aqui dentro (curso, app, e-book, serviço novo) |
| `Funil/` | `P.OF-<projeto>/3-Estrategia/Funis/<funil>/` | cada funil novo de um projeto de oferta |
| `Agente-Conversa/` | `.../Funis/<funil>/Conversa/Agente-<nome>/` | um agente que conversa (WhatsApp, Direct, Talk Unleashed) |
| `Peca.md` | um arquivo em `4-Entregas/<tipo>/` | toda peça |
| `Lote.md` | um arquivo em `4-Entregas/<tipo>/` | várias peças geradas juntas |
| `Identidade-Produto.md` | `<Negocio>/Marca/Identidade-<Produto>.md` | produto com identidade visual própria (logo, cores ou tipografia diferentes do negócio) |
| `Estudo/` | uma pasta em `2-Inteligencia/<categoria>/` ou `04-Mercado/<categoria>/` | todo estudo |

## As leis que valem em todo projeto
1. **Arquivo vivo tem nome fixo** (`Metas.md`, `COP-<produto>.md`). **Arquivo de registro tem data na frente** (`2027-11-15-reel-ambicao.md`). Nunca `v2`, `v3`, `final`, `novo`: a versão anterior vai para `_Arquivo/`.
2. **Nada solto.** Cada pasta tem um `CLAUDE.md` que diz o que entra. Arquivo fora da lista: o Revisor devolve.
3. **Nada se apaga.** O que sai de cena vai para `_Arquivo/`, no mesmo caminho, com `arquivado:` e `motivo:` no cabeçalho.
4. **Uma fonte por informação.** Se a informação já mora em outro arquivo, aponte com link; não copie.
5. **Mídia pesada mora na pasta de mídia ao lado do cofre**, no mesmo caminho do arquivo da peça (ver `05-Midia/CLAUDE.md`).
6. **Nome das pastas:** negócio só com o nome; projeto com a etiqueta na frente: `P.OF-` (vender), `P.CT-` (publicar), `P.PD-` (construir). Sem espaço, sem colchete, sem `< >`.
7. **Pedido, briefing e relatório de execução de agente não viram arquivo no projeto.** Ficam no chat (ou no card, para quem usa o Orquestrador). O que importa vira linha em `Decisoes.md` ou item do `Sprint-Atual.md`.

> Estas leis e as regras de cada pasta estão também em `_Sistema/Regras-das-Pastas.md`, que as atualizações do produto mantêm em dia. Se um `CLAUDE.md` de pasta e aquele arquivo discordarem, vale o de `_Sistema/`.
