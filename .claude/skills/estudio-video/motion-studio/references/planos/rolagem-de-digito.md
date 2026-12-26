# Rolagem de dígito (DigitRoll, hodômetro)

**Ideia.** Cada dígito é uma fita vertical 0–9 dentro de uma janela de uma linha; a fita rola e para no algarismo certo. Fica mais crível que um contador que só troca o número.

## Montagem
- Cada dígito: janela `display:inline-block; height: 1.15em; overflow:hidden`, dentro uma coluna com **duas** sequências `0123456789` empilhadas (20 linhas, `line-height: 1.15em`).
- **`font-variant-numeric: tabular-nums` obrigatório**, numa fonte mono ou com tabulares (JetBrains Mono, Manrope). Sem isso o número tremelica de lado.
- Vírgula, ponto, R$, % e espaço não rolam: ficam fixos.

## Movimento (contagem que aparece de uma vez)
- Dígito `i` (da esquerda) começa em `atraso + i·4 quadros` (0,133 s de escada) e dura **22 quadros (0,73 s)**.
- Desloca `(10 + alvo) × altura da linha`: dá uma volta inteira e pousa no alvo. Curva `cubic-bezier(.25,.8,.25,1)` (sai rápido, pousa macio).

## Movimento (contador que sobe junto com algo, ex.: cartões chegando)
- Use uma **posição contínua** `pos` na fita: cada evento soma +1 e rola **8 quadros** com a mesma curva.
- **O passo tem de ser mais curto que o intervalo entre eventos**, e o último tem de parar antes do corte. Remontar o contador a cada valor (rolar do 0 de novo) faz ele nunca terminar e congelar no número errado.
- Antes do primeiro evento, o contador acende 4–6 quadros antes (`scale .96 → 1`): leva o olho para lá.

## HyperFrames
```js
// alvo: "15"; altura da linha L em px
digits.forEach((el, i) => {
  const alvo = +el.dataset.d;
  tl.fromTo(el.querySelector('.fita'), { y: 0 },
    { y: -(10 + alvo) * L, duration: 22/30, ease: 'cubic' /* CustomEase .25,.8,.25,1 */ },
    inicio + i * 4/30);
});
```
## Armadilhas
- O número tem de parar antes de o plano sair (conte de trás para frente a partir do corte).
- Número grande (≥ 4 dígitos) com escada de 4 quadros fica longo: baixe para 2–3 quadros.

## Aprendido no teste
- Os algarismos da fita aparecem no meio do giro em quadros congelados (o júri viu um "84" a caminho do "15"). Se o quadro vai ser congelado por um flash, **o número tem de estar pousado antes** do flash.
- O `check` do HyperFrames acusa `line_unread` nos dígitos que passam: é esperado. Marque a fita com `data-layout-allow-occlusion`.
