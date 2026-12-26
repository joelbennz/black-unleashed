# Rubrica dos cortes (Formato 3 · vídeo longo → Shorts)

Leia `fonte/texto.md` inteiro antes de escolher. Escreva `fonte/candidatos.json` e rode `shorts/candidatos.py`.

> A estrutura de 5 dimensões com pesos vem da rubrica do **Claude Shorts** (Daniel Agrici, licença MIT, `licencas/LICENSE-claude-shorts.txt`), reescrita em português e somada às regras do Playbook de vídeo. O script calcula a nota final; você dá a nota de cada dimensão.

## Quantos e de que tamanho
- **Um corte a cada 5 a 8 minutos de vídeo**, entre 8 e 20 (aula de 1 h: ~10; evento de 2 h: ~16–20).
- **De 20 a 60 s** depois do corte de pausas (o trecho bruto pode ter ~10% a mais). Entre 25 e 45 s é o ponto mais forte. Abaixo de 15 s ou acima de 90 s, o script reprova.
- **Uma ideia por corte.** Assuntos variados; evite dois cortes sobre a mesma coisa.
- Cortes não se sobrepõem.

## As 5 dimensões (nota de 0 a 100 cada)

| Dimensão | Peso | 80–100 | 40–60 | 0–30 |
|---|---|---|---|---|
| **gancho** (primeiros 3 s da fala) | 0,30 | afirmação contrária ou ousada ("todo mundo faz X, e está errado"), lacuna de curiosidade ("tem uma coisa que ninguém conta sobre…"), número ou resultado concreto, cena no meio da ação | promessa genérica de valor | "hoje eu quero falar sobre…", "então, continuando…", cumprimento |
| **sozinho** (faz sentido sem o resto do vídeo) | 0,25 | começo, meio e fim completos | pequena lacuna que o público deduz | "como eu falei antes", "voltando àquilo", pronome sem dono ("ele disse que…"), termina no meio da ideia: **0–20** |
| **emocao** | 0,20 | opinião forte com convicção, revelação, humor de verdade, história de erro ou vulnerabilidade | explicação calma, mas interessante | leitura monótona de dados |
| **valor** (o que a pessoa leva por segundo) | 0,15 | passo a passo, método, dado específico, ideia contraintuitiva explicada | conselho geral com algum detalhe | frase de efeito vazia ("seja consistente"); mais de 30% de enrolação |
| **fecho** | 0,10 | arremate, revelação final, chamada clara | pensamento completo | corta no meio, sem conclusão |

Bônus no gancho (+5 a +10, até 100): número específico, nome conhecido (pessoa, empresa, ferramenta), experiência própria ("eu testei", "passei 6 meses").

**Nota final** = gancho×0,30 + sozinho×0,25 + emocao×0,20 + valor×0,15 + fecho×0,10. **Piso 60**: abaixo disso, não proponha.

## Regras do Playbook que pesam aqui
- **O gancho é a fala dos primeiros 3 s.** Se a frase forte vem no meio, comece o corte nela, não antes. Pode começar uma frase depois do "então…" ou do "e aí…".
- **Negação é sagrada:** não escolha um começo ou fim que deixe de fora um "não", "nunca", "sem", "nem", "ninguém" e inverta o sentido.
- O texto do **gancho na tela** (campo `gancho`) completa a fala, não a repete: 2 a 6 palavras, caixa alta, uma palavra-chave entre `[colchetes]` (vira o degradê).
- Em vídeo com várias pessoas: o corte precisa de **uma voz principal** (quem fala ao menos ~70% do trecho). Pergunta e resposta curta funcionam; conversa cruzada, não.
- Não use trecho com dado de terceiro, nome de cliente ou informação sensível sem o usuário confirmar.

## `fonte/candidatos.json`

```json
{"cortes": [
  {"id": 1, "de": "12:34", "ate": "13:20",
   "titulo": "O erro do tráfego frio",
   "gancho": "O ERRO QUE [QUEIMA] VERBA",
   "por_que": "Opinião contrária com número; fecha com a regra.",
   "notas": {"gancho": 85, "sozinho": 80, "emocao": 70, "valor": 75, "fecho": 80}}
]}
```

- `de` e `ate`: `"mm:ss"`, `"h:mm:ss"` ou segundos, tirados do `texto.md`. Não precisa acertar no milésimo: o script ajusta o começo para o início da frase e o fim para o ponto final mais perto (até 3 s depois), sem partir palavra.
- `id`: um número por corte (é o que o usuário marca na aprovação).
- `titulo`: 3 a 6 palavras, vira o nome do arquivo.
