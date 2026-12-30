# Montar o vídeo: passagens, palavras, voz, trilha e efeitos

Um arquivo só, `filme.json`, guarda **todos os tempos**. Quando a narração muda, mudam as marcas e o resto acompanha: imagem, palavra, batida da música e efeito. Copie `examples/film.json` para a pasta do projeto e troque.

```
python scripts/film.py score  filme.json                    trilha e efeitos, com um MP3 para a pessoa ouvir
python scripts/film.py stills filme.json --at '0,ouro,3.5'     quadros montados, numa prancha
python scripts/film.py check  filme.json                     procura defeito antes de montar
python scripts/film.py render filme.json --half              prévia rápida; sem --half, o final
```

Para só pousar uma peça em cima de um vídeo **já pronto**, sem montar nada, não precisa de `filme.json`: use `film.py over` (`motion.md`). O contrário também vale: cena com fundo transparente **não** entra em `shots`, porque aqui a transparência se perde; monte primeiro e ponha a peça no fim, com `over`.

Precisa de numpy, Pillow e `ffmpeg`. Se faltarem, o comando usa o ambiente de vídeo que já existir no computador e, sem ele, diz o que instalar. Instalar só com o sim da pessoa.

## A ordem que poupa trabalho

1. **Voz primeiro.** Escreva a fala, peça a gravação (a skill não gera voz; enquanto ela não chega, monte sem voz e com os tempos estimados) e anote o segundo de cada palavra importante. Sem voz, defina os tempos pela música.
2. **Marcas** com esses segundos, já na velocidade final. As cenas em 3D usam os mesmos números (`T_OURO = 2.4`).
3. **Trilha** (`score`) e a pessoa ouve. Você mede volume e equilíbrio, mas **não ouve**: a aprovação do som é sempre dela.
4. **Prancha**, **check**, prévia com `--half`, e só então o final.

## Os campos

| Campo | O que é |
|---|---|
| `size`, `fps`, `end` | tamanho, quadros por segundo (o mesmo das cenas: 24) e o fim do vídeo |
| `marks` | nome → segundo. Em qualquer tempo valem `2.4`, `"ouro"`, `"ouro+0.5"` ou `"fim-1"`. O nome não leva espaço, e uma marca pode partir de outra (`"fim": "volta+1.4"`) |
| `shots` | os planos, em ordem. `frames` = pasta de quadros; `at` = quando entra; `first` = primeiro quadro usado (sem ele, o primeiro da pasta); `fade` = segundos de passagem vindo do plano anterior (no primeiro plano não faz nada); `speed` = 0.5 para metade da velocidade; `reverse: true` toca de trás para a frente, a partir de `first` ou, sem ele, do último quadro. Quadro em outra proporção tem as bordas cortadas |
| `shots` com `stills` | uma ou duas imagens paradas. Com duas, `change` (obrigatório) diz quando a segunda entra e `mix` quantos segundos leva (0.45): é assim que se **muda só a luz** sem refazer a cena. `zoom: [1, 1.05]` dá vida |
| `text` | `say`, `in`, `out`, `y`; opcionais `size`, `align: "left"`, `x`, `weight`, `color`, `font` (só desta palavra), `shadow` (de 0 a 1; em fundo claro, 0.4 fica mais limpo), `style: "button"` e `fill` (cor só deste botão). `x` e `y` são pixels do tamanho do vídeo, e `y` é o **topo** da palavra ou do botão; o `y` padrão, 1335, é para 1080 x 1920. Palavra que entra em 0 ou sai no fim já aparece inteira |
| `font`, `color` | arquivo `.ttf` da marca e cor do botão |
| `voice` | `file`, `at`, `speed` (1.1 acelera sem afinar a voz). Se a fala passar do fim, o `check` avisa |
| `music` | arquivo de música da própria pessoa, no lugar da trilha feita por código. Os efeitos de `score` continuam; termina com saída suave, ajustável por `end_fade` dentro de `score` |
| `score` | a trilha e os efeitos (abaixo) |
| `mix` | `music` e `fx` em dB, para subir ou baixar |
| `look` | `vignette`, `glow`, `grain`: acabamento leve, já ligado |

Um plano precisa de quadros até o fim da passagem do plano **seguinte**: renderize meio segundo a mais no fim de cada cena. O `examples/film.json` espera `final product_studio.py --range 0s-5.5s` e `final exploded_view.py --range 0s-5s`, com o `filme.json` na mesma pasta das cenas.

## A trilha (`score`)

- `mood`: `cinema` (grave e bonita), `bright` (leve), `tense`. `key` e `bpm` mudam o tom e o andamento; use combinações diferentes em cada vídeo.
- `land`: a marca em que a batida 1 cai. Ponha a cena mais forte.
- `parts`: `[[0, "calm"], ["relogio", "drive"]]`. Do mais vazio ao mais cheio: `silence`, `calm`, `warm`, `drive`, `full`; `wide` é grande e sem ritmo, para paisagem ou revelação.
- `hits`: batidas de destaque, `[["ouro", 0.6]]`. `gaps`: um silêncio curto **antes** da cena forte, `[["relogio-0.35", 0.35]]`. É o que mais dá sensação de cinema.
- `fx`: `[nome, quando, volume, duração]`. `drop` gota, `water`, `metal`, `stone`, `tick`, `click`, `whoosh` (o centro cai na marca), `rise` (termina na marca), `boom`, `chime`, `sparkle`, `fire`, `wind`, `sea`, `keys` (teclado), `clock` (acelera).
- `end_fade`: segundos da saída suave no fim. O padrão é um oitavo do vídeo, no máximo 1.4. Com botão na tela até o fim, use pouco (0.3).
- `music: false` deixa só os efeitos. `seed`: outro número dá outra interpretação da mesma música.

Tudo sai de código: nenhum som de terceiro, nenhuma licença a pagar. Se a pessoa for dizer no vídeo que ele saiu "só com a assinatura do Claude", confira item por item: voz gravada por ela (voz clonada é serviço pago), trilha, imagens e fontes.

## O que o `check` acha

Quadro que falta ou pequeno demais para o vídeo (menos de 65 % da largura; entre isso e o tamanho cheio ele só avisa, porque o Cycles sai a 75 %), voz que passa do fim, salto entre quadros vizinhos (cintilação, cena refeita pela metade), palavra fora da área livre dos botões da rede e palavra que não dá tempo de ler. Ele acusa também uma troca de propósito, como uma peça que aparece de repente: olhe os dois quadros antes de corrigir. Ele **não** vê palavra ou botão em cima do produto, erro de português nem cena feia: isso é a prancha (`stills`) que mostra. Confira nela o quadro em que cada palavra está inteira.

## A revisão de imagem, com o vídeo montado

Nasceu da revisão de um vídeo inteiro de 60 segundos: vários pontos fracos só foram notados no conjunto, depois de cada cena ter passado pela prancha. Faça na prévia (`film/film-half.mp4`), antes de a pessoa ver o ritmo: olhe em sequência um quadro a cada meio segundo, nas pranchas que o comando abaixo faz. No vídeo final, repita só o texto ampliado. Os tempos abaixo são regra prática, não medida.

```
python scripts/film.py review filme.json
```

- **Um lugar só por muito tempo?** Passou de uns 6 segundos no mesmo enquadramento, aproxime, corte ou encurte. O trecho mais fraco daquele vídeo tinha 14 segundos do mesmo notebook, e em quase 2 deles a tela estava parada.
- **Um trecho bem mais escuro que os vizinhos?** No celular ele tende a sumir. Clareie a cena.
- **O assunto ocupa o quadro?** Casa, carro e cenário tendem a ficar pequenos, com o chão ou a rocha tomando metade da tela. Leve a câmera até o detalhe que interessa.
- **Cada variação fica tempo de ser vista?** Neve, noite, outro material: menos de 1 segundo costuma passar sem ser visto.
- **Antes e depois:** a diferença tem de saltar aos olhos sem a palavra na tela, e alguma coisa precisa se mover. Use o mesmo objeto que já apareceu no vídeo.
- **Objeto de exemplo parece de verdade?** Lata sem rótulo e loja sem letreiro denunciam a maquete. Olhe também o fundo desfocado: mancha de cor forte no alto do quadro distrai.
- **Texto ampliado:** abra em tamanho real os quadros com tela, rótulo ou letra pequena. Use os `still-*.png` do `film.py stills`, com os quadros do render final. Letra em dobro não aparece na prancha da cena (`blend.py stills`), que sai sem borrão, nem no `check`.
- **A palavra cobre o produto?** Principalmente a base e o rótulo.
- **O tecido** parece plástico? E ele revela alguma coisa? Pano que cai sobre nada é só efeito.
- **A capa:** o nome do assunto contrasta com o fundo? Cinza no céu cinza some na grade de vídeos.
- **O fim:** voltar à primeira cena é bom, porque o vídeo recomeça sem emenda (abaixo). O que não pode é o botão parecer colado por cima: ele pode nascer da cena, sair da água, acender.
- **As passagens:** se quase todas são por movimento, uma fusão com duas imagens sobrepostas destoa.

Mostre à pessoa o que achou, do mais grave ao menor, e diga também o que está forte e não se mexe. Só altere com o sim dela.

## O que segura quem assiste

- **Primeiro quadro completo:** o assunto e o nome já aparecem no segundo zero. Ele costuma ser a melhor capa.
- **A passagem liga as cenas:** termine uma e comece a outra com a mesma forma no mesmo lugar (tampa redonda → mostrador do relógio).
- **O último quadro igual ao primeiro**, com a primeira cena ao contrário no fim: o vídeo recomeça sem emenda.
- **Na tela, só a palavra-chave**, no segundo em que é dita. A frase inteira fica na legenda da rede.

---
*v0.1 · quarta 23/12/2027.*
*v0.2 · quarta 23/12/2027 · fonte e sombra por palavra, saída da música, o que o check não vê.*
*v0.3 · quarta 23/12/2027 · a revisão de imagem com o vídeo montado.*
*v0.4 · sábado 26/12/2027 · pranchas da revisão pelo `film.py review`; quadros do Cycles a 75 %.*
*v0.5 · sábado 26/12/2027 · aponta o `film.py over` e avisa da transparência.*
