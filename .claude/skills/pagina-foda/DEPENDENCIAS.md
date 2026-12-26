# DEPENDENCIAS.md · pagina-foda

## Notas do cofre que a skill lê

A copy aprovada da página, em `4-Entregas/Paginas/`, e a COP do produto (`3-Estrategia/COP-<Produto>.md`), sem a qual a página não sai. A skill trabalha na pasta da página e escreve lá o `PRODUCT.md`, o `DESIGN.md`, o código e o `CLAUDE.md` de entrega. Dentro de um cofre, a pasta da página fica fora dele, em `<gemea_dir>/codigo/<projeto>/` (pasta de mídia); no cofre a skill grava só a especificação e a URL, em `3-Estrategia/Funis/<funil>/Paginas/<pagina>.md` (definido no topo do `SKILL.md`).

**Para a Sprint 2 (ligar ao cofre do aluno):** dá para ligar a skill à base de copy (por exemplo, ler a copy aprovada da página direto do cofre) e gravar o `PRODUCT.md` do projeto numa nota. Hoje não faz isso.

## Outras skills que ela chama

Ficam em `<SKILLS>` (neste cofre, `.claude/skills`). O kit `kit-pagina-foda` já distribui as que têm licença livre.

| Skill | Para quê | Licença |
|---|---|---|
| `design-unleashed` | Direção visual, `PRODUCT.md`/`DESIGN.md`, detector de "cara de IA", critique e polish | Apache 2.0 |
| `ux-unleashed` | Ordem das seções, regras de UX, guia do shadcn (`scripts/search.py`) | MIT |
| `frontend-design` | Reserva, se o design-unleashed falhar | Apache 2.0 |
| `web-interface-guidelines` | Auditoria técnica final | ver a skill |
| `apple-design` | Revisão final com as 5 lentes | **sem licença de redistribuição**: o aluno instala pelo repositório do autor |
| `apple-hig-designer` | Tokens de movimento e toque | MIT |
| `apple-design-skill` | Diretrizes da Apple para consulta | Apache 2.0 |

## Conectores (MCP)

| Conector | Para quê | Obrigatório? |
|---|---|---|
| shadcn MCP | Componentes prontos | recomendado |
| Chrome DevTools MCP | Conferir a página no navegador | recomendado (sem ele, usa o navegador embutido) |
| Magnific | Imagens (gasta créditos; só com ok do usuário) | opcional |
| Magic MCP | Efeitos de destaque | opcional |

## Programas

Node.js (LTS), Python 3, `pillow` (só para `tira_pagina.py`), `puppeteer-core` com Google Chrome (só para os scripts `.js`), Next.js (criado por projeto), `wrangler` via `npx` para publicar no Cloudflare Pages.

## Chaves e contas

Nenhuma chave obrigatória. Para publicar: conta grátis no Cloudflare (o `wrangler` pede login no navegador). Para medição: ID do pixel (público, vai no `lib/config.ts`) e token da API de Conversões da Meta (variável de ambiente no painel do Cloudflare, nunca no código).

## O que mudou em relação à versão original

- **Talk Unleashed virou exemplo.** O código (`modelo-talk-unleashed-v6/` e `modelo-talk-unleashed/`), o `DESIGN.md`, o `PRODUCT.md` e os `prints/` saíram de `padrao/` e foram para `exemplos/talk-unleashed/` (pastas renomeadas para `modelo-v6/` e `modelo-v3/`), com um `README.md` que diz "exemplo, não regra".
- `SKILL.md`, `PLAYBOOK.md`, `LENTES-APPLE.md`, `SEO-GEO.md` e `animacoes/README.md`: as frases que faziam da Talk Unleashed a regra ("comece por ela", "a referência é a página da Talk Unleashed", "no padrão: preto #0b0c12", "o favorito do dono") viraram regra genérica + "exemplo". O `PLAYBOOK` citava um `modelo-talk-unleashed-v4/` que não existia; agora aponta para o `modelo-v6/`.
- **Caminhos:** os caminhos fixos viraram `<SKILL>/...` e `<SKILLS>/...` (explicado no topo do `SKILL.md`), porque a skill pode ser instalada em outro lugar (por exemplo, enviada em Configurações > Skills).
- Novo `padrao/PUBLICAR.md` genérico. O `PUBLICAR.md` do exemplo v6, que tinha a conta, a pasta e o domínio do dono, foi trocado pela versão genérica.
- `exemplos/talk-unleashed/PRODUCT.md`: saíram as pendências internas do dono, links privados, o nome da pasta do logo e o nome interno do demo. `DESIGN.md`: o nome da apresentação de referência virou "apresentação de negócio da marca". O comentário de ajustes no `lib/config.ts` passou a falar em "o dono da página".
- Travessões trocados nos `.md` e nas páginas de demonstração das animações (`.html`).

## Decidido

- **O exemplo é o case real do dono (21/10/2027):** a copy da Talk Unleashed fica com a história do dono; no pacote público, a foto, o extrato e o número de resultado saíram e viraram marcador, preços, "Fractal de Vendas" e os endereços ao vivo, sempre dentro de `exemplos/talk-unleashed/` e marcada como exemplo. Não trocar por marcador.
