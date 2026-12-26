---
tipo: ferramenta
area: skills-claude
licenca: Apache-2.0
fonte: https://github.com/ChromeDevTools/chrome-devtools-mcp
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Chrome DevTools MCP

**Em uma frase:** um conector do time do Google Chrome que deixa o Claude abrir o Chrome, olhar uma página por dentro, medir a velocidade e achar erros.

## Para quem serve
Para quem publica página de vendas ou landing page e quer saber se ela está rápida, se aparece certa no celular e se tem erro escondido. Página lenta perde visitante e encarece o tráfego pago. O Claude abre a página, mede, tira print e diz o que corrigir.

> **Já vem no seu cofre:** já vem dentro da **pagina-foda**, que usa este conector para conferir a página no navegador. Você só precisa instalar à parte se quiser usar sozinho.

Dois avisos do README: o Claude passa a ver tudo o que está naquele navegador, então não use com contas ou dados que você não quer mostrar. E o Google coleta estatísticas de uso por padrão; para desligar, acrescente `--no-usage-statistics` no fim do comando de instalação.

## Como instalar
Precisa do Node.js na versão LTS (baixe em nodejs.org) e do Google Chrome atualizado.

1. Abra o terminal.
2. Mac:
   ```bash
   claude mcp add chrome-devtools --scope user npx chrome-devtools-mcp@latest
   ```
   O `--scope user` liga o conector para todos os seus projetos, não só para o cofre. Para ligar só neste cofre, rode o comando dentro da pasta do cofre sem o `--scope user`.
3. Windows: o comando do README é o mesmo acima. A documentação do Claude Code orienta que, no Windows sem WSL, conectores que usam `npx` precisam do `cmd /c`. Se o de cima não funcionar, use:
   ```powershell
   claude mcp add chrome-devtools --scope user -- cmd /c npx chrome-devtools-mcp@latest
   ```
4. Feche e abra o Claude Code.

Alternativa por plugin, que traz também skills de apoio. Dentro do Claude Code:
```
/plugin marketplace add ChromeDevTools/chrome-devtools-mcp
/plugin install chrome-devtools-mcp@chrome-devtools-plugins
```
Use um caminho só. Se já instalou pelo primeiro, remova antes de usar o plugin.

**Como saber que deu certo:** no Claude Code, digite `/mcp` e veja o `chrome-devtools` conectado. O teste sugerido pelo README é pedir: "Check the performance of https://developers.chrome.com". O Chrome deve abrir e gravar a medição.

## Primeiro uso
Peça: "abra a minha página neste endereço, meça a velocidade no celular e me diga as três coisas que mais atrasam o carregamento". O Chrome abre sozinho quando o Claude precisa dele.

## Pedido pronto para o Arquiteto
> Arquiteto, instale a ferramenta **Chrome DevTools MCP** (https://github.com/ChromeDevTools/chrome-devtools-mcp) e me mostre um primeiro uso: meça a velocidade da minha página de vendas no celular, tire um print da primeira dobra e me diga as três correções que mais ajudam. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença
Apache-2.0 · permite uso comercial e modificar; pede para manter o aviso de copyright e a licença junto, e avisar o que você mudou. [LICENSE](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/LICENSE)
