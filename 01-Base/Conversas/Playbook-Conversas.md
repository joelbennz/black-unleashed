---
tipo: playbook
area: conversas
status: em-revisao
ticket: <id do ticket>
criado: 2027-11-04
---

# Playbook · conversas

> Playbook inicial: um índice do que já existe no cofre para conversas (fluxos de WhatsApp e Direct, recuperação, nutrição e os textos dos agentes conversacionais). Não traz regra nova: aponta as skills, os validados e a base da área.

## Skills da área

Skills do agente Copy de Conversa, em `.claude/skills/<skill>/SKILL.md`.

| Skill | Para quê | Quando usar |
|---|---|---|
| `lancamento-whatsapp` | Orquestra a venda por grupo de WhatsApp para base quente, com ficha dia a dia e mensagens com horário, ângulo e CTA. | Pré-lançamento, virada de lote, Black Friday, oferta-relâmpago ou carrinho para grupo VIP. |
| `cadencia-de-evento-online` | Desenha e escreve a comunicação de um evento online gratuito ao vivo: mensagens de grupo, e-mails e descrição do YouTube. | Há evento ao vivo com datas e tese definidas. |
| `cadencia-de-carrinho` | Escreve a cadência multicanal do carrinho aberto e o pós (encerramento, cupom, recuperação de Pix, boleto e cartão). | A oferta já foi apresentada e falta vender até o fechamento. |
| `whatsapp-api-templates` | Escreve e documenta templates da API oficial do WhatsApp (Meta) para eventos e lançamentos. | Disparo um a um de comparecimento, lembrete e abertura. |
| `script-closer-x1` | Escreve o playbook do closer ou SDR para a conversa individual no WhatsApp ou na ligação. | A campanha tem time comercial no privado (lançamento no WhatsApp, webinário, high ticket por aplicação). |
| `quebra-de-objecoes` | Monta o manual de respostas a objeções de venda, separado por categoria. | Call e direct; serve de insumo para anúncio, VSL e página. |
| `oferta-sem-cara-de-oferta` | Escreve oferta que soa como conversa: stories, DM, legenda e roteiro de anúncio com CTA leve. | O produto precisa aparecer no conteúdo do dia a dia, no social selling ou em anúncio estilo depoimento. |
| `escrita-de-conversa` | Tira o ar de "montado por método" e deixa a peça soando como alguém falando com uma pessoa. | Acabamento, sempre. |
| `anti-ia` | Filtro contra a cara de IA na copy em português. | Acabamento, sempre, antes de entregar. |

## Validados da área

Ainda não há validado de conversa em `03-Validados/`. Quando um fluxo ou mensagem der resultado, o `/guardar-resultado` grava o registro e acrescenta a linha no seu playbook, `03-Validados/Meu-Playbook-Conversas.md`.

## Base que já existe

- `_Sistema/Fabrica/Agentes/copy-conversa/AGENTS.md`: o agente dono da área (o que recebe, o que entrega, onde grava).
- `_Sistema/Fabrica/Bases-Copy.md`: a ordem de leitura das bases dos agentes de copy.
- No projeto:
  - identidade e tom: `02-Projetos/<Negocio>/Marca/Identidade.md`;
  - base da marca (público, FAQ e objeções): `02-Projetos/<Negocio>/Marca/` (`Ficha-DNA.md` e `Provas-e-Objecoes.md`);
  - agentes e fluxos que rodam: `02-Projetos/<Negocio>/<projeto>/3-Estrategia/Funis/<funil>/Conversa/`;
  - mensagens que vão ao ar e terminam: `02-Projetos/<Negocio>/<projeto>/4-Entregas/WhatsApp/`.

## Regras do playbook

As regras que nascem dos seus resultados ficam no seu playbook: `03-Validados/Meu-Playbook-Conversas.md`. O `/guardar-resultado` cria esse arquivo na primeira linha e acrescenta as seguintes, com o ok do dono. Quem lê este playbook lê também o do dono; onde os dois discordam, vale o do dono. Este arquivo é do produto: uma atualização pode trocá-lo, o do dono nunca.
