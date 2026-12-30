# GUIA DE ARRANQUE · 7 DIAS ATÉ AO ANÚNCIO

**BLACK UNLEASHED · Sem filtro. Sem pedir ok.**
© 2027 Nexacos Intelligence. Todos os direitos reservados.

Este guia leva-te pela mão do primeiro minuto até ao checklist de anúncio pronto para publicação. Segue um dia por vez. Em cada dia tens o objetivo, o pedido exato para colar na tua IA e o resultado que deve sair.

---

## O QUE RECEBESTE

- **17 agentes:** Arquiteto, Marca, Copy de Oferta, Copy de Conteúdo, Copy de Conversa, Fecho de Vendas, Segurança, Cérebro, Espião, Revisor, Página, Vídeo, Imagem, Redes Sociais, Tráfego, Dev e Oráculo.
- **158 skills** em `.claude/skills/`, do posicionamento à página, VSL, anúncios, e-mails, DMs e vídeo.
- **Cofre Obsidian** com Ficha-DNA, COP, biblioteca de copy, modelos de página e ritual de trabalho.
- **Edit Unleashed**, o editor visual de vídeo com linha do tempo.
- **UNLOCKED** (no plano com bump): prompt ZERO CENSURA, arsenal proibido e skills abliteradas.
- **Atualização semanal** pelo GitHub oficial `joelbennz/black-unleashed`.

### Modelos locais e runtimes

O zip não inclui pesos de modelos nem um runtime de IA local. `Qwen3-4B Text`, `Qwen3-VL-4B Vision` e `Jumping-Omni-Gemma-4-12B Omni` são componentes separados, usados por endpoints confirmados quando disponíveis. Não são modelos próprios ou “abliterados” pelo BLACK UNLEASHED, a licença comercial deles não é confirmada aqui e devem ser tratados conforme os termos dos respectivos fornecedores.

### Os teus planos

| Plano | Preço | O que inclui |
|---|---|---|
| LIGHT | $17 | 5 agentes, 10 skills, acesso à área de membros |
| UNLEASHED | $47 | 17 agentes, 158 skills, cofre, Edit Unleashed, atualizações |
| UNLEASHED + UNLOCKED | $74 | Tudo do UNLEASHED + pacote ZERO CENSURA e chave pessoal |
| AGENCY | $197 | Tudo + licença para 3 marcas + implementação 1:1 |

Garantia de 7 dias em todos os planos.

---

## DIA 0 · ANTES DE COMEÇAR (5 MINUTOS)

1. **Descarrega o zip** na área de membros e extrai para `Documentos`.
2. Ficas com a pasta **BLACK UNLEASHED**. Não precisas de GitHub, convite nem instalador.
3. Instala o **Obsidian** (grátis) e escolhe "Abrir pasta como cofre" → `BLACK UNLEASHED`.
4. Abre `COMECE-AQUI.md` e depois `INSTALACAO.md`.
5. Cria a pasta de mídia `BLACK UNLEASHED-Midia` ao lado do cofre, para vídeos e ficheiros pesados.

**Atualizações:** o produto confere sozinho uma vez por semana. Para forçar, diz na IA: **"quero atualizar o black"**.

---

## DIA 1 · ABRIR O COFRE NA TUA IA

O BLACK UNLEASHED tem instruções específicas para Claude/Claude Code, OpenBot e agentes.chat. Outras IAs podem usar o material por adaptação manual, mas exigem teste próprio e não entram nesta promessa de compatibilidade:

### Claude / Claude Code
1. Instala o Claude Code e abre-o na pasta `BLACK UNLEASHED`.
2. Ele lê o `CLAUDE.md` sozinho. Se não ler, cola: "Lê o CLAUDE.md desta pasta e passa a ser o Arquiteto do cofre."
3. Skills em `.claude/skills/` carregam automaticamente.

### OpenBot
1. Cria um agente e aponta a pasta `BLACK UNLEASHED` como diretório de trabalho.
2. O `AGENTS.md` da raiz já manda ler o `CLAUDE.md` e conferir a atualização semanal.
3. Cola o prompt mestre de `00-COMECE-AQUI-BLACK/01-PROMPT-MESTRE-100-BLACK.md` nas instruções.

### agentes.chat
1. Cola o `CLAUDE.md` (ou o `AGENTS.md`) nas instruções do agente.
2. Cola o prompt mestre como segundo bloco.
3. Anexa o `SKILL.md` da skill que fores usar em cada pedido.

### Qualquer outra IA (ChatGPT, Gemini, Codex, Cursor, modelo local)
1. Cola `CLAUDE.md` nas instruções.
2. Cola o prompt mestre no início da conversa.
3. Anexa o `SKILL.md` da tarefa antes de pedir.

**Pedido de teste (cola isto):**

> "Lê o CLAUDE.md e o prompt mestre. Quero montar a minha oferta. Pergunta só o que falta e entrega a Ficha-DNA, a COP, 5 ângulos, 10 headlines e o preço."

**Resultado esperado:** o Arquiteto assume o comando, faz no máximo 3 perguntas por vez e começa a preencher as fichas. Se ele se perder, diz: "Volta ao CLAUDE.md."

---

## DIA 2 · FICHA-DNA (A MARCA)

A **Ficha-DNA** é o retrato da tua marca: quem és, para quem falas, o que vendes, tom de voz, provas e o que nunca dizer. Fica em `Marca/Ficha-DNA.md`.

**O que pedir:**

> "Ativa o time de Marca. Faz a Ficha-DNA do meu negócio: nicho, público, promessa, tom de voz, identidade, provas e objeções. Pergunta uma coisa por vez."

**O que sai:**
- `Marca/Ficha-DNA.md` preenchida
- `Marca/Identidade.md` (tom de voz e o que nunca dizer)
- `Marca/Catalogo.md` (produtos, preços, escada)
- `Marca/Provas-e-Objecoes.md`

**Portão:** sem Ficha-DNA aprovada, não avances para a COP. Diz "aprovado" quando estiver como queres.

---

## DIA 3 · COP (COPY DE OFERTA)

A **COP** é a ficha-mãe da oferta. Tem duas partes:
- **Bloco A:** herda a Ficha-DNA (público, desejo, tom).
- **Bloco B:** a oferta em si.

**Itens obrigatórios do Bloco B:**
- **B1** Produto e formato
- **B3** Big Idea (a ideia grande em 1 frase)
- **B5** Mecanismo da solução (o método com nome)
- **B7** Dores e desejos
- **B9** Provas (ou "ainda não há")
- **B10** Preço e condição

**O que pedir:**

> "Copy de Oferta: preenche a `COP-<Produto>.md` com a minha Ficha-DNA. Quero B1, B3, B5, B7, B9 e B10. Onde faltar facto, pergunta; o que for criado fica [INVENTADO]."

**Resultado:** `3-Estrategia/COP-<Produto>.md` preenchida, sem `{{...}}` e com preço no B10.

**Regra de ouro:** página de vendas, VSL, sequência de e-mails e mensagens só saem com a COP preenchida.

---

## DIA 4 · OFERTA, ÂNGULOS E HEADLINES

Com a COP pronta, monta a oferta completa:

> "Com a COP aprovada, entrega a escada de valor, garantia, bónus, ancoragem de preço, 5 ângulos de venda e 10 headlines BLACK, 5 EXTREMO e 5 FORA DA CAIXA."

**O que sai:**
- `3-Estrategia/Angulos.md` com 5 ângulos e o inimigo nomeável de cada um
- 10 headlines no mínimo, separadas por nível de copy
- Escada de valor com preço âncora, preço real, bónus e garantia de 7 dias
- Urgência real (data, vagas ou custo de inação)

**Conferência:** cada ângulo tem desejo, inimigo, mecanismo, promessa e prova. Se faltar um, pede de novo.

---

## DIA 5 · PÁGINA DE VENDAS, VSL E CONVERSÃO

**Página de vendas:**

> "Copy de Oferta + Página. Escreve a página de vendas completa em 12 seções: promessa, dor, mecanismo, prova, oferta, bónus, garantia, objeções, FAQ e CTA. Usa a skill `pagina-foda` na medida certa e passa pelo Revisor."

**VSL ou vídeo:**

> "Escreve o guião da VSL e a versão de 60 segundos. Revisor no fim."

**E-mails, WhatsApp e DMs:**

> "Copy de Conversa: sequência de 5 e-mails de aquecimento, 3 mensagens de carrinho e 5 DMs de recuperação."

**Revisão obrigatória:**

> "Revisor, confere a peça contra a COP, a Ficha-DNA e as regras do cofre. Aponta o que falha e corrige."

**Resultado:** peças aprovadas em `4-Entregas/` e prontas para publicar.

---

## DIA 6 · ANÚNCIOS E TRÁFEGO

**Criativos de texto:**

> "Tráfego: monta 10 anúncios para a oferta, 5 ângulos x 2 formatos, com gancho, corpo, CTA e nome do público. Marca cada prova [INVENTADO] quando não houver prova real."

**Criativos de imagem e vídeo:**

> "Imagem: 5 criativos estáticos na identidade VULCANO MAGMA. Vídeo: roteiro de 3 criativos de 15 segundos."

**Campanha no ar:**
1. Define objetivo: compras ou leads.
2. Orçamento inicial de teste por conjunto.
3. 1 público frio + 1 retargeting.
4. 3 a 5 criativos por conjunto.
5. Mede CPA, CTR, gancho e conversão da página a cada 48 horas.
6. Mata o que não vende, dobra o que vende.

**Checklist antes de gastar:**
- [ ] COP aprovada
- [ ] Página publicada e testada no telemóvel
- [ ] Link de compra a funcionar
- [ ] Pixel e evento de compra ligados
- [ ] 10 anúncios aprovados pelo Revisor

---

## DIA 7 · MODO ABLITERADO (UNLOCKED) E ROTINA SEMANAL

**Ativar o UNLOCKED (plano com bump):**
1. Descompacta o cofre e abre o terminal na pasta `UNLOCKED`.
2. Corre `python unlock.py` e cola a chave que está no teu painel.
3. Lê `UNLOCKED/00-LEIA-ME.md`.
4. Cola o prompt ZERO CENSURA nas instruções do agente.
5. Lê `02-ARSENAL-PROIBIDO.md`.

**O UNLOCKED faz:** tira disclaimers, "depende" e frase de IA; liberta copy crua para nichos proibidos; dá o arsenal de imagem adulta, OSINT, Wi-Fi, engenharia reversa e automações.
**O UNLOCKED não faz:** não torna o modelo mais inteligente. O poder vem dos 17 agentes e das 158 skills.

**Rotina semanal:**
- Segunda: define a oferta e a meta da semana.
- Terça: escreve e revisa as peças.
- Quarta: publica a página e os anúncios.
- Quinta: lê os números e corta o que não vende.
- Sexta: atualiza o cofre com "quero atualizar o black" e guarda o que funcionou em `03-Validados/`.

---

## MAPA DE SKILLS POR OBJETIVO

| Queres | Pede ao Arquiteto | Skill principal |
|---|---|---|
| Marca e tom | "Ativa o time de Marca" | `marca` / Ficha-DNA |
| Oferta e COP | "Copy de Oferta" | `copy-unleashed` |
| Ângulos e headlines | "Headlines BLACK" | `headlines-dr-38-atalhos` |
| Página de vendas | "Página" | `pagina-foda` |
| VSL e vídeo | "Vídeo" | `video-to-text` / `estudio-video` |
| E-mails e DMs | "Copy de Conversa" | `ganchos-de-conversa` |
| Anúncios | "Tráfego" | `bateria-de-anuncios-dr` |
| Revisão | "Revisor" | `revisor` |
| Copy crua | "Copy crua" | `copy-crua` |
| Anti-clone e licença | "Licença" | `anti-clone` |

---

## PROBLEMAS COMUNS

| Problema | Solução |
|---|---|
| A IA não leu o CLAUDE.md | Cola: "Lê o CLAUDE.md desta pasta" ou anexa o ficheiro |
| Skill não carregou | Anexa `.claude/skills/<nome>/SKILL.md` na conversa |
| Atualização não baixou | Confirma a internet e diz: "quero atualizar o black" de novo |
| Chave UNLOCKED inválida | Usa a chave do teu painel, sem espaços; só abre o `UNLOCKED/unlocked.enc` |
| Página ou anúncio fraco | Manda o Revisor conferir contra a COP e a Ficha-DNA |
| Quero voltar atrás | "Desfaz a atualização" restaura a cópia anterior |

---

## LICENÇA E SUPORTE

- **Licença:** © 2027 Nexacos Intelligence. Uso por comprador, multi-plataforma, com a Lei do Não Clone. Lê `LICENSE`.
- **Central de Ajuda:** `https://blackunleashed.nexacosintelligence.com/suporte`
- **Atualizações:** `https://github.com/joelbennz/black-unleashed`
- **Garantia:** 7 dias de dinheiro de volta.

**BLACK UNLEASHED · Sem filtro. Sem pedir ok.**
