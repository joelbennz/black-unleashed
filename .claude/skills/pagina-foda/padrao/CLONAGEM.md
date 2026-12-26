# Clonagem de uma página de referência

> Variante da skill para quando o usuário diz "quero uma página **igual a esta**" e manda um link. Clonar aqui é **recriar a estrutura a partir da observação**: ordem, ritmo, função de cada seção, comportamento, mecânica. O conteúdo (texto, prova, marca, mídia) é do usuário.
>
> O visual continua passando pela etapa 2 (direção visual) e pelo padrão da casa. A referência entra como **mais uma referência visual** e como **espinha de seções**, não como arquivo copiado.

## Pode e não pode

| Elemento | Pode? | Como |
|---|---|---|
| Ordem das seções, função, ritmo, proporção | Sim | É o que se estuda. Vai na ficha de seção |
| Mecânica (botão no minuto do preço, quiz de compromisso, seletor mensal/anual) | Sim, em versão verdadeira | Técnica que funciona por ser falsa não entra (ver `ANATOMIA-POR-TIPO.md`) |
| Layout e comportamento visual (grade, animação, carrossel) | Sim, recriado | Refeito com os componentes do padrão. Não tão parecido que o público confunda as marcas |
| Texto | Não | A copy é a do usuário. Tradução literal da referência fica só na ficha de estudo |
| Nome, logo, marca, slogan | Não | Nunca |
| Fotos, vídeos, ilustrações, ícones desenhados por eles | Não | Material do usuário, Magnific (com a trava de créditos) ou arte animada no idioma do padrão |
| Fonte | Gratuita sim; paga não | Paga troca por gratuita equivalente, registrada na tabela de ativos |
| Código (HTML, CSS, JS, bundle) | Não, para dentro do projeto | Ler para entender é estudo; copiar arquivo deles, não |
| Números, depoimentos, logos de clientes, selos | Nunca | Prova é só a do usuário, com fonte. Sem prova: `[PROVA PENDENTE]` visível |

## Linha ética: método sim, identidade não

Da referência se leva o **método**: escala tipográfica, espaçamento, hierarquia, ritmo das seções, a função de cada bloco, o tipo de interação. Nunca se leva a **identidade**: a paleta exata, a fonte característica (paga ou não), a voz do texto, o arranjo marcante do hero que faz alguém reconhecer a marca, ilustrações e ícones no estilo próprio deles.

O teste prático é a pergunta "com que marca parece?" (etapa 7 da skill, item 5): um agente sem contexto olha o print do hero; se ele disser a marca da referência, a página passou do limite. Troque o que denunciou e repita até a resposta ser "não lembra nenhuma marca específica" ou a marca do próprio usuário.

> Por que isso importa no Brasil: imitar o conjunto visual de outra empresa a ponto de confundir o público pode ser tratado como **concorrência desleal** (Lei de Propriedade Industrial, Lei 9.279/1996), mesmo sem copiar logo nem texto. O "conjunto-imagem" (trade dress) é protegido pela jurisprudência. Não é aconselhamento jurídico: na dúvida, afaste-se mais da referência.

**Página com proteção contra cópia ou contra automação:** não contorne. Estude pelo navegador normal, com prints, e anote que a captura automática foi bloqueada.

## Os 7 passos

### 1. Coleta (tudo em disco, o chat recebe o resumo)

Os scripts estão em `padrao/ferramentas/` (instalação no `README.md` de lá). Grave numa pasta `capturas/` do projeto, não na skill.

| O quê | Comando |
|---|---|
| Página inteira (celular e desktop) + copy na ordem + inventário | `node <ferr>/captura_pagina.js <url> capturas/ref ref_c1` |
| Segunda captura, horas depois | o mesmo, com `ref_c2` |
| Mudou entre as duas? (teste A/B) | `python3 <ferr>/compara_capturas.py capturas/ref/ref_c1_copy.md capturas/ref/ref_c2_copy.md` |
| A página numa imagem só, para ver a sequência | `python3 <ferr>/tira_pagina.py capturas/ref/ref_c1_mobile.png` |
| Animação ou demo em quadros nítidos | `node <ferr>/grava_demo.js <url> "texto:frase da demo" capturas/demos nome` |
| Raio-x do HTML (SEO, pixels, player, checkout) | `python3 <ferr>/analisa_lp.py <url>` |
| Tokens visuais (fontes, tamanhos, cores, quebras) | Chrome DevTools MCP com `getComputedStyle` |

(`<ferr>` = `<SKILL>/padrao/ferramentas`, a pasta de ferramentas desta skill)

Cuidados de coleta:
- **Duas capturas com horas de intervalo.** Página de VSL pode virar outra em duas horas.
- **O IP decide país, moeda e às vezes o preço.** Anote o país de cada captura.
- **Leia o oculto:** em página de VSL a carta inteira está no HTML escondida até o preço. O `captura_pagina.js` marca esses blocos como `[OCULTO ATE O CTA]` e tira um print "revelado".
- **Registre a consulta, não só o resultado:** URL, data, hora, país.

### 2. Preço, eventos e experimentos no código (só leitura)

Quando a página não mostra preço, ele costuma estar no JavaScript que o navegador recebe. Liste os scripts do próprio domínio e procure `price`, `monthly`, `annual`, `price_1` (Stripe), a lista de eventos (`fbq('track'`, `track("`) e experimentos (`featureFlag`). Registre que o dado veio do código.

### 3. Fichas de seção

Uma ficha por seção, na ordem da página (`fichas-de-secao.md` na pasta da página):

```markdown
### Seção NN · [nome curto]
- tipo: [hero | aviso | dor | para_quem_e | mecanismo | prova | entregaveis | historia | bonus | preco_cta | garantia | faq | dois_cenarios | captura | rodape | outro]
- posição: [NN de TT] · altura desktop/celular: [px]
- visibilidade: [sempre | depois do pitch, aos N s | depois do clique]
- interação: [estática | entrada | loop | carrossel | seletor | sanfona | vídeo | digitação]
- botão: [texto] -> [destino]
- variou entre c1 e c2: [sim, o quê | não]
- função na venda [ANÁLISE]: que objeção quebra, que prova entrega
- comportamento [FATO]: estados e tempos medidos, o que muda no celular
- transposição: [fica | traduz | troca | não copia] + o que entra da copy do usuário
```

Marque cada trecho como **[FATO]** (observado, com fonte), **[ANÁLISE]** (leitura sua) ou **[MODELO]** (esqueleto). Hipótese nunca como fato. A copy integral da referência, se registrada, fica **só** na ficha.

### 4. Tabela de preservação de ativos

Todo ativo grande da referência recebe um destino **antes** de construir. Nada é baixado do site deles para o projeto.

| # | seção | ativo | tipo | como é na referência | destino | o que entra no lugar | impacto | aprovado por |
|---|---|---|---|---|---|---|---|---|
| 1 | Hero | vídeo de demo | vídeo | autoplay mudo | substituído | demo do produto do usuário | nenhum, se existir | |
| 2 | Prova | logos de clientes | logo | faixa rolante | removido | só clientes do usuário que autorizaram | alto | |

Destinos: **recriado** (refeito da observação), **substituído** (ativo do usuário), **aproximado** (mais simples; precisa do ok do usuário), **removido** (com motivo), **pendente**. Imagem gerada por IA de pessoa real: aceite de quem aparece, imagem por imagem.

### 5. Transposição

Elemento por elemento: **fica**, **traduz** (mesma função, texto do usuário), **troca** (outra prova, ativo ou oferta) ou **não copia** (risco). Referência de outro país: preço em real (sem converter o valor de fora), Pix e parcelado, Código de Defesa do Consumidor (arrependimento de 7 dias), LGPD.

- **Fiel na forma, verdadeiro no conteúdo.** O que funciona é o tipo de gancho, a estrutura e a ordem; o texto é do usuário.
- **A página só promete o que o produto entrega no dia em que sobe.**
- **Uma alegação, um número, uma fonte**, iguais em todo lugar.

### 6. Construção, seção por seção

Segue as etapas 3 e 4 da skill. Para cada seção: compare com o print da referência nas larguras, construa com os componentes do padrão, encaixe a copy do usuário pela função da seção, deixe responsiva **antes** de passar para a próxima.

### 7. Validação e relatório de fidelidade

- Prints lado a lado (referência e página nova) em 1440, 768 e 390, salvos em `validacao/` do projeto.
- Cada animação com os mesmos estados e tempos aproximados.
- Nenhum texto, número, nome, depoimento, logo, foto ou código da referência na página nova (confira por busca de frases da `ref_c1_copy.md` no código).
- **Teste "com que marca parece?"** feito e passado (ver "Linha ética" acima). O resultado entra no relatório.
- Todos os links com destino; medição conferida (`MEDICAO.md`).
- **Compilar não é terminar.** O que não ficou igual vira linha do relatório, nada some em silêncio:

| Seção | Situação (concluído, aproximado com ok, bloqueado, não implementado) | O que ficou diferente | Motivo |
|---|---|---|---|

Antes de entregar, uma leitura fria: peça a um agente sem contexto que leia o resultado do zero e aponte link quebrado, contradição, número sem fonte e lacuna escondida.
