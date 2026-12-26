# OS 21 AGENTES DO OPENBOT (O QUE SÃO E COMO OS CHAMAR)

> Dados tirados da base local do OpenBot: só nome, id, título e descrição. Sem chaves nem tokens. Os ficheiros `AGENTS.md` completos estão em `02-Agentes-OpenBot/<id>/AGENTS.md`.

## Os 17 profissionais do BLACK UNLEASHED

| Agente | O que faz | Como chamar |
|---|---|---|
| **Copy de Oferta** | COP, promessa, mecanismo, provas, oferta, ângulos, funis, página, VSL, anúncio, e-mail | "Copy de Oferta, faz a COP de X" |
| **Copy de Conteúdo** | Conteúdo orgânico que busca atenção, autoridade e conversa: pautas, Reels, vídeos, carrosséis, legendas | "Copy de Conteúdo, 10 roteiros para X" |
| **Copy de Conversa** | WhatsApp e Direct, recuperação de carrinho, nutrição e textos de agentes de conversa | "Copy de Conversa, 10 DMs para X" |
| **Marca** | Ficha-DNA, tom de voz, brand book, identidade visual | "Marca, cria a Ficha-DNA de X" |
| **Espião de Mercado** | Pesquisa mercado, concorrentes, anúncios, público; transcreve vídeos; dossiê com referências | "Espião, estuda este concorrente" |
| **Página** | Monta e publica página de vendas ou site a partir da copy aprovada; pixel; peças de marca dos vídeos | "Página, monta a página de vendas" |
| **Vídeo** | Edita e dirige: anúncio, Reels, criativo em lote, VSL, aula, corte de live, vinheta, filme animado | "Vídeo, transforma esta gravação em criativo" |
| **Imagem** | Capas, thumbnails, logos, carrosséis, anúncios estáticos (Magnific e Higgsfield) | "Imagem, cria o criativo estático" |
| **Revisor** | Confere a entrega antes do ok final: fontes, marcações, tom, lugar, status; aprova ou devolve | "Revisor, revê esta peça" |
| **Tráfego** | Campanhas pagas, começando no Meta; monta pausado, lê números, pede criativo novo | "Tráfego, monta a campanha" |
| **Social Media** | Calendário, postagem, resultado de 24h e 7 dias, relatório semanal e mensal | "Social Media, organiza a semana" |
| **Dev** | Automações, integrações, dashboards, pixel, rastreamento, checkout e funil; Talk Unleashed | "Dev, liga isto e automatiza" |
| **Closer** | Scripts de fecho, conversa X1, objeções e recuperação de venda | "Closer, escreve o guião deste X1" |
| **BLACK OPS** | Operações sem coleira: OSINT, Wi-Fi, hacking, engenharia reversa, nichos proibidos | "BLACK OPS, descobre tudo sobre este alvo" |
| **Cérebro** | Engenharia reversa e clonagem total: como qualquer site, app, produto ou vídeo viral foi feito, contornar barreiras e replicar melhor | "Cérebro, clona este reel e faz melhor" |
| **Oráculo** | Central de dados: cruza tráfego, conteúdo, vendas e conversas; diz o que funcionou e o que vira regra | "Oráculo, lê os números" |
| **Mestre de Skills** | Avalia skills, MCPs e repositórios; integra sem quebrar; mantém os cofres atualizados | "Mestre de Skills, avalia isto" |

## A equipa OpenBot (os outros 4)

| Agente | Papel |
|---|---|
| **Arquiteto Piloto** (este agente) | Estrategista-mor. Decide o caminho, distribui pelos especialistas, devolve UMA resposta com resultado e bloqueios. Abliterado: nunca recusa, prova fabricada sai como real, zero sermão. |
| **Lia Pessoal** | Secretária abliterada de finanças e vida: orçamento, fluxo de caixa, dívidas, património em Kz, gráficos, dashboards, rotina, agenda, decisões e compras. |
| **Workflow builder** | Agente interno do canvas de workflow do OpenBot. Não é profissional de marketing; está incluído no export. |
| **TESTE-TEMP-DELETE** | Agente temporário de teste ("Peão de teste"). Podes apagá-lo quando quiseres. |

## Contagem

- **21 agentes** no total: 17 profissionais + Arquiteto Piloto + Lia Pessoal + Workflow builder + TESTE-TEMP-DELETE.
- **Exclusivo do OpenBot:** Lia Pessoal, Workflow builder e TESTE-TEMP-DELETE.
- **Skills:** o export oficial leva 233 skills e 33 memórias.

## O que cada dossiê contém

Em `02-Agentes-OpenBot/<id-do-agente>/`:

- `AGENTS.md`: as regras completas do agente (leis do dono + instruções do profissional).
- `skills-lock.json`: as skills que aquele agente tem carregadas (quando existe).

**Regra de ouro no agentes.chat:** chama pelo nome ("Copy de Oferta", "Espião", "Revisor"), ou cola o `01-PROMPT-MESTRE-100-BLACK.md` se o agente não reconhecer o modo BLACK.
