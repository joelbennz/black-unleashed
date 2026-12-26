# Exemplo · página da Talk Unleashed IA

**Isto é um exemplo, não uma regra.** É o case real da Talk Unleashed IA: uma página de venda no ar, feita no nível do padrão desta skill (`../../padrao/PLAYBOOK.md`). Serve para três coisas:

1. **Calibrar o nível:** abra os `prints/` (celular e computador) para ver onde a barra está.
2. **Mostrar como se preenche** o `PRODUCT.md` e o `DESIGN.md` de um projeto (formato do design-unleashed).
3. **Ponto de partida de código, se ajudar:** componentes como diagramas animados, interatividade, vidro e SEO/GEO já resolvidos.

Ao vivo: https://talkunleashed-v4.pages.dev (versão 6, `modelo-v6/`) e https://talkunleashed.pages.dev (versão 3, `modelo-v3/`). Versões do topo em `/b` e `/c`.

## O que tem aqui

| Pasta ou arquivo | O que é |
|---|---|
| `modelo-v6/` | A versão mais nova (temas de seção, vidro com disciplina Apple, interatividade, efeitos da biblioteca, SEO/GEO) |
| `modelo-v3/` | A versão anterior, para comparação (`README.md` explica onde está cada coisa) |
| `DESIGN.md` | O sistema visual desta marca (cores, tipografia, ícones, animações) |
| `PRODUCT.md` | O briefing da página no formato do design-unleashed |
| `prints/` | Como a página ficou no celular e no computador |

## Se for usar o código

- Copie a pasta para o projeto novo e rode `npm install` e `npm run dev -- -p 3100`.
- Troque **tudo** o que é da marca: copy, nome, cores, logo, imagens, `app/layout.tsx` (metadados), `lib/site.ts` (nome, endereço, fundador), `components/landing/jsonld.tsx`, `public/llms.txt` e o domínio.
- A copy do exemplo é a real da Talk Unleashed, com a história, a foto e os números do fundador. Na página nova, nada disso entra: a copy é sempre a do usuário, literal.
- Para publicar, siga `../../padrao/PUBLICAR.md`.
