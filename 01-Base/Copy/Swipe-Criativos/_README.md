---
type: reference
status: active
created: 2027-10-14
updated: 2027-10-21
language-content: pt-br
language-properties: en
tags:
  - tipo/referencia
  - escopo/produto-cofre
  - tema/swipe-anuncios
  - fonte/swipe-criativos
related:
  - "[[_Guia-de-Analise]]"
  - "[[_Indice]]"
  - "[[Diretriz-Criativos]]"
---

# Swipe de Criativos · 437 anúncios de Meta Ads analisados

> **Base de estudo.** Use como referência de **mecânica** (formato, gancho, estrutura, prova, CTA). Orientação de estilo (não trava): não copie a peça inteira de outro como se fosse sua.

## Como usar (pessoas e agentes)
1. **Comece pelo [[_Indice]].** A seção ⭐ lista os 79 criativos com aproveitamento 3.
2. **Cada nota em `Criativos/`** tem até 3 camadas: 🧠 **Análise** (a ficha), 🖼️ **Tela/Peça** (texto lido da imagem) e 🎙️ **Fala** (transcrição automática com tempo).
3. ⚠️ **Números, nomes e valores: confie na camada de tela**, não na fala. A transcrição automática erra nomes de produto.
4. **Filtre pelo frontmatter:** `format`, `hook-type`, `proof-type`, `cta-type`, `reuse`, `media`, e os filtros de origem (`site-strategy`, `site-objective`, `site-placement`, `site-niche`). Exemplo Dataview (ajuste o caminho para onde a pasta estiver no seu cofre):
   ```dataview
   TABLE format, hook-type, cta-type, duration FROM "Swipe-Criativos/Criativos"
   WHERE reuse = 3 AND media = "video" SORT creative-id DESC
   ```
5. **Os rótulos** estão definidos no [[_Guia-de-Analise]].
6. **Aproveitamento (`reuse`, 0 a 3)** foi dado para um produto de exemplo, a Talk Unleashed (agentes de IA que vendem pelo direct do Instagram). Para o seu produto, use como ponto de partida e reavalie.

## Origem

As peças vieram da biblioteca de anúncios **Swipe Unleashed (Elmer)**; os "filtros de origem" (`site-*`) são os dessa biblioteca. A análise, a classificação e o aproveitamento são nossos.

## Números da base
- **437 criativos:** 155 vídeos (cerca de 174 min no total, média de 68 s), 281 imagens e 1 PDF. A numeração original foi mantida, então há saltos.
- **Filtros de origem** (incompletos, muitos sem posicionamento):
  - **Nicho:** Marketing Digital 366, Negócios 20, E-commerce 15, Outros 9, IA + Marketing Digital 7, Finanças 4.
  - **Estratégia:** Lançamento Gratuito 119, Lançamento Pago 71, Sessão Estratégica 27, Low Ticket 19, Página de Vendas 11, Aplicação Direta 11.
- **A classificação da base:**
  - **Formatos:** foto do expert + headline 89, tipográfico 49, talking head 48, oferta direta 41, talking head + b-roll 40, convite de evento 21, print falso 19, legenda cinética 13, esquete 12.
  - **Ganchos:** pergunta 50, chamada de público 50, contraintuitivo 47, curiosidade 39, número/resultado 37.
  - **CTA:** clique no link 181, inscrição em evento 100, compra 63, aplicação 36, **direct 14, comentar palavra 5**.
  - **Aproveitamento:** 79 com nota 3, 154 com nota 2, 162 com nota 1, 42 com nota 0.
- **Como foi feito:** os vídeos passaram pela skill `video-to-text` (fala e tela), as imagens foram lidas por um modelo de visão e as fichas foram preenchidas por agentes seguindo o guia.

## Padrões que se repetem
1. **Teste de gancho:** o mesmo roteiro em vários cortes, trocando só a primeira frase. Exemplos: #007 a #040, #096 a #100, versões #051/#060 e #401/#420.
2. **Story nativo que puxa para o direct:** texto em fundo preto, seta ou círculo desenhado à mão e "manda X no direct" ou "responde 10K". Exemplos: série "Sem Promessa" (#014 a #026), #170, #179, #181, #184, #188, #371, #379.
3. **Imitar a interface do Instagram ou do celular** para parecer conteúdo orgânico:
   - caixinha de perguntas (#059, #182, #185, #358);
   - nota do iPhone (#074, #095);
   - aviso de "Conteúdo Sensível" (#381);
   - alerta de "Ação Pendente" e lembrete do iOS (#207, #209);
   - enquete (#231).
4. **O anúncio é a própria prova:** "veja com seus próprios olhos", com o produto rodando na tela. Exemplos: #411, #412, #416, #417. E "esta foto foi gerada com o método" (#136, #141).
5. **Tirar a culpa do suspeito óbvio e apontar o culpado real:** "não é seu closer que é ruim", "seu marido não é o problema" (#438), "pare de usar seu SDR para fazer faxina".
6. **Ensinar antes de vender:** conteúdo útil nos primeiros dois terços e a oferta só no fim. Exemplos: #101, #109, #110, #269, #406, #422.
7. **Esquete ou cena de humor que vira dor:** "seu perfil morreu", no hospital (#433); carro de som (#447); objeção encenada com "ai, mas…" (#421).
8. **Funil de evento completo:** captura, lembrete de véspera ("HOJE ÀS 20H", "ative o lembrete") e remarketing que cita a ação anterior ("eu sei, você chegou até aqui", #448; "você está no meu remarketing").
9. **Low ticket com âncora do dia a dia:** "por menos que uma pizza", preço riscado, lista de entregáveis com ✅ e "toque em saiba mais".
10. **A IA vendendo por você como ângulo** (#097, #118, #147, #210, #217, #241, #249, #250). O #097 diz que "o infoproduto do futuro é um agente de IA". Exemplo: para a Talk Unleashed, são referências diretas de posicionamento e de concorrência.

## Problemas conhecidos
- **Duplicatas ou quase duplicatas:** #051/#060, #098/#099, #401/#420, #342/#343, #274/#276. Séries de variação: #154 a #159, #160 a #164, #424 a #428.
- **Material didático dentro da peça** (anotações de design): #149 a #152.
- **Fora da base:** 14 itens sem arquivo ou sem conteúdo analisável (só música ou fala ininteligível) foram descartados.
