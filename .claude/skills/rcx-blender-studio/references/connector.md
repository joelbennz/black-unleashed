# Ligação ao vivo com o Blender aberto, licença e fontes

Esta skill trabalha **sem** conector: escreve a cena e renderiza por linha de comando. O conector serve para outra coisa: a pessoa com o Blender aberto, pedindo mudanças e vendo acontecer.

## Conector oficial (feito pela equipe do Blender)

Fonte: tutorial da Anthropic, https://academy.claude.com/tutorials/using-the-blender-connector-in-claude (lido em quarta 23/12/2027).

1. No Claude Desktop, abrir os conectores, procurar **Blender** e adicionar.
2. Na página do servidor MCP do Blender (https://www.blender.org/lab/mcp-server/), arrastar o link de instalação para a janela do Blender. Ele pede para incluir o repositório de extensões **lab**; arrastar de novo para instalar.
3. No Blender: "Go to Edit > Preferences > Add-ons" e iniciar o servidor MCP.

- "The connector was built by the Blender developers".
- Versão mínima, segundo o tutorial: "Blender 4.2 or later". Se a instalação reclamar da versão, atualize o Blender.
- Não funciona no claude.ai pelo navegador: "The connector needs Blender running on the same machine as Claude, so it requires Claude Desktop."
- "works with other MCP clients, including Claude Code", sem passo a passo no tutorial.
- "Changes apply to your session and are written to disk when you save in Blender." Salvar uma cópia do arquivo antes de começar.

O [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) é um projeto da comunidade, não o oficial. Ele roda qualquer código Python dentro do Blender, e o próprio autor manda salvar antes.

## Licença

- O Blender é gratuito, sob a GNU GPL ("It is subject to the GNU GPL license, which is part of this download", `copyright.txt` da instalação).
- O texto da GPL que acompanha o programa: "The output from running a covered work is covered by this License only if the output, given its content, constitutes a covered work." Imagem e vídeo feitos nele são de quem fez, inclusive para uso comercial.
- Os scripts desta skill que rodam dentro do Blender (`scripts/studio.py`, `motion.py`, `_probe.py`, `_places.py` e `examples/*.py`) seguem a GNU GPL 3 ou posterior (`LICENSE-GPL-3.0.txt`, na pasta da skill). O resto da skill segue a licença do BLACK UNLEASHED.
- Se a pessoa for entregar a cena a alguém: `_Sistema/Licenca-de-Uso.md`, "Cena feita no Blender".

---
*v0.2 · quarta 23/12/2027.*
