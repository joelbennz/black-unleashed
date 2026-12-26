---
tipo: playbook
area: imagem
status: em-revisao
ticket: <id do ticket>
criado: 2027-11-04
---

# Playbook · imagem

> Playbook inicial: um índice do que já existe no cofre para imagem estática (capa, thumb, logo, carrossel, anúncio em imagem). Não traz regra nova: aponta as skills, os validados e a base da área.

## Skills da área

Ainda não há skill própria de imagem estática em `.claude/skills/`. O agente Imagem trabalha pelas regras do próprio `AGENTS.md` e pelos conectores (Magnific).

| Skill | Para quê | Quando usar |
|---|---|---|
| `estudio-video/carrossel` (módulo do Studio, só no cofre mestre) | Carrossel de um tema, de uma ideia ou de um vídeo, no visual do criador: escreve a copy de cada slide, espera a aprovação e renderiza os PNGs com prévia. | Carrossel de Instagram e LinkedIn. Regras na seção `carrossel` do `_Sistema/Mapa-Skills.md`. |
| `gerar-video` | O caminho obrigatório para qualquer uso do Higgsfield, inclusive imagem: o `CHECKLIST DE GERAÇÃO` do topo do `SKILL.md`. | Antes de qualquer geração no Higgsfield (regra do dono de 03/11 no `AGENTS.md` da Imagem). |

## Validados da área

Ainda não há validado de imagem em `03-Validados/`. Quando uma peça estática der resultado, o `/guardar-resultado` grava o registro e acrescenta a linha no seu playbook, `03-Validados/Meu-Playbook-Imagem.md`.

## Base que já existe

- `_Sistema/Fabrica/Agentes/imagem/AGENTS.md`: o agente dono da área (o que recebe, o que entrega, onde grava, formatos das peças).
- `_Sistema/Fabrica/Contratos.md`, seções "Tráfego ↔ Copy ↔ Criação" e "Ciclo de criativos": como chega o Pedido de criativo e como a peça volta ao Tráfego.
- `01-Base/Copy/Biblioteca-Angulos-e-Formatos/Formatos-de-Anuncio.md`: os formatos de anúncio, a embalagem do criativo.
- `01-Base/Copy/Swipe-Criativos/_README.md`: swipe de criativos de Meta Ads de terceiros, para estudar a mecânica.
- `04-Mercado/Referencias/`: as referências guardadas pelo dono.
- No projeto:
  - identidade (paleta, tipo, logo): `02-Projetos/<Negocio>/Marca/` (`Identidade.md` e `Logo/`);
  - as peças: `02-Projetos/<Negocio>/<projeto>/4-Entregas/<tipo>/` (anúncio: `Anuncios/`; conteúdo: `Imagem/` ou `Carrossel/`), com os arquivos na pasta da peça, na pasta de mídia.

## Regras do playbook

As regras que nascem dos seus resultados ficam no seu playbook: `03-Validados/Meu-Playbook-Imagem.md`. O `/guardar-resultado` cria esse arquivo na primeira linha e acrescenta as seguintes, com o ok do dono. Quem lê este playbook lê também o do dono; onde os dois discordam, vale o do dono. Este arquivo é do produto: uma atualização pode trocá-lo, o do dono nunca.
