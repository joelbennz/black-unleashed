---
tipo: ferramenta
area: skills-claude
licenca: MIT
fonte: https://github.com/vercel-labs/skills
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Find Skills (instalador de skills da Vercel)

**Em uma frase:** um programa de terminal que procura, instala, atualiza e remove skills de qualquer repositório do GitHub com um comando só.

## Para quem serve
Para quem vai juntar várias skills de marketing (copy, SEO, anúncio, Instagram) e não quer copiar pasta por pasta. Ele busca skills por assunto, mostra o que existe num repositório e coloca cada uma no lugar certo do Claude Code. Várias notas deste acervo usam o comando `npx skills add`, que é deste programa.

## Como instalar
Precisa do Node.js 22.20 ou mais novo. Confira com `node --version`. Se não tiver, baixe a versão LTS em nodejs.org (vale para Mac e Windows).

Não há instalação separada: o `npx` baixa o programa na hora em que você usa.

1. Abra o terminal **na pasta do cofre**. Sem o `-g`, a skill vai só para este cofre, em `.claude/skills/`.
2. Para procurar skills por assunto:
   ```bash
   npx skills find marketing
   ```
3. Para instalar uma skill de um repositório, dizendo que é para o Claude Code:
   ```bash
   npx skills add <dono>/<repositorio> --skill <nome-da-skill> -a claude-code
   ```
   Exemplo real:
   ```bash
   npx skills add coreyhaines31/marketingskills --skill copywriting -a claude-code
   ```
4. Outros comandos úteis:
   ```bash
   npx skills list
   npx skills check
   npx skills update
   npx skills remove <nome-da-skill>
   ```

Os comandos são iguais no Mac e no Windows.

Dica: passe sempre `-a claude-code`. Quando o comando roda de dentro de uma conversa com o Claude, ele pode gravar numa pasta que o Claude Code não lê.

Privacidade: o programa manda dados anônimos de uso para a Vercel. Para desligar, defina `DISABLE_TELEMETRY=1` antes do comando (no Mac: `DISABLE_TELEMETRY=1 npx skills list`; no Windows, conferir no README como definir a variável).

**Como saber que deu certo:** `npx skills list` mostra a skill instalada, e ela aparece em `/skills` quando você abre o Claude Code na pasta do cofre.

## Primeiro uso
Rode `npx skills find copy` e veja a lista que volta. Escolha uma skill, instale com `npx skills add ... -a claude-code` e peça ao Claude uma tarefa curta com ela, por exemplo revisar uma headline.

## Pedido pronto para o Arquiteto
> Arquiteto, instale a ferramenta **Find Skills** (https://github.com/vercel-labs/skills) e me mostre um primeiro uso: procure skills de copywriting, me mostre as três mais relevantes e explique em uma linha o que cada uma faz. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença
MIT · permite usar, inclusive comercialmente, e modificar; pede só que o aviso de copyright e a licença fiquem junto de cópias do código. Cada skill que você instala com ele tem a licença do próprio repositório dela. [LICENSE](https://github.com/vercel-labs/skills/blob/main/LICENSE)
