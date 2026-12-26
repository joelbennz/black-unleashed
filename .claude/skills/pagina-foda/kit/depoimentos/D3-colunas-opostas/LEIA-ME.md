# D3 · colunas opostas

**O que faz.** Colunas de cartões rolando na vertical, uma para cima e a do meio para baixo, com o topo e a base esmaecendo. São 3 colunas em tela larga, 2 em média e 1 no celular.

**Quando usar.** Parede de depoimentos, quando você tem muitos e quer mostrar volume sem ocupar a página inteira.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `depoimentos` | lista de `{ frase, nome, papel? }` | sim | os cartões, repartidos entre as colunas |
| `altura` | número (px) | não | altura da área visível; padrão 640 |
| `duracao` | número (segundos) | não | tempo de uma volta; padrão 45 (cada coluna soma 6 s a mais, para não andarem juntas) |
| `className` | string | não | ajustes de espaço |

## Cuidados
- Reduzir movimento: nada anima. A área vira uma lista rolável com o dedo ou o teclado (recebe foco).
- Pausa no hover, no foco e ao tocar.
- A cópia repetida dos cartões é `aria-hidden` e `inert`.
- 360 px: vira uma coluna só. Com 1 coluna, nada anda em sentido oposto.
- Dê cartões o bastante para cada coluna encher a altura; senão aparece um vazio na emenda.

## Decisões
- Quantas colunas aparecem é decidido pela largura da tela (`matchMedia`), não por prop.
- Começa com 3 colunas antes de medir a tela; o ajuste vem logo após carregar.
