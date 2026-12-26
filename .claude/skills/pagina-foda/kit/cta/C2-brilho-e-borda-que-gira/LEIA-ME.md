# C2 · brilho e borda que gira

**O que faz.** Botão em pílula com um brilho que passa a cada 3 s e uma borda de degradê (cor primária e de destaque) que gira devagar (6 s por volta).

**Quando usar.** Botão principal da página, o que você quer que todo mundo veja. Use um só por tela.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `texto` | string | sim | texto do botão |
| `href` | string | sim | destino |
| `className` | string | não | ajustes de espaço |

## Cuidados
- Reduzir movimento: borda parada e sem brilho.
- Foco por teclado desenha contorno ao redor.
- O hover só clareia o botão; não há nada escondido atrás do hover.

## Decisões
- A borda gira com um degradê cônico num elemento maior cortado pela pílula (funciona em todos os navegadores, sem `@property`).
