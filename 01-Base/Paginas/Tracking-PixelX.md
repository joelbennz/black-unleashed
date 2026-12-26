---
tipo: base
departamento: pagina
status: aprovado
origem: pesquisa pixelx.app
criado: 2027-10-23
atualizado: 2027-10-23
---

# Tracking · Pixel X

> Ferramenta de tracking opcional (paga, da Pixel X). Se você usar, siga o fluxo abaixo; a documentação completa fica dentro do painel da Pixel X.

## O que é

Plataforma brasileira que liga origem do clique, comportamento na página, lead, checkout e venda aprovada, e manda os eventos pelo navegador e pelo servidor para as plataformas de anúncio. Promete dispensar GTM Server. Não garante ROAS: melhora o dado que chega às plataformas.

## O que tem

- **Super Pixel:** o script que vai na página e captura os eventos.
- **Eventos navegador + servidor.**
- **Origem preservada** entre páginas, domínios e checkout; links rastreados.
- **Jornada de leads**, conversões comportamentais (clique, página, tempo), testes A/B.
- **Saúde do tracking** e análise de vendas (bruto, taxas, reembolso, líquido).
- **Integrações:** Hotmart, Kiwify, Eduzz, Monetizze, Braip, Cakto, Kirvano, Greenn, Guru, Hubla, Ticto, Lastlink, PerfectPay, Yampi, Cartpanda e outras; Make, n8n, Zapier e webhooks.
- **MCP Pixel X** e API, documentados só dentro do painel (`dash.pixelx.app`). Não inventar endpoint nem ferramenta.

## Instalação (fluxo deles)

1. Criar o projeto no painel.
2. Definir o domínio.
3. Instalar o Super Pixel na página.
4. Validar o primeiro evento real.

Requisitos: acesso ao domínio, ao site, à conta de anúncios e ao checkout. Todo plano tem uma call de implantação.

## Planos (site, out/2027)

Unique R$199,90 (1 projeto) · Advanced R$399,90 (5) · Agency R$799,90 (15). A conta é sua, criada no site da Pixel X.

## Divisão de trabalho

- **Agente Página:** cria a página, sobe, deixa rápida e instala o Super Pixel conforme o padrão que o dono definir. Confere no navegador que o evento dispara.
- **Agente Dev:** integração de checkout e funil (Hotmart, Kiwify etc.), caso a caso: investiga o checkout e a ação e propõe a estratégia.

## Pendente (quando a conta sair)

- Trecho exato do Super Pixel e onde colocar (head, GTM?).
- Lista de eventos padrão e nomes.
- Como conectar o MCP Pixel X no Claude Code.
- Padrão da agência: quais eventos em cada tipo de página (VSL, captura, obrigado).

## Links

- https://pixelx.app/
- https://pixelx.app/desenvolvedores
- https://pixelx.app/dash-bc (base de conhecimento)
- https://dash.pixelx.app/docs/api/ (precisa de login)
