# Publicar (Cloudflare Pages, grátis)

Só com o ok explícito do usuário (etapa 9 do `SKILL.md`). Rode dentro da pasta da página (num cofre: `<gemea_dir>/codigo/<projeto>/`, fora do cofre). Gere a versão estática e suba (troque `NOME-DO-PROJETO`):

```bash
STATIC_EXPORT=1 NEXT_DIST_DIR=deploy npx next build
npx wrangler@3 pages deploy deploy --project-name NOME-DO-PROJETO --branch main --commit-dirty=true
```

Na primeira vez o `wrangler` abre o navegador para você entrar na conta Cloudflare e cria o projeto. Sai um link `NOME-DO-PROJETO.pages.dev` para mandar ao time.

Domínio próprio: Cloudflare › Pages › projeto › Custom domains, e no registro do domínio um CNAME `subdominio` → `NOME-DO-PROJETO.pages.dev`.
