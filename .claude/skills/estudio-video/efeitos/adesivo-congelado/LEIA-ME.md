<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# adesivo-congelado · A pessoa vira adesivo (opcional)

**Saída:** sobreposição 1080 × 1920 com alfa, 30 fps (primeiro e último quadro transparentes: cai em qualquer ponto do bruto). Mudo. Com recorte (de **um quadro só**, o congelado).

## Quando usar
Apresentar ("esse sou eu: …") e momento de humor.

## O que faz
Na palavra `congela` o quadro para (fundo desfocado e escurecido para o `bg` da marca) e a pessoa ganha uma borda branca grossa e uma sombra, como adesivo recortado, com um pequeno pulo. Em volta, de 1 a 3 notas escritas à mão se desenham, cada uma na sua palavra, com uma seta curva até o corpo. Um carimbo opcional bate com tremor. Na palavra `volta`, corte seco: o vídeo volta a andar.

## O que precisa do bruto
O recorte do quadro congelado (`pessoa.webm` do `scripts/recorte_cena.py`; o montador tira o quadro em `midia.pessoa.t`) e a caixa do rosto. 1 a 3 notas curtas **da fala ou da copy aprovada**; sem nota verdadeira, o efeito não entra.

## Marca
Notas na manuscrita da marca (sem manuscrita: `apoio` em itálico) em `ink`; carimbo em `destaque`, fonte `titulo`; fundo escurecido com `bg`. **A borda do adesivo é branca de verdade** (cor do material, não da marca): é a única cor fixa do efeito. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC §21)
- **Recorte:** quadro congelado com mão ou cabelo borrados vira borda suja: escolha outro quadro (`midia.pessoa.t`), de preferência com a pessoa parada. Confira na folha, não só no `checa-bruto`.
- **Espaço:** nota nunca sobre olhos e boca, sempre dentro da zona segura; o carimbo desce ou sobe até sair de cima das notas.
- **Tempo de leitura:** a nota fica na tela até a volta; a cena precisa de fala suficiente para ler 3 notas.
- Erro se a cena traz 0 ou mais de 3 notas, ou se `congela` não vem antes de `volta`.

## Som sugerido (o Editor põe na montagem)
um "pop" seco no congelamento (adesivo colando); um tique de caneta por nota; um impacto curto no carimbo.

## Conferir na folha
adesivo · notas · volta.

## Ritmo
Os tempos são do Dev e ficam no objeto `RITMO` (`foco`, `pulo`, `escreve`, `seta`, `borda`).

## Como montar

```bash
$PY scripts/recorte_cena.py $P --cena <C05>
python3 $S/efeitos/_base/montar.py adesivo-congelado --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C05> [--de <início da cena>]
```

Ensaio: `$PY _base/teste_v2opcionais.py --so adesivo-congelado --folha`.

## Como desligar
É uma cena: tire a linha `efeito:adesivo-congelado` do plano de cenas (ou mova a pasta `compositions/<id>/` para `_backup/` e refaça o `index.html` com o montador).
