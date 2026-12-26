---
tipo: peca
id: zoom-fala
estado: parametrizada
dono: Vídeo (é layout do Editor)
---
# zoom-fala (punch-in)

**O que faz.** Aproxima a imagem da pessoa por trecho (z de 1,04 a 1,2), centrada no rosto. O padrão é o corte seco de zoom no início da palavra de ênfase, que volta a z 1 na palavra ou pausa que fecha o trecho. Opcional: um empurrão curto no lugar do corte seco.

**Quando usar.** Em palavras de ênfase no criativo de venda (é um tipo de peça na régua de densidade) e na VSL para quebrar plano longo de rosto. Também serve para dar respiro entre duas peças grandes.

**Entrada.** O corte do trecho (`midia.bruto`), o centro do rosto e as palavras de cada trecho.

**Saída padrão.** Cena cheia 1080×1920 sem alfa. Fora dos trechos, o bruto fica intocado (z 1).

**Som sugerido.** Corte seco: nenhum, ou um "tique" baixo (−18 dB) só no maior zoom do vídeo. Empurrão: whoosh curto e macio.

**Conferir na folha.** O quadro antes da ênfase, o primeiro quadro do zoom (o rosto continua no quadro e os olhos não sobem para fora da zona segura) e o quadro da volta.

**Riscos.** Bruto de celular acima de 1,2 perde nitidez. Zoom com o rosto perto da borda corta a cabeça: ajuste o `centro`. Dois zooms iguais encostados não se percebem: alterne 1,08 e 1,15.

**Equivalente em ffmpeg** (quando a montagem é toda em ffmpeg): `scale=1080*z:1920*z,crop=1080:1920:x:y`, com x e y centrados no rosto, aplicado por trecho.
