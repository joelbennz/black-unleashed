# Ferramentas do Espião

Ordem de preferência: a ferramenta oficial ou o MCP primeiro, a busca na web depois, o navegador por último.

## Anúncios

| Fonte | Ferramenta | Como |
|---|---|---|
| Meta (Facebook e Instagram) | MCP Meta, `ads_library_search` | `search_terms` (palavra do nicho ou nome da marca), `countries: ["BR"]`, `ad_active_status: "ACTIVE"`, `limit` até 50. Depois filtre por `page_ids` do player. Guarde o `ad_snapshot_url`. Não use para raspar a biblioteca em massa. |
| Google e YouTube | MCP `google-ads-transparency` | Sem chave, grátis. Busque pelo domínio do concorrente; compare domínios; puxe criativos. Se o nome do anunciante não bate com o domínio, não atribua os anúncios a ele (a ferramenta avisa). |
| TikTok | Busca na web + navegador no TikTok Creative Center (público) | Ainda sem MCP grátis instalado. |

Se o MCP Meta não aparecer para você: busque `"<nome do player>" site:facebook.com/ads/library`, procure o pixel (`fbq(`) no HTML da página e anote "biblioteca Meta indisponível neste ambiente".

## Busca na web (sempre disponível)

- **Páginas com anúncio Meta:** `intext:"Este site não faz parte do Facebook" <palavra>` e a versão em inglês `intext:"This site is not a part of the Facebook" <palavra>`.
- **Checkouts indexados (produto ativo):** `site:pay.kiwify.com.br <palavra>`, `site:pay.hotmart.com <palavra>`, `site:go.hotmart.com <palavra>`, `site:sun.eduzz.com <palavra>`, `site:app.monetizze.com.br <palavra>`.
- **Marketplaces:** `site:hotmart.com <palavra>`, `site:kiwify.com.br <palavra>`, "mais vendidos <nicho> hotmart".
- **Volume pelo avesso:** `site:reclameaqui.com.br "<marca ou produto>"`. Muita reclamação costuma indicar muita venda. Anote o número e a nota.
- **YouTube:** `site:youtube.com "<palavra>"` para canais e vídeos do nicho.
- **Indiretos:** "como <resolver o problema>", "<problema> app", "alternativas para <tipo de produto>".

## Público e linguagem

| Fonte | Ferramenta |
|---|---|
| Reddit | MCP `reddit-mcp-buddy` (sem chave: navegar subreddits e posts). Bom para nicho com público em inglês ou tema universal. |
| Reclame Aqui, YouTube (comentários), Instagram (comentários públicos), grupos abertos, avaliações de marketplace | Busca na web + leitura da página |
| Comentários dos anúncios do concorrente | Snapshot do anúncio no Meta |

## Página e funil

- Ler a página: busca/fetch da URL. Se não renderiza (página em JS), use o navegador (Playwright ou Chrome DevTools MCP) só para ler e tirar print.
- Detectar tracking no HTML: `fbq(` (pixel Meta), `gtag(` ou `AW-` (Google Ads), `ttq` (TikTok), `GTM-` (Tag Manager). Cada um conta como sinal.
- Seguir os botões da página até o checkout, sem preencher nada. Anote cada URL e o que tem em cada etapa.

## Vídeo

Skill `video-to-text`: aceita link do YouTube, Instagram, TikTok, Vimeo e arquivo local. Pede as chaves do Groq (fala) e do Gemini (tela): sem elas, guie a conexão por `.claude/skills/arquiteto/conectar-ferramentas.md` ou siga sem transcrever e diga o que ficou de fora. Lote acima de 10 vídeos: avise no ticket o custo e o limite grátis antes.

## Pago (só com ok do dono no ticket)

Apify (conta da própria pessoa, cobra por uso; a conexão é guiada por `.claude/skills/arquiteto/conectar-ferramentas.md` no primeiro uso). Não estão instalados e não devem ser usados: DataForSEO, Foreplay, Semrush, Similarweb, Ahrefs, Atria.
