---
tipo: ferramenta
area: automacao-dados
licenca: BSD-3-Clause
fonte: https://github.com/D4Vinci/Scrapling
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Scrapling

**Em uma frase:** uma ferramenta para ler páginas da web e tirar delas o conteúdo que interessa (texto, preços, listas), pelo terminal ou pelo próprio Claude.

## Para quem serve
Para pesquisa de mercado e de conteúdo: juntar as ofertas e os preços de uma página pública, transformar um artigo em texto limpo para estudar, levantar os temas que um site do seu nicho publica. Com o servidor MCP, você pede ao Claude em português e ele busca e organiza os dados.

> **Uso responsável:** respeite os termos de uso de cada site e plataforma. Só use conteúdo que você tem direito de usar (o seu, o do cliente com autorização, ou o liberado pelo autor). Dado de pessoa (nome, contato, perfil) cai na LGPD: não colete nem guarde sem base legal e finalidade clara.

## Como instalar
Precisa do **Python 3.10 ou mais novo**. Funciona no Mac e no Windows.

1. Confira o Python:
   ```bash
   python3 --version
   ```
   No Windows, se não responder, use `python --version`.
2. Instale o Scrapling com o servidor para IA:
   ```bash
   pip install "scrapling[ai]"
   ```
   Se quiser também os comandos de terminal, use `pip install "scrapling[all]"`.
3. Instale os navegadores que ele usa para páginas mais pesadas:
   ```bash
   scrapling install
   ```
4. Descubra onde o comando do servidor ficou:
   ```bash
   which scrapling-mcp
   ```
   No Windows: `where scrapling-mcp`
5. Ligue no Claude Code, trocando pelo caminho que apareceu no passo 4:
   ```bash
   claude mcp add ScraplingServer "/caminho/que/apareceu/scrapling-mcp"
   ```
6. Feche e abra o Claude Code.

Tem também uma imagem pronta no Docker (`docker pull pyd4vinci/scrapling`) e uma skill que ensina o Claude a escrever código com a ferramenta (`npx skills add D4Vinci/Scrapling --skill scrapling-official`).

**Como saber que deu certo:** no Claude Code, digite `/mcp`. O `ScraplingServer` deve aparecer na lista como conectado.

## Primeiro uso
Peça ao Claude: "use o Scrapling para ler esta página pública e me devolva o texto principal em tópicos". Teste com uma página sua ou com um site de treino, como https://quotes.toscrape.com/. O próprio projeto recomenda dizer qual ferramenta usar (pedido simples ou navegador), para gastar menos e ter resultado mais estável.

## Pedido pronto para o Arquiteto
> Arquiteto, instale a ferramenta **Scrapling** (https://github.com/D4Vinci/Scrapling) e me mostre um primeiro uso: leia a página pública de preços de um concorrente que eu indicar e monte uma tabela com plano, preço e o que cada um inclui, sem coletar dado de pessoa nenhuma. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença
BSD-3-Clause · permite uso comercial, modificar e redistribuir. Pede que o aviso de copyright e a licença acompanhem as cópias, e proíbe usar o nome do autor para promover produtos feitos a partir dela sem autorização. [Arquivo de licença](https://github.com/D4Vinci/Scrapling/blob/main/LICENSE)
