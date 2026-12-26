# Anatomia por tipo de página (ordem, função, CTA)

> Use **antes da pesquisa de estrutura** (etapa 1 da skill). Primeiro diga qual é o tipo de página; depois encaixe a copy do usuário na ordem do tipo. A copy continua literal: aqui se decide **ordem e função de cada seção**, nunca o texto.
>
> Este arquivo decide a espinha. O visual (fundo, ícones, diagramas, animações) continua sendo o do `PLAYBOOK.md`.

## Três regras que valem para todo tipo

1. **Uma página, um trabalho, uma ação.** Comprar, WhatsApp, inscrição ou agendamento. Pode haver seis botões; todos vão para o mesmo destino.
2. **Quem vende decide o tamanho.** Se o vídeo vende, a página embaixo dele só sustenta a promessa. Sem vídeo, o texto faz o trabalho inteiro e a página é longa.
3. **Argumento antes do preço.** Quem chega frio do anúncio e vê o preço antes de entender o que compra compara com a coisa errada e sai.

Cada seção recebe um **trabalho** (que objeção quebra, que prova entrega, para onde empurra) antes de receber layout. Se a copy do usuário vier numa ordem que fere estas regras, **não reordene sozinho**: proponha a ordem nova numa linha, junto da pausa da etapa 2.

## Como identificar o tipo

| Sinal no briefing | Tipo provável |
|---|---|
| Tem VSL e o vídeo faz a venda inteira | 1a. VSL mínima |
| Tem VSL, mas o público também lê, volta depois ou precisa de vários botões | 1b. VSL com página longa oculta |
| Sem vídeo, ou vídeo curto de apoio; produto barato, evento datado | 2. Página longa |
| Várias perguntas antes da oferta, resultado "seu plano", "seu diagnóstico" | 3. Quiz |
| Live, aula, evento gratuito, isca, grupo | 4. Captura para evento |
| Serviço vendido 1 a 1, "proposta para [cliente]" | 5. Proposta comercial |
| Clínica, consultório, escritório, prestador local | 6. Site de serviço profissional |

Na dúvida entre dois, pergunte ao usuário numa linha (é uma das 2 perguntas permitidas do briefing).

---

## 1a. VSL mínima

Para oferta vendida inteira pelo vídeo, tráfego frio.

| # | Seção | Trabalho |
|---|---|---|
| 1 | Aviso no topo | Só condição real e verificável |
| 2 | Título | Resultado mais a objeção principal ("[RESULTADO] mesmo que [OBJEÇÃO]") |
| 3 | Player | Convite para ativar o som (o autoplay mudo é o padrão dos players) |
| 4 | Abaixo do player | No máximo o que sustenta a promessa: credencial, referência, aviso de privacidade |
| 5 | Botão | Nasce **no segundo em que o preço é dito** no vídeo, nunca antes |
| 6 | Rodapé | Razão social, CNPJ, contato, termos |

**CTA:** um só, revelado no segundo do preço. Nada de botão no carregamento.

## 1b. VSL com página longa oculta

Mesma abertura da 1a. No segundo do preço, aparece embaixo do vídeo a **carta de vendas inteira** (a sequência do tipo 2, do item 5 em diante), com vários botões ao longo da rolagem.

Mecânica:
- O bloco é liberado pelo script do player com o tempo do pitch (VTurb e Panda Video têm isso). Guarde a liberação para quem volta (`localStorage`), assim quem retorna já vê a oferta.
- No modelo Next, o bloco oculto é um componente cliente com estado `liberado`. **Enquanto não libera, o bloco não precisa estar no HTML** (renderize só depois); se ficar no HTML com `hidden`, lembre que robô lê e que `[hidden] { display: none !important; }` precisa estar no CSS.
- O evento `ViewContent` dispara **no segundo do preço**, não no carregamento (ver `MEDICAO.md`).

## 2. Página longa (aberta)

Carta de vendas sem esconder nada, com ou sem vídeo no topo. Presentes em toda página longa que funciona: botão, prova, entregáveis e FAQ.

| # | Seção | Trabalho |
|---|---|---|
| 1 | Aviso | Condição real, sem data fictícia |
| 2 | Título | "[RESULTADO] mesmo que [OBJEÇÃO 1], [OBJEÇÃO 2] e [OBJEÇÃO 3]" |
| 3 | Vídeo (se houver) | Apoio, não o vendedor |
| 4 | **Primeiro botão cedo** | Por volta de 1/3 da página, antes da prova, para quem já decidiu |
| 5 | Dor e lista "cansado de" | Identificação |
| 6 | Para quem é | Filtro (no padrão: alternância "é para você / não é") |
| 7 | Mecanismo | O que é o produto em uma frase, com antes e depois |
| 8 | Prova | A objeção como título da galeria ("Mas meu perfil é pequeno..."), prints autorizados |
| 9 | Entregáveis | Fases ou módulos, cada um com 2 ou 3 benefícios |
| 10 | História | Quem ensina ou quem somos, com um número verificável. Vem **depois** dos entregáveis |
| 11 | Bônus, pilha de valor, preço | Parcela primeiro, depois à vista |
| 12 | Garantia | Com o caminho do reembolso |
| 13 | FAQ | Abre pela objeção número um |
| 14 | Dois cenários | "Daqui a [PRAZO], onde você estará?" e o último botão |
| 15 | Rodapé | Razão social, CNPJ, contato real, termos que abrem |

**CTA:** cedo (item 4), depois do preço (11), depois da garantia ou FAQ, e no fecho (14). No celular, a barra fixa com botão do padrão cobre o resto.

## 3. Quiz

A primeira pergunta já na capa. O quiz leva à VSL ou à oferta. Os que funcionam não ramificam: a resposta muda no máximo o texto devolvido.

| Formato | Telas | Pede contato? | Para quê |
|---|---|---|---|
| Compromisso | cerca de 4 | não | Quatro "sins" crescentes (sou do público, tenho o sintoma, quero a solução, vou assistir até o fim) para aceitar um vídeo longo |
| Meta | cerca de 8 | não | A pessoa declara o objetivo e recebe um resultado que usa a resposta |
| Venda fatiada | dezenas | no fim | O quiz vende tudo; o contato vem depois do diagnóstico e a oferta usa nome e respostas |

Regras:
- **Peça contato só se a oferta vai usar as respostas.** Se a venda é na VSL, o quiz não captura.
- **O quiz faz o que o anúncio disse que ele faz** e a duração anunciada é a real.
- **Resultado "personalizado" usa de fato a resposta.** Projeção que ignora a resposta não entra.
- No padrão, o quiz é um componente cliente com uma tela por vez, barra de progresso e botões de 44 px no mínimo (ver `LENTES-APPLE.md`).

## 4. Captura para evento ou isca

| # | Seção | Trabalho |
|---|---|---|
| 1 | Faixa de agenda | "TODA [DIA] · SEMPRE ÀS [HORA] · GRATUITO" |
| 2 | Título em pergunta e botão | "O que separa [RESULTADO GENÉRICO] de quem [RESULTADO DESEJADO]?" |
| 3 | Quatro dores em cartões e um diagnóstico | "O que trava você é [CAUSA SIMPLES]" |
| 4 | Três entregáveis do evento | O que a pessoa sai sabendo |
| 5 | "Tudo isso de graça" e botão | Reforço |
| 6 | Bio curta | 2 ou 3 números verificáveis |
| 7 | Formulário curto | Nome, e-mail, WhatsApp; em janela depois do clique |

Depois do envio: página de obrigado que dispara `Lead` e leva ao grupo ou conteúdo em 1 a 2 segundos, repassando UTM e o mesmo `event_id` (ver `MEDICAO.md`). Link do grupo por encurtador próprio, para trocar o destino sem mexer na página. Escassez só de acesso real ("não fica gravado"), nunca prazo que vence hoje.

## 5. Proposta comercial

Para quem vende serviço: um link no lugar da proposta em texto. Dez seções, alternando fundo para dar ritmo (no padrão, os temas de seção do v6 resolvem isso).

1. **Hero:** "Proposta para [Cliente]", o tema em duas palavras, título com o benefício, subtítulo com o método em uma frase, botão para o investimento e botão para agendar.
2. **O momento:** a situação nas palavras do cliente. Só o que ele disse vira afirmação.
3. **A virada:** por que o jeito comum não resolve, e três pilares reais.
4. **O escopo:** um card por entregável, com o que o cliente sai tendo.
5. **A jornada:** fases numa linha do tempo (no celular, ciclo; nunca linha vertical de passos).
6. **Antes e depois:** duas colunas que se correspondem item a item.
7. **Quem conduz:** foto, bio, números verificáveis, time.
8. **Investimento:** pilha de valor e fechamento (regras abaixo).
9. **Próximo passo:** agendar ou WhatsApp, com mensagem pronta do ponto de vista do cliente.
10. **Rodapé.**

Entrega: rota **privada** do site, com `noindex`, fora do menu, do sitemap e do `llms.txt`, og:image neutra (ver `SEO-GEO.md`).

## 6. Site de serviço profissional (clínica, consultório, escritório)

- **Objetivo único:** WhatsApp do atendimento, com mensagem só de agenda ("Olá, gostaria de agendar [serviço]. Meu nome é ___ e os dias que me servem são ___ (Página: site)").
- **Ordem que funcionou:** barra fixa com o botão; hero com a frase que o cliente diz na consulta; reconhecimento da queixa nas palavras dele; o ciclo do problema; evidência publicada com a referência do estudo; o método em passos, sem nome comercial; o que a pessoa leva da consulta; quem é o profissional (credenciais, números de carreira com fonte); para quem é, em dois perfis; como agendar em três passos; FAQ; fecho.
- **Regra do conselho profissional manda no texto e no SEO.** "Melhor" e promessa de prazo de recuperação costumam ser proibidos. Se a copy do usuário tiver algo assim, avise; não corrija sozinho.
- **Estudo citado é conferido na fonte** (título, revista, ano) antes de publicar.
- **Travas** (endereço, número de registro, nome de quem aparece) ficam desligadas no `lib/config.ts` até a aprovação, e **fora do HTML** enquanto desligadas.
- **Número grande repetido** (anos, atendimentos) pode aparecer no hero e na seção do profissional: no celular eles ficam muito distantes.
- Título da página com serviço e lugar ("[Serviço] em [cidade] | [Nome]").

---

## A oferta na página

- **Coerência do anúncio ao checkout:** mesmo nome, preço, parcela, garantia e prazo de acesso no anúncio, na página, no FAQ e no checkout. Diferença entre etapas é o primeiro motivo de desconfiança.
- Preço dito primeiro em parcela; preço cheio só como âncora riscada, e só se existir de verdade.
- **Uma âncora limpa** ("de R$ X por R$ Y") com o corte visível. Duas âncoras próximas enfraquecem.
- Desconto com motivo dito. Validade só se for real.
- Acesso limitado (1 ano, por exemplo): valor e regra de renovação **antes do botão**, iguais no vídeo, no FAQ e no checkout.
- Garantia maior que os 7 dias da lei, incondicional, é o argumento de menor risco.
- Cupom só no vídeo, depois do preço; não aparece na página.
- **Um link de checkout por página ou variante**, para ler cada entrada separada.
- **Teste de variante com endereço próprio** (no padrão: `/b`, `/c`, com `noindex`). Cada anúncio aponta para uma. Alternador aleatório dentro da página mistura os dados.

## O que não copiar (nem que a referência faça)

Se a técnica funciona **por ser falsa**, ela não entra. Se funciona **pela forma**, entra com conteúdo verdadeiro.

- Data-limite que sempre vence hoje ou amanhã (gerada pelo navegador).
- "Pesquisa" com período que termina no dia da visita.
- Comentários e depoimentos fabricados ou reciclados.
- Barra de progresso falsa no player.
- CNPJ, aviso legal ou termos ausentes.
- Logotipo de órgão público sem relação com a oferta.
- Garantia de ganho, promessa corporal com prazo, garantia condicional a resultado.
- "De graça" que vira taxa no checkout; "aula gratuita" que é vídeo de venda permanente.
- Projeção "personalizada" que ignora a resposta.

Passam: contagem que expira o preço de fato, número calculado das respostas reais, vagas contadas de verdade.

Se a copy do usuário trouxer algum item da lista proibida, **avise no final com o motivo** (risco de bloqueio de conta de anúncio e de reclamação). A decisão é dele.
