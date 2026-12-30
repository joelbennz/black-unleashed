# Os cinco pedidos

Preencha tudo que está entre colchetes. Linha que não se aplica sai inteira. Só vai para a ferramenta sem nenhum colchete aberto. Mostre em bloco de copiar. O idioma do pedido é o da pessoa.

## 1. Ver o objeto

```text
Quero [o objeto], para [para que serve e quem usa], em [lugar].

O que tem de caber: [produto ou aparelho], com [largura x altura x profundidade] mm e [peso] g.
Espaço disponível: [largura x profundidade x altura] mm.
O que se mexe: [o movimento e até onde vai, ou "nada se mexe"].

Como vai ser feito: [impressão 3D, corte ou outro], em [material, ou "no material que você escolher pelo peso e pelo calor do lugar, explicando a escolha"], com peças de até [tamanho] mm. [Impressora e bico, ou "vou mandar imprimir fora".] Vou fazer [quantidade]. Segura o peso [o tempo todo, por 10 anos | só durante o uso], num lugar de até [temperatura] °C. Parafusos e peças prontas podem entrar na lista de compras.
Guardado ou no carro: fica [vazio | com o peso], num lugar de até [temperatura] °C.
Limites do uso: [o que nunca acontece, por exemplo "as velas ficam sempre apagadas"].

Visual: [cores com código, acabamento, estilo]. Não quero [o que evitar]. Nenhum logotipo.

Na aba Experimentar, monte a cena de uso, com [o movimento principal, ou "o produto no lugar"] num botão.

Os testes que você vai fazer: [teste 1 com número]; [teste 2 com número]; [teste 3 com número].

Faça em duas etapas. Primeiro, monte o modelo completo, com cor, e a cena funcionando, e pare para eu ver, dizendo o que ainda não testou. Só depois do meu sim, faça os testes, corrija e prepare compras, impressão e montagem.

Pode decidir o resto sem me perguntar. Escreva tudo em português do Brasil, com medidas em milímetros. As informações deste pedido valem só para este projeto: não guarde na memória.
```

**Tamanho máximo da peça:** quem tem impressora usa a mesa dela (confira o modelo com a pessoa). Quem não tem pergunta à gráfica. Sem resposta, use 220 mm, que cabe numa impressora comum, e avise que é suposição.

**Peso o tempo todo ou só durante o uso:** na dúvida, o tempo todo por 10 anos, que é a conta mais dura. "Só durante o uso" serve para o que fica vazio e guardado entre um uso e outro.

**Logotipo:** se a marca vai na peça, a pessoa anexa o SVG ou DXF dela na conversa e o pedido diz onde e de que tamanho. Aí a frase "Nenhum logotipo" sai. Traço com menos de 1,5 mm costuma se perder.

**Só para ver** (ideia ainda sem fabricação, e todo objeto de risco): tire a linha dos testes, troque a linha "Como vai ser feito" por "É só para ver e discutir; não vou fabricar." e o parágrafo das duas etapas por:

```text
Monte o modelo completo, com cor, e a cena funcionando, e pare. Não prepare compras, impressão nem montagem. No fim, liste onde alguém pode se machucar e o que um profissional precisa conferir antes de alguém fabricar.
```

Em peça que segura pessoa e produto de criança, a última frase é: "No fim, liste onde alguém pode se machucar e o que um fabricante com certificação precisa resolver."

## 2. Ajustar o visual

```text
Está quase. Mude só isto e mantenha o resto como está:

1. [ajuste, com medida ou cor quando houver]
2. [ajuste]

Pare de novo para eu ver antes de testar.
```

## 3. Testar, proteger e montar

```text
Aprovado, pode seguir para a segunda etapa. O visual fica como está.

1. Faça todos os testes do primeiro pedido e diga o número de cada um. Mudou alguma peça depois de um teste, refaça o teste.
2. Faça uma revisão de segurança do projeto inteiro: onde alguém pode se machucar, o que pode cair, esquentar, soltar ou quebrar. Nada pesado pode ficar preso só por cola, fita ou silicone.
3. Confira a montagem passo a passo, na ordem: cada peça entra, e cada parafuso pode ser alcançado com a ferramenta.

Corrija o que falhar e teste de novo. Quando as peças pararem de mudar, refaça a revisão de segurança inteira com as peças finais; se ela mudar mais alguma, refaça os testes e a revisão. Só então prepare compras, impressão e montagem.

No fim, me diga: o que testou, com os números; o que falhou no caminho e como corrigiu; quais peças imprimir primeiro, como prova; e do que tem menos certeza.
```

## 4. Voltou com falha

Cite cada ponto do relato, um por linha, e deixe só os itens que servem. Se a revisão de segurança e a montagem já foram feitas com as peças finais e nenhuma vai mudar, tire o parágrafo que as pede. Se só falta refazer a revisão, saem os itens, e a abertura fica "Ainda não vou fabricar."

```text
Ainda não vou fabricar. Antes, resolva o que ficou aberto no projeto atual:

1. [Peça] deu [número], e o mínimo é [número]. Reforce até passar.
2. [Peça] mudou depois do teste. Refaça o teste dela e os que dependem dela, com a medida nova.
3. [Parte] não foi simulada. Calcule o que for possível e diga claramente o que o cálculo não cobre.
4. Falta o teste de [vazio, carga só em cima, mão apoiada]: [o que pedir], com mínimo de [número].
5. O lugar pode chegar a [temperatura] °C. Refaça com essa temperatura as contas que dependem dela.
6. A gráfica sugeriu [material]. Não troque o do projeto: diga se ele passaria nos mesmos testes, com o número de cada um, inclusive no pior caso.

Com as peças finais, faça a revisão de segurança do projeto inteiro, mesmo que já tenha feito antes, e confira a montagem passo a passo, com a ferramenta alcançando cada parafuso. Se isso mudar alguma peça, refaça os testes e a revisão. No fim, atualize compras, impressão e montagem.

Mude a aparência só onde o reforço exigir, e me diga onde. No fim, liste cada teste com o número novo, o que falhou e como corrigiu, e do que tem menos certeza.
```

## 5. No dia de fabricar

```text
Antes de eu fabricar, refaça todos os testes com o cálculo atual. Considere a carga [ligada o tempo todo, por 10 anos | só durante o uso] e a temperatura do lugar onde a peça vai ficar: [temperatura] °C.

Corrija só o que ficar abaixo do fator mínimo de cada teste e teste de novo. Se uma peça mudar de forma, refaça a revisão de segurança e confira outra vez a montagem e a aba Fabricar. Mude a aparência só se o reforço exigir, e me diga onde.

No fim, liste cada teste com o número novo e diga o que mudou.
```

Use a mesma escolha de carga do primeiro pedido. Vitrine com sol e carro fechado contam como quente: carro ao sol pode passar de 50 °C.

---
*v0.5 · sábado 26/12/2027 · modelos 1 e 3 enviados ao 3D Builds no expositor de velas: ele parou para mostrar e entregou o relato como pedido. Depois do teste, o modelo 3 ganhou três coisas: nada pesado preso só por cola, revisão refeita com as peças finais e peças de prova. O modelo 1 ganhou o material à escolha dele, a temperatura de quando está guardado e os limites do uso; o 4, três itens e a revisão que se repete se uma peça mudar; a variante "Só para ver", o fim próprio para o que segura pessoa ou é de criança. Revisão independente no mesmo dia. Essas formas, e os modelos 2, 4 e 5, ainda não foram enviadas. O modelo 3 deixa de ser igual ao do guia.*
*v0.4 · sábado 26/12/2027 · variante "Só para ver" sem fabricação, para objeto de risco.*
*v0.3 · sábado 26/12/2027 · modelo 4 novo (voltou com falha); o do dia de fabricar passa a 5 e aceita mudança visual quando o reforço exige.*
*v0.2 · sábado 26/12/2027 · modelo 3: igual ao do guia. Modelo 1: o do guia, com lugar, quantidade, carga, temperatura, logotipo e memória, e os testes em branco. Dia de fabricar: o do guia, com a escolha da carga e a revisão de segurança. Modelo 2: novo. Nenhum enviado nesta forma.*
