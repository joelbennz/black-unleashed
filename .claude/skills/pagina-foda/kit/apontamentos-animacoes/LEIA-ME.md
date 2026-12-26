# Apontamentos `anim:` · efeitos que já são nossos (onda 3 do kit)

Conferido em 08/11/2027. **41 códigos de ficha apontam para 11 efeitos** que já moram em `padrao/animacoes/efeitos/`. Nenhum ganha padrão novo no kit: a gente usa o efeito. Origem dos efeitos: biblioteca do Augusto Fonteboa, sócio do projeto.

## Como usar (4 passos)

1. Cole `padrao/animacoes/base.js` uma vez na página e **chame `readTheme()` (o `base.js` só define, não chama) depois que o `DESIGN.md` virar variáveis**. Ele lê `--ink-rgb` (cor do texto) e `--paper-rgb` (cor do fundo), cada uma no formato `r,g,b` (ex.: `8,76,84`), no `<html>`. Converta `--foreground` e `--background` do `DESIGN.md` para esse formato.
2. Copie do `<style>` de `biblioteca.html` só as classes `.vm-*` da coluna "classes" abaixo.
3. Cole a marcação e o script de `efeitos/NN-nome.html` e ligue com a linha `// ligar:` que está no fim do arquivo.
4. No máximo 1 ou 2 efeitos de canvas (`32`, `33`, `34`) por página; pesam no celular.

## O que foi conferido (11 de 11)

Teste: página nova com `base.js` + as classes + os 11 efeitos, paleta do `DESIGN.md` de teste (tinta verde-petróleo `8,76,84` sobre papel `250,246,236`), Chrome 1000 px, com e sem "reduzir movimento". **Sem erro de console em nenhum.** Atenção ao testar: na `biblioteca.html` as variáveis ficam dentro de `.vm`, que ganha da `:root`; numa página de verdade, ponha `--ink-rgb` e `--paper-rgb` no `:root`.

| Efeito | Cor segue o `DESIGN.md`? | Em "reduzir movimento" | O que fazer |
|---|---|---|---|
| `04-fillText` | texto sim (`--ink-rgb`) | sem erro | — |
| `09-cursor` | sim | sem erro | só computador |
| `15-scramble` | sim | **conferido**: mostra a palavra final | — |
| `16-wordReveal` | sim | **conferido**: texto inteiro visível | — |
| `17-rotWords` | texto sim; **a palavra que troca é laranja fixo** (classe `.vm-rot-list`) | **conferido**: mostra a 1ª palavra | trocar o laranja por `var(--primary)` ao copiar a classe |
| `20-flipList` | sim | sem erro | — |
| `22-morph` | **folhas brancas fixas** (`.vm-morph-sheet`) | sem erro | trocar o branco por `var(--card)` ao copiar |
| `24-infinite` | sim | sem erro | — |
| `32-stars` | **sim** (canvas lê `--ink-rgb`) | não desenha | — |
| `33-shader` | **não**: laranja e violeta fixos | não desenha | trocar `ORANGE` e `VIOLET` do `base.js` pelas cores da página |
| `34-particleText` | **não**: pontos em laranja fixo | **mostra pontos soltos, a palavra não aparece** | antes de usar, escrever versão nossa com o texto legível (arquivo ao lado; não editar o do Augusto) |

"Sem erro" = abriu sem erro de console e sem rolagem horizontal; o estado final em reduzir movimento só foi olhado nos três marcados "conferido".

## Os 41 códigos → efeito

| Código | O que é | Efeito | Classes CSS a copiar |
|---|---|---|---|
| `texto-animado:shining-text` | Textos: shining text | `04-fillText` | `.vm-fill` |
| `texto-animado:highlighter` | Textos: marca-texto · ótimo p/ copy | `04-fillText` | `.vm-fill` |
| `texto-animado:text-scroll-animation` | Textos: text scroll animation | `04-fillText` | `.vm-fill` |
| `texto-animado:hand-writing-text` | Textos: escrita à mão · acolhedor | `04-fillText` | `.vm-fill` |
| `texto-animado:svg-follow-scroll` | Textos: svg follow scroll | `04-fillText` | `.vm-fill` |
| `texto-animado:text-shimmer` | Textos: text shimmer | `04-fillText` | `.vm-fill` |
| `texto-animado:hero-highlight` | Textos: destaque no título | `04-fillText` | `.vm-fill` |
| `texto-animado:magic-text` | Textos: magic text | `04-fillText` | `.vm-fill` |
| `texto-animado:text-color` | Textos: text color | `04-fillText` | `.vm-fill` |
| `texto-animado:animated-underline` | Textos: sublinhado | `04-fillText` | `.vm-fill` |
| `texto-animado:morphing-cursor` | Textos: cursor que vira texto | `09-cursor` | `.vm-cursor-zone`, `.vm-dot`, `.vm-ring` |
| `texto-animado:special-text` | Textos: special text | `15-scramble` | `.vm-scramble` |
| `texto-animado:text-scramble` | Textos: letras embaralhando · tech | `15-scramble` | `.vm-scramble` |
| `texto-animado:text-reveal` | Textos: revela ao rolar | `16-wordReveal` | `.vm-words` |
| `texto-animado:text-effect` | Textos: text effect | `16-wordReveal` | `.vm-words` |
| `texto-animado:text-parallax-content-scroll` | Textos: text parallax content scroll | `16-wordReveal` | `.vm-words` |
| `texto-animado:reveal-text` | Textos: reveal text | `16-wordReveal` | `.vm-words` |
| `texto-animado:layered-text` | Textos: layered text | `16-wordReveal` | `.vm-words` |
| `texto-animado:hero-shutter-text` | Textos: hero shutter text | `16-wordReveal` | `.vm-words` |
| `texto-animado:text-block-animation` | Textos: text block animation | `16-wordReveal` | `.vm-words` |
| `texto-animado:blurred-stagger-text` | Textos: blurred stagger text | `16-wordReveal` | `.vm-words` |
| `texto-animado:text-rotate` | Textos: palavra girando | `17-rotWords` | `.vm-rot`, `.vm-rot-win`, `.vm-rot-list` |
| `texto-animado:typewriter` | Textos: máquina de escrever | `17-rotWords` | `.vm-rot`, `.vm-rot-win`, `.vm-rot-list` |
| `texto-animado:flip-links` | Textos: flip links | `20-flipList` | `.vm-flip-zone`, `.vm-flip-item` |
| `texto-animado:gooey-text-morphing` | Textos: palavra que derrete em outra | `22-morph` | `.vm-morph-*` |
| `texto-animado:infinite-text-marquee` | Textos: faixa de texto | `24-infinite` | `.vm-inf` |
| `fundo:sparkles` | Fundos: brilhos | `32-stars` | `.vm-cv` |
| `fundo:glyph-portal` | Fundos: glyph portal | `32-stars` | `.vm-cv` |
| `fundo:canvas` | Fundos: canvas | `32-stars` | `.vm-cv` |
| `fundo:fluid-particles-background` | Fundos: partículas | `32-stars` | `.vm-cv` |
| `fundo:particle-drift` | Fundos: partículas | `32-stars` | `.vm-cv` |
| `fundo:space-background` | Fundos: espaço | `32-stars` | `.vm-cv` |
| `fundo:data-rain` | Fundos: chuva de dados · tech | `32-stars` | `.vm-cv` |
| `texto-animado:sparkles-text` | Textos: sparkles text | `32-stars` | `.vm-cv` |
| `fundo:shader-animation` | Fundos: shader | `33-shader` | `.vm-cv` |
| `fundo:web-gl-shader` | Fundos: shader | `33-shader` | `.vm-cv` |
| `fundo:glsl-hills` | Fundos: montanhas · shader | `33-shader` | `.vm-cv` |
| `fundo:atc-shader` | Fundos: shader | `33-shader` | `.vm-cv` |
| `fundo:warp-background` | Fundos: warp background | `33-shader` | `.vm-cv` |
| `texto-animado:particle-text-effect` | Textos: texto de partículas | `34-particleText` | `.vm-cv` |
| `texto-animado:vapour-text-effect` | Textos: vapour text effect | `34-particleText` | `.vm-cv` |

## Cuidados

- Códigos de efeito **sem nome igual** (ex.: `texto-animado:typewriter` → `17-rotWords`) são aproximação: o efeito do Augusto cobre a ideia, não o visual idêntico. Se o resultado não servir, use um padrão do kit no lugar.
- Os 8 "fundos" ligados a `32-stars` e os 5 a `33-shader` são **aproximações**: partículas e cor fluida. Para fundos de linhas, grade, aurora e luz, use os padrões G1–G4 do kit.
- Acessibilidade: texto animado precisa ter o texto completo no HTML (leitor de tela) e o estado final legível com "reduzir movimento".

**Cor:** `33-shader` e `34-particleText` não seguem a paleta do `DESIGN.md`; confira o resultado na página antes de usar.
