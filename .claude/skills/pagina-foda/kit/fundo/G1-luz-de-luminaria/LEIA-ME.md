# G1 · luz de luminária

**O que faz:** fundo escuro com um cone de luz que acende sobre o título quando a página carrega (acende com uma leve tremida, como lâmpada).

**Quando usar:** hero ou seção de abertura que precisa de foco no título; clima de palco ou produto premium.

## Props
| Prop | Tipo | Padrão | Descrição |
|---|---|---|---|
| `children` | `ReactNode` | | Conteúdo que fica por cima do fundo. |
| `className` | `string` | | Classes extras (use para definir a altura, ex.: `min-h-[34rem]`). |
| `duracao` | `number` | `1.6` | Segundos que a luz leva para acender. |

## Cuidados
- O fundo é `pointer-events-none` e `aria-hidden`: não bloqueia clique nem é lido por leitor de tela.
- O bloco usa `bg-background`; a cor da luz vem de `--primary`. Funciona melhor em tema escuro.
- Só CSS, sem WebGL nem imagem. Testado em 360 e 1440 px.

## Decisões
- A luz acende uma vez ao carregar (não repete). O cone é um polígono desfocado, com um foco no topo e uma poça de luz embaixo.
- A espec não diz a cor da luz: usei `--primary`.
- Com "reduzir movimento" a luz já aparece acesa, parada.
