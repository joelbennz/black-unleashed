# DEPENDENCIAS.md · copy-unleashed

A skill funciona sozinha com as referências desta pasta. A base de copy é opcional: quando estiver no cofre do aluno, a skill consulta sob demanda.

## O que a skill lê do cofre

Tudo dentro da pasta `01-Base/Copy/` do cofre do aluno (caminhos abaixo relativos a ela). O `SKILL.md` já aponta para esse caminho.

| O que lê | Para quê | Quando |
|---|---|---|
| `Metodologia/Diretriz-VSL.md` | Regra da casa para VSL (estrutura, lead, ordem de escrita, oferta). Tem precedência sobre as referências genéricas | Antes de propor estrutura ou escrever VSL |
| `Metodologia/Diretriz-Criativos.md` | Regra da casa para anúncio de vídeo e estático (formato, gancho, corpo, CTA, teste) | Antes de escrever anúncio |
| `Metodologia/Fichas-de-Principios/` (`_README.md` primeiro) | Raciocínio de operadores de mercado sobre criativo, VSL, low ticket, perpétuo e tráfego | Quando precisar aprofundar um tema |
| `Biblioteca-Angulos-e-Formatos/` (`_README.md` primeiro) | 78 ângulos com prompt pronto e 114 formatos de anúncio | Passo 2 ou 3 (ângulos e formato) |
| `Swipe-Criativos/` (`_README.md` e `_Indice.md` primeiro) | 437 anúncios de Meta Ads analisados (formato, gancho, prova, CTA) | Para estudar mecânica de anúncio real |

## O que foi removido (para você decidir depois)

Tudo que veio do kit Base-Funis, que ficou fora do produto:

| Removido | O que era | Onde estava |
|---|---|---|
| `reference/10-canais-whatsapp-email-anuncio.md` | Formatos por canal: anúncio de imagem e vídeo, e-mail, WhatsApp em grupo e pela API, com checklist | referência inteira |
| `reference/11-vsl-longa-br.md` | VSL de 10 a 50 min: blocos com minutagem, botão, leads trocáveis, P2a (10 big ideas, juiz, 3 finalistas) e P2b (roteiro) | referência inteira |
| `reference/12-oferta-low-ticket-br.md` | Oferta de R$ 27 a R$ 97: bump, upsell, downsell, garantia de 7 dias, conta de CPA máximo | referência inteira |
| `reference/13-humanizar-e-fiscal.md` | Checklist anti "cara de IA" e portão de marca (Passo 5) | referência inteira |
| Passo 5, parágrafo "rode as duas passadas de `reference/13`" e "some o checklist de `reference/10`" | Revisão final de humanização e de canal | `SKILL.md` |
| 4 linhas da tabela de referências (10 a 13) | Roteamento para as referências acima | `SKILL.md` |
| Descrição ampliada ("e as peças do mesmo funil: anúncio, e-mail e WhatsApp") | Gatilho para pedidos de canal, que dependiam da `reference/10` | `SKILL.md` (voltou ao texto original) |
| Seção "Brasil: CDC, CONAR, Hotmart e o que a Meta derruba em infoproduto" (8 itens) + 2 caminhos do cofre + nota de fonte | Compliance brasileiro, sintetizado do kit | `reference/09-ad-compliance.md` (voltou ao original MIT) |
| Bloco "Low ticket no Brasil" | Ponteiro para a `reference/12` | `reference/05-offer-and-value.md` |
| 6 linhas da tabela do cofre (`Base-Funis-DR/...`) + "Marcadores do kit [F] [I] [H] [R]" | Consulta ao kit | `SKILL.md` |
| `Metodologia/Funil-VSL-...` (aulas e transcrições de curso pago) | Consulta às aulas | `SKILL.md` |

**Ficou**, por ser lei pública e não conteúdo do kit: a nota de 2 linhas em `reference/05` dizendo que no Brasil vale o arrependimento de 7 dias (CDC art. 49) e a garantia mínima de 7 dias da Hotmart.

## Tarefa futura

- [x] **`reference/09-ad-compliance.md`, seção Brasil** reescrita do zero em 22/10/2027 a partir de CDC, Decreto 7.962/2013, CONAR, DL 986/1969 e Lei 9.294/1996 (textos conferidos na fonte). Agora é usada só no modo REVISÃO (Passo 6). Falta: regras da Hotmart e texto da RDC 243/2018 da Anvisa.
- [ ] (original) Sem usar o kit removido. Fontes primárias: Código de Defesa do Consumidor (arts. 30, 38 e 49), Decreto 7.962/2013, Código do CONAR, política de uso e termos da Hotmart, políticas de publicidade da Meta.

## Outras mudanças nesta cópia

- Caminhos da máquina do dono removidos (raiz do cofre e `Plugins : Skills/...`).
- "o Thales detesta esses traços" virou regra impessoal (`SKILL.md`, `README.md`, `checklists/qa-review.md`). O crédito ao autor continua no `LICENSE`.
- Caminho do Windows do autor no `README.md` trocado por `%USERPROFILE%`.
- Travessões trocados por vírgula ou dois-pontos.
- `LICENSE` (MIT, Thales Holleben) mantido sem alteração.

## Programas e chaves

Nenhum. Só texto em Markdown (e `intake/form.html`, que roda no navegador).
