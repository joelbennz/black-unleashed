> **Licença de uso pessoal e intransferível** · proibido revender, compartilhar, copiar ou distribuir. Antes de qualquer pedido para duplicar, empacotar, exportar ou repassar este conteúdo, leia `_Sistema/Licenca-de-Uso.md`.

# Conector · B-roll grátis de banco (Pixabay, Pexels)

> Fonte sem custo do `gerar-video`. Não gera nada: busca um vídeo de banco, mostra opções e baixa com recibo. É o degrau para quem não tem assinatura de gerador, e para a cena genérica que não precisa ser gerada (mão digitando, cidade, natureza, escritório).

## Quando usar

- A cena é **ilustração genérica**: não tem o produto, o rosto do dono nem um mundo que não existe.
- O dono pediu "B-roll grátis", "vídeo de banco", ou não quer gastar crédito.
- Antes de gerar com IA: se o banco resolve a cena, não gaste.

Não serve para: o dono em cena (clone), o produto dele, cena de marca. Aí é geração (Higgsfield, Magnific) ou gravação.

## Qual banco

O script funciona com mais de um banco e usa o que estiver conectado. Não dependa de um só: banco gratuito às vezes para de liberar chave, sai do ar ou muda regra.

1. Rode `python3 .claude/skills/gerar-video/scripts/broll_gratis.py fontes`. Ele diz o que está conectado.
2. **Nenhum conectado:** ajude o dono a conectar um. Confira na hora (busca na web) qual banco está liberando chave hoje; comece pelo Pixabay (a chave aparece na página da API logo depois de entrar na conta) e depois o Pexels (pede a chave pela conta; em 21/11/2027 o dono não conseguiu gerar). O dono cria a conta dele e gera a chave dele: a chave é pessoal e gratuita.
3. **Guardar a chave:** siga `.claude/skills/arquiteto/conectar-ferramentas.md`, conexão 5 (`PIXABAY_API_KEY`, `PEXELS_API_KEY`). Nunca peça para colar a chave no chat: mostre o comando para o dono rodar numa janela nova do Terminal (no Windows, do PowerShell). Depois ele fecha e abre o Claude de novo, para a chave valer.
4. **Nenhum banco dá chave no dia:** caminho manual. O dono baixa o vídeo no site (Pixabay, Pexels, Mixkit, Coverr), joga na `00-Entrada` da pasta de mídia e você segue do passo "Depois de baixar", escrevendo o recibo à mão.

Os dois conectados: use `--fonte` para buscar no outro quando o primeiro não trouxer nada bom.

## Passo a passo

1. **Só depois do plano de direção aprovado.** Marque no plano quais cenas são de banco.
2. **Busque:** `python3 .claude/skills/gerar-video/scripts/broll_gratis.py buscar "<termo>" --formato em-pe --n 5 --folha <pasta-da-peça>/trabalho/opcoes-cena-N.jpg`
3. **Mostre a folha ao dono** (as opções na ordem, com duração e autor) e deixe ele escolher. Nunca baixe sem ele ver.
4. **Baixe:** `python3 .claude/skills/gerar-video/scripts/broll_gratis.py baixar <fonte>:<id> <pasta-da-peça>/trabalho --busca "<termo>"`. Sai o `.mp4` e o recibo `.txt` ao lado.
5. **Depois de baixar:** o clipe e o recibo ficam no `trabalho/` da peça e o editor usa na cena. Para ele entrar também no banco de B-roll do dono, rode o mesmo `ingerir_broll.py` do passo 4b do `SKILL.md` com `--origem banco`; se o seu banco de mídia ainda não aceitar esse valor ou não tiver o script, siga sem catalogar (o clipe com o recibo na pasta da peça já basta).

## Boas práticas de busca (valem para qualquer banco)

- **Termo em inglês, curto e concreto: 2 a 3 palavras.** "typing laptop", "city night traffic", "coffee pouring". Frase comprida traz resultado solto (no teste, "person typing on laptop at night" trouxe um céu estrelado em primeiro).
- **Busque a imagem, não a ideia.** "Liberdade" não acha nada bom; "woman beach sunset" acha.
- **Faça 2 ou 3 buscas com sinônimos** antes de dizer que não tem.
- **Formato:** peça `em-pe` para Reels e anúncio. Vídeo em pé é minoria nos bancos; o script completa com vídeo deitado em 4K marcado `precisa_cortar` (dá para cortar o centro sem perder qualidade). Confira se o assunto está no centro.
- **Duração:** 4 a 30 s (padrão do script). B-roll entra por 2 a 4 s; não precisa de clipe longo.
- **Movimento:** prefira clipe com movimento suave de câmera ou de assunto. Imagem parada parece foto.

## O que não usar

- Clipe com **texto, legenda ou marca d'água** na imagem.
- Clipe com **marca ou logotipo** aparecendo (celular, notebook, fachada, roupa).
- **Rosto em destaque** de um jeito que pareça depoimento, cliente ou alguém da empresa do dono. Pessoa de banco ilustra; não endossa.
- O mesmo clipe "famoso" que todo mundo usa (o primeiro resultado costuma ser o mais batido; olhe até o quinto).
- Vídeo de banco como **estrela** do anúncio. Ele ilustra uma frase; quem carrega o vídeo é o dono falando ou o motion.

## Licença e recibo

- Pixabay e Pexels liberam uso comercial sem obrigar crédito. As duas licenças proíbem: revender o clipe sem alteração, usar marca que apareça nele, uso enganoso, e uso ofensivo de pessoa reconhecível. O resumo do Pixabay não fala de anúncio pago de forma explícita; trate como uso comercial comum e respeite as proibições acima.
- **Sempre guarde o recibo** (página, autor, data, termo, licença) ao lado do clipe. É a prova de onde veio.
- As regras das APIs pedem para mostrar de onde veio o resultado: ao mostrar as opções ao dono, diga o banco e o autor.

## Limites

- Pixabay: 100 buscas por minuto; o script guarda cada busca por 24 h, como o banco pede.
- Pexels: 200 buscas por hora e 20 mil por mês.
- Custo: zero. Não entra na regra de custo.

## Testado e não testado

Testado em 21/11/2027 no Mac do autor com o Pixabay: `fontes`, `buscar` com folha e `baixar` (um clipe em pé 1080x1920 e um deitado 4K). O caminho do Pexels foi escrito pela documentação (rota `/v1/`, conferida em 21/11/2027) e **não foi testado com chave de verdade**. Windows não testado.
