# N4 · anel de progresso

**O que faz:** um anel que preenche até uma porcentagem, com o número no centro. Começa a preencher quando entra na tela, uma vez só.

**Quando usar:** vagas de uma turma, lote ou mentoria. **Só com número real.** Se a porcentagem for inventada, não use (é escassez falsa).

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `porcentagem` | `number` (0 a 100) | | Valor direto. |
| `ocupadas`, `total` | `number` | | Alternativa: o anel calcula a porcentagem (ex.: 42 de 50). |
| `legenda` | `string` | | Texto pequeno sob o número. |
| `rotulo` | `string` | `Progresso` | Descrição para leitor de tela. |
| `tamanho` | `number` | `160` | Diâmetro em px. |
| `espessura` | `number` | `12` | Espessura do traço em px. |
| `duracao` | `number` | `1400` | Tempo do preenchimento em ms. |

## Cuidados
- Passe `ocupadas`/`total` vindos do seu sistema, não digitados na mão.
- Em 360 px, tamanhos até 180 cabem bem; o anel nunca passa da largura do pai.
- A legenda é curta (2 a 3 palavras); texto longo fica fora do anel.

## Decisões
- Aceita `porcentagem` OU `ocupadas`+`total`; se vierem os dois, vale `porcentagem`.
- O número é arredondado para inteiro; o traço usa a mesma cor de destaque (`primary`) sobre trilho `muted`.
- Com "reduzir movimento" o anel já aparece cheio até o valor, sem contagem.
- Usa `role="progressbar"`; leitor de tela lê o valor final, não a contagem.
