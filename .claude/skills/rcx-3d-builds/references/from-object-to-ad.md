# Do objeto ao anúncio

O 3D Builds inventa o objeto. A cena, a luz e o vídeo vêm de outra ferramenta.

## O que a peça de venda pode dizer

| Situação | Pode | Não pode |
|---|---|---|
| só o projeto existe | "projeto", "prévia", "em desenvolvimento", lista de espera | mostrar como produto pronto para entrega |
| vai vender antes de fabricar | pré-venda, com prazo e o que acontece se não sair | esconder que ainda não foi feito |
| passou no cálculo | falar da forma, do uso e do material | qualquer número de carga; "testado", "aguenta", "garantido", "seguro" |
| peça fabricada e testada na mão | o que foi medido, com o número e como foi medido | número do cálculo como se fosse medido |
| objeto de risco (seção 1 da skill) | nada de venda, até cumprir o que a seção 1 pede | pré-venda, lista de espera |

Copy, página e anúncio seguem as skills de sempre. Leve a elas a ficha de resultados, para ninguém completar com número inventado.

As linhas se somam: vale a mais restrita. **Número que a pessoa já traz pronto** ("aguenta 20 kg"): pergunte de onde veio. Se não foi medido no objeto fabricado, fica fora, e você diz como medir (seção 5 da skill).
Em imagem de objeto que ainda não existe, escreva "prévia do projeto".

## O que levar

1. **Capturas** da aba Experimentar: bastam para aprovar ideia, mostrar ao cliente e fazer post simples.
2. **As peças em STL**, para cena 3D: aba Fabricar > Impressão com filamento > Baixar > "STL para oficina". Vem um zip com um arquivo por peça. O navegador pede o clique da pessoa para salvar.

## No Blender

Opcional: só com o Blender no computador. Se houver uma skill de cena 3D instalada, passe a ela as peças e o que segue. Testado no Blender 5.3 com 41 peças:
- **STL entra direto; 3MF e STEP, não.**
- **Escala 0,001** na importação (`bpy.ops.wm.stl_import(filepath=..., global_scale=.001)`), porque o STL vem em milímetros e sem unidade.
- **As peças chegam soltas**, cada uma deitada na posição de imprimir. Para o objeto montado é preciso remontar, com as capturas de referência. Peças soltas girando no ar funcionam sem remontar.
- **Vêm sem cor:** dê um material a cada peça.
- Peças de metal ficam em outros botões, às vezes só em STEP.

## Sem Blender

**Não testado.** Leve uma captura limpa do objeto como referência para a skill `gerar-video` (gênero `3d-cgi`), com custo mostrado e ok antes. A IA pode mudar a forma: compare com a captura. Dar a primeira e a última imagem de cada movimento segurou bem o produto no nosso teste, mas com quadros feitos no Blender.

---
*v0.3 · sábado 26/12/2027 · a régua de venda vem primeiro; origem do número.*
*v0.2 · sábado 26/12/2027 · número de carga só depois do teste na mão; objeto de risco fora da venda; Blender opcional.*
