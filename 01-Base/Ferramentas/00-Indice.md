---
tipo: indice
area: ferramentas
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Acervo de ferramentas grátis

25 ferramentas de código aberto para quem faz marketing com IA: skills e conectores para o Claude, design de página, vídeo, voz, transcrição e automação. Todas tiveram a licença conferida no repositório original em 22/10/2027.

**Como usar:** abra a nota da ferramenta, leia "Para quem serve" e cole o **pedido pronto** no Claude, dentro do cofre. O Arquiteto mostra o que vai instalar e onde, e só instala com o seu ok (instalar mexe fora do cofre, por isso ele sempre pede).

> **Antes de instalar, veja se já tem.** Algumas destas já vêm dentro das skills do cofre e funcionam sem você fazer nada: Design Unleashed, UX Unleashed e Chrome DevTools MCP (pagina-foda), HyperFrames (estudio-video), Whisper e yt-dlp (video-to-text). A nota de cada uma diz isso.

## Skills e conectores (MCPs) para o Claude

| Ferramenta | O que resolve | Licença |
|---|---|---|
| [[Skills-Oficiais-Anthropic]] | pacote oficial de skills (criar skill, design de interface, identidade de marca, construir MCP) | Apache-2.0 por skill (docx, pdf, pptx e xlsx ficam de fora: não são abertas) |
| [[Find-Skills]] | acha e instala outras skills por busca | MIT |
| [[Human-Unleashed]] | tira os vícios de texto com cara de IA | MIT |
| [[Marketing-Unleashed]] | skills de marketing (copy, SEO, CRO, e-mail, lançamento) | MIT |
| [[Instagram-Agent-Skill]] | Reels, legenda, carrossel e nota de gancho antes de gravar | MIT |
| [[Trend-Unleashed]] | pesquisa o que se falou de um tema nos últimos 30 dias | MIT |
| [[Claude-Mem]] | memória entre sessões no Claude Code | Apache-2.0 |
| [[Playwright-MCP]] | o Claude navega e testa páginas sozinho | Apache-2.0 |
| [[Chrome-DevTools-MCP]] | o Claude olha a página no Chrome, lê erros e mede | Apache-2.0 |
| [[MCP-Servers-Oficiais]] | conectores de referência (arquivos, memória, busca na web) | Apache-2.0 (parte antiga em MIT) |

## Design e páginas

| Ferramenta | O que resolve | Licença |
|---|---|---|
| [[Design-Unleashed]] | direção visual e detector de "cara de IA" | Apache-2.0 |
| [[UX-Unleashed]] | regras de UX, ordem de seções e guia de componentes | MIT |
| [[Design-MD-Unleashed]] | DESIGN.md de grandes marcas para estudar método | MIT |
| [[Taste-Unleashed]] | gosto visual: evita o layout genérico | MIT |
| [[Skills-Emil-Kowalski]] | movimento e animação de interface com acabamento | MIT |
| [[Screenshot-to-Code]] | print ou vídeo de uma tela vira código | MIT |

## Vídeo, voz e transcrição

| Ferramenta | O que resolve | Licença |
|---|---|---|
| [[HyperFrames]] | vídeo animado escrito em HTML | Apache-2.0 |
| [[OpenCut]] | editor de vídeo aberto, no navegador | MIT |
| [[Whisper]] | transcrição de áudio e vídeo no seu computador | MIT |
| [[yt-dlp]] | baixa vídeo do seu canal ou que você tem direito de usar | Unlicense |
| [[Voicebox]] | voz e narração geradas no seu computador | MIT |
| [[Handy]] | ditado por voz no computador, sem internet | MIT |
| [[Montage-Unleashed]] ⚠ | monta vídeo automaticamente a partir de roteiro | **AGPL-3.0** (instalar à parte) |

## Automação e dados

| Ferramenta | O que resolve | Licença |
|---|---|---|
| [[Activepieces]] | automações entre apps (alternativa aberta ao Zapier) | MIT no núcleo |
| [[Scrapling]] | coleta dados públicos de sites | BSD-3-Clause |

---

## ⚠ Sobre a licença AGPL (Montage Unleashed)

A AGPL-3.0 é uma licença aberta, mas com uma regra a mais: se você **modificar** o programa e oferecê-lo **como serviço** para outras pessoas (pela internet, por exemplo), precisa abrir o código modificado. Usar no seu computador para os seus vídeos não tem essa obrigação.

Por isso: **instale o Montage Unleashed à parte, numa pasta só dele, e não misture o código com as skills do cofre.** As skills do cofre não usam nada dele.

## Uso responsável

Scrapling, Instagram Agent Skill e yt-dlp mexem com conteúdo e dados de outras pessoas ou plataformas. Cada nota traz o aviso: respeite os termos de uso da plataforma, use só conteúdo que você tem direito de usar e lembre que dado de pessoa (nome, contato, perfil) cai na LGPD.

## Licenças em uma linha

- **MIT, Apache-2.0, BSD-3-Clause, Unlicense:** pode usar, modificar e usar em trabalho pago. Peça mínima: manter o aviso de copyright e a licença junto do código, se redistribuir.
- **AGPL-3.0:** pode usar à vontade; se modificar e oferecer como serviço, abre o código.

Fonte de cada licença: o arquivo LICENSE no repositório original (link no fim de cada nota).
