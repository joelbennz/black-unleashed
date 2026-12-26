---
tipo: referencia
skill: gestor-trafego-unleashed
fonte: "Respostas do time do Matheus, 27/10/2027 (doc 'ORÇAMENTO DE CAMPANHA' + refinamentos). Original no material interno do time"
status: em-revisao
---
# Orçamento, leitura e decisão (método do Matheus, perpétuo)

> Vale sobre as seções 5, 6 e 7 do `SKILL.md` onde discordar. As travas de dinheiro da seção 0 continuam vencendo tudo.

## 1. Regra base: o ticket é a unidade
Todo orçamento sai do **ticket do produto**. Antes de propor qualquer número, escreva o ticket (em reais) e a conta.

## 2. Orçamento de teste (campanha nova)
| Modelo | Orçamento/dia | Duração do teste | Gasto total esperado | Quando usar |
|---|---|---|---|---|
| **Conservador** | 0,5 ticket | 2 a 3 dias | ~1,5 ticket | pouco caixa ou sem pressa; teste mais longo |
| **Acelerado** | 1 ticket | resultado mais rápido | maior risco se não vender no 1º dia | caixa disponível e tolerância a risco |

Regra para o agente: **mais orçamento = teste mais rápido; menos orçamento = teste mais longo.** Pergunte ao dono o **caixa disponível** e o **prazo para decidir** e escolha o modelo por isso. Na dúvida, conservador.

**Tempo mínimo de leitura do teste: 2 a 3 dias.** Um dia ruim não invalida a campanha. Antes disso, só a trava de anomalia (seção 0) pausa.

**Campanha nova compra dados primeiro:** rode sem interferência até ter a média base da operação. Só depois as métricas servem para comparar e calibrar o Mandato.

## 3. Campanha validada (vendas recorrentes)
**Escala vertical**
- Orçamento inicial recomendado: **3 a 5 tickets/dia** (mais espaço no leilão, mais tráfego sobre o criativo, mais compradores novos).
- Vendas recorrentes e ROAS no padrão → **sobe até +30%/dia, gradual.**
- CPA voltou a subir acima do limite depois de um aumento → **desce 30%/dia até estabilizar.**
- CPA muito alto em relação ao que o dono aceita pagar → reduz o orçamento e acompanha.
- **Teto da escala:** depois de **3 aumentos seguidos**, para de aumentar por **2 dias** e lê o CPA antes de continuar.
- Variação brusca (para cima ou para baixo) desestabiliza o algoritmo e joga a campanha em nova fase de aprendizado. **Nunca mais que 30% de uma vez.**

**Escala lateral**
- Duplica a campanha com o **mesmo orçamento** da original.
- As duplicadas que performarem melhor sobem +30%/dia, pela mesma lógica da vertical.
- Duplicata nasce PAUSADA e liga com ok (ou pelo Mandato).

## 4. O que é "estar na média"
- **Não é número fixo.** É definida pelo dono a partir de: ticket, **ROAS mínimo aceitável** da operação e as métricas da **campanha campeã** (a que mais vende). Muda por nicho, produto e momento da escala.
- Grave no `_Sistema/config.md` (bloco `## Tráfego`): `roas_minimo`, `cpa_limite`, e as médias da campeã (CPM, CPC, CTR, custo por IC) com a data.
- **Leitura por ROAS** (sempre a partir do ROAS mínimo do dono): ROAS **2** = equilibrado; **1,5** = ROI apertado, atenção. Cada faixa pede uma ação diferente.

## 5. Hierarquia de métricas: CPA manda
- **Primárias, nesta ordem:** **CPA**, **IC** (finalizações de compra iniciadas), **custo por IC**.
- **Secundárias:** CPM, CPC, CTR e as demais. Dão contexto, **não** decidem sozinhas.
- Secundárias fora do padrão, mas CPA baixo e vendas saindo → **segue e pode escalar.**

## 6. Decisão por CPA
| Situação | Ação |
|---|---|
| CPA apertado, ainda dentro do limite, vendendo com recorrência | reduzir o orçamento e acompanhar, sem mais interferência |
| CPA acima do limite, mas ROAS bom e campanha performando | manter e observar |
| CPA negativo (prejuízo) | **pausar ou reduzir** e decidir: **duplicar** ou **subir criativos novos**. **Nunca otimizar no prejuízo** esperando a campanha virar sozinha |

## 7. Fadiga de criativo (alerta antes do CPA virar)
**CTR caindo ou CPM subindo por 2 dias seguidos, sem mudança de orçamento** = fadiga. Registre o alerta no Inventário (estado `fadiga`) e abra o **Pedido de criativo** (seção 10 da skill) **antes** de o CPA ficar negativo.

## 8. Bid Cap: regra de lance
- O lance (bid) é o **CPA máximo** que o dono aceita pagar por venda. O Facebook busca compradores dentro dele.
- **Configuração inicial: bid = 1 ticket.**
- Erro comum: bid baixo demais (ex.: R$ 5) → a campanha **não gasta**. Não é público nem criativo: é bid.
- Gastou pouco depois da configuração inicial → **sobe o bid para 2 tickets** e observa.
- Gastou demais sem retorno → **reduz o bid** e espera **2 a 3 dias** antes de qualquer outra decisão.
- **Paciência:** a Bid Cap otimiza com o tempo (sinais de IC e compra). Leitura mínima depois de qualquer ajuste: **2 a 3 dias**. Antes disso é prematuro.
- **Nova x duplicada:** duplicata **com histórico** (que manteve o aprendizado) não precisa esperar o ciclo inteiro de 2 a 3 dias; campanha **nova**, ou duplicata que começou do zero, espera. Não aplique o bid de uma campanha madura numa campanha nova ainda aprendendo: comece em 1 ticket.

## 9. Pausa e depois da pausa
- **Campanha pausada nunca é reativada.** A pausa é definitiva (pausada há mais de 7 dias, perde parte do aprendizado de qualquer forma).
- Depois da pausa, existem **só duas opções**, e o agente apresenta as duas:
  1. **Duplicar:** a original fica pausada; a duplicata roda como campanha nova (nasce PAUSADA, liga com ok ou Mandato).
  2. **Descartar:** cria uma campanha nova do zero com criativos novos (Pedido de criativo).
- Não sugerir reativar, "otimizar" a pausada nem esperar recuperação espontânea.

## 10. Moeda da conta
A conta é em **USD** (o tráfego é pago em dólar); o produto é vendido em **reais**. Antes de analisar CPA, ROAS ou comparar métricas, **converta os custos pela cotação do dia** e escreva a cotação usada. A lógica não muda com a moeda.

## 11. Perpétuo nunca estabiliza
Perpétuo exige otimização constante entre criativos e tráfego. Não existe ponto de estabilidade permanente: a rotina diária e o ciclo de criativos (`fluxo-producao-criativos.md`) nunca param.
