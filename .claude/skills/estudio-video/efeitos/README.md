---
tipo: referencia
ticket: <id do ticket>
status: em-construcao
criado: 2027-10-26
---

# Biblioteca de efeitos própria (HyperFrames, marca do cliente) · v0

> Substitui o `studio/` (pacote de terceiros, licenciado "não redistribuir") no DNA Editorial e destrava o front completo. Código nosso, escrito do zero, que pode ir no cofre vendido.

## Sala limpa (regra que não se quebra)

1. **O que cada efeito faz** está descrito em palavras no `ESPEC.md` (escrito pelo Gestão de Skills olhando só o comportamento visível). O `ESPEC.md` não tem código, nomes de variável, números de ajuste nem trechos do `studio/`.
2. **Quem escreve o código é o Designer de Página**, a partir do `ESPEC.md` e do que ele já sabe de HyperFrames. **Não abre, não lê, não copia** nada de `studio/` (scripts, `build.py`, `effect.md`, `slot.json`, previews, fontes, sons). Se precisar de um detalhe que o `ESPEC.md` não diz, pergunta no ticket; o Mestre responde em palavras.
3. Todo arquivo desta pasta leva no topo: `// BLACK UNLEASHED · biblioteca de efeitos · código original`.
4. Fontes, ícones e sons só livres (OFL, MIT, CC0) e com a licença em `licencas/`.

## Estrutura (o que a Página entrega)

```
efeitos/
  ESPEC.md                    o comportamento de cada efeito (sala limpa)
  marca.schema.json           os tokens de marca que todo efeito lê
  exemplos/marca-black-unleashed.json
  _base/                      peças comuns: tokens -> CSS, brilho de ícone, entrada presa à palavra, zona segura, máscara do rosto
  <chave>/                    um efeito por pasta
    efeito.html               a composição HyperFrames (fundo transparente quando é sobreposição)
    parametros.json           o que a cena preenche (palavra, batidas, textos, ponto, lado)
    LEIA-ME.md                quando usar, o que precisa do bruto, onde falha (em palavras, do ESPEC)
  legendas/<chave>/           as 5 legendas do DNA Editorial
  licencas/
```

## Como um efeito é usado numa cena

1. O plano de cenas diz `peca: "efeito:<chave>"` e traz `palavra`, `batidas`, `texto_na_tela` e a `saida` (`reference/direcao-de-arte.md`).
2. A Página copia `efeitos/<chave>/` para a pasta da cena, `$P/pecas/compositions/<id-da-cena>/` (uma pasta por cena, como no contrato D4), preenche o `parametros.json` com os dados da cena e o `marca.json` do projeto, e põe a linha `const T` com os tempos relativos ao início da cena.
3. O que o efeito precisa do bruto vem do motor, nunca do `studio/`: quadro do bruto (`ffmpeg`), caixa do rosto (`scripts/rosto.py`), recorte da pessoa na janela da cena (`$PY scripts/recorte_cena.py $P --cena <id> [--png]`, usa o `scripts/recorte.py`, MediaPipe, Apache 2.0): grava `$P/pecas/recorte/<id>/pessoa.webm` (VP9 com alfa, começa no `de` da cena) e, com `--png`, a sequência RGBA em `png/`. **Não use o `scripts/recorte_janela.py`**: ele é RVM e depende do Python e do `skillenv` do `studio/`. No vídeo final, a peça renderizada entra no `direcao.py` com `clipe(..., alfa=True)` (transparência mantida, sem esticar; ver `reference/direcao-de-arte.md`, D6-D8).
4. Folha de quadros → crítica do Editor (no máximo 2 voltas) → render no Mac Antigo pela Ponte.

## Pronto quando (por efeito)

- Funciona com os tokens de duas marcas diferentes (a do BLACK UNLEASHED e uma segunda, inventada para teste) sem mexer no código.
- A folha de quadros mostra cada momento do `ESPEC.md` no lugar certo, preso à palavra, dentro da zona segura e fora do rosto.
- `npx hyperframes lint` sem erro; nada carregado da rede no render.
- O primeiro e o último quadro da sobreposição são transparentes (o efeito cai em qualquer ponto do bruto).

## Estado

| Efeito | ESPEC | Código | Testado no Mac Antigo |
|---|---|---|---|
| pull-back-reveal · freeze-and-label · pointer-callout · timeline-burn · before-after · zoom-through · ui-world · phone-mockup | ✅ | ✅ Página (26/10): lint e `check` limpos nas duas marcas (BLACK UNLEASHED e a de teste `exemplos/marca-teste-aurora.json`), sem rede | ⏳ folha de quadros e render pela Ponte |
| legendas: vitrine · rotulo-e-peso · uma-palavra · caderno · assinatura | ✅ | ✅ Página: idem | ⏳ |
| legendas L1 a L16 (v3): fixa · placa · minuscula-gigante · peito-e-parede · vazada · ficha-tecnica · prompt · discreta · livro · filme · serifa-alta · calma-e-brilho · caixa-e-serifa · painel-de-humor · palavra-flutuante · fliperama | ✅ | ✅ Dev (08/11): motor comum `legendas/_motor.js` (mesmo `T.falas` da `legenda`), lint 0 erro nas 3 marcas, folha na Prumo (`_base/teste_legendas.py --folha`, `_base/folha_legendas.mjs`) | ⏳ |

## As ferramentas do `_base/` (Página)

| Arquivo | O que faz |
|---|---|
| `base.js` | as peças comuns, carregadas uma vez pelo `index.html` (`FXbase(T, P, M, ID)`): cor e brilho a partir do `marca.json`, tempo da palavra (`FX.t`, até 2 quadros antes), entradas presas à palavra, zona segura, máscara do rosto (pontos do corpo pelo `rosto.json`, etiqueta nunca sobre olhos e boca), trilha suavizada, acaso com semente, ícones próprios com brilho, o motor das 5 legendas |
| `base.css` | as peças visuais comuns (chip, janela, barra, linha com ponto), todas em variáveis CSS da marca |
| `montar.py` | `python3 montar.py <chave> --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <s>]`: monta a cena na marca (tokens → variáveis CSS e `@font-face` locais, `const T` no topo), prepara a mídia com ffmpeg (trecho do bruto, recorte `.mov` ou `.webm` do `scripts/recorte_cena.py` → `.webm` com alfa, quadro parado e desfocado, versão tratada), copia o GSAP do pacote `hyperframes` (render sem rede) e grava a cena em `compositions/<id>/` (`index.html` + `parametros.json`, uma pasta por cena) e refaz `index.html` + `cenas.json`. Ritmo próprio de cada efeito no objeto `RITMO` (ajuste por cena com `ritmo`) |
| `trilha.py` | `$PY trilha.py <corte.mp4> --de <s> --ate <s>`: trilha do rosto quadro a quadro para o pointer-callout (mesmo detector do `scripts/rosto.py`) |
| `teste.py` | ensaio: monta os 13 nas duas marcas em `_teste/<nome-da-marca>/` (fora do git) e roda `lint` (`--check` para o gate completo). Sem bruto, desenha um bruto de ensaio com ffmpeg; com `--bruto --recorte --rosto [--trilha]`, usa o real |
| `folha.py` | `$PY folha.py <projeto>`: quadros de cada momento do "Conferir na folha" (snapshot local), sobre o bruto, com zona segura e caixa do rosto, e a conferência das bordas (alfa: primeiro e último quadro transparentes; sem alfa: iguais ao bruto). Grava `folha/folha-vNNN.jpg` |

Cada efeito: `<chave>/efeito.html` (a composição, com os marcadores que o montador preenche), `parametros.json` (exemplo + `_como_preencher` campo a campo) e `LEIA-ME.md` (quando usar, o que precisa do bruto, onde falha, som sugerido, o que conferir na folha). Licenças em `licencas/LICENCAS.md`.

**Saída de cada um:** com alfa (sobreposição) = freeze-and-label, pointer-callout, timeline-burn, phone-mockup e as 5 legendas · cena cheia com o bruto dentro (primeiro e último quadro = bruto) = pull-back-reveal, before-after (termina no "depois"), zoom-through, ui-world (volta ao bruto só com `sobe`).
