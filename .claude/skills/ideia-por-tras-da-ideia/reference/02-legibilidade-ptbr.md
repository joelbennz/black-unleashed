# 02 · Legibilidade em PT-BR: do FK < 7,5 de Ford ao Flesch adaptado

## O que a fonte pede

Mark Ford (BBB1 p37–41) define boa escrita como bom raciocínio expresso com clareza. Na prática da Agora, todo ensaio ou promo chegava com **a ideia principal em uma frase** e **a nota Flesch-Kincaid**. Ideia que não impressionava voltava sem leitura; FK acima de 7,5 também voltava. Brian Hunt acrescenta a meta de zero voz passiva (BBB1 p68). Base citada por Ford: fluência cognitiva, frase simples parece mais crível que frase complexa de mesmo sentido.

## Por que não usar o FK americano direto

- O Flesch-Kincaid Grade Level (`0,39 × palavras/frase + 11,8 × sílabas/palavra − 15,59`) foi calibrado em inglês, com anos escolares americanos.
- Palavras em português têm, em média, mais sílabas que em inglês. Aplicado sem ajuste, o FK joga quase todo texto brasileiro para "difícil", e a régua 7,5 perde sentido.
- Não há versão do **FK grade level** validada para PT-BR. O que existe validado é o **Flesch Reading Ease adaptado**.

## A adaptação usada: Martins et al. (1996)

Martins, Ghiraldelo, Nunes e Oliveira Jr. (ICMSC-USP, atual ICMC, 1996; "Readability formulas applied to textbooks in Brazilian Portuguese") ajustaram o Flesch Reading Ease para o português brasileiro somando 42 pontos à fórmula original, para compensar o tamanho maior das palavras:

```
Flesch_PT = 248,835 − 1,015 × (palavras / frases) − 84,6 × (sílabas / palavras)
```

| Faixa | Leitura | Escolaridade aproximada (nomenclatura atual) |
|---|---|---|
| 75–100 | muito fácil | 1º ao 5º ano |
| 50–75 | fácil | 6º ao 9º ano |
| 25–50 | difícil | ensino médio e universitário |
| 0–25 | muito difícil | textos acadêmicos |

## Conversão do Arsenal `[INFERÊNCIA]`

FK 7,5 corresponde, nos EUA, a meados do 7º/8º ano escolar. A faixa equivalente em Martins é "fácil" (6º ao 9º ano). Daí:

| Texto | Meta mínima | Ideal | Observação |
|---|---|---|---|
| Pitch de jantar de 30 s (60–80 palavras) | ≥ 50 | ≥ 60 | Medida principal do critério "Legível" |
| Lead e corpo de copy para público amplo | ≥ 50 | ≥ 60 | Use nas skills de redação |
| Público técnico (médicos, advogados, B2B) | ≥ 40 | ≥ 50 | Termo técnico do nicho é repertório, não ruído |
| Frase única da ideia | só informativo | — | Índice instável com 1 frase; use os proxies |

### Proxies para a frase única

- Até 20 palavras (Ford: ideia em uma frase; acima de ~25, é parágrafo disfarçado).
- No máximo 25% das palavras com 4 ou mais sílabas, **excluindo termos obrigatórios do nicho** que o público usa todo dia.
- Zero voz passiva.
- No máximo 1–2 números por frase (Bonner, revisão CUB).

## Como rodar

```
python3 .claude/skills/ideia-por-tras-da-ideia/templates/flesch_ptbr.py "texto aqui"
python3 .claude/skills/ideia-por-tras-da-ideia/templates/flesch_ptbr.py --arquivo pitch.txt
```

Saída: frases, palavras, sílabas, palavras por frase, sílabas por palavra, índice, faixa, % de palavras com 4+ sílabas (com a lista) e suspeitas de voz passiva.

## Limites (diga isso ao dono quando reportar)

1. A contagem de sílabas do script é heurística (ditongos, nasais, qu/gu); margem típica de ±5 pontos.
2. Números contam aproximado; "R$ 1.497" vira tokens curtos e pode inflar a facilidade.
3. Legibilidade mede forma, não ideia. Texto fácil com ideia fraca continua reprovado na camada B.
4. Simplicidade de linguagem não é simplificação da ideia; Ford insiste que linguagem simples permite ideias mais ricas.
5. Para segunda opinião, existem ferramentas online de Flesch em português `[A CONFIRMAR: disponibilidade e fórmula usada]`. Reporte qual ferramenta e qual fórmula.

## Como baixar o índice sem emburrecer

| Sintoma | Correção |
|---|---|
| Frase com mais de 20 palavras | Quebre em duas no ponto do "que" ou do "porque" |
| Substantivo abstrato ("otimização", "adequação") | Troque pelo verbo ("melhorar", "ajustar") |
| Voz passiva ("foi desenvolvido") | Ponha o sujeito ("a expert desenvolveu") |
| Jargão do expert | Desça ao "nível da máquina" (BBB1 A7): a cena, o objeto, a ação |
| Número difícil ("10 vezes menos") | Formato simples ("10%") |
