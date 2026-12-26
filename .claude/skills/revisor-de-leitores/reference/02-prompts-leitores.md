# 02 · Prompts dos leitores CUBDE e consolidação

Uma chamada Task por leitor; as 4–5 chamadas no mesmo bloco (paralelo). Nenhum leitor recebe marcas de outro.

## 1. Composição dos leitores

Palmer pede gente **com interesse no tema**, não copywriters. Monte 4–5 cartões:

| Assento | Perfil | Função |
|---|---|---|
| R1 | prospect típico, consciência do público-alvo | linha de base |
| R2 | prospect cético (já comprou algo parecido) | sensível a I |
| R3 | prospect apressado, lê no celular | sensível a T |
| R4 | prospect menos consciente, novo no tema | sensível a C |
| R5 (opcional) | comprador anterior do expert | sensível a E (o produto entrega isso?) |

Cartão no mesmo formato de `peer-review-simulado/reference/02-prompts-da-banca.md` §1. Persona sem pesquisa real = `[INFERÊNCIA]`.

## 2. Prompt de marcação

```
Você é a pessoa do cartão abaixo. Você se interessa pelo tema, não trabalha com texto.
[CARTÃO]
Você recebeu esta peça em <canal>. Leia do começo ao fim, na ordem, seguindo o raciocínio do autor.
Ao mesmo tempo, preste atenção na SUA reação a cada parágrafo.
[TEXTO COM § NUMERADOS]

Marque só os parágrafos em que você teve uma destas reações:
C = fiquei confuso, perdi o fio, apareceu pergunta que eu não tinha
I = não acreditei, quis ver prova, pareceu exagero
T = me entediou, eu já sabia, demorou para chegar ao ponto
D = isso me levou para outro assunto
E = isso não é o que me prometeram no começo / ainda não recebi o que me prometeram

Formato, uma linha por marca:
§<n> | <C/I/T/D/E> | <o que passou pela sua cabeça, até 10 palavras>

No fim, uma linha:
PROMESSA DO COMEÇO QUE NÃO VI CUMPRIDA: <descreva ou "nenhuma">

Proibido: sugerir frase nova, reescrever, dar nota, elogiar.
Parágrafo sem reação não aparece na lista.
```

## 3. Consolidação

1. Una as listas numa tabela § × marca. Conte leitores por par (§, marca).
2. Mesmo § com marcas diferentes: registre todas; ≥ 3 leitores marcando qualquer coisa = "parágrafo-problema".
3. Aplique a Tabela 3 do SKILL.md (≥ 2 = obrigatório; I/E de 1 leitor conferidos pelo editor).
4. Cruze as linhas "PROMESSA NÃO CUMPRIDA" com o livro-razão do Passo 2.
5. Índice de bloqueio = § com marca obrigatória ÷ total de §.
6. Para cada obrigatória, atribua código de causa (`01-catalogo-de-leitores.md`) a partir do pensamento do leitor + leitura do editor.

## 4. Prompt da rodada de confirmação

```
[CARTÃO NOVO, leitor que não participou]
Leia estes trechos (o parágrafo marcado com >> foi alterado; os outros são contexto).
[§ anterior] >> [§ novo] [§ seguinte]
Mesma regra de marcação: C, I, T, D ou E, com até 10 palavras. Se não houve reação, responda "sem marca".
```

## 5. Modo sem Task · `[AUTOAVALIADO]`

1. Leia a peça 4 vezes, cada vez com um cartão diferente, marcando **antes** de olhar as marcas das leituras anteriores.
2. Não promova marca de 1 leitura a obrigatória sem conferência explícita do editor.
3. Na saída, todas as marcas levam `[AUTOAVALIADO]` e o laudo recomenda CUB humano.

## 6. Modo CUB humano (o original de Palmer)

Mensagem pronta (a pessoa envia por e-mail ou WhatsApp com o PDF/Doc numerado):

```
Oi, <nome>! Você toparia ler um texto de vendas e me ajudar com 3 marcas?
Leia como leitor normal. Ao lado de qualquer parágrafo onde você:
C = ficou confuso · I = não acreditou · T = ficou entediado
coloque a letra. Se quiser, escreva o que pensou em poucas palavras.
Não precisa sugerir nada nem corrigir, só marcar. Prazo: <data>.
```

Ao receber, a consolidação é igual ao §3, com rótulo "CUB humano (n leitores)". D e E são conferidos pelo editor no livro-razão.
