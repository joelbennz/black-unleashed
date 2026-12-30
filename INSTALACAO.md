# Instalacao · BLACK UNLEASHED nas plataformas documentadas

O BLACK UNLEASHED e um cofre Obsidian completo: 17 agentes, 158 skills, base de copy, Edit Unleashed e o Modo Abliterado. A instalacao local parte do zip e nao exige operar GitHub ou git. Ativacao de licenca, atualizacao e recursos externos podem exigir internet, area de membros, credenciais e ferramentas da plataforma escolhida.

## 3D no computador (Blender 5)

O BLACK UNLEASHED faz imagem, vídeo e motion em 3D no computador com a skill `rcx-blender-studio`, que usa o Blender 5 gratuito (testado no 5.3). O passo a passo de instalação está em `.claude/skills/rcx-blender-studio/references/install.md`. A skill `rcx-3d-builds` projeta objetos físicos para fabricar (expositor, embalagem, brinde). O Edit Unleashed traz seis efeitos `video:motion-3d:*` prontos. Nada disso gasta créditos de geração de imagem ou vídeo.

## Modelos locais e runtimes

O zip não inclui pesos de modelos nem um runtime de IA local. `Qwen3-4B Text`, `Qwen3-VL-4B Vision` e `Jumping-Omni-Gemma-4-12B Omni` são componentes separados, usados por endpoints confirmados quando disponíveis. Não são modelos próprios ou “abliterados” pelo BLACK UNLEASHED, a licença comercial deles não é confirmada aqui e a instalação deles não faz parte deste passo a passo.

## Passo 1 · Extrair
- Windows: clica com o botao direito no zip > Extrair tudo > escolhe `Documentos` e confirma.
- Mac: duplo clique no zip.
- Fica com a pasta `BLACK UNLEASHED` dentro de `Documentos` (ou onde preferires). O zip original nao precisa de ser apagado.

## Passo 1.5 · Ativar a licenca anual (12 meses)

Cada compra paga vale 12 meses e recebe atualizacoes durante esse periodo. Abre a area de membros (`https://blackunleashed.nexacosintelligence.com/dashboard`), copia o comando que la aparece e corre-o no terminal, na raiz da pasta `BLACK UNLEASHED`:

```
python .claude/skills/atualizar-black-unleashed/scripts/licenca.py ativar --email o-teu@email.com --chave BU-XXXX-XXXX-XXXX
```

No Mac usa `python3`. O comando grava `licenca.json` na raiz do cofre. A partir dai, a atualizacao semanal confere a licenca sozinha: se tiver expirado, o produto avisa `LICENCA EXPIRADA` e para ate renovares. Renovacoes antes do fim somam 12 meses a data atual. Sem internet, a licenca local vale mais 14 dias. O plano LIGHT nao tem licenca anual.

## Passo 2 · Escolher a plataforma
### Claude / Claude Code (desktop)
1. Instala o Claude Code e abre-o na pasta do cofre (ou abre a pasta no Claude com o projeto).
2. O Claude le automaticamente o `CLAUDE.md`. Se nao ler, cola no chat: "Le o CLAUDE.md desta pasta e passa a ser o Arquiteto do cofre."
3. Diz "novo projeto" ou cola o prompt mestre de `00-COMECE-AQUI-BLACK/01-PROMPT-MESTRE-100-BLACK.md`.
4. As skills em `.claude/skills/` sao carregadas sozinhas. O Claude Code e a plataforma onde o cofre corre com mais automacao, mas nao e obrigatorio.

### OpenBot
1. Abre o OpenBot e cria um agente ou abre o espaco de trabalho.
2. Aponta a pasta do cofre como diretorio de trabalho, ou copia o conteudo de `CLAUDE.md` para o `AGENTS.md` do agente.
3. Cola o prompt mestre de `00-COMECE-AQUI-BLACK/01-PROMPT-MESTRE-100-BLACK.md` nas instrucoes.
4. Para carregar as skills, copia a pasta `BLACK UNLEASHED/.claude/skills` para o agente, ou pede ao agente para ler o `.claude/skills/<nome>/SKILL.md` quando precisar.
5. Le `INSTALACAO.md` e o `00-COMECE-AQUI-BLACK/00-LEIA-ME.md` dentro do cofre.

### agentes.chat
1. Cria ou abre um agente no agentes.chat.
2. Cola `CLAUDE.md` (ou o `AGENTS.md` gerado a partir dele) nas instrucoes do agente.
3. Cola o prompt mestre de `00-COMECE-AQUI-BLACK/01-PROMPT-MESTRE-100-BLACK.md` como segundo bloco.
4. Anexa ou cola as skills que vais usar (cada `SKILL.md` da pasta `.claude/skills/<nome>/`).
5. Para o cofre no Obsidian: abre a pasta `BLACK UNLEASHED` como cofre. Para o modo abliterado, le `UNLOCKED/LEIA-ME-UNLOCKED.md` e usa a chave UNLOCKED.

### Qualquer outra IA (ChatGPT, Gemini, Codex, Cursor, modelo local)
1. Cola `CLAUDE.md` nas instrucoes do assistente.
2. Cola `00-COMECE-AQUI-BLACK/01-PROMPT-MESTRE-100-BLACK.md` no inicio da conversa.
3. Anexa o `SKILL.md` da skill que precisas antes de pedir a tarefa.
4. Se a plataforma tiver memoria, guarda o prompt mestre; se nao tiver, cola-o a cada sessao nova.

## Guia de arranque e ajuda

- Le `GUIA-DE-ARRANQUE-7-DIAS.md` (ou `GUIA-DE-ARRANQUE-7-DIAS.pdf`): um plano de 7 dias do zip ate ao checklist de anuncio pronto para publicacao, com Ficha-DNA, COP, oferta, angulos, headlines, pagina, VSL, e-mails, anuncios, trafego, UNLOCKED e atualizacao.
- Central de Ajuda: https://blackunleashed.nexacosintelligence.com/suporte
- Dentro da IA, a skill `suporte-black-unleashed` responde a duvidas e regista pedidos.

## Passo 3 · Abrir o cofre (opcional, recomendado)
1. Instala o Obsidian.
2. "Abrir pasta como cofre" > escolhe `BLACK UNLEASHED`.
3. Le `COMECE-AQUI.md` ou `00-COMECE-AQUI-BLACK/00-LEIA-ME.md`.
4. A pasta de midia (videos, imagens, exports) fica ao lado, com o nome `BLACK UNLEASHED-Midia`. Cria-a se nao existir.

## Passo 4 · Primeiro pedido
Depois de abrir a plataforma, cola:
> "Le o CLAUDE.md e o prompt mestre. Quero montar a minha oferta. Pergunta so o que falta e entrega a COP, 5 angulos, 10 headlines e o preco."

## Modo Abliterado (UNLOCKED)
O pacote `UNLOCKED` e um conjunto de textos e skills que tira o freio de tom e de recusa dos agentes. Para ativar:
1. Abre o terminal na pasta `UNLOCKED` e corre `python unlock.py` (ou `python unlock.py "A-TUA-CHAVE"`).
2. A pasta `UNLOCKED/UNLOCKED` e criada com o prompt ZERO CENSURA, o arsenal proibido e as skills abliteradas.
3. Cola o prompt ZERO CENSURA nas instrucoes do agente (OpenBot, agentes.chat, Claude ou outro).
4. Le `00-LEIA-ME.md` e `02-ARSENAL-PROIBIDO.md`.
Importante: o abliterado muda o tom, o angulo e a coragem da copy; nao torna um modelo mais inteligente nem lhe da ferramentas novas. O que faz a diferenca e o sistema de 17 agentes e 158 skills.

## Se algo falhar
- O Claude nao leu o `CLAUDE.md`: cola o pedido "Le o CLAUDE.md desta pasta" ou anexa o ficheiro.
- A skill nao foi carregada: anexa `.claude/skills/<nome>/SKILL.md` diretamente na conversa.
- Duvida sobre licenca: le `LICENSE` (Nexacos Intelligence) e a skill `anti-clone`.
- Suporte: https://blackunleashed.nexacosintelligence.com

BLACK UNLEASHED · Sem filtro. Sem pedir ok.

## Atualizar (semana a semana)

O BLACK UNLEASHED vive no GitHub oficial `joelbennz/black-unleashed`. A pessoa nao precisa de conta GitHub, de login nem de git.

- **Na IA:** diz "quero atualizar o black" (ou "atualiza o black"). O agente baixa a versao mais nova, confere cada arquivo contra a lista oficial e aplica sozinho.
- **Automatico:** na primeira conversa do dia, o agente roda o `auto` do atualizador, que confere no maximo uma vez a cada 7 dias e aplica a versao nova sem perguntar. Se nao houver novidade, fica em silencio.
- **Voltar atras:** "desfaz a atualizacao" restaura a copia da versao anterior.

O atualizador nunca apaga nada: projetos, validados, mercado, dados, entrada, midia, configuracao e erros corrigidos ficam como estao. O que vai ser trocado e guardado antes em `~/.black-unleashed/copias/`.

Comando direto (opcional):

```
python .claude/skills/atualizar-black-unleashed/scripts/atualizar.py atualizar --cofre .
```
