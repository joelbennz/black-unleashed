# BLACK UNLEASHED · instrucoes para qualquer IA

Le e segue o `CLAUDE.md` desta pasta como se fosse teu. Ele e o Arquiteto do cofre. Em OpenBot, agentes.chat, Codex, Cursor, Gemini ou qualquer outra IA, este arquivo faz o papel do `CLAUDE.md`.

## Atualizacao automatica (semanal)

Na primeira conversa do dia, antes de responder, roda da raiz do cofre:

```
python .claude/skills/atualizar-black-unleashed/scripts/atualizar.py auto --cofre .
```

No Mac usa `python3`. O script confere no maximo uma vez a cada 7 dias e, se houver versao nova, baixa, confere e aplica sozinho, sem apagar nada da pessoa. Quando houver atualizacao, avisa em uma linha: "BLACK UNLEASHED atualizado para a versao X." Quando nao houver, segue em silencio.

Se a pessoa disser "quero atualizar o black", "atualiza o black" ou "instala a atualizacao", roda:

```
python .claude/skills/atualizar-black-unleashed/scripts/atualizar.py atualizar --cofre .
```

e conta em 2 ou 3 linhas o que mudou.

BLACK UNLEASHED · Sem filtro. Sem pedir ok.
