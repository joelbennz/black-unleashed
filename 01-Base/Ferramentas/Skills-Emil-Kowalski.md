---
tipo: ferramenta
area: design-paginas
licenca: MIT
fonte: https://github.com/emilkowalski/skills
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Skills do Emil Kowalski

**Em uma frase:** um pacote de skills focado em movimento de interface, que ensina o Claude a animar botões, menus, janelas e transições do jeito certo.

## Para quem serve
Para quem já tem a página pronta e quer que ela pareça viva e cuidada, sem animação exagerada ou travando. As skills escolhem a curva e a duração certas, revisam as animações que já existem, apontam onde vale animar (e onde não vale) e corrigem animação que deixa o site lento. Tem também skills para testar a página com dados extremos e para deixar o site com cara de app no celular.

> **Atenção, nome repetido:** este pacote tem uma skill chamada **apple-design** (princípios de movimento da Apple adaptados para a web). Ela **não é** a mesma coisa que outras skills de diretrizes da Apple que usam nome parecido (as que revisam app pelo guia oficial da Apple, o Human Interface Guidelines). Se você já tiver uma skill `apple-design` instalada, uma pode sobrepor a outra. Confira qual está ativa antes de usar, ou instale só as skills deste pacote que você precisa.

## Como instalar
Precisa do **Node 22 ou mais novo** (o instalador `npx skills` exige). O comando é o mesmo no Mac e no Windows.

1. Abra o terminal.
2. Rode:
   ```bash
   npx skills@latest add emilkowalski/skills
   ```
3. O instalador mostra a lista de skills do pacote. Para evitar o conflito de nome, você pode desmarcar a `apple-design` se já tiver outra com esse nome.

**Como saber que deu certo:** feche e abra o Claude Code e peça "quais skills de animação você tem?". Devem aparecer nomes como `animate`, `review-animations` e `emil-design-eng`.

## Primeiro uso
Abra a sua landing e peça para usar a `find-animation-opportunities`: ela lista onde um movimento ajudaria. Depois peça a `review-animations` para revisar o que já existe. Para entender o vocabulário, a `animation-vocabulary` ajuda a pedir exatamente o efeito que você quer.

## Pedido pronto para o Arquiteto
> Arquiteto, instale a ferramenta **Skills do Emil Kowalski** (https://github.com/emilkowalski/skills) e me mostre um primeiro uso: revise as animações da minha landing page e sugira onde um movimento sutil deixaria o botão de compra mais convidativo. Antes de instalar, me diga o que vai ser instalado e onde, avise se a skill apple-design dele vai conflitar com alguma que eu já tenho, e espere o meu ok.

## Licença
MIT · permite uso comercial, modificar e redistribuir. Pede que o aviso de copyright e a licença acompanhem as cópias. [Arquivo de licença](https://github.com/emilkowalski/skills/blob/main/LICENSE)
