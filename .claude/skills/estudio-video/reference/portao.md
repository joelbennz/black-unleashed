# Portão de qualidade e Revisão

> Módulo da skill `estudio-video` v2. Abra só quando o roteador (`SKILL.md`) mandar. `S`, `PY` e `P` como no roteador.

**Portão (`nota.py`):** reprova, cada um sozinho: corte reprovado pelo juiz (inclui negação engolida); silêncio de 0,25 s ou mais entre falas (o fim parado não conta); volume fora de -14 ± 1 LUFS ou pico real acima de -1 dBTP; imagem e som de tamanhos diferentes; preto de 0,08 s ou mais (a abertura é perdoada); texto fora da zona segura; **peça ou legenda sobre olhos ou boca** (medido em cada instante, com a câmera); título aparecendo só em parte por mais de 0,4 s fora da animação; e qualquer item que não pôde ser checado. Efeito que é de propósito sobre o rosto (máscara, óculos desenhados): ponha `"sobre_o_rosto": true` na cena. A nota técnica de 0 a 100 e a de direção (contraste, tempo de leitura 0,3 s + 0,25 s por palavra, nenhum crossfade) ficam como informação.

**Portão contra a referência (protocolo, parada 3):** depois do PASSOU, `protocolo.py $P --comparar` grava `saida/comparacao-referencia.jpg` + `.md`, com a referência e o nosso lado a lado e as trocas de quadro por 10 s medidas nos dois. Confira ritmo, motions, transições, texto, som e acabamento e grave `--veredito igual|acima|abaixo`. O `exportar.py` recusa sem `igual` ou `acima` (a não ser no automático explícito ou no lote aprovado). Abaixo da referência é reprovação: siga a Revisão abaixo.

Animado: `animado/finalizar.py`. Cortes: a nota de cada corte exige ainda duração 15–90 s e primeira palavra em até 0,6 s. Modo básico, ou recorte da pessoa não instalado (`scripts/recorte_env.py`): a trava de densidade não exige texto atrás da pessoa.

### Revisão (portão reprovou ou o usuário pediu ajuste)

1. **Ordem fixa:** sentido (fala certa, nada inventado, ressalva inteira) → voz e sincronia (corte, palavra mordida, peça na palavra certa) → enquadramento (rosto livre, zona segura, legenda) → acabamento (volume, preto, som). Resolva um nível antes de passar ao seguinte.
2. **Cada problema em 4 partes:** *onde* (segundo, cena nº ou id do trecho), *o quê* (o defeito medido), *a mudança* (verificável: "y de 1180 para 560", "ate do trecho 'gancho' +0,15 s") e *o que preservar* (o que não pode mudar junto).
3. **Da saída mais leve para a mais forte:** deixar → mover → encolher → atrasar → tirar. Só suba um degrau se o anterior não resolve.
4. **Regra das 2 falhas:** se a mesma correção falhar duas vezes, pare. Compare o esperado com o obtido (número do portão, folha, quadro), formule uma hipótese e teste uma de cada vez no trecho mais curto (`--rascunho` ou `--folha`) antes de rodar o vídeo inteiro.
5. **Teto de 3 voltas no corte** (passo 3): na terceira que reprovar, mostre o problema ao usuário em vez de tentar de novo.
