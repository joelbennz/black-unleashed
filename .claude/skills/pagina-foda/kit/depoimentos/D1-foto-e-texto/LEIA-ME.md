# D1 · foto e texto

**O que faz.** Mostra um depoimento por vez: foto grande de um lado, frase e nome do outro. Setas e pontos trocam o depoimento com uma transição suave.

**Quando usar.** Poucos depoimentos fortes, com foto boa, em que a pessoa importa. No celular, foto em cima e texto embaixo.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `depoimentos` | lista de `{ foto, fotoAlt?, frase, nome, papel }` | sim | os depoimentos (foto, frase, nome e papel são obrigatórios em cada um; `fotoAlt` é opcional e, sem ele, usa o nome) |
| `className` | string | não | ajustes de espaço |

## Cuidados
- Reduzir movimento: a troca é instantânea, sem deslocar nem aumentar a foto.
- Foco: setas e pontos são botões com contorno visível. Cada ponto tem área de toque de 32 px; as setas, 44 px.
- A frase fica numa região `aria-live`, então leitor de tela anuncia a troca.
- 360 px: a coluna única cabe sem rolagem lateral. A foto tem proporção 4:5.
- A área do texto tem altura mínima para a página não pular quando a frase muda de tamanho.

## Decisões
- Um por vez, sem troca automática: quem lê controla o ritmo.
- Foto e frase trocam juntas, sempre do mesmo depoimento.
