# Modelo · página da Talk Unleashed IA

Exemplo de página no nível do padrão (versão 3). A versão mais nova está em `../modelo-v6/`.

Pode servir de **ponto de partida de código** para páginas novas: copie a pasta e troque tudo o que é da marca (copy, nome, cores, logo, imagens, metadados em `app/layout.tsx` e `lib/site.ts`, domínio).

## Rodar

```bash
npm install
npm run dev -- -p 3100
```

Abra http://localhost:3100 (versões do topo em `/b` e `/c`).

## Onde está cada coisa

- `app/globals.css`: cores, fundos ameixa (`plum-*`), palavra em degradê (`.grad-word`), card aceso (`.lit`), card que acende (`.glow-card`), filete entre dobras (`.seam`).
- `components/landing/deck.tsx`: ícones de traço (grade 48), o nó com brilho (`Node`), a palavra em degradê (`G`), a etiqueta (`Pill`).
- `components/landing/diagrams.tsx`: os diagramas animados (HeroOrbit, Hub, HowFlow/HowCycle, Trio, CreatorAnim, WatcherAnim, OracleAnim, FractalArt, NewsArt, Crossroads).
- `components/landing/hero.tsx` e `sections.tsx`: as 18 dobras.
- `lib/config.ts`: link do checkout, @ do Instagram, variante da dor.
- `PUBLICAR.md`: como subir no Cloudflare Pages.
