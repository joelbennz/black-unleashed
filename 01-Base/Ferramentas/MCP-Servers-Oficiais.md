---
tipo: ferramenta
area: skills-claude
licenca: Apache-2.0
fonte: https://github.com/modelcontextprotocol/servers
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# MCP Servers Oficiais

**Em uma frase:** os conectores de exemplo mantidos pelo grupo que cuida do padrão MCP, que dão ao Claude habilidades simples como ler páginas da web, mexer em arquivos de uma pasta e saber a hora certa.

## Para quem serve
Para quem quer dar ao Claude uma ou outra habilidade básica sem depender de serviço pago. Os mais úteis para marketing:

1. **Fetch:** lê uma página da web e devolve o texto limpo. Bom para resumir a página de um concorrente ou um artigo.
2. **Time:** hora e fuso horário certos. Ajuda a montar calendário de postagem e campanha com datas certas.
3. **Filesystem:** lê e grava arquivos só nas pastas que você liberar.
4. **Memory:** guarda fatos (cliente, produto, preferências) numa memória que dura entre conversas.

Os próprios mantenedores avisam: são **exemplos de referência**, para aprender e testar, não produtos prontos para uso pesado. Para achar conectores de outras empresas, eles indicam o registro oficial em registry.modelcontextprotocol.io.

## Como instalar
Cada conector é instalado à parte. Os comandos abaixo usam o `claude mcp add` do Claude Code com o comando de cada conector que está no README. O README não traz a linha pronta do Claude Code para estes conectores; se algo falhar, conferir no README da pasta de cada um (`src/fetch`, `src/time`, `src/filesystem`, `src/memory`).

Requisitos:
1. Fetch e Time são feitos em Python e rodam com o `uvx`. Instale o uv seguindo docs.astral.sh/uv (tem instrução para Mac e Windows).
2. Filesystem e Memory rodam com o `npx`. Precisa do Node.js (baixe em nodejs.org).

Abra o terminal **na pasta do cofre** e rode o do conector que quiser.

Fetch:
```bash
claude mcp add fetch -- uvx mcp-server-fetch
```

Time:
```bash
claude mcp add time -- uvx mcp-server-time
```

Filesystem (troque o caminho pela pasta que o Claude pode acessar; no cofre, prefira uma pasta do próprio cofre):
```bash
claude mcp add filesystem -- npx -y @modelcontextprotocol/server-filesystem /caminho/da/pasta
```

Memory:
```bash
claude mcp add memory -- npx -y @modelcontextprotocol/server-memory
```

No Windows: os comandos com `uvx` ficam iguais. Nos comandos com `npx`, o README orienta envolver com `cmd /c`, assim:
```powershell
claude mcp add memory -- cmd /c npx -y @modelcontextprotocol/server-memory
```

Feche e abra o Claude Code depois de adicionar.

**Como saber que deu certo:** no Claude Code, digite `/mcp`. Cada conector adicionado aparece na lista como conectado.

## Primeiro uso
Com o Fetch ligado, peça: "leia esta página do concorrente e me diga a oferta, o preço e a promessa principal". Com o Time, peça: "monte o calendário de postagens das próximas quatro semanas a partir de hoje".

## Pedido pronto para o Arquiteto
> Arquiteto, instale a ferramenta **MCP Servers Oficiais** (https://github.com/modelcontextprotocol/servers) e me mostre um primeiro uso: instale só o Fetch, leia a página de vendas de um concorrente que eu indicar e me traga a oferta, o preço e a promessa principal. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença
Apache-2.0 · permite uso comercial e modificar; pede para manter o aviso de copyright e a licença junto, e avisar o que você mudou. O repositório está em transição: o código mais antigo ainda está em MIT, e a documentação está em CC-BY-4.0 (pode usar dando o crédito). [LICENSE](https://github.com/modelcontextprotocol/servers/blob/main/LICENSE)
