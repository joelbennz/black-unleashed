---
tipo: ferramenta
area: skills-claude
licenca: Apache-2.0
fonte: https://github.com/thedotmack/claude-mem
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Claude-Mem

**Em uma frase:** um plugin que faz o Claude Code lembrar do que aconteceu nas conversas anteriores, guardando um resumo de cada sessão e trazendo de volta quando for útil.

## Para quem serve
Para quem trabalha muitos dias seguidos no mesmo projeto (um cliente, um lançamento) e cansa de explicar tudo de novo a cada conversa. Ele anota decisões, ajustes e o que foi feito, e permite buscar isso depois ("o que decidimos sobre a oferta semana passada?").

Leve em conta: o cofre já guarda o que importa em arquivos (o `CLAUDE.md` de cada projeto e as entregas). O Claude-Mem é um extra, não substitui isso. Ele também instala coisas para o seu usuário inteiro, não só para o cofre, e grava o que passa nas conversas no seu computador. Use a marcação `<private>` em volta de qualquer trecho que não deve ser guardado.

## Como instalar
Precisa do Node.js 20 ou mais novo (confira com `node --version`; baixe em nodejs.org). O instalador baixa sozinho o Bun e o uv, que ele usa por dentro.

1. Abra o terminal (pode ser em qualquer pasta).
2. Rode:
   ```bash
   npx claude-mem install
   ```
   O comando é igual no Mac e no Windows.
3. No fim, o instalador pede para entrar numa conta do claude-mem pelo navegador (teste grátis de 30 dias de um serviço hospedado deles). **Isso é opcional.** Para pular, o README indica passar a opção `--provider` ou definir `CLAUDE_MEM_ONLINE_OPTIN=false`; os valores aceitos pelo `--provider`, conferir no README.

Alternativa por plugin, dentro do Claude Code:
```
/plugin marketplace add thedotmack/claude-mem
/plugin install claude-mem
```
Não use `npm install -g claude-mem`: segundo o README, isso instala só a biblioteca e não liga a memória.

No Windows: depois de instalar, feche e abra o terminal para o sistema achar o programa. Se aparecer erro de programa não encontrado, rode `npx claude-mem doctor`.

Para as anotações saírem em português, o projeto tem o modo `code--pt-br`. Ele é ligado no arquivo `~/.claude-mem/settings.json`, na chave `CLAUDE_MEM_MODE`.

**Como saber que deu certo:** abra uma conversa nova no Claude Code, trabalhe um pouco, feche e abra outra. Na conversa nova, pergunte "o que fizemos na última sessão?". Ele deve responder com base na memória. O instalador também mostra um endereço local para ver a memória no navegador.

## Primeiro uso
Trabalhe uma sessão normal num projeto do cofre (por exemplo, ajustar uma headline). No dia seguinte, abra o Claude Code e pergunte o que foi decidido sobre essa headline. Confira se a resposta bate com o que você aprovou.

## Pedido pronto para o Arquiteto
> Arquiteto, instale a ferramenta **Claude-Mem** (https://github.com/thedotmack/claude-mem) e me mostre um primeiro uso: configure em português, sem criar conta no serviço deles, e me mostre como buscar o que decidimos na última sessão sobre o meu projeto. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença
Apache-2.0 · permite uso comercial e modificar; pede para manter o aviso de copyright e a licença junto, e avisar o que você mudou. O serviço hospedado opcional tem termos próprios. [LICENSE](https://github.com/thedotmack/claude-mem/blob/main/LICENSE)
