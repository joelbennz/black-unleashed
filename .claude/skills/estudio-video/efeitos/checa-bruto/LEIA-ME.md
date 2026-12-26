<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# checa-bruto · ferramenta (não é efeito)

**O que faz:** mede o bruto uma vez e diz, para cada efeito da biblioteca, **ENTRA**, **OLHAR** ou **FORA**, com uma linha de motivo em português simples. Rode antes de escolher os efeitos de um vídeo (ESPEC, seção T).

## Como rodar

```bash
$PY $S/efeitos/checa-bruto/checa_bruto.py <bruto.mp4> [--saida <pasta>] [--de <s>] [--ate <s>] [--so <efeito> ...] [--sem-recorte]
```

Saída (padrão: `<pasta do bruto>/checa-bruto/<nome>/`): `checa-bruto.md` (para o editor ler), `checa-bruto.json` (medidas e vereditos) e, quando algum efeito dá OLHAR, `provas/trecho-N.jpg`: 3 quadros de cada trecho com a zona segura (branco), o rosto (vermelho) e a parede calma (verde). **No OLHAR o checa-bruto não decide: o editor olha as provas e escolhe.**

## O que mede (por trecho entre cortes)

| Medida | Como | Valores |
|---|---|---|
| cortes | troca brusca da cor entre quadros, comparada com a vizinhança | tempos em s |
| enquadramento | altura da caixa do rosto (`scripts/rosto.py`, YuNet); rosto que o detector perde por ser grande demais é achado de novo com o quadro reduzido | aberto · medio · close · colado · sem-rosto |
| câmera | movimento do **fundo** (pontos fora do recorte da pessoa), comparando quadros a 0,1 s (tremor) e a 2 s (deriva). Pontos perdidos em 2 s = a cena mudou | parada · balanca · anda |
| parede | faixas calmas (pouca textura, pouca mudança) dentro da zona segura: acima da cabeça (150 px ou mais) ou ao lado dela até o queixo (190 px ou mais) | acima · esq · dir |
| texto sob o queixo | espaço entre o queixo e o fim da zona segura (260 px ou mais) | sim · não |
| espaço acima | do topo da zona ao topo da cabeça (200 px ou mais cabem um título) | px |
| recorte | a borda do recorte MediaPipe (o mesmo do `scripts/recorte.py`) tremendo entre 9 quadros seguidos | limpo · tremido · não medido |

As réguas ficam no objeto `REGUA` do topo do `checa_bruto.py`. Foram escolhidas pelo Dev e medidas nos 10 brutos de teste; nenhuma vem de outra ferramenta.

## De onde lê o que cada efeito precisa

Do bloco `precisa` no `parametros.json` de cada efeito, escrito por quem fez o efeito a partir dos **Riscos** do ESPEC:

```json
"precisa": {
  "rosto": true,
  "enquadramento": { "entra": ["medio"], "olhar": ["close", "aberto"] },
  "camera": { "entra": ["parada", "balanca", "anda"] },
  "parede": { "lados": ["acima", "esq", "dir"], "minimo": 1, "sem": "OLHAR" },
  "recorte": false,
  "texto_sob_queixo": "OLHAR",
  "texto_fora_do_rosto": "OLHAR",
  "material": ["o que o cliente precisa mandar"],
  "motivos": { "enquadramento:close": "frase em português simples", "camera:anda": "..." }
}
```

Valor que não está em `entra` nem em `olhar` dá **FORA**. O veredito é o pior entre os critérios; com vários trechos, vale o melhor trecho (e a linha diz qual). `recorte: true` com borda tremida (ou sem o modelo para medir) dá OLHAR. `material` não se mede no bruto: sai na tabela para o editor conferir. Efeito sem `precisa` sai na lista **sem dado**. Hoje só os do lote 3 têm o bloco; cada card da v3 acrescenta o seu.

## Teste (ESPEC: acertar 9 de 10)

```bash
$PY $S/efeitos/checa-bruto/teste_checa.py
```

Mede os 10 brutos de `efeitos/_teste/checa-bruto/brutos/` e compara com `gabarito.json` (enquadramento, câmera, cortes, parede livre e texto sob o queixo de cada trecho; o caso só conta como acerto com todos os campos certos). **Resultado em 08/11: 9 de 10.** Erra o c09: o plano aberto tem uma faixa desfocada acima da pessoa que o humano chama de livre, mas o checa-bruto não, porque a faixa mexe (é o mesmo vídeo desfocado).

O gabarito teve uma revisão (`_revisao_1` no próprio arquivo), feita **depois** da primeira rodada. Os brutos do estúdio pareciam de tripé nas miniaturas, mas a fita de 1 em 1 s mostra a câmera na mão. E "acima livre" virou "parede livre dentro da zona segura". Cada mudança está listada lá, para o Mestre ou o dono confirmarem.

## Onde falha

- Fundo liso e sem detalhe (parede branca, céu limpo): poucos pontos para seguir; a câmera é medida no quadro todo e a confiança sai "baixa".
- A medida do recorte (limpo ou tremido) ainda **não tem gabarito**: a régua é provisória e conservadora (quase tudo sai "tremido", o que leva os efeitos com recorte a OLHAR).
- Parede calma é textura e movimento, não cor: não sabe se a parede é "escura" ou "clara".

## Precisa de

O Python do motor (`cv2`, `numpy`, `PIL`, `ai_edge_litert`) e os modelos de `estudio-video/modelos/` e `shorts/modelos/`. Nada de rede, nada pago. Sem o LiteRT, roda com `--sem-recorte` (a pessoa é estimada pela caixa do rosto).
