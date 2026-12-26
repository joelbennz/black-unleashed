---
tipo: playbook
area: trafego
status: em-revisao
ticket: <id do ticket>
criado: 2027-11-04
---

# Playbook · tráfego

> Playbook inicial: um índice do que já existe no cofre para tráfego pago (estrutura de campanha, orçamento, leitura de métricas). Não traz regra nova: aponta as skills, os validados e a base da área.

## Skills da área

Skills do agente Tráfego, em `.claude/skills/<skill>/SKILL.md`.

| Skill | Para quê | Quando usar |
|---|---|---|
| `gestor-trafego-unleashed` | O método da casa: opera tráfego pago no Meta em camadas, com leitura, corte, escala, rotina e as travas de dinheiro embutidas. | Para montar, revisar, ler ou ajustar campanha no Meta. |
| `meta-ads-referencias` | Referências de gestão de campanha no Meta (quando pausar, escalar, fadiga de criativo, regras de troca) e de pesquisa de preço. | Para decidir pausar, escalar ou trocar criativo de uma campanha no ar. Só consulta. |
| `ab-testing` | Planeja e desenha um teste A/B. | Ao comparar duas versões de criativo, público ou página. |
| `analytics` | Monta, melhora ou confere o rastreamento e a medição. | Para conferir que o evento certo chega antes de ler o resultado. |
| `plano-de-campanha` | Monta o plano de uma campanha antes de qualquer ticket do time. | Para transformar uma meta em plano executável (calendário, peças, verba, métrica de decisão). |

## Validados da área

Ainda não há validado de tráfego em `03-Validados/`. Quando uma campanha der resultado, o `/guardar-resultado` grava o registro e acrescenta a linha no seu playbook, `03-Validados/Meu-Playbook-Trafego.md`.

## Base que já existe

- `_Sistema/Fabrica/Agentes/trafego/AGENTS.md`: o agente dono da área (regras de dinheiro, modos, onde grava).
- `.claude/skills/gestor-trafego-unleashed/referencias/`:
  - `passo-a-passo.md`: os passos da aula na ordem;
  - `exemplos-de-configuracao.md`: campanha, conjunto e colunas como o método configura;
  - `metodo-orcamento-e-decisao.md`: orçamento, leitura e decisão;
  - `lacunas.md`: o que a aula não mostrou e as perguntas em aberto;
  - `modos-e-mandato.md`: a apresentação da primeira conversa e os modos Copiloto e Automático;
  - `modelo-mandato-trafego.md`: o modelo do Mandato de Tráfego;
  - `inventario-e-pedidos.md`: o inventário de criativos e o Pedido de criativo;
  - `fluxo-producao-criativos.md`: o fluxo de produção de criativos;
  - `modo-leigo.md`: como falar com o cliente que nunca rodou anúncio;
  - `rastreamento-venda.md`: o rastreamento da venda com o Dev, antes da primeira campanha de vendas.
- `.claude/skills/meta-ads-referencias/references/`:
  - `meta-decision-system.md`: critério de corte, fadiga e regras de troca;
  - `meta-andromeda-playbook.md`: como montar a estrutura no Meta de hoje;
  - `audit-guardrails.md`: cuidados antes de auditar uma conta no ar.
- `_Sistema/Fabrica/Contratos.md`, seções "Tráfego ↔ Copy ↔ Criação" e "Ciclo de criativos": o caminho do Pedido de criativo até o teste pausado.
- No projeto: `02-Projetos/<Negocio>/<projeto>/3-Estrategia/Funis/<funil>/` (o funil, com `Trafego/`), `3-Estrategia/Rastreamento/` (pixel, UTM e links) e `5-Resultados/<funil>/` (relatórios semanais e mensais; os padrões vão para o `Aprendizados.md`).

## Regras do playbook

As regras que nascem dos seus resultados ficam no seu playbook: `03-Validados/Meu-Playbook-Trafego.md`. O `/guardar-resultado` cria esse arquivo na primeira linha e acrescenta as seguintes, com o ok do dono. Quem lê este playbook lê também o do dono; onde os dois discordam, vale o do dono. Este arquivo é do produto: uma atualização pode trocá-lo, o do dono nunca.
