---
tipo: ferramenta
area: skills-claude
licenca: MIT
fonte: https://github.com/mvanhorn/last30days-skill
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Trend Unleashed

**Em uma frase:** uma skill de pesquisa que vasculha o que as pessoas falaram de um assunto nos últimos 30 dias (Reddit, Hacker News, YouTube, X e outras fontes) e entrega um resumo com o que mais teve engajamento.

## Para quem serve
Para pesquisa antes de criar: descobrir o que o público anda dizendo sobre um tema, um concorrente ou um produto, quais dores aparecem nos comentários e quais ângulos estão em alta. Serve de matéria prima para copy, pauta de conteúdo e briefing de cliente. Sem nenhuma chave, já busca em Reddit, Hacker News, Polymarket e GitHub. Outras fontes (X, YouTube, TikTok, Instagram) pedem chave ou programa extra, e algumas são pagas depois de uma cota grátis.

## Como instalar
Precisa do Python 3.12 ou mais novo (confira com `python3 --version`; no Windows, baixe em python.org). Para o caminho do `npx`, precisa também do Node.js 22.20 ou mais novo. Para buscar no YouTube, precisa do yt-dlp (no Mac: `brew install yt-dlp`).

**Caminho A, como plugin (o autor recomenda, porque atualiza sozinho).** Dentro do Claude Code:
```
/plugin marketplace add mvanhorn/last30days-skill
/plugin install last30days
```
Isso vale para o seu usuário inteiro, não só para o cofre.

**Caminho B, só neste cofre.** No terminal, dentro da pasta do cofre:
```bash
npx skills add mvanhorn/last30days-skill -a claude-code
```
Sem o `-g`, fica só neste projeto. O README diz que nesse caso a pasta pode ser `./.skills/`; conferir no README se o `-a claude-code` grava em `.claude/skills/`.

Use um caminho só. Se instalar dos dois jeitos, o `/last30days` aparece duas vezes.

No primeiro uso, um assistente de configuração oferece ligar mais fontes. As chaves ficam num arquivo seu (`~/.config/last30days/.env`) ou, no Mac, no Keychain.

Sobre o Windows: o README traz caminhos de pasta para Windows, mas o pacote para o Claude Desktop ainda não roda lá. No Claude Code, conferir no README.

**Como saber que deu certo:** feche e abra o Claude Code e digite `/last30days` seguido de um assunto. Ele deve começar a buscar e mostrar de onde está tirando.

## Primeiro uso
Peça `/last30days` com um tema do seu nicho, por exemplo "tráfego pago para clínicas". Leia o resumo e separe as três dores que mais aparecem. Os relatórios ficam salvos em `Documentos/Last30Days/`, fora do cofre; traga para o cofre só o que for usar.

## Pedido pronto para o Arquiteto
> Arquiteto, instale a ferramenta **Trend Unleashed** (https://github.com/mvanhorn/last30days-skill) e me mostre um primeiro uso: pesquise o que as pessoas falaram nos últimos 30 dias sobre o tema do meu produto e me traga as cinco dores e objeções que mais aparecem, com a fonte de cada uma. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença
MIT · permite usar, inclusive comercialmente, e modificar; pede só que o aviso de copyright e a licença fiquem junto de cópias do código. As fontes de dados que você ligar têm regras e custos próprios. [LICENSE](https://github.com/mvanhorn/last30days-skill/blob/main/LICENSE)
