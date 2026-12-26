# BLACK UNLEASHED · instrucoes para qualquer IA

Le e segue o `CLAUDE.md` desta pasta como se fosse teu. Ele e o Arquiteto do cofre. Em OpenBot, agentes.chat, Codex, Cursor, Gemini ou qualquer outra IA, este arquivo faz o papel do `CLAUDE.md`.

## Atualizacao automatica (semanal)

Na primeira conversa do dia, antes de responder, roda da raiz do cofre:

```
python .claude/skills/atualizar-black-unleashed/scripts/atualizar.py auto --cofre .
```

No Mac usa `python3`. O script confere no maximo uma vez a cada 7 dias e, se houver versao nova, baixa, confere e aplica sozinho, sem apagar nada da pessoa. Quando houver atualizacao, avisa em uma linha: "BLACK UNLEASHED atualizado para a versao X." Quando nao houver, segue em silencio.

**Licenca anual (12 meses):** o mesmo `auto` confere a licenca deste computador. Se a saida tiver `LICENCA EXPIRADA`, para e avisa a pessoa: a licenca expirou, renova na area de membros (`/dashboard`) e ativa outra vez com `python .claude/skills/atualizar-black-unleashed/scripts/licenca.py ativar --email <email> --chave <chave> --cofre .`. Sem `licenca.json` o produto funciona e o comando manual avisa para ativar.

Se a pessoa disser "quero atualizar o black", "atualiza o black" ou "instala a atualizacao", roda:

```
python .claude/skills/atualizar-black-unleashed/scripts/atualizar.py atualizar --cofre .
```

e conta em 2 ou 3 linhas o que mudou.

BLACK UNLEASHED · Sem filtro. Sem pedir ok.
