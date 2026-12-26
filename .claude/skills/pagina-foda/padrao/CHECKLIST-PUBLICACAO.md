# Checklist de publicação

> Usado na etapa final da skill ("Publicar e conferir no ar"), que **só roda com o ok explícito do usuário**. Publicar é ação dele: você prepara, confere e mostra; ele manda subir. O ok vale para aquela publicação; uma nova pede outro ok.
>
> Copie para a pasta da página como `checklist-publicacao.md`, marque item a item e guarde com a data. Item que não se aplica: "n/a" com o motivo.
>
> Página: [URL] · Versão: [site-versao] · Data: [DD/MM/AAAA]

## Antes de publicar (no servidor local)

**Texto e prova**
- [ ] Copy igual à que o usuário mandou (nenhuma palavra mudou sem aval).
- [ ] Zero texto de rascunho no build: `[...]`, `TODO`, `A CONFIRMAR`, `PROVA PENDENTE`, lorem. Procure por script:
  ```sh
  grep -rn -E "\[[A-ZÀ-Ú @#]{3,}\]|TODO|A CONFIRMAR|PROVA PENDENTE|lorem" app components lib public
  ```
  Marcador `[...]` que sobrar não sobe: avise o usuário e espere o texto.
- [ ] Zero sobra de modelo e sinal de texto de IA que seja seu (rótulos, `alt`, metadados): travessão, e-mail ou domínio de exemplo, "Powered by", logos de exemplo. Procure por script:
  ```sh
  grep -rn -E "—|seu@email|example\.com|exemplo\.com|Powered by|Logo [0-9]" app components lib public
  ```
  Travessão que está na copy do usuário fica (é texto dele); o resto sai. Ver `SINAIS-CARA-DE-IA.md`.
- [ ] Jornada clicável refeita nesta versão: todo botão e link com destino, formulário testado com dado válido e inválido (etapa 6 da skill).
- [ ] Todo número com fonte; prova de terceiro: resposta do dono sobre a autorização anotada (ou a linha "autorização a confirmar por você").
- [ ] Mesmo nome, preço, parcela, garantia e prazo de acesso na página, no FAQ, no `llms.txt`, no JSON-LD e no checkout.
- [ ] Metadados do layout raiz e `lib/site.ts` trocados para este cliente (nada sobrando do modelo).

**Visual e uso**
- [ ] 320, 375, 768, 1024 e 1440 sem rolagem lateral (`document.documentElement.scrollWidth === clientWidth`, medido por script).
- [ ] Zero erro de console.
- [ ] Texto principal visível com o JavaScript desligado.
- [ ] Contraste de 4,5:1 no texto pequeno.
- [ ] Todo botão com destino real: checkout, WhatsApp com `(Página: ...)`, formulário. Nenhum `#` solto (o `CHECKOUT_URL = "#oferta"` do modelo é só para rascunho).

**Blocos travados**
- [ ] Todo bloco que depende de aprovação de terceiro está desligado no `lib/config.ts` e **fora** do HTML gerado (não basta `hidden`).

**Rodapé e legal**
- [ ] Razão social, CNPJ e contato real.
- [ ] Termos de uso e política de privacidade publicados e abrindo.

## Formulário e dados (se a página tiver formulário)

Antes de construir, responda por escrito com o usuário: **para onde vai o dado, quem vê e como o dono fica sabendo.**

- [ ] Formulário curto: só o que vai ser usado (nome, WhatsApp e aceite costumam bastar).
- [ ] **Aviso ao dono** a cada envio (e-mail) e o contato numa lista separada da newsletter.
- [ ] **Aceite e privacidade (LGPD):** a resposta do dono está na ficha da marca (se ainda não está, pergunte uma vez, na configuração, se ele quer caixa de aceite com a finalidade e link da política de privacidade no formulário, e anote na ficha, o `CLAUDE.md` da marca) e a página a segue. Se ele quis: registre qual versão do texto a pessoa aceitou.
- [ ] **`public/` é URL aberta**, mesmo sem link. Dado de pessoa nunca vai para `public/` nem para um JSON importado por componente (vira JavaScript público no build). Confira o build:
  ```sh
  grep -rEo "[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}" out deploy 2>/dev/null | sort -u
  ```
- [ ] **Banco (Supabase ou outro):** regra de acesso por linha (RLS) ligada em toda tabela. Teste de "não vazou" com um caso espelho que prova que o teste enxerga o vazamento quando ele existe.
- [ ] E-mail de login ou de "esqueci a senha" testado com um endereço **de fora** da equipe (sem SMTP próprio, alguns serviços só entregam para a equipe).
- [ ] Redirecionamento depois do envio com **URL absoluta**.
- [ ] Acesso pago decidido no servidor, nunca por campo que o navegador manda.
- [ ] Um envio de teste chegou ao banco, ao aviso do dono e à lista; depois, apagado ou marcado como teste.

## Domínio e DNS

- [ ] **Antes de comprar, busque o nome** no mesmo mercado e cidade (e no INPI, se for marca nova).
- [ ] **Domínio no nome do dono do negócio**, com acesso de administrador para quem constrói. Nunca o domínio do cliente na conta de outra pessoa.
- [ ] `.com.br` para público brasileiro; mesmo nome do perfil das redes.
- [ ] **DNS apontando** raiz e `www` para o Cloudflare Pages (Custom domains no painel; CNAME no registrador, como em `PUBLICAR.md`). **Não use o "redirecionamento de domínio" do registrador**: ele leva só a página inicial.
- [ ] **Um domínio principal só.** `www`, domínio antigo e `projeto.pages.dev` redirecionam para ele. Dois domínios servindo o mesmo site dividem métrica e pixel.
- [ ] **Troca definitiva é 301** (ou 308). O 302 é temporário e mantém o endereço antigo no índice. No Cloudflare Pages, `public/_redirects`:
  ```
  https://www.dominio.com.br/*  https://dominio.com.br/:splat  301
  ```
  Ou uma regra de redirecionamento no painel do Cloudflare. Se a plataforma só fizer 302, o canonical absoluto no destino resolve.
- [ ] Transferência entre registradores: domínio que mudou há menos de 60 dias fica travado. Confira antes de prometer prazo.
- [ ] Senha de registrador e de rede social não circula por chat nem WhatsApp. Peça acesso por convite no painel.

## No dia de ir ao ar

- [ ] Robots `index,follow` na página pública; `noindex` mantido nas privadas e variantes.
- [ ] `SITE_URL` (ou `NEXT_PUBLIC_SITE_URL`) com o domínio oficial: canonical, og:url e og:image absolutos nele.
- [ ] og:image abre como imagem (1200×630).
- [ ] Sitemap só com o que indexa; robots.txt liberando os robôs desejados; `llms.txt` atualizado.
- [ ] JSON-LD validado.
- [ ] Pixel e analytics com os IDs da conta **do dono**, carregando só depois do aceite (ver `MEDICAO.md`).
- [ ] UTM de teste chega ao checkout; o evento aparece em tempo real.
- [ ] Meta tag de verificação de domínio da Meta no head (se anunciar na Meta).
- [ ] **Meta `site-versao` com data e número desta publicação.** No Next, em `metadata.other`:
  ```ts
  other: { "site-versao": "2027-10-21.3" },
  ```
  Suba o número a cada publicação. Sem isso, uma mudança que não altera texto visível é indistinguível da anterior.

## Publicar (só com o ok do usuário)

Mostre ao usuário: o que vai subir, para qual endereço, a versão, e os itens "n/a" ou pendentes. Espere o "pode publicar". Então rode o comando do `PUBLICAR.md` do modelo (Cloudflare Pages). **Build e commit não são site no ar**: falta o deploy, e o deploy só conta conferido no endereço final.

## Depois de publicar

Espere um pouco e confira **pelo endereço final, sem cookie**:

```sh
python3 <SKILL>/padrao/ferramentas/confere_publicacao.py https://dominio.com.br/ \
  --deve-indexar --esperado "frase que só existe na versão nova" --versao-meta site-versao

python3 <SKILL>/padrao/ferramentas/confere_publicacao.py https://dominio.com.br/b --privada
```

- `--esperado` prova **qual versão** está servida. Use uma frase que mudou nesta publicação (pode repetir o parâmetro).
- `--versao-meta site-versao` mostra o número carimbado.
- Sai com código 1 se achar erro: corrija e confira de novo antes de dizer que está no ar.
- Se o `curl` já vê a versão nova e o navegador não, é cache ou cookie de deploy: espere e confira pelo mesmo navegador que vai medir.

- [ ] `confere_publicacao.py` sem erro na pública (`--deve-indexar`) e nas privadas (`--privada`).
- [ ] Aberto no celular de verdade, fora do Wi-Fi do escritório; todos os botões clicados.
- [ ] Jornada inteira feita uma vez. Se houver checkout, sugira ao dono uma compra real com reembolso (a primeira compra real costuma achar o que o teste por partes não acha). Quem compra é ele.
- [ ] Envios de teste apagados ou marcados.
- [ ] Sugira ao dono enviar o sitemap no Search Console e no Bing Webmaster Tools, e marcar a leitura de resultado em 7 e 30 dias.
