# Parâmetros da Meta (WhatsApp Business Platform) · registro datado

**Data deste registro: 2027-10-22.** Origem: conhecimento do modelo, não consulta à documentação no dia. **Todos os itens abaixo são `[A CONFIRMAR na documentação da Meta]`** antes de subir templates ou orçar campanha. Onde conferir: documentação oficial da WhatsApp Business Platform (seções de templates, categorias, preços e política comercial) e o painel do WhatsApp Manager da conta. Se o dono pedir, a skill usa WebFetch na documentação oficial e atualiza esta tabela com a data da consulta.

## 1. Categorias de template

| Categoria | Para quê | Observação | Status |
|---|---|---|---|
| Marketing | Promoção, oferta, convite, reengajamento, conteúdo promocional | Categoria mais cara; sujeita a limites de frequência por usuário | [A CONFIRMAR] |
| Utility | Atualização ligada a uma ação ou transação que a pessoa iniciou (confirmação, lembrete, status) | Conteúdo promocional dentro de utility leva à reclassificação | [A CONFIRMAR] |
| Authentication | Códigos de verificação (OTP) | Fora do escopo desta skill | [A CONFIRMAR] |

## 2. Reclassificação e revisão

| Ponto | Registro | Status |
|---|---|---|
| A Meta pode reclassificar o template na criação ou depois de aprovado, quando julga que o conteúdo é de outra categoria | Conhecimento geral | [A CONFIRMAR] |
| Existe pedido de revisão no painel para contestar a categoria | Relato da fonte (swipe MCEX F-16): ~95 % reclassificados na criação, > 90 % revertidos após revisão | [REFERÊNCIA DA FONTE, sem data] · processo atual [A CONFIRMAR] |
| Mudanças de política em 2025 alteraram a forma de recategorização (ex.: atualização automática de categoria) | Conhecimento geral, sem data exata | [A CONFIRMAR] |

Postura da skill: escrever utility que seja logística de verdade. Se a Meta reclassificar um texto realmente logístico, pedir revisão; se o texto tinha promoção, reescrever ou aceitar marketing.

## 3. Janela de atendimento e cobrança

| Ponto | Registro | Status |
|---|---|---|
| Janela de atendimento de 24 h a partir da última mensagem da pessoa; dentro dela, mensagem livre | Conhecimento geral | [A CONFIRMAR] |
| Clique em botão de resposta rápida conta como mensagem da pessoa e abre a janela | Prática da fonte (DRV 07 F-F10) | [A CONFIRMAR] |
| Modelo de cobrança por mensagem de template entregue (substituiu a cobrança por conversa em 2025) | Conhecimento geral | [A CONFIRMAR: data e regra] |
| Utility enviado dentro de janela aberta sem cobrança; marketing sempre cobrado | Conhecimento geral | [A CONFIRMAR] |
| Preço por categoria varia por país (tabela Brasil) | Conhecimento geral | [A CONFIRMAR: valores atuais em R$ ou USD] |

## 4. Componentes e limites de texto

| Componente | Limite registrado | Status |
|---|---|---|
| Nome técnico do template | minúsculas, números e sublinhado | [A CONFIRMAR] |
| Cabeçalho de texto | ~60 caracteres, até 1 variável | [A CONFIRMAR] |
| Corpo | ~1.024 caracteres | [A CONFIRMAR] |
| Rodapé | ~60 caracteres, sem variável | [A CONFIRMAR] |
| Botões | até 10 no total; texto de botão ~25 caracteres; tipos resposta rápida, URL, telefone, copiar código | [A CONFIRMAR] |
| Variáveis | exigem exemplo na submissão; corpo não deve começar nem terminar com variável; sem variáveis coladas; proporção de texto fixo maior que de variável | [A CONFIRMAR] |
| Idioma | pt_BR por template; cada idioma é um template | [A CONFIRMAR] |

## 5. Entrega, qualidade e frequência

| Ponto | Registro | Status |
|---|---|---|
| Limite de quantos templates de marketing uma pessoa recebe num período (de todas as empresas); excedente não é entregue | Conhecimento geral | [A CONFIRMAR] |
| Qualidade do número e limites de envio por faixa (tiers) afetados por bloqueios e denúncias | Conhecimento geral | [A CONFIRMAR] |
| Opt-in exigido pela política comercial do WhatsApp; registrar origem e data | Conhecimento geral | [A CONFIRMAR] |

## 6. LGPD (Brasil)

Base legal de consentimento para mensagens de marketing; registro do opt-in (formulário, data, texto aceito); atendimento ao pedido de parar (botão de bloqueio + tag). Revisão jurídica e de anúncio: a revisão de risco do `copy-unleashed` (opcional, só se o dono pedir).

## 7. Como atualizar este arquivo

1. Conferir cada linha na documentação oficial.
2. Trocar `[A CONFIRMAR]` por `[CONFERIDO em AAAA-MM-DD]` e anotar a fonte.
3. Atualizar `metadata.updated` do SKILL.md.
4. Se uma regra mudou o fluxo (ex.: janela, cobrança), revisar a Tabela 3 do SKILL.md.
