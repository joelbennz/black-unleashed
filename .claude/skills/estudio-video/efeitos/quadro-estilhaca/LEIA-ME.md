<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# quadro-estilhaca · O quadro racha e estilhaça

**Saída:** cena cheia 1080 × 1920 com o bruto dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo. Sem recorte. **Via B: pré-render em three.js** (pesado, feito antes do render final).

## Quando usar
Gancho e quebra de crença ("isso que te ensinaram está errado").

## O que faz
Na palavra `racha` o quadro racha em peças de tamanhos e profundidades diferentes (menores perto do rosto, maiores longe), com um leve tranco; entre as peças aparece o fundo da marca e as bordas brilham em `destaque`. A peça do rosto fica sempre inteira, reta e anda com a pessoa. Na palavra `soco` um clarão curto, o fundo some e tudo estilhaça para fora, girando e saindo do quadro, e revela o bruto limpo por baixo.

## Como funciona (Via B)
1. `node _base/estilhaca_prerender.mjs --params <cena>.json --marca $P/marca.json --saida $P/pecas/estilhaca/<id>` monta as peças (three.js r181, MIT, `terceiros/three/`, servido de uma porta local: sem rede), põe os quadros do bruto como textura e grava `estilhaco.webm` (VP9 com alfa, cena inteira, transparente fora da janela rachadura → última peça sair do quadro). O desenho das rachaduras é nosso (células de Voronoi com semente fixa): mesma semente, mesmos quadros em duas rodadas.
2. A cena (`parametros.json`) leva `midia.estilhaco = { "src": ".../estilhaco.webm", "copia": true }` (o montador usa o arquivo como veio) e os mesmos `T.racha` e `T.soco` do pré-render.
3. `montar.py quadro-estilhaca ...` como nos outros. O `efeito.html` só põe a camada por cima do bruto, o fundo da marca entre as peças, o clarão e o tempo preso às palavras.

A cor de `destaque` da marca fica gravada nas bordas do `.webm`: troque a marca, refaça o pré-render (uns 25 s por cena). O fundo (`bg`) e o clarão são HTML e já seguem a marca.

## O que precisa do bruto
Caixa do rosto (`scripts/rosto.py`) e, para a peça do rosto seguir a pessoa, a trilha (`_base/trilha.py`). Câmera parada ou balançando pouco.

## Marca
Brilho de borda em `destaque`; fundo entre as peças em `bg`. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC §35, viraram o bloco `precisa`)
- **Tempo:** sem intervalo entre as duas palavras (menos de 0,5 s) o efeito avisa e não deve entrar.
- **Movimento:** zoom ou câmera andando com o quadro rachado: FORA no `checa-bruto`; câmera na mão = OLHAR.
- **Espaço:** close grande faz a peça do rosto tomar quase a tela; confira na folha. Decisão conservadora: rosto colado = FORA.
- O pré-render avisa se as peças só saem do quadro depois do fim da cena.

## Licença
three.js r181, MIT (`terceiros/three/LICENSE`, anotado em `licencas/LICENCAS.md`). Nenhum pacote novo: Chrome, ffmpeg e puppeteer-core já são do `hyperframes`.

## Som sugerido (o Editor põe na montagem)
Estalo seco de vidro na rachadura (com um "thud" no tranco); impacto grave + vidro estilhaçando no soco.

## Conferir na folha
rachado · tranco · estilhaçando · limpo.

## Ritmo
Pré-render (`ritmo`): `abre` (s até as rachaduras abrirem), `tranco`, `amorte`, `fresta`. `efeito.html`: `entra`, `fundo`, `solta`, `claro`, `intervalo_min`.

## Como desligar
É uma cena: tire a linha `efeito:quadro-estilhaca` do plano (ou mova `compositions/<id>/` e `pecas/estilhaca/<id>/` para `_backup/` e refaça o `index.html` com o montador).
