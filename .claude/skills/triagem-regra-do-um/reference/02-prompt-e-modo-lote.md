# 02 · Prompt do triador isolado e modo lote

## 1. Quando usar Task

Use subagente quando o rascunho foi escrito nesta mesma sessão (pela skill, pelo `copy-unleashed` ou por outra skill do kit). O autor tende a enxergar a ideia que quis escrever, não a que está no papel. Sem Task, a 1ª linha da triagem leva `[AUTOAVALIADO]`.

## 2. Prompt do triador

```
Você é editor sênior de resposta direta fazendo Edição de Valor em menos de 5 minutos.
Não leia parágrafo a parágrafo. Escaneie.
Público: <…> (o que já sabe: <…>) · Canal: <…> · Ação desejada: <…>
[PRIMEIRAS 100 PALAVRAS]
[SUBTÍTULOS + 1ª FRASE DE CADA BLOCO + CTA]
[TEXTO COMPLETO, só para consulta do mapa P/S/X]

Responda nesta ordem e pare no primeiro "não":
Q1. Ideia em 1 frase, usando palavras do texto. Notas 0–2 com trecho:
    V1 ideia em 1 frase · V2 nova e excitante para este público · V3 interesse · V4 leitor feliz lendo · V5 incita a ação
    Aprovada só se V1 = 2 e soma ≥ 7.
Q2. Ação → emoção útil → ideia → história-âncora. Mapa por bloco: P / S / X; para cada X, o que ele puxa (outra ideia, emoção ou ação).
    Aprovada só se 0 X no lead e ≤ 1 X no total.
Q3. Arquétipo atual (Oferta, Promessa, Solução de problema, Segredo, Revelação, História) e arquétipo indicado pela consciência.
    Ideia no lead? Emoção provocada? Motivo para continuar? Existe frase mais forte enterrada depois da 100ª palavra? Cite.
VEREDITO (1 palavra-chave): APROVAR | CORTAR DESVIOS | REESCREVER LEAD | REPENSAR IDEIA
Proibido: comentar estilo, gramática, vírgula; inventar ideia, dado ou caso.
```

## 3. Modo lote (pautas, pitches, rascunhos de equipe)

1. Para cada item, peça ou recorte as primeiras 100 palavras (ou a frase de pitch).
2. Rode só Q1 (ideia em 1 frase + V1–V5).
3. Tabela de ranking:

| # | Pauta | Ideia em 1 frase | V1 | V2 | V3 | V4 | V5 | Soma | Decisão |
|---|---|---|---|---|---|---|---|---|---|

4. Corte tudo com V1 < 2 ou soma < 7.
5. Os 2 melhores seguem para Q2 e Q3 completos. Em empate, vence V2 (novidade para o público), depois V5.

Em lote com 10+ itens e Task disponível: um subagente por bloco de 5 itens, mesma régua; a consolidação do ranking é feita pela skill.

## 4. Sinais rápidos de X (para varredura)

| Sinal no texto | Costuma ser |
|---|---|
| "Além disso, outra coisa importante…" | ideia concorrente |
| Dado de mercado geral no 1º parágrafo | ideia concorrente ou T1 (problema que o leitor já conhece) |
| Bônus, depoimento ou bastidor no meio do argumento | outra ação |
| Medo regulatório numa peça de esperança | outra emoção |
| História pessoal sem ligação com a ideia | história concorrente |
| Segundo CTA (seguir, comentar, comprar outro produto) | outra ação |

## 5. Ligação com as skills seguintes

- APROVAR → `peer-review-simulado` (headline + lead), depois `revisor-de-leitores` (corpo).
- REESCREVER LEAD → `leads-6-arquetipos` (arquétipo indicado) ou `desenterrador-de-lead` (quando há lead enterrado).
- REPENSAR IDEIA → `ideia-por-tras-da-ideia`, `teste-de-big-idea`, `promessa-primaria`.
- CORTAR DESVIOS → a própria skill aplica os cortes e reavalia Q3.

## 6. Mini-exemplo de lote (fictício)

Nicho: confeitaria caseira para vender. Ação desejada: inscrição na aula gratuita.

| # | Pauta | Ideia em 1 frase | V1 | V2 | V3 | V4 | V5 | Soma | Decisão |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10 receitas de bolo de pote | (não há ideia, há lista) | 0 | | | | | | devolver |
| 2 | Por que o bolo de pote parou de vender | o cliente enjoou do formato, e o que vende agora é a fatia gourmet embalada | 2 | 2 | 2 | 1 | 2 | 9 | triagem completa |
| 3 | Minha história na confeitaria | a confeiteira começou na cozinha da mãe | 1 | 0 | 1 | 1 | 0 | 3 | cortar |
| 4 | O custo escondido da caixinha | a embalagem come 30% do lucro de quem vende por unidade `[A CONFIRMAR]` | 2 | 2 | 2 | 1 | 1 | 8 | triagem completa |

Seguem para Q2 e Q3: #2 e #4.
