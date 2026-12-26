---
tipo: ferramenta
area: skills-claude
licenca: Apache-2.0
fonte: https://github.com/microsoft/playwright-mcp
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Playwright MCP

**Em uma frase:** um conector da Microsoft que deixa o Claude abrir um navegador e navegar sozinho: entrar em sites, clicar, preencher campos e ler o que está na tela.

## Para quem serve
Para tarefas de marketing que hoje você faz clicando: conferir se uma página de vendas abre e se o botão funciona, testar um formulário de captura, olhar a página de um concorrente e anotar a oferta, ou tirar print de várias páginas. O Claude lê a estrutura da página, então não depende de imagem para entender onde clicar.

> **Já vem no seu cofre:** a skill **estudio-video** já usa o **motor** Playwright por dentro, para gerar as telas do vídeo. Este MCP é outra coisa: é a versão que deixa o Claude navegar sozinho. Só instale se quiser esse uso.

## Como instalar
Precisa do Node.js 18 ou mais novo (confira com `node --version`; baixe em nodejs.org) e do Claude Code.

1. Abra o terminal **na pasta do cofre** (assim o conector fica ligado a este projeto).
2. Mac:
   ```bash
   claude mcp add playwright npx @playwright/mcp@latest
   ```
3. Windows: o comando do README é o mesmo acima. A documentação do Claude Code orienta que, no Windows sem WSL, conectores que usam `npx` precisam do `cmd /c`. Se o de cima não funcionar, use:
   ```powershell
   claude mcp add playwright -- cmd /c npx @playwright/mcp@latest
   ```
4. Feche e abra o Claude Code.

Se o navegador não abrir no primeiro uso, o próprio conector tem uma opção para instalar o navegador; conferir no README (seção "Browser installation").

**Como saber que deu certo:** no Claude Code, digite `/mcp`. O `playwright` deve aparecer como conectado.

## Primeiro uso
Peça: "abra a minha página de vendas neste endereço, clique no botão de compra e me diga para onde ele leva". Você vai ver uma janela do navegador abrir e o Claude contar o que achou.

## Pedido pronto para o Arquiteto
> Arquiteto, instale a ferramenta **Playwright MCP** (https://github.com/microsoft/playwright-mcp) e me mostre um primeiro uso: abra a minha página de vendas, clique em todos os botões de compra e me diga se algum está quebrado ou levando para o lugar errado. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença
Apache-2.0 · permite uso comercial e modificar; pede para manter o aviso de copyright e a licença junto, e avisar o que você mudou. [LICENSE](https://github.com/microsoft/playwright-mcp/blob/main/LICENSE)
