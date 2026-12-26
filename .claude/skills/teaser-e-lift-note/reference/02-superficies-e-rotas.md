# 02 · Superfícies digitais, rotas e exemplos extras

Regras de campo por superfície. Limites de caracteres são referência prática: sempre confira na prévia real do app e do aparelho da persona. Exemplos fictícios.

## 1. E-mail: remetente + assunto + pré-header

- **Remetente** é o primeiro teaser. Nome de pessoa abre mais conversa que nome de empresa; o nome precisa ser o mesmo que assina o e-mail.
- **Assunto:** 3 a 7 palavras; a palavra que carrega a ideia vai no começo (o fim é cortado no celular).
- **Pré-header:** trate como a segunda linha do teaser. Ele completa o assunto, nunca repete. Se o editor do e-mail não tem campo de pré-header, a 1ª linha do corpo vira pré-header: escreva-a sabendo disso.
- **Eco:** a 1ª linha do e-mail retoma a promessa do par assunto/pré-header com outras palavras.
- **Caixa:** frase normal ou tudo minúsculo, conforme a voz. Nada de Title Case.
- **Proibido:** "Re:"/"Fwd:" sem conversa anterior; urgência sem prazo real; promessa que o e-mail não cumpre.

Pares fictícios bons:
- "o boleto que ninguém abriu" / "R$ 640 que a loja deixou na mesa em março"
- "3 abas" / "foi o que sobrou depois que a gente apagou o resto"

## 2. YouTube e vídeo longo: título + thumbnail

- Título com a ideia nos primeiros ~60 caracteres.
- Thumbnail com 2 a 5 palavras que **complementam** o título (um diz o problema, o outro a pista), nunca repetem.
- **Eco:** a promessa do par aparece falada nos primeiros 5 a 15 segundos e a cena da thumbnail aparece nos primeiros 30.
- Em VSL hospedada (página), a "thumbnail" é o frame de capa do player com a frase de play: mesma lógica.

## 3. Reels, capa e carrossel

- Capa ou card 1 com até 8 palavras; uma ideia.
- **Eco:** a 1ª fala do reels ou o card 2 continuam exatamente o que a capa prometeu.
- Sem segredo revelado na capa.

## 4. Primeira linha de legenda

- O que aparece antes do "mais" (~125 caracteres) é o teaser. Ele precisa gerar o toque.
- Abrir com cena, número ou frase do meio da conversa. Saudação ("Oi, gente!") gasta a linha.
- **Eco:** a 2ª linha paga a 1ª.

## 5. Prévia de notificação do WhatsApp

- Aparece o nome do grupo ou contato e o começo da mensagem (em geral 1 a 2 linhas, varia muito).
- A frase forte abre a mensagem. Link na linha seguinte, nunca na primeira (a prévia do link pode ocupar o espaço).
- Em grupo de lançamento, o nome do grupo funciona como remetente: alinhe com a promessa da campanha.
- Em template de API (utility/marketing), o texto passa por aprovação da Meta: rota 1 e rota 10 costumam ser as mais seguras. Detalhe em `whatsapp-api-templates`.
- **Eco:** o resto da mensagem e a headline da página do link.

## 6. Texto acima do criativo (anúncio)

- Complementa o criativo; não descreve a imagem.
- **Eco:** headline da página de destino. Anúncio que promete uma coisa e página que abre com outra derruba conversão e qualidade do anúncio.

## 7. Rotas: perguntas de geração

| # | Rota | Pergunta que gera o teaser |
|---|---|---|
| 1 | Envelope em branco | como eu escreveria se fosse um e-mail pessoal sem nada para vender? |
| 2 | Número | qual número do lead é quebrado, crível e tem lastro? |
| 3 | Pergunta | qual pergunta a persona responderia "sim, eu" sem pensar? |
| 4 | Meio da conversa | o que ela acabou de pensar, e qual é a minha resposta? |
| 5 | Testemunho | qual fala literal de cliente cabe na promessa e na superfície? |
| 6 | Motivo | por que estou escrevendo hoje, e não mês que vem? (fato real) |
| 7 | Segredo | qual é o efeito do segredo que posso mostrar sem nomeá-lo? |
| 8 | Nome novo | o apelido do mecanismo tem uma promessa colada nele? |
| 9 | Consequência | qual cena concreta mostra o custo de continuar igual? |
| 10 | Continuidade | o que eu prometi na peça anterior e ainda devo? |

## 8. Lift notes: esqueletos por tipo (adaptação digital da estrutura de Ford)

**L1 · Nota do expert (e-mail ou mensagem antes do link)**
`[saudação curta] → [motivo real de escrever agora] → [1 benefício ou curiosidade sem tocar o cofre] → [promessa de prova adiante] → [link] → [prazo real, se houver] → [assinatura]`

**L2 · Outra voz**
`[quem fala e por que é crível] → [a objeção, dita como ela pensava] → [o que aconteceu, específico] → [o ponto reforçado: garantia/bônus/suporte] → [link]`

**L3 · Entrega / bounce back**
`[confirmação e acesso] → [primeiro passo para ter resultado rápido] → [próxima oferta ligada à compra, em 1 frase] → [condição e prazo reais] → [botão]`
Regra: a nota de entrega não pode atrasar o acesso ao que foi comprado nem colocar a próxima oferta acima do botão de acesso.

## 9. Diagnóstico rápido de teaser já em uso

| Sintoma nos números | Hipótese provável | Ação |
|---|---|---|
| abre muito, clica pouco | sem eco ou isca e troca | Portão 1 e 2; ajustar 1ª linha |
| abre pouco, quem abre clica | teaser fraco, peça boa | gerar rotas 2, 3, 7 contra o controle |
| teaser novo ganha 1 semana e cai | novidade gasta; peça pode estar cansada | `refresh-de-controle` (vem no Orquestrador) |
