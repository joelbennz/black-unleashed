# Prova da BANCADA BLACK 2.0 (BLACK VIDEO 1.1 · BLACK UNLEASHED 1.3.0)

Esta pasta vai dentro do pacote, em `.claude/skills/video-bancada-unleashed/prova/`. Foi gerada por execução real em Chrome headless (CDP), a 29/12/2026, sobre o `bancada.html` de 212 082 bytes (SHA-256 `358cd9d70a5afb3013a396663e0fc991a4adc26b90bb6b8481eac9c22111b14d`).

## Ficheiros

| Ficheiro | O que prova |
|---|---|
| `evidencias-bancada.json` | Execução real: sem frase o campo fica vazio (sem autoexemplo), o botão **Copiar pedido** fica bloqueado, não existe `<frase>` literal; com a frase `a tua marca` o botão libera e o pedido sai com a frase. Zero erros de consola, zero exceções, zero pedidos externos (só o próprio ficheiro e as 3 fontes em `data:`). `passou: true`. |
| `snapshot-dom-final.html` | DOM final depois de escrever a frase real, com o pedido pronto dentro do `#pedido-texto`. |
| `bancada-pedido-pronto.png` | Retrato do palco 9:16 e do pedido pronto com a frase real. |
| `bancada-desktop-1440.png` | Vista desktop 1440 px da bancada. |
| `bancada-desktop-editorial.png` | Filtro Editorial (4 peças) e palco. |
| `bancada-mobile-390.png` | Vista mobile 390 px (sem transbordo horizontal). |
| `bancada-testes.json` | Saída completa dos 16 testes de interacção (22 cartões, filtros, busca, DNA, pedido, palco, som, mobile, erros de JS). |
| `doctor-cofre-principal.json` | `bv.py doctor` corrido no cofre principal já integrado: `ok: true`, motor 1.1.0, BANCADA 2.0.0 com 22 peças. |

## Regra da frase dita (fechada)

- O campo **Frase dita** é obrigatório (`required`, `aria-required="true"`).
- Adicionar uma peça **não** escreve nenhuma frase de exemplo dentro do campo.
- Sem frase escrita, o botão **Copiar pedido** fica desativado e o aviso "Escreve a frase dita. Sem ela o pedido não sai." aparece.
- Frase só com espaços conta como vazia.
- O pedido nunca contém `<frase>`; quando o botão libera, o texto já inclui `Na frase «...», usa: ...`.

## Reproduzir

```bash
cd abliteracao/video-black
python BLACK-VIDEO/video-bancada-unleashed/construir_bancada.py
node tests/testar_bancada.mjs BLACK-VIDEO/video-bancada-unleashed/bancada.html
node tests/evidencias_bancada.mjs BLACK-VIDEO/video-bancada-unleashed/bancada.html BLACK-VIDEO/video-bancada-unleashed/prova
node tests/capturar_bancada.mjs BLACK-VIDEO/video-bancada-unleashed/bancada.html prova
```

## Versões (para não haver confusão)

- **Produto BLACK UNLEASHED:** `VERSION` = `1.3.0` (igual nos três ZIPs e no cofre principal).
- **BLACK VIDEO (suíte/motor `bv.py`):** `1.1.0`.
- **BANCADA BLACK (catálogo `bancada.json`/`bancada.html`):** `2.0.0`, com 22 peças.
- **Manifesto interno:** `versao` = `1.3.0`.
