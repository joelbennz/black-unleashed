<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# vidro-na-parede · Uma palavra em vidro grosso (opcional)

**Saída:** cena cheia 1080 × 1920 com o bruto e o recorte dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo. Com recorte.

## Quando usar
Frase-marca, abertura com cara premium. **Só com fundo que tenha o que entortar** (janela, luminária, objetos, linhas) e câmera parada.

## O que faz
Na palavra `entra` uma palavra (uma só) se forma na parede ao lado ou acima da pessoa como letras de vidro grosso e transparente: a imagem que está atrás das letras é deslocada pelo formato delas (refração aproximada), com leve separação de cor nas bordas, um reflexo e um brilho de borda fraco na cor `destaque`. A pessoa (recorte) fica na frente. Na palavra `sai` o vidro se desfaz.

## Como faz (shader WebGL nosso)
Um canvas WebGL com um fragment shader nosso (sem biblioteca): as letras são desenhadas em canvas 2D com a fonte de título da marca no peso mais grosso; o contorno desfocado em dois raios vira a "espessura" (lente larga + chanfro da borda); o shader lê a inclinação dessa espessura e desloca a imagem de trás por ela. A imagem de trás é **um quadro parado do bruto** (`midia.quadro`, extraído com ffmpeg): por isso a câmera tem de estar parada. Sem pacote novo, sem textura de terceiro. O resultado é determinístico (mesma GPU de software do render, sem acaso).

## O que precisa do bruto
O recorte da cena e a caixa do rosto. Câmera parada. Parede livre acima ou ao lado; melhor com algo atrás para entortar.

## Marca
Fonte de título da marca no peso mais grosso (`peso` muda, padrão 900); brilho de borda em `destaque` bem leve. Nenhuma outra cor.

## Riscos (ESPEC §39, viraram o bloco `precisa`)
- **Visual (o maior):** vidro sobre fundo liso (céu, parede lisa) lê como "contorno brilhante", não como vidro: na folha do ensaio (fundo desfocado e céu) ficou **entre vidro e plástico**. **Regra: se na folha parece plástico, não entra.** O vidro só convence com detalhe atrás (a folha do ensaio sobre o plano aberto mostra o limite). Por isso o efeito é opcional.
- **Movimento:** câmera andando ou zoom: a refração não bate com o fundo vivo: não entra. Câmera na mão: OLHAR.
- **Espaço:** sem parede livre acima ou ao lado: erro; abaixo de 110 px de corpo avisa que não deveria entrar (em plano médio de rosto grande a palavra sai pequena: não entra).
- Aviso se o vidro fica pronto por menos de 0,8 s (leitura).
- O quadro parado (`midia.quadro.t`) deve ser um quadro com a pessoa parada perto de `entra`; a pessoa que está no quadro é coberta pelo recorte ao vivo.

## Som sugerido (o Editor põe na montagem)
Um "ting" de vidro suave ao se formar; um "shhh" fino ao se desfazer.

## Conferir na folha
vidro sobre fundo calmo · vidro sobre fundo com detalhe · borda do recorte contra o vidro.

## Ritmo
No objeto `RITMO`: `forma` (0,55 s), `some` (0,35 s), `refracao` (força do desvio), `borda` (brilho de borda). A cena ajusta com `ritmo`.

## Como montar

```bash
$PY scripts/recorte_cena.py $P --cena <C02>
python3 $S/efeitos/_base/montar.py vidro-na-parede --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C02> [--de <início da cena>]
```
`midia.quadro.t` = segundo no corte de um quadro com a pessoa parada (de + entra + 1).

Ensaio: `$PY _base/teste_v3lote5_giz.py --so vidro-na-parede --folha`.

## Como desligar
É uma cena: tire a linha `efeito:vidro-na-parede` do plano de cenas (ou mova `compositions/<id>/` para `_backup/` e refaça o `index.html` com o montador).
