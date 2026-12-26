# last30days · coletor do passo 2 do radar

Origem: https://github.com/mvanhorn/last30days-skill (licença MIT, `LICENSE` nesta pasta). Open-source, de terceiros.

**Não vem dentro do pacote.** A instalação pelo zip (skill `instalar-black-unleashed`) ainda não baixa este coletor: sem a pasta `scripts/`, o radar usa só a busca na web. No instalador antigo, o `instalador/ferramentas.py` baixa a pasta `scripts/` do GitHub oficial, no commit fixo de `instalador/ferramentas.json`, e tira os arquivos que leem cookie do navegador e o keychain. Para instalar de novo: `python3 instalador/ferramentas.py instalar --cofre <cofre>`. Para desligar: apague a pasta `scripts/` (o radar volta a usar só a busca na web).

Comando travado (está no passo 2 do `SKILL.md` do radar), a partir da raiz do cofre:

```bash
AGENTCOOKIE=off LAST30DAYS_CONFIG_DIR= python3 -I .claude/skills/radar-de-ondas-e-noticias/terceiros/last30days/scripts/last30days.py "<tema>" \
  --research-only --no-browser-cookies --web-backend keyless --search reddit,youtube,hackernews --emit json --auto-resolve --output <gemea>/radar/<tema>.json
```

Sem chave: Reddit, YouTube e Hacker News dos últimos 30 dias. O planejador tenta um LLM e, sem resposta, cai no modo local (aviso "deterministic fallback"; é esperado).

## O que fica de fora, de propósito

Os leitores de cookie e de keychain (`lib/chrome_cookies.py`, `lib/cookie_extract.py`, `lib/vendor/bird-search/lib/cookies.js`, `box_chrome_login.py`, `setup-keychain.sh`, `setup-pass.sh`) e os scripts de teste. Com `--no-browser-cookies` o coletor não precisa deles. `lib/agentcookie.py` fica porque o código importa o módulo; `AGENTCOOKIE=off` o desliga.

Não use as fontes X, Instagram, TikTok nem a web paga (pedem chave ou cookie). Não carregue o `SKILL.md` original do last30days.
