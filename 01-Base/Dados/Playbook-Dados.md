---
tipo: playbook
area: dados
status: em-revisao
ticket: <id do ticket>
criado: 2027-11-04
---

# Playbook · dados

> Playbook inicial: um índice do que já existe no cofre para analisar os números (métricas que importam, cruzamentos, formato do relatório). Não traz regra nova: aponta as skills, os validados e a base da área.

## Skills da área

Skill do Oráculo, em `.claude/skills/<skill>/SKILL.md`.

| Skill | Para quê | Quando usar |
|---|---|---|
| `unidade-economica` | Diagnostica se a aquisição dá lucro e qual a próxima alavanca (CAC, LTV, quanto dá para pagar por cliente). | Antes de escalar verba, dar desconto, lançar produto ou aceitar meta de cliente. |

## Validados da área

Ainda não há validado de dados em `03-Validados/`. Quando um insight se confirmar com número, o `/guardar-resultado` grava o registro e acrescenta a linha no seu playbook, `03-Validados/Meu-Playbook-Dados.md`.

## Base que já existe

- `_Sistema/Fabrica/Agentes/oraculo/AGENTS.md`: o agente dono da área (o que recebe, o que entrega, onde grava).
- `06-Dados/`: a central do Oráculo, com a visão de todos os projetos juntos (`Fontes-de-Dados.md`, `Relatorios/` e `Insights.md`).
- `02-Projetos/<Negocio>/<projeto>/5-Resultados/`: o resultado de cada projeto (semanal e mensal por funil ou canal, e o `Aprendizados.md`). O resultado de cada peça fica no cabeçalho dela.
- `_Sistema/Modelos/Resultado-Validado.md`: o modelo do registro que entra em `03-Validados/`.
- `_Sistema/Modelos/Linha-Playbook.md`: o modelo da linha de playbook que o Oráculo propõe.

## Regras do playbook

As regras que nascem dos seus resultados ficam no seu playbook: `03-Validados/Meu-Playbook-Dados.md`. O `/guardar-resultado` cria esse arquivo na primeira linha e acrescenta as seguintes, com o ok do dono. Quem lê este playbook lê também o do dono; onde os dois discordam, vale o do dono. Este arquivo é do produto: uma atualização pode trocá-lo, o do dono nunca.
