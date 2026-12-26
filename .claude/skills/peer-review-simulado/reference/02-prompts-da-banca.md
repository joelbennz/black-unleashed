# 02 · Prompts da banca, consolidação e modos alternativos

Uso: o moderador (a skill) copia estes moldes para cada chamada Task. Uma chamada por leitor por rodada, todas as chamadas de uma rodada no mesmo bloco (paralelo). Nenhum prompt contém nota, sugestão ou voto de outro leitor.

## 1. Cartão de persona (preencher antes do passo 2)

```
ASSENTO: L<n> · <rótulo da Tabela 2>
Quem é: <idade, ocupação, contexto de vida em 1 linha>
O que já tentou / comprou: <…>
O que sabe sobre o tema: <…> · O que NÃO sabe: <…>
Como fala da dor (verbatim, se houver): "<…>" [FATO: fonte] ou [INFERÊNCIA]
O que desconfia: <…>
O que quer ser / como quer ser visto: <…>
Onde lê isto: <Instagram, e-mail, WhatsApp, YouTube…> · Momento: <celular no ônibus, intervalo do trabalho…>
```

Regra: L4 e L5 têm repertório técnico, mas o cartão diz explicitamente "leia como prospect que por acaso entende do assunto". Nenhum cartão diz "você é copywriter".

## 2. Prompt · rodada de NOTA (passos 2, 4, 5 e 7)

```
Você é a pessoa descrita no cartão abaixo. Não é revisor, não é copywriter.
[CARTÃO DE PERSONA]
Contexto: você recebeu isto em <canal>. Produto: <…>. Preço: <…>.
Leia SOMENTE o texto abaixo, uma vez, no ritmo em que leria de verdade.
[TEXTO: headline | headline + lead]

Responda só com este bloco, sem nenhuma frase a mais:
NOTA: <1,0 a 4,0, uma casa decimal>
  1 = definitivamente não continuaria lendo
  2 = provavelmente não continuaria
  3 = provavelmente continuaria, com ceticismo
  4 = continuaria com muito interesse
[se headline] NOTÁVEL: <1–4> (quanto isto me fez parar a rolagem)
[se headline] CONTINUA: <1–4> (quanto quero ler a próxima linha)
[se lead] É DISSO QUE PRECISO: <sim/não>
[se lead e NOTA < 3] ENTUSIASMO: <1–4> · BENEFÍCIO: <1–4> · CREDIBILIDADE: <1–4>
Proibido: explicar a nota, elogiar, criticar, comentar técnica.
```

## 3. Prompt · rodada de SUGESTÃO (passos 3 e 6)

```
[CARTÃO DE PERSONA] [CONTEXTO] [TEXTO ATUAL]
Proponha de 0 a 2 FRASES SUBSTITUTAS que fariam você, esta pessoa, continuar lendo com mais vontade.
Formato obrigatório para cada uma:
TRECHO ORIGINAL: "<trecho exato que sai>"
FRASE NOVA: "<texto completo que entra no lugar>"
Regras:
- só a frase; nada de "porque", "acho que", "deveria"
- se criar número, nome, depoimento, prazo ou fonte que não esteja no contexto, marque [INVENTADO]
- sem travessão, sem "não é X, é Y", sem emoji, sem Title Case
- zero sugestões é uma resposta válida
```

## 4. Prompt · rodada de VOTO

```
[CARTÃO DE PERSONA] [CONTEXTO]
ORIGINAL: [texto atual]
Abaixo há propostas de troca, em ordem aleatória, de autoria desconhecida.
Para cada uma, compare a versão com a troca contra o original, como esta pessoa.
Responda só: S<n>: MELHOR | PIOR | NEUTRO  (opcional: MUITO MELHOR / MUITO PIOR)
[S1 … Sn]
```

O moderador remove do pacote de cada leitor as sugestões que ele mesmo propôs.

## 5. Consolidação (moderador)

1. **Filtro de forma.** Toda sugestão que não tem o par TRECHO ORIGINAL / FRASE NOVA, ou que contém justificativa, avaliação ou regra geral, é cortada e listada em "Cortadas pelo moderador: <motivo: crítica | comentário>".
2. **Deduplicação.** Sugestões quase iguais viram uma só (registre os proponentes).
3. **Embaralhamento** antes de enviar para voto.
4. **Contagem.** Para cada sugestão: + (melhor/muito melhor), − (pior/muito pior), 0 (neutro). Votantes = banca − proponente(s).
5. **Regra de adoção** (Tabela 3 do SKILL.md):
   - unânime + = deve adotar;
   - + > 50% dos votantes = preferível (padrão: adota);
   - − > 50% = proibida;
   - resto = ambígua, para a pessoa.
   - No passo 6 (lead): todo saldo positivo (+ > −) é obrigatório.
6. **Conflito** (duas adotadas no mesmo trecho): fica a de maior saldo; a combinação, se fizer sentido, volta como sugestão nova na próxima rodada de voto.
7. **Montagem da versão nova** e nova rodada de NOTA com o texto inteiro, nunca só com o trecho trocado.
8. **Estatística:** média (2 casas), dispersão (máx − mín), quem destoou. Dispersão ≥ 2,0 → "banca dividida".

## 6. Modo sem Task · `[AUTOAVALIADO]`

Quando o ambiente não tem subagentes:
1. Escreva todos os cartões primeiro.
2. Para cada leitor, em sequência, dê a nota **antes** de ler as notas dos anteriores e não reabra notas já dadas.
3. Sugestões: gere por leitor; votos: aplique o mesmo filtro e a mesma contagem.
4. Toda nota da ata leva `[AUTOAVALIADO]`; o veredito "lançar" vira "lançar com ressalva: banca não independente".
5. Recomende à pessoa a banca humana (§7) ou nova rodada isolada quando houver Task.

## 7. Modo banca humana (4 a 6 pessoas reais)

Mensagem pronta para WhatsApp ou formulário (a pessoa envia; a skill só redige):

```
Oi, <nome>! Preciso de 3 minutos seus para uma leitura rápida.
Imagine que você é <descrição curta do público> e recebeu isto no <canal>.
1) Leia só o título e dê uma nota:
   1 = eu pararia aqui · 2 = provavelmente pararia · 3 = continuaria, desconfiado(a) · 4 = continuaria com vontade
2) Agora leia o começo do texto e dê outra nota, na mesma escala.
3) Se quiser, escreva UMA frase que você colocaria no lugar de alguma frase do texto.
Não precisa explicar nada nem elogiar, só as notas e, se tiver, a frase.
```

Ao receber: a skill consolida igual ao §5, com rótulo "banca humana (n pessoas)". Votos sobre as frases recebidas podem ser feitos numa segunda mensagem curta (A ou B?).

## 8. Prompt · Pro Review

```
Você é um copywriter sênior de resposta direta com dez minutos para esta peça.
[CONTEXTO] [HEADLINE v2 + LEAD v2]
Devolva até 3 trocas no formato TRECHO ORIGINAL / FRASE NOVA, as que mais subiriam a nota de um prospect típico.
Mesmas proibições da rodada de sugestão. Sem explicação.
```

As trocas do Pro Review vão para a rodada de voto da banca como qualquer sugestão.
