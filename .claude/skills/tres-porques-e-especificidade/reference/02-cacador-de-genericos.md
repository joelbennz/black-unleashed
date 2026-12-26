# 02 · Caçador de genéricos (mercado BR)

Varra a peça por estes termos. Cada ocorrência pede: qual dado substitui isto? Se não há dado, corte ou rebaixe a afirmação.

## 1. Lista de genéricos (54 termos)

**Resultado e transformação:** transforme sua vida · transformação · resultados incríveis · resultados extraordinários · mudar de vida · próximo nível · alto nível · faturar alto · escalar · liberdade financeira · liberdade geográfica · vida dos sonhos · destravar · virar a chave.

**Prova vaga:** método comprovado · cientificamente comprovado · milhares de alunos · centenas de casos · vários clientes · resultados reais · quem aplica tem resultado · já ajudei muita gente.

**Superlativos:** o melhor · o mais completo · o único (sem checagem) · número 1 · referência · revolucionário · inovador · exclusivo · definitivo · poderoso · incrível · absurdo.

**Facilidade e velocidade:** fácil · simples · rápido · do zero · sem complicação · passo a passo (sem dizer quais passos) · em poucos dias · sem esforço.

**Urgência vazia:** vagas limitadas (sem motivo) · por tempo limitado · corre · últimas vagas · oportunidade única · só hoje (sem data) · não perca.

**Autoridade vaga:** especialista · expert renomado · anos de experiência · grandes empresas · reconhecido no mercado.

## 2. Substituição por tipo de dado

| Genérico | Dado que substitui | Pergunta ao cliente |
|---|---|---|
| "milhares de alunos" | número exato + fonte + data | "Quantos alunos a plataforma registra até hoje?" |
| "resultados incríveis" | resultado médio ou típico + prazo | "Qual o resultado mais comum, não o maior, e em quanto tempo?" |
| "transforme sua vida" | a mudança concreta na rotina | "O que a aluna faz hoje que não fazia antes? Em que horário, onde?" |
| "método comprovado" | quantos aplicaram, quantos tiveram o resultado X, em quanto tempo | "Há pesquisa, base, print? Com quantos respondentes?" |
| "do zero" | ponto de partida real dos casos | "De onde partiram as 3 alunas que vamos citar?" |
| "rápido" | prazo do primeiro resultado mensurável | "Em quantos dias a maioria vê o primeiro sinal?" |
| "fácil" | tempo diário, nº de passos, exigência mínima | "Quantos minutos por dia, quantos passos?" |
| "o mais completo" | o que só ele tem, contado | "O que você entrega que nenhum concorrente entrega?" |
| "vagas limitadas" | número + motivo técnico | "Por que há limite? Quantas vagas?" |
| "por tempo limitado" | data e hora + o que muda | "O que acontece exatamente no fim do prazo?" |
| "especialista" | credencial específica | ver `credibilidade-do-expert` |
| "grandes empresas" | nomes autorizados | "Quais marcas podemos citar?" |

## 3. Escada de especificidade · moldes por degrau

- **Degrau 2 (dado):** `[N exato] [quem] [resultado] em [prazo]`.
- **Degrau 3 (verificável):** `[Nome], [profissão/situação anterior] em [cidade], [resultado com número] em [prazo], [detalhe que só quem viveu sabe]`.
- **Empilhamento (TRU T04):** 2–3 casos de degrau 3 com perfis diferentes (idade, cidade, ponto de partida) para matar o "isso não funciona para mim".

## 4. Sinais de realidade (Halbert, versão digital)

CNPJ e cidade no rodapé · nome de quem atende no suporte · horário de atendimento · tempo de mercado da empresa · plataforma de pagamento conhecida · prazo e regra da garantia por extenso · convite para aula aberta ou evento.

## 5. Teste de Ogilvy (BBB1 F15)

Para cada frase: metáfora → figura concreta? clichê → fato? advertência vazia → oferta concreta? superlativo → fato mensurável? Se não, reescreva.

## 6. Regex de varredura sugerida

```
(transform\w*|incr[ií]ve\w*|extraordin\w*|comprovad\w*|milhares|centenas|o melhor|mais complet\w*|n[úu]mero 1|revolucion\w*|f[áa]cil|simples|r[áa]pido|do zero|vagas limitadas|tempo limitado|[úu]ltimas vagas|especialista|alto n[íi]vel|pr[óo]ximo n[íi]vel|destrav\w*)
```

Ocorrência dentro de depoimento verbatim fica (é a voz do cliente), mas não conta como prova.
