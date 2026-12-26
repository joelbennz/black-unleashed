---
tipo: mandato
projeto: <Negocio>/<projeto>
modo: copiloto            # copiloto | automatico (só o dono muda para automatico)
status: rascunho          # rascunho | aprovado | descartado
aprovado_por:
aprovado_em:
valido_ate:               # sugestão: 30 dias depois da aprovação
versao: 2
ticket:
---

# Mandato de Tráfego: <projeto>

> Copie este modelo para `02-Projetos/<Negocio>/<projeto>/3-Estrategia/Funis/<funil>/Trafego/Estrategia.md`, no bloco `## Mandato de Tráfego`: os campos do cabeçalho acima viram uma lista logo abaixo do título do bloco (`- modo:`, `- status:`, `- aprovado_por:`, `- aprovado_em:`, `- valido_ate:`, `- versao:`), e não vão para o cabeçalho do arquivo. Os títulos `## 1.` a `## 5.` abaixo descem um nível (`###`), para ficarem dentro do bloco. A aprovação vale só para este bloco; se as partes 1 a 4 mudarem, o `status` volta a `rascunho` (acrescentar uma linha no Histórico, parte 5, não muda a aprovação). O título `# Mandato de Tráfego: <projeto>` e esta nota não se copiam: o título do bloco os substitui. Ele diz o que o Tráfego pode fazer **sozinho** no modo Automático. O que não está numa regra continua pedindo o seu ok. As travas da parte 3 não mudam, mesmo que alguma regra diga outra coisa.
>
> As regras R1 a R4 e o protocolo pós-pausa vêm do método do Matheus (27/10). Os números marcados *(proposta)* que sobraram são proposta da skill, a confirmar pelo dono: não vêm da aula nem do método aprovado (lista em `referencias/lacunas.md`). O dono pode trocá-los antes de aprovar.

## 1. Números da oferta

| Campo | Valor | De onde veio |
|---|---|---|
| Ticket líquido | R$ ___ | `_Sistema/config.md` ou dono |
| CPA máximo | R$ ___ | dono (sugestão: 40% do ticket líquido *(proposta)*) |
| Trava de escala (CAC) | **< 50% do ticket líquido = R$ ___** | fixa |
| Teto diário da conta | (não se repete aqui) | `trafego_teto_diario` no `_Sistema/config.md`: um lugar só |
| Teto diário deste funil | R$ ___ | dono (a soma dos funis da mesma conta nunca passa do teto da conta) |
| Teto por campanha | R$ ___ | dono |
| Envelope da aposta (acumulado) | R$ ___ | dono (casa: R$ 20–30 mil por aposta) |
| Teto de crédito de IA para criativos (por mês) | R$ 0 (desligado) | dono |
| Mínimo de criativos ativos por camada | topo 3 · meio 2 · fundo 2 *(proposta)* | dono |

## 2. Regras SE / ENTÃO (método do Matheus, 27/10)

> O agente age **sozinho só nas situações exatamente descritas abaixo**. Qualquer situação fora delas → **pergunta antes de agir**. "CPA referência" e "limite aceitável" são os números da parte 1; "média" é a da campanha campeã gravada no `_Sistema/config.md` (`referencias/metodo-orcamento-e-decisao.md` §4). Conta em USD: converta para reais antes de comparar.

**R1. Escalar (+20%)** · ligada
SE o **CPA está abaixo do limite aceitável** E a campanha registrou **N ou mais compras** no período analisado (N = ___, definido pelo dono) E o **CAC está abaixo de 50% do ticket líquido** (trava fixa),
ENTÃO sobe o orçamento em **+20%**, no máximo **3 aumentos por dia**. Depois do 3º aumento, **pausa a escala por 2 dias** antes de continuar. Nunca passa do teto da campanha nem do teto diário.

**R2. Pausar (definitivo)** · ligada
SE gastou **1,5× o CPA referência** E **não houve nenhuma venda** E as métricas secundárias **CPM, CPC e IC estão todas fora da média ao mesmo tempo**,
ENTÃO pausa. A pausa só ocorre quando **todas** as condições se confirmam juntas; se só uma ou duas métricas estão fora, **não pausa**. Depois segue o **Protocolo pós-pausa** (abaixo).
*Nunca pausa um anúncio perdedor dentro de um CBO que vende: ele é a bússola.*

**R3. Manter 24 h sem intervenção** · ligada
SE gastou **1,5× o CPA referência** E não houve venda, **MAS** CPM, CPC e IC estão dentro da média (ou pelo menos a maioria),
ENTÃO não mexe, espera **mais 24 h** e reanalisa.

**R4. Recuar o orçamento (degrau anterior)** · ligada
SE o **CPA ficou acima do limite aceitável em 2 leituras seguidas**,
ENTÃO volta ao orçamento do **degrau imediatamente anterior** e aguarda estabilizar (não escala no mesmo dia).

**Protocolo pós-pausa (vale sempre)**
Campanha pausada **nunca é reativada**: a pausa é permanente. Depois dela, o agente apresenta ao dono **exatamente duas opções**:
1. **Duplicar:** a original fica pausada; a duplicata roda como campanha nova (nasce PAUSADA; liga com ok ou pela R6).
2. **Descartar:** cria uma campanha nova do zero com criativos novos (abre o Pedido de criativo).
Não existe terceira opção: não sugerir reativar, otimizar a pausada nem esperar recuperação.

*Opcionais (desligadas no começo):*
- [ ] **R5. Criar teste PAUSADO** com criativo novo aprovado que chegou da Criação (só cria; ligar continua pedindo ok, a menos que a R6 esteja ligada).
- [ ] **R6. Ligar teste novo** no modelo conservador (0,5 ticket/dia) ou acelerado (1 ticket/dia) = ___, quando o criativo veio de um Pedido de criativo aprovado, dentro do teto diário.
- [ ] **R7. Bid Cap:** conjunto que **não gasta** com bid = 1 ticket → sobe para **2 tickets**; gastando demais sem retorno → reduz e **espera 2 a 3 dias** (sem passar do CPA máximo).
- [ ] **R8. Gastar crédito de IA em criativo** até o teto do mês (parte 1), quando a Criação precisar e o dono não puder gravar.
- [ ] **R9. Escala lateral:** duplicar campanha que vende com o **mesmo orçamento**, nascendo PAUSADA e ligando só com a R6.

## 3. Travas que nunca caem

1. Nada passa do teto diário nem do teto por campanha.
2. Envelope: avisa a 80%; a 100%, para de escalar.
3. Escala só com CAC < 50% do ticket líquido.
4. Nunca cria nada ativo: tudo nasce PAUSADO.
5. Nunca apaga.
6. "Trava o piloto" = volta ao Copiloto na hora.
7. Anomalia (gasto fora do teto, CPA do dia acima de 2× o máximo, pixel sem compra com gasto, conta mexida por fora, erro do conector) = para o que mexe em dinheiro e avisa: pausa a campanha que furou o próprio teto; inventário, pedidos de criativo e log seguem. Lista completa: `referencias/modos-e-mandato.md` §3.

## 4. Rotina e aviso

- Rodadas de leitura: ___ (Orquestrador: rotina do Paperclip · front: "roda a rotina do tráfego").
- Cada ação vai ao `3-Estrategia/Funis/<funil>/Trafego/Decisoes.md`; o resumo do dia, ao bloco `## Piloto` do resumo da rotina.
- Avisar o dono por: ___ (comentário no ticket · chat).

## 5. Histórico

| Versão | Data | O que mudou | Status |
|---|---|---|---|
| 1 | AAAA-MM-DD | Modelo conservador | rascunho |
