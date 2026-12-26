# SEO e GEO

> **A base de toda página** (o exemplo em `../exemplos/talk-unleashed/modelo-v6/` já traz pronta): metadados no `layout.tsx`, canônico, Open Graph 1200×630, JSON-LD (`components/landing/jsonld.tsx`), `robots.ts` liberando os robôs de IA, `sitemap.ts`, `public/llms.txt` e `noindex` nas variantes `/b` e `/c`. **Isso continua sendo a base.** Este arquivo é o que falta conferir por cima.
>
> SEO é aparecer no Google e no Bing. GEO é ser lido e citado por ChatGPT, Claude, Gemini e Perplexity. Os dois começam no HTML que o servidor entrega, lido por um robô que muitas vezes não roda JavaScript.

## 1. Title e textos

- **Title com serviço e lugar**, ou com o que o produto faz: "[Serviço] em [cidade] | [Nome]". Para produto digital: "[Nome] · [o que faz, nas palavras que o público busca]".
- **Confira os metadados do layout raiz**, não só os da página: `siteName`, `applicationName`, `description` e o JSON-LD global também são lidos. Copiar o exemplo e esquecer o layout faz o Google ler o nome do exemplo ("Talk Unleashed IA") no site do cliente.
- **A palavra que o público busca precisa aparecer na página.** Landing que converte costuma ter zero ocorrência do nome técnico do problema. Se faltar, **não mude a copy**: proponha a troca numa lista de "mudanças para confirmar", com o motivo.
- **Um h1 por página**, com a palavra principal.
- Landing de conversão é para o tráfego pago. Para busca, **uma página por tema** (serviço, dúvida). Ofereça isso como próximo passo, não faça sem pedido.

## 2. Robots: uma meta só, no servidor

- **Uma única meta robots por página.** Com duas (a do layout e a da rota), o buscador obedece à mais restritiva. No Next a rota substitui a do layout, mas confira por `curl`:
  ```sh
  curl -s https://dominio/ | grep -io '<meta name="robots"[^>]*>'
  ```
- **Noindex no HTML ou no cabeçalho, nunca por JavaScript.** Mexer no robots num componente cliente não muda o que o robô leu no HTML cru. No Next, sempre via `metadata` (renderizado no build).
- **Bloquear no `robots.txt` impede o robô de ler o `noindex`.** Para tirar uma página do índice, deixe ler e marque `noindex`. Atenção: o `robots.ts` do v6 tem `disallow: ["/b", "/c"]` **e** as rotas têm `noindex`. Em projeto novo, prefira tirar o `disallow` e manter só o `noindex`.
- **Cabeçalho `X-Robots-Tag` no Cloudflare Pages:** arquivo `public/_headers` (vai para a raiz do export):
  ```
  /b/*
    X-Robots-Tag: noindex, nofollow, noarchive
  /proposta/*
    X-Robots-Tag: noindex, nofollow, noarchive, nosnippet
  ```

## 3. Escondido não é trava

- **`hidden`, `display: none` ou bloco desligado por CSS continua no HTML**, legível por qualquer robô e por quem abre o código-fonte. Endereço que ainda não foi aprovado, registro profissional, nome de terceiro, garantia que não existe no checkout: **fora do HTML publicado**.
- No modelo Next: interruptor no `lib/config.ts` e `{TRAVA_X && <Bloco />}` no componente de servidor. Desligado, o bloco não é renderizado no build.
- Se algum bloco usar o atributo `hidden`, garanta `[hidden] { display: none !important; }` no `globals.css`. Sem isso, um bloco com `display: grid` ignora o `hidden`.
- **Noindex não é senha.** Quem tem o link abre. Dado sensível pede senha conferida no servidor, sem o conteúdo no HTML antes dela.

## 4. Privado por padrão

Para site com várias rotas (proposta, área do cliente, obrigado, variantes de teste):
- Uma **lista do que pode indexar** (por exemplo, só `/` e uma página de serviço). Todo o resto sai com `noindex, nofollow, noarchive, nosnippet`, `X-Robots-Tag`, fora do sitemap e do `llms.txt`, sem canonical para si, sem JSON-LD de conteúdo.
- **og:image neutra** em toda rota privada. Sem og:image, algumas plataformas injetam um print automático da tela, e esse print pode ter dado pessoal.
- `sitemap.ts` lista só o que indexa (obrigado, painel, proposta e rascunho ficam fora).
- Texto novo nasce rascunho (noindex, fora do sitemap e do `llms.txt`) e só vira público depois da revisão do dono.

## 5. Dados estruturados válidos

O `jsonld.tsx` do v6 usa Organization, Person, SoftwareApplication+Offer, FAQPage e WebPage. Ao adaptar:
- **Tipo certo para o negócio:** `Organization` (produto digital, serviço online), `LocalBusiness` (atende num endereço), `Person` (profissional), `Physician` e `MedicalClinic` (saúde), `Product`/`Offer`, `FAQPage`, `Article`. Sem endereço de atendimento, não use `LocalBusiness`.
- **Valor inválido é ignorado em silêncio.** Confira cada valor de lista (especialidade, categoria) contra a lista do schema.org.
- **Nada que a página não mostra:** avaliação, preço, endereço, número de alunos. Se não está visível, não vai no JSON-LD.
- `sameAs` com os perfis oficiais (Instagram, LinkedIn, diretório do setor): é o que liga o site à mesma entidade.
- Validar em validator.schema.org e no Teste de resultados avançados do Google. Diga ao usuário que esse passo é dele ou peça para abrir no navegador.

## 6. Entidade e consistência

O buscador e a IA juntam as peças por consistência:
- **O mesmo nome em todo lugar:** domínio, perfil das redes, title, JSON-LD, `llms.txt`, diretórios. Repita o nome que o público já conhece (o do Instagram).
- **Contato e endereço iguais** no site, no Google Business Profile e nos diretórios.
- **Uma alegação, um número, uma fonte**, iguais na página, no `llms.txt` e no JSON-LD.
- Em saúde e finanças: quem escreve, quem revisa, data da revisão.

## 7. llms.txt e robôs de IA

- `public/llms.txt`: Markdown com o que é, para quem, a oferta, as perguntas frequentes e as páginas principais (o do v6 é o formato). **Só fatos que estão na página**, sem número sem fonte, sem rota privada.
- Robôs de IA liberados no `robots.ts` (o v6 já lista `GPTBot`, `OAI-SearchBot`, `ChatGPT-User`, `ClaudeBot`, `Claude-SearchBot`, `PerplexityBot`, `Google-Extended`, `Applebot-Extended`, `CCBot`). Se o dono **não** quiser ser lido por IA, é ali que se bloqueia; pergunte, não decida.
- `ferramentas/confere_publicacao.py` mostra quais robôs de IA estão bloqueados para a URL.
- GEO na prática (sugira ao dono, mensal): perguntar aos assistentes o que o cliente dele perguntaria ("quem faz [serviço] em [cidade]") e anotar quem aparece. Tráfego de IA aparece no analytics como referência de `chatgpt.com`, `perplexity.ai`.

## 8. Velocidade que conta para SEO

- Imagem do topo com `priority` no `next/image` (ou `fetchpriority="high"`), variação menor para o celular (`sizes`), `width` e `height` em toda imagem, `loading="lazy"` abaixo da dobra, WebP.
- Canvas e shader pesados contam: no máximo 1 ou 2 por página (já é regra do `PLAYBOOK.md`).

## 9. Conferência rápida

```sh
python3 <SKILL>/padrao/ferramentas/analisa_lp.py http://localhost:3000            # o que está no HTML cru
node <SKILL>/padrao/ferramentas/captura_pagina.js http://localhost:3000 capturas/meu meu --so-mobile --sem-js   # como o robô sem JS vê
```

Se o texto principal sumir no `--sem-js`, a copy está sendo montada só no cliente: mova para componente de servidor.

- [ ] Title com serviço e lugar (ou o que o produto faz); description; **uma** meta robots.
- [ ] Metadados do layout raiz trocados para o cliente (nome, descrição, JSON-LD global).
- [ ] Canonical e og:image absolutos no domínio oficial; og:image abre.
- [ ] Texto principal no HTML cru.
- [ ] JSON-LD do tipo certo, só com o que a página mostra.
- [ ] Sitemap só com o que indexa; rotas privadas com noindex, `_headers` e og:image neutra.
- [ ] Nenhuma trava com `hidden`: o que não pode ser lido está fora do HTML.
- [ ] `llms.txt` com os fatos da página e nada de rota privada.
