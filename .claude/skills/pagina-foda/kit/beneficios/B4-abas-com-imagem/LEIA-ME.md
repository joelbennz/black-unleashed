# B4 · abas com imagem

**O que faz:** abas no topo; cada aba troca a imagem e o texto com um fade suave. No celular (abaixo de 768 px) vira sanfona, uma aberta por vez.

**Quando usar:** apresentar 3 a 5 partes de um produto, cada uma com sua imagem.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `abas` | `{ rotulo; titulo; texto; imagem; alt }[]` | obrigatório | `rotulo` é o nome curto da aba; `imagem` é URL; `alt` descreve a imagem. |
| `inicial` | `number` | `0` | Aba aberta no início. |
| `titulo`, `subtitulo`, `className` | | | Opcionais. |

## Cuidados
- Rótulos curtos (1 a 2 palavras) para caber na linha.
- Imagens na mesma proporção (4:3) para a altura não pular.
- Teclado: setas, Home e End trocam de aba (padrão ARIA de abas).

## Decisões
- O modo (abas ou sanfona) é escolhido por `matchMedia`; no servidor/primeira pintura renderiza a sanfona. Só um modo existe no HTML por vez.
- No celular a sanfona pode ficar toda fechada; no desktop sempre há uma aba ativa.
- Com "reduzir movimento" a troca é instantânea.
