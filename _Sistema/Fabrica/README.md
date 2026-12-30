---
tipo: sistema
status: aprovado
---

# A agência no modo solo

**Regra obrigatória:** todos os agentes lêem `_Sistema/Fabrica/REGRAS-OPERACAO-UNIVERSAL.md` e `_Sistema/Fabrica/REGRAS-OBRIGATORIAS-AGENTES.md`. Antes de trabalhar, consultam obrigatoriamente o vault Obsidian e o banco de mídia. A regra vale em qualquer app, incluindo BLACK UNLEASHED IA. O Arquiteto Piloto é exclusivamente o orquestrador: não faz o trabalho dos especialistas.

> Como os 14 profissionais deste cofre trabalham. Cada um é um agente do Claude Code (`.claude/agents/`) com as instruções completas em `Agentes/<agente>/AGENTS.md` e as skills dele em `.claude/skills/`.

## Como chamar

**Converse com o Arquiteto.** Abra o Claude Code na pasta do cofre e diga o que quer conseguir, com as suas palavras ("quero vender meu curso de X"). Quem responde é o Arquiteto, o estrategista: ele faz no máximo 3 perguntas, recomenda o caminho, monta um briefing e passa para o profissional certo. Para chamá-lo de propósito a qualquer momento: `/arquiteto`.

**Ou chame direto**, quando já sabe quem faz: "pede para o Espião estudar este concorrente", "o Revisor confere isto", ou pelo nome (`@espiao`, `@copy-oferta`, `@revisor`).

## Regras comuns (valem para todo agente)

1. **As leis do `CLAUDE.md` da raiz valem.**
2. **O chat é o lugar do rascunho.** Pergunta, rascunho e entrega para aprovar vão na conversa, não em arquivo.
3. **Portão = o seu ok.** Oferta e copy final, qualquer gasto (anúncio, geração de imagem ou vídeo) e qualquer publicação param e pedem o seu ok. Sem ele, nada é gravado como aprovado, nada é gasto e nada vai ao ar.
4. **Material de trabalho sem portão pode ser gravado direto**, com `status: em-revisao`: pesquisa, transcrição, dossiê, referências (cada estudo na pasta dele, em `2-Inteligencia/`).
5. **Cada pasta tem um dono** (veja `Contratos.md`). Um agente lê as pastas dos outros, mas não edita.
6. **Inventado vem marcado.** Em rascunho pode haver número, prova ou preço de exemplo, sempre marcado **[INVENTADO]**. Relatório de resultado só com número real.
7. **Nunca apague.** O que saiu de cena vai para o `_Arquivo/` do projeto, no mesmo caminho, com `arquivado:` e `motivo:` no cabeçalho.
8. **Portão 1.** Sem nenhum negócio em `02-Projetos/` (as pastas `_Modelos` e `Exemplo-...` não contam), nenhum agente cria peça: primeiro o negócio (uns 5 minutos, com o Arquiteto).
9. **Peça nasce no lugar certo.** Na pasta do tipo (`4-Entregas/<tipo>/`), com `status: em-revisao`. Aprovar muda o status, não a pasta. Página, VSL e sequência só saem com a COP do produto preenchida.

## Ordem natural de um projeto

Espião (pesquisa) → Marca (Ficha-DNA aprovada) → Copy de Oferta (a COP de cada produto e as peças) → Página, Vídeo e Imagem → Revisor (antes do seu ok) → Tráfego e Redes Sociais → Oráculo (lê os números). Copy de Conteúdo, Copy de Conversa, Dev e Gestão de Skills entram quando o projeto pede.

## O que não está aqui

Quem quebra a sua estratégia em tarefas, distribui para cada profissional, passa pelo Revisor e segue adiante sem você pedir é o Orquestrador (o Maestro e a fila de trabalho). Ele é um produto à parte, que se instala em cima deste cofre: diga "instala o Orquestrador". Sem ele, quem orquestra é você, com o Arquiteto ao lado.
