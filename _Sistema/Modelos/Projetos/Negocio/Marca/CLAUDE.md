# Marca

Quem o negócio é, para todos os projetos dele. **Quem grava:** o agente Marca (Ficha-DNA e Identidade) e o Copy de Oferta (Catálogo e Provas), sempre com o ok do dono. **Nenhum projeto escreve aqui;** projeto lê.

| Arquivo | O que tem | Quem faz |
|---|---|---|
| `Ficha-DNA.md` | A marca inteira: o porquê, o público em 2 camadas, o inimigo, a promessa (tese-mãe), o atributo valioso, o universo, os atributos por contraste, as linhas editoriais, os canais e os indicadores | Marca (skill `plataforma-de-marca`) |
| `Identidade.md` | Tom de voz, brand book (cores, tipografia, uso do logo), glossário e disclaimers | Marca |
| `Identidade-<Produto>.md` | Só para produto com identidade visual própria: o que muda em relação à `Identidade.md` (logo, cores, tipografia, ajustes de tom). Molde: `_Sistema/Modelos/Projetos/Identidade-Produto.md` | Marca |
| `Catalogo.md` | Os produtos, o preço de cada um e a escada de valor | Copy de Oferta |
| `Provas-e-Objecoes.md` | História, provas reais, depoimentos, FAQ e objeções que valem para todos os produtos | Copy de Oferta |
| `Logo/` | Os arquivos do logo (o pesado fica na pasta de mídia) | Marca / Imagem |
| `Logo/<Produto>/` | Os arquivos do logo de um produto com identidade própria: no cofre, o SVG e o PNG leve; o pesado fica na pasta de mídia, no mesmo caminho | Marca / Imagem |

## Regras
- **Uma Ficha-DNA por negócio.** Não existe DNA por produto: o pedaço de marca de cada produto é o bloco A da COP dele, que herda daqui e não pode contradizer.
- Mudança na DNA passa pelo ok do dono antes de valer. Nada vira padrão antes disso.
- **Só estes 4 arquivos e a pasta `Logo/`, mais uma `Identidade-<Produto>.md` e uma `Logo/<Produto>/` para cada produto com identidade visual própria.** A ficha do produto herda da `Identidade.md` e só traz o que muda (logo, cores, tipografia, ajustes de tom). Versão anterior vai para `../_Arquivo/Marca/`.
- A ficha do produto só nasce quando o produto tem identidade visual própria. Produto sem logo próprio usa a do negócio e não ganha ficha.
- O que vale só para um produto fica na COP do produto, não aqui. A única exceção é a identidade visual dele (a `Identidade-<Produto>.md` e a `Logo/<Produto>/`): o texto de marca do produto continua no bloco A da COP.
