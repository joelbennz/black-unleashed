<!-- BLACK UNLEASHED · biblioteca de efeitos · código original (sala limpa) -->

# clone · Clones

**Saída:** cena cheia 1080 × 1920 com o bruto e o recorte dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo. Com recorte.

**Origem (sala limpa):** escrito só a partir do comportamento descrito no catálogo (`video:efeito:clone`: a pessoa recortada duplicada em cópias atrasadas e deslocadas). Nenhum código, mídia ou prompt de terceiros; a prévia (`previa.webm`) é render nosso, sobre vídeo do próprio JP.

## Quando usar
Ênfase, humor, "eu me multiplico", "somos eu e eu mesmo".

## O que faz
Na palavra `entra` aparecem 1 a 3 cópias da pessoa (padrão 2), uma de cada lado, atrás da pessoa real. Cada cópia repete o movimento dela com atraso (`atraso`, padrão 0,35 s a mais por cópia), é menor (`escala`, padrão 0,82 a cada cópia) e mais escura (`escuro`). Na palavra `sai` somem.

## Parâmetros
`clones` 1–3 · `atraso` s · `afastamento` (fração da largura do rosto, padrão 1,7) · `escala` · `escuro` 0–0,6 · `T.entra` < `T.sai`.

## O que precisa do bruto
Recorte quadro a quadro (`pessoa.webm`) e a caixa do rosto. Plano aberto ou médio, câmera parada. Sem material do cliente (só a própria pessoa).

## Riscos
- Close/colado: as cópias não cabem ao lado (aviso/OLHAR no `checa-bruto`).
- Recorte tremido: as cópias chiam.
- Erro se `entra` não vier antes de `sai`.

## Som sugerido
um "pop" curto em cada cópia que entra.
