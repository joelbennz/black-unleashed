---
tipo: ferramenta
area: skills-claude
licenca: MIT
fonte: https://github.com/coreyhaines31/marketingskills
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Marketing Skills

**Em uma frase:** um pacote grande de skills de marketing (copy, conversão de página, SEO, anúncio, e-mail, preço, lançamento) que se ajudam entre si.

## Para quem serve
Para quem faz marketing digital e quer um "time" de especialistas dentro do Claude. Tem skill para escrever copy, revisar copy, melhorar a conversão de uma página, planejar conteúdo, montar anúncio, sequência de e-mail, oferta, preço e pesquisa de cliente. Elas leem um arquivo comum sobre o seu produto, então você explica o negócio uma vez só. O material é em inglês e pensado para o mercado americano: adapte ao Brasil.

O cofre já tem a **copy-unleashed** para página de vendas e VSL. Estas skills somam, não substituem.

## Como instalar
Precisa do Node.js 22.20 ou mais novo (confira com `node --version`).

1. Abra o terminal na pasta do cofre.
2. Veja a lista de skills do pacote:
   ```bash
   npx skills add coreyhaines31/marketingskills --list
   ```
3. Instale só as que vai usar, para o Claude Code (exemplo com duas):
   ```bash
   npx skills add coreyhaines31/marketingskills --skill cro copywriting -a claude-code
   ```
   Para instalar todas:
   ```bash
   npx skills add coreyhaines31/marketingskills -a claude-code
   ```
   Os comandos são iguais no Mac e no Windows. O `-a claude-code` garante que vão para `.claude/skills/` do cofre.

Alternativa por plugin (vale para o seu usuário inteiro). Dentro do Claude Code:
```
/plugin marketplace add coreyhaines31/marketingskills
/plugin install marketing-skills
```

**Como saber que deu certo:** feche e abra o Claude Code na pasta do cofre e digite `/skills`. As skills instaladas aparecem na lista (por exemplo `copywriting` e `cro`).

## Primeiro uso
Comece pela skill `product-marketing`: ela faz perguntas sobre o seu produto e cria o arquivo de contexto que as outras leem. Depois peça algo concreto, como "use a cro e me diga o que melhorar nesta página".

## Pedido pronto para o Arquiteto
> Arquiteto, instale a ferramenta **Marketing Skills** (https://github.com/coreyhaines31/marketingskills) e me mostre um primeiro uso: instale só product-marketing, copywriting e cro, monte o contexto do meu produto e sugira três melhorias para a dobra principal da minha página. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença
MIT · permite usar, inclusive comercialmente, e modificar; pede só que o aviso de copyright e a licença fiquem junto de cópias do código. [LICENSE](https://github.com/coreyhaines31/marketingskills/blob/main/LICENSE)
