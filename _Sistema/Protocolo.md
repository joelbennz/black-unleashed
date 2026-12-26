---
type: system
status: active
created: 2027-10-21
updated: 2027-11-16
tags:
  - sistema/protocolo
---

# Protocolo do cofre

> Como um trabalho anda, do primeiro rascunho até virar algo que deu certo. Vale para copy, página, vídeo e transcrição.

---

## 1. O caminho de um trabalho

| Etapa | Onde fica | Quem decide passar para a próxima |
|---|---|---|
| **Rascunho** | Só no chat, com a pessoa olhando. Não vira arquivo. (`status: rascunho` existe para o arquivo que o agente ainda está montando, antes de pedir o ok.) | A pessoa diz "aprovado" |
| **Em revisão** | Peça feita por um profissional sem a pessoa olhando: arquivo novo já na pasta do tipo (`4-Entregas/<tipo>/` do projeto), com `status: em-revisao`. Ficha: no lugar dela, com `status: em-revisao`. Aparece no `Painel.base`, aba "Esperando você" | A pessoa diz "aprovado" |
| **Aprovado** | O mesmo arquivo, no mesmo lugar, com `status: aprovado` e `atualizado:` de hoje. Nada se move: aprovar muda o status, não a pasta. Rascunho feito no chat é gravado direto na pasta do tipo, já como `aprovado`. Ficha: fica onde está (`3-Estrategia/`, `1-Direcao/`, `Marca/` do negócio...), só o status muda | A pessoa avisa que publicou |
| **No ar** | Mesmo arquivo, com `status: no-ar`. O resultado (24 horas, 7 dias, vendas) entra no cabeçalho e na seção "Resultado" da própria peça | A pessoa traz o resultado ou pausa |
| **Pausado** | Mesmo arquivo, com `status: pausado` | A pessoa religa (`no-ar`) ou tira de cena |
| **Validado** | Cópia com o porquê em `03-Validados/` (pelo `/guardar-resultado`), validada pelo número (foi ao ar e o número provou) ou pelo dono (a pessoa disse "é esse o padrão", com o porquê, sem número). O arquivo da entrega fica com `status: validado` e `validado_por: numero` ou `dono` | Fim do caminho. O do dono vira `numero` quando o número chegar (mesmo arquivo, linha `Ajuste`) |
| **Saiu de cena** | O arquivo vai para o `_Arquivo/` do projeto, no mesmo caminho, com `arquivado:` (data) e `motivo:` no cabeçalho. Nunca é apagado. Não existe peça `descartado` parada na pasta | Fim do caminho |


**Os status.** `rascunho → em-revisao → aprovado → no-ar → pausado`, e `validado` quando o número provou (ou o dono disse "é esse o padrão"). O status mora no cabeçalho, nunca na pasta.

**Peça ou ficha.** Peça é o que vai ao ar (anúncio, VSL, post, carrossel, e-mail, WhatsApp, página, vídeo, imagem): cada uma é um arquivo novo, pelo molde `_Sistema/Modelos/Projetos/Peca.md`, com nome `AAAA-MM-DD-<assunto>.md` (o tipo é a pasta e o campo `tipo:`), e tudo dela dentro: a copy ou o roteiro, o link da mídia, o status e, depois, o resultado. Várias peças geradas juntas: um arquivo de lote (molde `Lote.md`). Ficha é o documento único que vai sendo atualizado (a COP do produto, Ângulos, Funil, Dossiê, Metas, Playbook de Conteúdo, Ficha-DNA, Identidade, Catálogo): nasce e fica sempre no lugar dela; só o status muda, e mudança depois de aprovada segue o item 4. A peça nasce na pasta do tipo (`4-Entregas/Anuncios/`, `Video-Curto/`...) e não muda de pasta: o que espera o ok é o que está com `status: em-revisao`. **Página, VSL e sequência só saem com a COP do produto preenchida.**

**O Painel.** Há um `Painel.base` em `02-Projetos/` (todos os negócios), um no negócio e um em cada projeto (no Obsidian, o `Painel` com a etiqueta BASE). Ele lê o cabeçalho de todos os arquivos e mostra 5 abas: Esperando você (`em-revisao`), No ar, Resultados, Por funil e Tudo. A explicação para a pessoa fica no `CLAUDE.md` do projeto, seção "Onde está cada coisa". Por isso o `status:` do cabeçalho tem de estar sempre certo.

---

## 2. O cabeçalho de todo arquivo gravado

Toda peça começa com o cabeçalho do molde `_Sistema/Modelos/Projetos/Peca.md` (a fonte: se o molde mudar, vale o molde):

```yaml
---
tipo: anuncio | vsl | pagina | email | whatsapp | video-curto | video-longo | carrossel | imagem | texto | stories
status: rascunho | em-revisao | aprovado | no-ar | pausado | validado
projeto: "<Negocio>/<projeto>"
funil: "<funil | vazio no conteúdo>"
produto: "<COP-... | vazio no conteúdo>"
linha: "<linha editorial | vazio na oferta>"
angulo: "<ângulo | vazio>"
canais: []
agente: "<quem fez>"
midia: "<caminho na pasta de mídia | vazio>"
criado: AAAA-MM-DD
atualizado: AAAA-MM-DD
publicado:
views_7d:
salvamentos:
comentarios:
cliques:
vendas:
custo_por_venda:
---
```

Os campos de resultado (`publicado` em diante) começam vazios: quem preenche é o Social Media (24 horas e 7 dias) ou o Tráfego, e o Painel lê dali. Peça validada ganha `validado_por: numero | dono`.

Os outros arquivos (ficha, estudo, lote, registro em `03-Validados/`) levam pelo menos `tipo:`, `status:`, `projeto:`, `criado:` e `atualizado:`, e seguem o molde deles (`_Sistema/Modelos/Projetos/` e `_Sistema/Modelos/`). O que sai de cena ganha `arquivado:` e `motivo:`.

Ao mudar o status, atualize também a data em `atualizado`.

---

## 3. Nomes de arquivo

- Arquivo vivo tem nome fixo (`Metas.md`, `COP-<Produto>.md`). Arquivo de registro tem data na frente: `AAAA-MM-DD-<assunto>.md` (por exemplo, `2027-10-21-dor-nas-costas.md`; o tipo é a pasta).
- Nunca `v2`, `v3`, `final` ou `novo` no nome: a versão anterior vai para o `_Arquivo/`.
- Vídeos e imagens: na pasta da peça, na pasta de mídia (o mesmo nome do `.md`, sem o `.md`). Em `final/` só o que vai ao ar, com o formato no nome (`<assunto>-9x16.mp4`); as versões anteriores ficam em `trabalho/`. Nunca grave por cima.
- Nomes curtos, sem acento, palavras separadas por hífen.

---

## 4. Mudar algo que já foi aprovado

1. Mostre no chat o que vai mudar (antes e depois).
2. Com o ok, grave a mudança e acrescente no fim do arquivo uma linha: `Ajuste AAAA-MM-DD: <o que mudou e por quê>`.
3. Se a mudança for grande (mudou de ângulo), é peça nova: grave um arquivo novo e mande o antigo para o `_Arquivo/` do projeto, com `arquivado:` e `motivo:`. Não apague o antigo.

---

## 5. O que nunca fazer

- Apagar arquivo, pasta ou trecho de texto.
- Gravar rascunho em arquivo.
- Gravar fora do cofre (exceções: a pasta de mídia, que mora ao lado do cofre, e o código, as dependências e os builds, ver o item 6).
- Mudar `01-Base`, `_Sistema` ou `.claude` sem ok explícito.
- Mover arquivo sem mostrar antes para onde vai.
- Deixar `node_modules`, `.venv`, build ou dependência numa pasta visível do cofre.

---

## 6. Código fica fora do cofre

O Obsidian indexa toda pasta sem ponto no nome, e o `userIgnoreFilters` não impede isso. Um `node_modules` sozinho (46 mil arquivos, 83% do cofre) já travou o Obsidian do dono em 24/10.

- Projeto com código (página, script, app) fica **fora do cofre**: na pasta de mídia, em `_Sistema/codigo/<projeto>/` (a linha `gemea_dir:` do `_Sistema/config.md`), ou no repositório do projeto.
- `node_modules`, `.venv`, `.next`, `deploy`, `out` e qualquer build ficam junto do código, fora do cofre, e sempre no `.gitignore`.
- No cofre fica só a especificação: `3-Estrategia/Funis/<funil>/Paginas/<pagina>.md`, com a estrutura, a URL e onde está o código. Os documentos de trabalho do código (DESIGN, PRODUCT, PUBLICAR) ficam com o código.
- Antes de rodar `npm install`, `pip install` ou um build, confira se você está na pasta do código, fora do cofre.

Item 6 e exceção no item 5: `node_modules` dentro do cofre trava o Obsidian.
