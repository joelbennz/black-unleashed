# Como criar o pacote de poses do mascote

Feito uma vez por pessoa. Sai um conjunto de PNGs sem fundo, todos com o mesmo traço, a mesma cara e o mesmo enquadramento, para o motor trocar de pose sem o boneco "pular".

## O que pedir ao dono

- 2 ou 3 fotos de frente, bem iluminadas (uma com os óculos, se ele usa).
- A roupa que é a cara dele (a do mascote não muda entre as poses).
- O ok para o custo: são cerca de 30 imagens e 30 recortes de fundo. Simule antes e mostre o número.

## Passo 1 · O boneco-base

Gere 4 opções com um modelo de imagem que aceite foto de referência e mantenha personagem (serve o que o dono tiver conectado: Magnific, Gemini, ChatGPT; testado só com o Nano Banana 2.1 pelo Magnific), em 3:4, 2K, com as fotos como referência:

```
Chibi cartoon sticker caricature of the man in the reference photos, full body, standing, facing the viewer,
neutral relaxed pose with arms at his sides and a slight confident smile. Big head and small body (about 2.5
heads tall). Keep his likeness: <cabelo>, <barba>, <óculos>, <roupa de cima>, <calça>, <tênis>.
Clean vector-like digital illustration with soft cel shading, bold dark outline, and a thick white sticker
border around the whole figure with a subtle drop shadow. Plain flat solid mint green background (#7CFFB2),
nothing else in the image, no text, no props, feet fully visible, centered with margin around the figure.
```

Descreva só cabelo, barba, óculos e roupa; o rosto vem das fotos. Mostre as 4 ao dono e fique com a que ele escolher: ela é a **referência de todas as poses**.

## Passo 2 · As poses

Para cada pose, uma geração com **o boneco-base como única referência**:

```
Same chibi sticker character as the reference image, identical art style, proportions, face, hair, beard,
<óculos>, <roupa>, white sticker border. New pose: full body, <POSE>.
Plain flat solid mint green background (#7CFFB2), no other props, no text, feet visible, centered with margin.
```

As 30 poses do pacote padrão (nome do arquivo → o que vai em `<POSE>`) estão em `poses.json`. Regras que evitam retrabalho:

- Pose com direção (apontar, apresentar, correr, cochichar) aponta **para a esquerda de quem vê**: o mascote fica à direita do palco e os objetos, à esquerda.
- Pose com objeto na mão (lupa, celular, notebook, dinheiro): peça **sem logo e sem marca** no objeto.
- Mãos para cima: acrescente "hands fully inside the frame".
- Confira cada pose antes de seguir: mesma cara, mesma roupa, pés inteiros, nada cortado.

## Passo 3 · Tirar o fundo e padronizar

1. Recorte o fundo de cada imagem: `$PY .claude/skills/editor-animacao/mascote/recortar.py <geradas> <recortadas>` faz no próprio computador, sem custo (ou use o recorte do gerador, se tiver).
2. Reduza todas para 1200 px de altura, **sem cortar as bordas**: o motor conta com o mesmo enquadramento em todas (pés a 89% da altura).
3. Grave em `02-Projetos/<Negocio>/Marca/Mascote/` na pasta de mídia, um arquivo por pose, com o nome da lista (`apontando.png`, `surpreso.png`...). Guarde os originais em `Mascote/original/` e o boneco-base como `neutro.png`.
4. Monte uma folha com todas as poses e mostre ao dono. Pose de que ele não gostar, gere de novo.

## Pose nova depois

Mesmo molde do passo 2, sempre a partir do boneco-base (nunca a partir de outra pose, para o traço não ir se afastando).
