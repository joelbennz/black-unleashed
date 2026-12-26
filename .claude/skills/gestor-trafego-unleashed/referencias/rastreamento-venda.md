---
tipo: referencia
skill: gestor-trafego-unleashed
fonte: "Pedido do dono, 27/10/2027: Tráfego e Dev configuram juntos o rastreamento; a venda tem que aparecer no Gerenciador de Anúncios"
status: em-revisao
---
# Rastreamento da venda (Tráfego + Dev)

> **Sem rastreamento não existe tráfego.** Se a venda não aparece no Gerenciador de Anúncios, o Facebook não aprende quem compra, o CPA não existe e o método inteiro (e o Mandato) para. Por isso o Tráfego **não cria campanha de vendas** enquanto o checklist da seção 3 não estiver verde.

## 1. Quem faz o quê
| Parte | Dono | O quê |
|---|---|---|
| Diagnóstico e conferência | **Tráfego** | lê o conjunto de dados (pixel) pelo conector do Meta, diz o que falta, confere o evento de compra chegando e aparecendo nas colunas |
| Código na página | **Dev** (com a Página) | instala o pixel e os eventos na página de vendas, publica, testa |
| Checkout e plataforma de venda | **Dev** guia, **dono** clica | liga o pixel e a API de Conversões na plataforma (Hubla, Kiwify, Hotmart etc.) |
| Chaves e tokens | **dono** | o token da API de Conversões é segredo: vai **direto** no campo da plataforma ou no `~/.zshrc`, **nunca** no chat, no ticket ou no cofre |

No front (um Claude só), o Tráfego conduz e chama as instruções do Dev na mesma conversa. No Orquestrador, o Tráfego abre um ticket para o Dev com o checklist e espera ele voltar verde.

## 2. O caminho da venda (o que tem que acontecer)
1. Pessoa vê o anúncio e clica → **PageView** na página de vendas.
2. Clica em comprar e chega no checkout → **InitiateCheckout** (é o "IC" do método).
3. Paga → **Purchase** com **valor e moeda** (`value`, `currency: BRL`).
4. O Purchase chega no **Gerenciador de Eventos** do Meta, pelo navegador (pixel) **e** pelo servidor (API de Conversões), com o mesmo `event_id` para não contar em dobro.
5. A venda aparece na coluna **Resultados / Compras** e no **valor de conversão** do Gerenciador de Anúncios, ligada ao anúncio que trouxe a pessoa.

## 3. Checklist (o Tráfego só cria campanha com tudo verde)
- [ ] **Conjunto de dados (pixel)** existe e é o mesmo nos 3 lugares: página, checkout e conjunto de anúncios (`ads_get_datasets`).
- [ ] **Página de vendas:** pixel instalado; PageView chegando. O Dev confere no código da página e no "Testar eventos" do Gerenciador de Eventos.
- [ ] **Botão de compra / checkout:** InitiateCheckout chegando.
- [ ] **Plataforma de venda (ex.: Hubla):** pixel configurado no produto **e** API de Conversões ligada (token gerado no Gerenciador de Eventos, colado pelo dono no campo da plataforma). Conferir no painel da plataforma o lugar exato; as telas mudam.
- [ ] **Domínio** da página verificado no Business Manager (se o Meta pedir).
- [ ] **Compra de teste** (cupom de 100% ou produto de teste de baixo valor, a critério do dono) → o Purchase aparece no Gerenciador de Eventos com valor e moeda, sem duplicar.
- [ ] **Qualidade do evento** boa (`ads_get_dataset_quality`): correspondência de eventos (EMQ) e deduplicação ok. Se estiver baixa, o Dev revisa os dados enviados (e-mail, telefone com hash, `fbp`/`fbc`).
- [ ] **No Gerenciador de Anúncios:** com a primeira venda real, a compra aparece na coluna Resultados da campanha. Se a venda saiu na plataforma e **não** apareceu no Meta em até algumas horas, é rastreamento: **pausa a escala** (não a campanha) e volta para o Dev.

## 4. Conferência contínua (rotina diária)
- Compare **vendas na plataforma** x **compras no Meta** do dia anterior. Diferença grande e repetida = rastreamento quebrado (não é criativo nem público).
- Diga no relatório, em linguagem simples: "Ontem a Hubla registrou 5 vendas e o Facebook viu 5: o rastreamento está certo." ou "A Hubla registrou 5 e o Facebook viu 2: estou pedindo ao Dev para conferir."
- Enquanto o rastreamento estiver quebrado, **nenhuma regra do Mandato escala** (os números estão errados).

## 5. Para o leigo (como explicar)
"O pixel é um código que avisa o Facebook quando alguém compra. Sem ele, o Facebook não sabe quem comprou e não consegue achar mais gente parecida. Vamos ligar isso agora, eu e o Dev, e fazer uma compra de teste para ver a venda aparecer lá. Leva uns 15 minutos."
