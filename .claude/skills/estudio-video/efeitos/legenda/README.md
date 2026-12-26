---
tipo: peca
id: legenda
estado: parametrizada
dono: Vídeo (a legenda é do Editor, não da Página)
---
# legenda

**O que faz.** Legenda de uma linha, em minúsculas, que entra por grupos de até 5 palavras. O grupo fecha na pausa da fala, na pontuação ou no limite. Em cada grupo, uma palavra-chave fica na cor de destaque da marca. Cada grupo entra com um pop curto e some quando o próximo entra (ou meio segundo depois da última palavra).

**Quando usar.** Em todo reel falado e em toda VSL, do começo ao fim. Esconda com `esconde` onde uma peça já escreve a mesma fala ou onde o layout não tem rosto.

**Entrada.** O JSON de palavras **corrigido** (o reconhecimento de voz erra e inverte palavras na pausa: confira palavra a palavra antes), as chaves do plano de cenas e as janelas sem legenda.

**Saída padrão.** Sobreposição 1080×1920 com alfa; primeiro e último quadro transparentes. Fonte `apoio` da marca em `ink`; chave em `destaque` (ou `numero` / degradê). Faixa y 1430–1580, x 70–1010.

**Som sugerido.** Nenhum. A legenda é muda; o som é das peças.

**Conferir na folha.** Um grupo comum, um grupo com chave, o quadro logo depois de um `esconde` (nada sobrando) e a última palavra do vídeo. Legenda nunca sobre a boca: se o rosto desce até a faixa, suba o `y` para logo abaixo do queixo.

**Riscos.** Grupo de 5 palavras longas passa da largura: baixe `tamanho` ou `max_palavras`. Fala muito corrida (sem pausa > 0,3 s) vira grupos de 5 sempre iguais: ok, é o limite.
