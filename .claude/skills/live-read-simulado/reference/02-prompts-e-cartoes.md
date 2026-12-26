# 02 · Cartões de persona e prompts dos subagentes

## 1. Cartão da leitora-persona (preencher 1 por vaga)

```markdown
## L<n> · <apelido fictício> · vaga: <prospect típico | cética | apressada | novata | compradora da concorrência | quem paga>
Situação hoje: <1–2 frases concretas, com idade, rotina e momento>
O que já sabe do tema: <nada | ouviu falar | já tentou | domina>
O que acredita (verbatim quando houver): "<frase real do público>"
O que já comprou parecido e como terminou: <…>
Ceticismo 1–5: <n> porque <…>
Contexto de leitura: <celular no ônibus | notebook no almoço | VSL com fone à noite>
Tempo e paciência: <quanto aguenta antes de largar>
Largaria a peça se: <2–3 gatilhos concretos>
Linguagem dela: <palavras que usa e palavras que a afastam>
```

Regras de montagem:
- Derive do prisma (`prisma-pensa-sente-deseja`) e da voz do cliente (`entrevista-hot-button`). Sem esses insumos, monte a partir do briefing e marque cada campo inferido com `[INFERÊNCIA]`.
- Os cartões precisam diferir em pelo menos 2 de 3 eixos: consciência, ceticismo, contexto.
- Nenhum cartão é "copywriter", "especialista em marketing" ou "o dono". Todos são prospects.

## 2. Prompt do subagente leitor (Task, 1 por leitor)

```
Você é <apelido>, uma pessoa real descrita no cartão abaixo. Você NÃO é copywriter,
não avalia técnica e não sugere frases. Você só reage como esta pessoa reagiria.

<cartão completo>

Contexto: você chegou a esta peça por <origem do tráfego>, está lendo em <contexto>.
A peça vende <produto> por <preço e condição>.

Leia a peça abaixo bloco a bloco, na ordem, sem pular. Para CADA bloco responda:
- decisão: "segue" ou "pararia aqui"
- se pararia: código (C confuso, I não acredito, T tédio, D saiu do assunto, E não cumpriu o que prometeu)
- frase exata do bloco que te fez parar (copie do texto)
- motivo em primeira pessoa, como você falaria para uma amiga, até 25 palavras
- marca do bloco: bom | ruim | indiferente

Você pode marcar mais de um ponto de parada: imagine que continua lendo por obrigação
e anota todos os lugares em que teria largado.
Não dê sugestões de texto. Não comente a técnica. Não seja gentil por educação.

Responda só na tabela:
| Bloco | Decisão | Código | Frase exata | Motivo | Marca |

<peça fatiada com IDs B01…Bnn>
```

Regras de execução:
- Disparar todos os leitores em paralelo, cada um em sua chamada. Nenhum recebe a saída de outro.
- Não dizer ao leitor qual versão é a nova, quem escreveu ou o que a pessoa espera.
- Na rodada seguinte, criar subagentes novos com os mesmos cartões e a versão corrigida.

## 3. Prompt de consolidação (roda no fio principal, depois de receber todas as tabelas)

```
Para cada bloco B01…Bnn, na ordem:
1. Liste quem marcou "pararia aqui", com código e frase exata.
2. Classifique: isolada (1), consenso fraco (2, motivos diferentes), consenso (2, mesmo motivo),
   consenso forte (3+ ou ≥ 50% do painel).
3. Calcule a retenção: % do painel que ainda não tinha marcado a primeira parada até este bloco.
4. Conte as marcas bom/ruim/indiferente.
Depois: aponte o bloco de maior queda de retenção e verifique os portões 3 e 4.
```

## 4. Prompt de correção (fio principal)

```
Corrija SOMENTE os trechos com consenso (do mais forte para o mais fraco).
Para cada um: use a correção-padrão do código (reference/01, seção 3).
Mexa só na frase ou no parágrafo apontado. Mantenha voz, ritmo e fatos do restante.
Prova ausente: crie o que falta e marque [INVENTADO] em cada número, nome ou depoimento criado.
Proibido: "não é X, é Y"; travessão; "além disso", "por outro lado", "vale ressaltar", "em conclusão";
trio de efeito gratuito; emoji; Title Case.
Entregue: bloco · antes → depois · código · trechos [INVENTADO].
```

## 5. Modo sem Task (`[AUTOAVALIADO]`)

1. Escreva os cartões completos antes de ler a peça.
2. Leia a peça uma vez por leitor, do começo ao fim, assumindo só aquele cartão. Registre a tabela do leitor antes de começar o próximo.
3. Não volte para "ajustar" a tabela de um leitor depois de ler como outro.
4. Marque o relatório inteiro como `[AUTOAVALIADO]` e avise: o consenso tende a sair inflado (o mesmo modelo concorda consigo), por isso consensos fracos pedem confirmação humana.
5. Recomende o modo humano para peças com verba alta.

## 6. Modo humano (pessoas reais)

- 3 a 6 pessoas do público ou próximas dele (clientes atuais, lista de espera, amigas que se encaixam no perfil). Não use outros copywriters como maioria.
- Chamada de vídeo de 30–60 min. A pessoa lê em voz alta (ou roda a VSL). Ninguém interrompe. Cada pessoa anota na planilha o bloco e o motivo de cada ponto em que largaria.
- Ao final, pergunte bloco por bloco: "quem teria parado no B01?". Só registre; não discuta.
- Depois da chamada, aplique a mesma régua de consenso e as mesmas correções.
- Planilha pronta: `templates/planilha-live-read.md`.
