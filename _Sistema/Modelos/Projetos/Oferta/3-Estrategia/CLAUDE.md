# 3-Estrategia

O coração do projeto. Todo agente lê antes de criar.

```
3-Estrategia/
├── COP-<Produto>.md      ← uma por produto da escada (principal, upsell, downsell)
├── Angulos.md            ← os ângulos de venda tirados das COPs; alimenta os criativos
├── Rastreamento/         ← vale para TODOS os funis do projeto
│   ├── Pixel-e-Eventos.md
│   ├── Padrao-de-UTM.md
│   └── Links.md
└── Funis/<funil>/        ← um por funil (molde em _Sistema/Modelos/Projetos/Funil/)
```

## Regras
- **Uma COP por produto.** Bloco A = a marca do produto (herda da `Marca/Ficha-DNA.md` do negócio, não contradiz). Bloco B = a oferta. Quem faz: Copy de Oferta. Não existe outro arquivo de "oferta e copy": tudo o que é do produto mora na COP.
- **Rastreamento é do projeto, não do funil.** Pixel, eventos e padrão de UTM valem para todos os funis.
- **Links:** até ~100 linhas e sem conta, tudo em `Rastreamento/Links.md`. Passou disso, ou o tráfego roda com número diário: a planilha completa (modelo na skill do Tráfego) e o `Links.md` aponta para ela. **Todo arquivo de fora do cofre tem ponteiro aqui.**
- **Vivo × peça:** o que roda e é ajustado (agente, régua de recuperação, página no ar) mora no funil. A peça que vai ao ar e termina (um anúncio, um e-mail avulso) mora em `4-Entregas/`.
- Funil que mudou de desenho: o antigo vai para `_Arquivo/3-Estrategia/Funis/<funil>-AAAA-MM/`.
