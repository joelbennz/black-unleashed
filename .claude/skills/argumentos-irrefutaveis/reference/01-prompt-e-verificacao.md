# 01 · Prompt, protocolo de verificação e escala humana

Fontes: DRM · F43 (prompt original no doc "17/09 big idea & mecanismos"), F42; BBB1 · F6, F50, F56; CB · F39.

## 1. O prompt original (generalizado)

O doc da pessoa pede, em essência: dez argumentos impossíveis de refutar, mostrando que é muito melhor um público fazer A do que B, todos provados por pesquisa, dados e argumentação sólida. No caso de origem (imersão de licitações), a lógica era provar que vender para o governo é melhor do que depender só de clientes privados.

Limite do original: pede prova, mas não obriga fonte aberta. Modelos de linguagem completam o pedido com autor, ano e número plausíveis. Por isso a versão v2.

## 2. Prompt v2 (para gerar candidatos, nunca a lista final)

```
Contexto: [público], que hoje faz [B]. O produto viabiliza [A].
Critério de "melhor": [tempo | dinheiro | risco | saúde | esforço | status].

Liste 15 a 20 argumentos de que é muito melhor [público] fazer [A] do que [B].
Para cada um:
1. o argumento em 1 frase;
2. a fonte primária que o sustentaria (autor, ano, veículo) e como encontrá-la;
3. o tipo de prova (empírica, anedótica, social, track record, autoridade independente,
   profissional/cético convertido, visual, analogia de fonte crível);
4. qual porquê responde (melhor, acreditar, agora);
5. o melhor contra-argumento que um cético faria.
Se não souber uma fonte real, escreva "fonte desconhecida". Não invente autor, ano nem número.
```

Tudo o que sai daqui é `[HIPÓTESE]` até o passo de verificação.

## 3. Protocolo de verificação (por candidato)

1. **Buscar a primária.** Consulta com autor + ano + termo-chave; se não houver autor, termo-chave + "estudo" / "pesquisa" / "dados" + órgão provável (IBGE, Sebrae, ministério, universidade).
2. **Abrir.** Ler resumo, método e resultado. Se só existir o resumo, registrar "lido: resumo".
3. **Conferir 3 coisas:**
   - população (quem foi estudado);
   - condição (em que situação);
   - magnitude (quanto, comparado com o quê).
4. **Comparar com a frase do argumento.** Tudo bate → VERIFICADO. Algo maior na frase do que na fonte → PARCIAL (reescrever). Não abriu → NÃO LOCALIZADO. Fonte diz o oposto → CONTRADITO.
5. **Registrar** link, data de acesso e o achado em paráfrase (sem colar trecho longo).
6. **Fonte secundária** (matéria, blog) só vale se citar a primária; aí abrir a primária.

### Hierarquia de fontes (da mais forte à mais fraca)

| Nível | Exemplos |
|---|---|
| 1 | revisão sistemática, metanálise, dado oficial (IBGE, Banco Central, ministérios) |
| 2 | estudo primário revisado por pares; relatório de instituição independente |
| 3 | dado próprio do cliente com print/planilha (track record) |
| 4 | reportagem de veículo grande citando a primária |
| 5 | blog, post, vídeo sem fonte (não vale como prova) |

## 4. Steelman: como escrever o contra-argumento

- Escreva como o cético mais inteligente do nicho escreveria, não como espantalho.
- Ataques comuns: "a população é outra", "correlação não é causa", "o estudo é antigo", "quem vende o produto financiou", "funciona em laboratório, não na vida real", "o ganho é pequeno".
- Resposta válida usa a própria fonte (ou outra verificada). Resposta "mas funciona" não vale.

## 5. Escala humana: conversões

| Número cru | Conversão | Exemplo |
|---|---|---|
| percentual | frequência natural | 30% → "3 de cada 10" |
| valor anual | por mês ou por dia | R$ 2.400/ano → "R$ 200 por mês" |
| valor por dia | objeto conhecido | R$ 6/dia → "um café na padaria" |
| tempo agregado | situação do dia a dia | 120 h/ano → "duas semanas de férias" |
| tamanho de efeito estatístico | comparação de grupos | "o grupo A lembrou X de 10, o grupo B lembrou Y" |
| números grandes | comparação local | "gente que lotaria o Maracanã [n] vezes" |

Regras: manter o número original ao lado; não arredondar a favor da tese; não converter quando a conversão distorce (ex.: média que esconde grande variação).

## 6. Do argumento ao loop C-P-P-P-B (Schriefer)

Cada seção de uma carta ou VSL pode ser: Claim → Prova 1 → Prova 2 → Prova 3 → Benefício. As provas mudam conforme a objeção: autoridade para "posso confiar?", casos e números para "quanto ganho?". Use argumentos de tipos diferentes como as 3 provas da mesma claim (ex.: empírica + track record + cético convertido).

## 7. Dosagem (BBB1 F6 e F50)

- Emoção primeiro; a prova racional vem em segundo lugar, mas é indispensável.
- Prove tudo na fase de pesquisa; o excesso se corta na edição final.
- Argumento sem prova é descartado ou ajustado até caber na prova.
- Uma história bem escolhida pesa mais que muitos fatos soltos: combine ao menos 1 anedótica verificável com as empíricas.
