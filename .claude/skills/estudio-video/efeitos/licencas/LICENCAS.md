<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->
# Licenças da biblioteca de efeitos

| O quê | Licença | Onde |
|---|---|---|
| Código (`_base/`, cada `efeito.html`, `legendas/`) | original do BLACK UNLEASHED, sala limpa: pode ir no cofre vendido | esta pasta |
| Ícones (`_base/base.js`, `ICONES`) | desenho próprio (SVG escrito à mão), sem biblioteca de terceiros | `_base/base.js` |
| Bricolage Grotesque | SIL OFL 1.1 | `OFL-BricolageGrotesque.txt` · arquivo em `estudio-video/fontes/bricolage-grotesque/` (origem e sha256 no `ORIGEM.txt`) |
| Manrope | SIL OFL 1.1 | `OFL-Manrope.txt` · `fontes/manrope/` |
| JetBrains Mono | SIL OFL 1.1 | `OFL-JetBrainsMono.txt` · `fontes/jetbrains-mono/` |
| Silkscreen (pixel da legenda L16 fliperama) | SIL OFL 1.1 | `OFL-Silkscreen.txt` · `fontes/silkscreen/` |
| Instrument Serif (fallback do DNA Editorial) | SIL OFL 1.1 | `OFL-InstrumentSerif.txt` |
| Playfair Display | SIL OFL 1.1 | `OFL-PlayfairDisplay.txt` |
| Figtree | SIL OFL 1.1 | `OFL-Figtree.txt` |
| Caveat (manuscrita do fallback) | SIL OFL 1.1 | `OFL-Caveat.txt` |
| Inter, Sora (marca de teste) | SIL OFL 1.1 | `OFL-Inter.txt`, `OFL-Sora.txt` |
| three.js r181 (pré-render do `quadro-estilhaca`) | MIT | `estudio-video/terceiros/three/LICENSE` (origem e sha256 no `ORIGEM.txt`); roda só no pré-render local, não vai no render final |
| GSAP | licença padrão (gratuita) da GreenSock/Webflow | **não vai com a biblioteca**: o `montar.py` copia, na hora de montar, o GSAP que já vem dentro do pacote `hyperframes` para `<projeto>/assets/vendor/` (render sem rede) |

Sons: a biblioteca não tem som (o efeito sai mudo; o som é do Editor, dos bancos dele).
Nada desta pasta veio do `studio/` (pacote de terceiros): o comportamento saiu só do `ESPEC.md`, em palavras.
