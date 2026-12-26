---
tipo: ferramenta
area: skills-claude
licenca: Apache-2.0
fonte: https://github.com/anthropics/skills
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Skills Oficiais da Anthropic

**Em uma frase:** a coleção de skills que a própria Anthropic publica, para você usar como estão ou como modelo para criar as suas.

> **Atenção à licença:** nem tudo nesse repositório é aberto. As skills `docx`, `pdf`, `pptx` e `xlsx` são "todos os direitos reservados": a Anthropic mostra o código só como referência, e o uso segue os termos de serviço dela. Não copie essas quatro para o cofre nem para um produto seu. Use só as que têm o arquivo LICENSE com Apache 2.0 dentro da pasta.

## Para quem serve
Para quem quer criar skills próprias de marketing (de copy, de página, de atendimento) e precisa de um ponto de partida confiável. A `skill-creator` ajuda a montar uma skill nova do zero. A `brand-guidelines` mostra como ensinar o Claude a seguir uma identidade de marca. A `frontend-design` dá mais capricho visual a páginas. A `mcp-builder` serve para quem quer ligar o Claude a uma ferramenta nova.

Skills com Apache 2.0 conferidas na pasta `skills/` (outubro de 2027): `skill-creator`, `frontend-design`, `brand-guidelines`, `mcp-builder`, `canvas-design`, `theme-factory`, `internal-comms`, `algorithmic-art`, `slack-gif-creator`, `web-artifacts-builder`, `webapp-testing`, `claude-api`. A `doc-coauthoring` está sem arquivo de licença na pasta: conferir no repositório antes de usar.

## Como instalar
O jeito mais seguro para o cofre é pôr só a pasta da skill que você quer em `.claude/skills/` do cofre.

**Caminho A, com o instalador de skills** (precisa do Node.js 22.20 ou mais novo; veja a nota [[Find-Skills]]). O README da Anthropic não cita este comando; ele vem do instalador da Vercel, que aceita qualquer repositório do GitHub.

1. Abra o terminal na pasta do cofre.
2. Rode (exemplo com a `skill-creator`):
   ```bash
   npx skills add anthropics/skills --skill skill-creator -a claude-code
   ```
   O comando é igual no Mac e no Windows.

**Caminho B, copiando a pasta na mão** (precisa do Git: no Mac costuma vir com as ferramentas do Xcode; no Windows, baixe em git-scm.com).

1. Abra o terminal na pasta do cofre.
2. Baixe o repositório numa pasta temporária:
   ```bash
   git clone https://github.com/anthropics/skills.git /tmp/anthropic-skills
   ```
   No Windows (PowerShell), troque o destino:
   ```powershell
   git clone https://github.com/anthropics/skills.git $env:TEMP\anthropic-skills
   ```
3. Copie a skill escolhida (exemplo com a `skill-creator`):
   ```bash
   mkdir -p .claude/skills
   cp -r /tmp/anthropic-skills/skills/skill-creator .claude/skills/
   ```
   No Windows (PowerShell):
   ```powershell
   Copy-Item -Recurse $env:TEMP\anthropic-skills\skills\skill-creator .claude\skills\
   ```
4. Repita o passo 3 para cada skill com Apache 2.0 que quiser.

Existe também o caminho oficial por plugin, que instala para o seu usuário inteiro (não só no cofre). Dentro do Claude Code:
```
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills
```
Use o `example-skills`. Evite o `document-skills`: é ele que traz as quatro skills fechadas.

**Como saber que deu certo:** feche e abra o Claude Code na pasta do cofre e digite `/skills`. A skill copiada deve aparecer na lista.

## Primeiro uso
Com a `skill-creator` instalada, peça: "use a skill-creator para criar uma skill que revisa headlines de anúncio no meu tom de voz". Ela faz perguntas, monta a pasta da skill nova e mostra como testar.

## Pedido pronto para o Arquiteto
> Arquiteto, instale a ferramenta **Skills Oficiais da Anthropic** (https://github.com/anthropics/skills) e me mostre um primeiro uso: copie só a skill-creator para o cofre e use ela para criar uma skill que revisa headlines de anúncio no meu tom de voz. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença
Apache-2.0 por skill, só nas pastas que têm o arquivo LICENSE com esse texto. Permite uso comercial e modificar; pede para manter o aviso de copyright e a licença junto, e avisar o que você mudou. As skills `docx`, `pdf`, `pptx` e `xlsx` não são abertas (todos os direitos reservados). Exemplo de licença Apache: [skills/skill-creator/LICENSE.txt](https://github.com/anthropics/skills/blob/main/skills/skill-creator/LICENSE.txt).
