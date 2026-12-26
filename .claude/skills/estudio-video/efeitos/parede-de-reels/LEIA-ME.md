<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# parede-de-reels · Capas em grade na parede (ESPEC §27, OPR-153)

Variante do `manchetes-na-parede`: em vez de cartões de notícia, entram as **capas dos reels do próprio cliente** (4 a 12) em grade 9:16 na parede, uma por palavra (`entra` a primeira, `cheia` a última, `sai` somem). A pessoa fica na frente (recorte MediaPipe, `scripts/recorte_cena.py`; nunca o RVM). Visualizações nas capas só se o cliente der.

**Precisa do bruto** (bloco `precisa`, lido pelo `checa-bruto`): aberto e médio = ENTRA; close = OLHAR; câmera parada; parede lisa livre na parte de cima; sem parede = FORA. Mínimo 4 capas.

**Marca:** tudo pelo `marca.json`. **Primeiro e último quadro = bruto.**

**Como montar:**
```bash
$PY scripts/recorte_cena.py $P --cena <id>
python3 $S/efeitos/_base/montar.py parede-de-reels --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <id>
```
Ensaio: `_base/teste_lote4.py --so parede-de-reels --folha`.
