# Ferramentas da pagina-foda

Seis scripts pequenos para estudar uma página de referência (`../CLONAGEM.md`) e para conferir a página antes e depois de publicar (`../SEO-GEO.md`, `../CHECKLIST-PUBLICACAO.md`). Todos rodam no computador e gravam em disco; o chat só recebe o resumo. **Nada é preenchido, clicado ou enviado** em página de terceiros.

Pasta: `<SKILL>/padrao/ferramentas/`, onde `<SKILL>` é a pasta da skill pagina-foda (abaixo, `$F`).

```sh
F="<SKILL>/padrao/ferramentas"   # troque pelo caminho real da skill
```

| Script | Para quê | Precisa de |
|---|---|---|
| `captura_pagina.js` | Print de página inteira (celular emulado a 390 px e desktop 1440), copy em Markdown na ordem da página, inventário de links, pixels, player, checkout e sinais de SEO | Node, `puppeteer-core` e Chrome |
| `grava_demo.js` | Grava uma animação ou demo em quadros nítidos (DPR 3) e monta um vídeo com o tempo de cada estado | Node, `puppeteer-core`, Chrome e ffmpeg |
| `compara_capturas.py` | Compara duas capturas da mesma página tiradas com horas de intervalo (teste A/B, troca de versão) | Python |
| `tira_pagina.py` | Transforma o print de página inteira numa imagem só, em colunas, para ver a sequência de uma vez | Python e Pillow |
| `analisa_lp.py` | Raio-x do HTML cru (arquivo ou URL): SEO, headings, pixels, player, checkout, scripts, links | Python |
| `confere_publicacao.py` | Confere a página **no ar**: redirecionamentos (301 x 302), noindex, canonical, og:image que abre, texto de rascunho esquecido, versão servida, robots.txt (inclusive robôs de IA), sitemap e llms.txt | Python |

Fora dessa lista, dois scripts de montagem, só com a biblioteca padrão do Python: `fichas.py` (etapa 3b do `SKILL.md`) e `modelos.py` (página feita de um modelo pronto do cofre: `listar`, `campos`, `copiar` e `conferir`; passo a passo em `../MODELOS-PRONTOS.md`).

## Instalação (uma vez, só quando for usar os `.js`)

Os `.py` usam só a biblioteca padrão, exceto o `tira_pagina.py` (Pillow). Os `.js` precisam de `puppeteer-core`.

- **Jeito mais simples:** rode os `.js` de dentro de um projeto feito a partir do exemplo `exemplos/talk-unleashed/modelo-v6/`, que já tem `puppeteer-core` nas dependências de desenvolvimento:
  ```sh
  cd <projeto> && node "$F/captura_pagina.js" <url> capturas/ref ref_c1
  ```
  Se reclamar que não acha `puppeteer-core`, use `NODE_PATH=<projeto>/node_modules`.
- **Ou instale nesta pasta** (pergunte ao usuário antes; a skill não instala nada sozinha):
  ```sh
  cd "$F" && npm init -y && npm i puppeteer-core
  python3 -m venv .venv && . .venv/bin/activate && pip install pillow
  ```
- Chrome no caminho padrão do Mac. Fora do Mac: `export CHROME_PATH=/usr/bin/google-chrome`.
- ffmpeg só para o `grava_demo.js` (`brew install ffmpeg`).

Grave as saídas numa pasta `capturas/` **do projeto**, nunca dentro da skill.

## Como rodar

```sh
# estudar uma página de referência (duas capturas com horas de intervalo)
node "$F/captura_pagina.js" https://referencia.com.br capturas/ref ref_c1
node "$F/captura_pagina.js" https://referencia.com.br capturas/ref ref_c2
python3 "$F/compara_capturas.py" capturas/ref/ref_c1_copy.md capturas/ref/ref_c2_copy.md
python3 "$F/tira_pagina.py" capturas/ref/ref_c1_mobile.png

# o que um robô sem JavaScript enxerga da sua página
node "$F/captura_pagina.js" http://localhost:3000 capturas/meu meu_semjs --so-mobile --sem-js

# gravar uma demo animada (seletor CSS ou um texto que aparece nela)
node "$F/grava_demo.js" https://referencia.com.br "texto:Frase da demo" capturas/demos editor --segundos 15

# raio-x do HTML cru
python3 "$F/analisa_lp.py" http://localhost:3000

# depois de publicar (só com o ok do usuário para publicar)
python3 "$F/confere_publicacao.py" https://dominio.com.br/ --deve-indexar --esperado "frase nova" --versao-meta site-versao
python3 "$F/confere_publicacao.py" https://dominio.com.br/b --privada
```

## O que cada saída significa

- `*_copy.md`: a copy na ordem da página. `[OCULTO ATE O CTA]` marca o que está no HTML mas escondido no carregamento (em VSL, o bloco do minuto do preço).
- `*_meta.json`: altura, links de checkout e WhatsApp, pixels, ferramentas detectadas, robots, canonical, og:image e o segundo em que o player libera o bloco oculto, quando aparece no código.
- `*_mobile_revelada.png`: a página com o bloco oculto aberto, só na cópia local.
- `confere_publicacao.py` sai com código 1 quando acha erro: dá para usar como portão.

## Limites e cuidados

- **Respeite a proteção do site.** Se a página bloqueia automação ou cópia, o script não contorna. Estude pelo navegador normal, com prints, e registre o bloqueio.
- **O IP muda a página** (moeda, idioma, preço). Anote o país junto da captura.
- **Print de celular:** o Chrome headless no Mac não desce abaixo de uns 500 px de janela. Pedir 390 px com `--window-size` gera print cortado que parece estouro e não é. O `captura_pagina.js` emula o aparelho; confirme estouro por script (`scrollWidth` x `clientWidth`), nunca pelo print.
- Material capturado de terceiros é estudo: texto, imagem, marca e código deles não entram no projeto (ver `../CLONAGEM.md`).
