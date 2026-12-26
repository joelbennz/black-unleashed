---
tipo: ferramenta
area: design-paginas
licenca: MIT
fonte: https://github.com/Leonxlnx/taste-skill
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Taste Skill

**Em uma frase:** uma skill que faz o Claude escolher uma direção de arte para a página, usar fotos reais de acervos abertos e conferir o próprio resultado no navegador antes de entregar.

## Para quem serve
Para quem quer uma página com personalidade, que não pareça mais uma landing genérica. Serve para página de produto, de evento, de negócio local e também para painéis e telas de app. Ela parte do que só aquele cliente tem e busca imagens com licença livre, já com os créditos.

## Como instalar
Precisa do **Node 22 ou mais novo** e de um navegador **Chrome, Edge ou Chromium** instalado. Não pede chave de API. Usa internet só para buscar imagens.

**Pelo terminal** (igual no Mac e no Windows):
```bash
npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"
```
O instalador detecta as ferramentas de IA do computador e coloca a skill nelas.

**Ou dentro do Claude Code:**
```
/plugin marketplace add Leonxlnx/taste-skill
/plugin install taste-skill@taste-skill
```

Para conferir a versão do Node:
```bash
node --version
```

**Como saber que deu certo:** feche e abra o Claude Code e peça "quais skills de design você tem?". A `design-taste-frontend` (ou `Taste Unleashed:` no caminho do plugin) deve aparecer.

## Primeiro uso
Dê um briefing curto, por exemplo "landing para uma cafeteria de bairro que torra o próprio café", e peça para a skill montar a página. Conte com uma rodada longa: o próprio projeto avisa que leva de 30 a 45 minutos e gasta bastante token, porque ela testa a página em três larguras de tela e corrige.

## Pedido pronto para o Arquiteto
> Arquiteto, instale a ferramenta **Taste Skill** (https://github.com/Leonxlnx/taste-skill) e me mostre um primeiro uso: monte a primeira dobra de uma landing para uma escola de idiomas local, com direção de arte própria e imagens de acervo aberto com crédito. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença
MIT · permite uso comercial, modificar e redistribuir. Pede que o aviso de copyright e a licença acompanhem as cópias do código. As fotos que ela encontra têm licença própria de cada acervo, por isso mantenha os créditos na página. [Arquivo de licença](https://github.com/Leonxlnx/taste-skill/blob/main/LICENSE)
