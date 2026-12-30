# Defeito que se vê, causa e conserto

Vale para o Blender 5.3 com o motor Eevee; as linhas de Cycles dizem isso. O Eevee refrata e reflete **o que está na tela**: quase todo defeito de vidro e de água vem daí.

| O que se vê | Causa | Conserto |
|---|---|---|
| parece animação, não foto | objeto no vazio, com luz desenhada | `place(...)`, objeto apoiado numa mesa, uma janela de um lado (ver `real_place.py`) |
| janela atrás do objeto estourada, e o objeto escuro | o lugar está claro demais para a luz da frente | `place(..., strength=.20)` e rebatedor mais forte (perto de 100) do lado da câmera |
| mesa de madeira laranja e listrada | `wood()` num tampo grande repete o veio | `planks('mesa')`, ou `grain(nome)` no tampo. Ainda laranja: a janela está quente demais, clareie a cor da `area` |
| disco escuro de borda dura embaixo do objeto, em lugar fechado | o Eevee tira da foto um sol que não existe ali | `place(...)` já desliga; só use `sun=True` em lugar aberto com sol |
| objeto parece flutuar na mesa | a luz do lugar é forte demais perto da janela, e a sombra de apoio some | `place(..., strength=.40)` e `area` da janela mais forte (perto de 200) e menor |
| comida ou doce com cara de maquete, massa granulada | o Eevee não leva a luz para dentro do material nem do pote | `--set engine=cycles`, a partir de `food_jar.py` |
| divisa reta entre camadas de doce, terra ou bebida | cor trocada numa altura exata | somar ruído à altura em três tamanhos (ver `camadas()` em `food_jar.py`) |
| creme ou chantilly parece gesso | luz que não entra no material | `Subsurface Weight` .35 e `Subsurface Scale` .05 |
| a câmera engasga no corte entre dois planos | ela parte e chega parada | `camera_path(..., through=True)`, com a última chave no fim do trecho renderizado, não no corte |
| líquido transparente dentro do vidro mostra uma camada só | o Eevee não resolve vidro dentro de vidro | cena separada com `--set engine=cycles` |
| canto de peça pequena vira pastilha | `rounded_box` arredonda em proporção ao tamanho | `round_rect(..., r=.03)` |
| tecido parece plástico amassado | malha fina demais | `cloth(..., n=130)`, que é o padrão; com 190 franziu |
| tecido parado no ar no quadro solto | a simulação não foi calculada antes | terminar a cena com `run(S, A)`, que calcula os panos sozinho |
| letras ou imagem em dobro numa tela que toca vídeo ou texto correndo (notebook, celular, TV) | o borrão de movimento mistura duas imagens seguidas da tela | renderizar essa cena com `--set mb=0`, no `ready`, no `estimate` e no `final`. A prancha da cena e a prévia não mostram o defeito, porque já saem sem borrão. Ponha a tela num arquivo de cena só dela, para o resto do vídeo continuar com o borrão |
| imagem em sequência (tela, vídeo) sai rosa no primeiro quadro | o borrão de movimento pede a imagem anterior à primeira | copiar a primeira imagem com o número anterior e a última com o seguinte |
| o objeto muda de forma no meio do plano | forma feita com ruído sem semente (linha de baixo), ou arquivo de fora que mudou | fixar a semente; `--fresh` |
| rocha, terreno ou textura feita por código sai diferente a cada render | `mathutils.noise.noise_vector` e as funções aleatórias dele sorteiam de novo a cada abertura do Blender | `begin(...)` já fixa as duas sementes. Fora dele: `noise.seed_set(4)` e `random.seed(4)` antes de criar as formas |
| pontos ou cópias somem no meio do script | o resultado calculado (`evaluated_geometry()`) não ficou guardado numa variável | guardar enquanto usar |
| vidro preto | nada claro atrás dele | `backdrop(...)` atrás do objeto |
| conteúdo opaco do pote (vela, creme) preto | o Eevee trata o pote como maciço, e o vidro faz sombra no que está dentro | `jar(...)`; em outra forma, `glass(..., wall=.03)` e `objeto.visible_shadow = False` no vidro |
| buraco ou triângulo preto dentro do vidro | refração forte demais, procura fora da tela | baixar o `ior` de `glass()` para 1,2 a 1,3 |
| texto gravado aparece duas vezes | o vidro refrata o texto da frente | `out_of_trace(material_do_texto)` |
| manchas em volta de gotas ou enfeites na frente do vidro | mesma causa | tirar da frente do vidro, ou `out_of_trace` |
| tampa transparente mostra imagem deformada | refração em peça longe do fundo | `clear_cover()`: transparente com brilho, sem refratar |
| metal chapado, sem vida | face reta, ou nenhuma caixa de luz naquela direção | `rounded_box`; mais uma caixa em `studio_world` |
| metal preto numa vista e bom na outra | liso demais, reflete um ponto escuro | rugosidade 0,3 a 0,35, ou luz de área fraca daquele lado |
| logotipo ou texto de metal quase preto | é plano e de frente: reflete só o que está atrás da câmera | material sem metal (`metal=0`), ou uma caixa de luz na direção da câmera em `studio_world` |
| nome some quando o material muda | nome claro sobre material claro | animar a cor do nome na mesma hora da troca (ver `product_studio.py`) |
| ouro parece marrom, em lugar real | provável: a face da frente reflete a parte escura do lugar | (sem teste) experimentar um painel claro (`area`) do lado da câmera ou girar o lugar (`turn`), e conferir na prancha o quadro em que o ouro está inteiro |
| metal estourado, branco | luz de área forte ou perto demais | cortar a energia por três |
| borda do disco de fundo aparece | o degradê ainda tem luz na borda | `backdrop(..., fade=.6)` com cor de fora preta |
| rótulo some do reflexo no chão | efeito de `out_of_trace` | usar só no texto que está sobre vidro transparente |
| painel de luz aparece refletido no chão | caixa de `studio_world` no ângulo da câmera | girar a direção dessa caixa para o lado |
| chão cinza na vista de cima | o chão reflete a luz do teto | animar `Specular IOR Level` do chão para 0 nesse trecho |
| reflexo no chão sumiu | sonda plana (light probe) na cena | remover a sonda |
| uma peça atravessa outra quando tudo se fecha | alturas não somadas | o topo de cada peça fica abaixo da base da próxima |
| peça dentro de outra atravessa a parede ao fechar (garrafa, caneta, lente) | raio de fora maior que o vão, ou ordem de volta errada | raio externo de cada peça menor que o interno da seguinte; a de dentro volta primeiro |
| objeto cortado no quadro | câmera perto demais, ou recua depois que a peça já saiu | `fit_distance(altura aberta)` e câmera recuada antes de `t_open + 0,3 s` |
| pontos de luz viram bolas brancas | partícula clara perto da câmera, fora de foco | só atrás do objeto, menor e mais fraca |
| texto ou logotipo sai da zona segura no meio da cena | a câmera se aproxima ou contorna, e a largura muda | provar sempre o primeiro e o último quadro em que o texto aparece, **antes** do render final; reduzir o grupo de letras |
| letras em 3D encostadas | o contorno engrossou | aumentar `data.space_character` |
| fonte variável sai fina | o Blender abre só o peso padrão | `text(..., weight=.018)` |
| cor da marca lavada | brilho próprio alto demais | baixar `Emission Strength` do material |
| motion: olhos ou desenho descolam do corpo quando ele gira | peça plana na frente de corpo curvo | dar à peça a curva do corpo (ver `disc` em `motion_mascot.py`) |
| motion: manchas escuras no rosto do mascote | a sombra das peças do rosto cai no corpo | `peca.visible_shadow = False` |
| borrão em fatias num giro rápido (ponteiro, hélice) | poucos passos dentro do quadro | `--set steps=16` no `ready`, no `estimate` e no `final` |
| motion: letra encostada na vizinha ou em outra peça | contorno ou peça que ocupa mais que a letra | `letters(..., air=.10)`, ou diminuir a peça |
| motion: confete ou faísca vira uma bolinha antes de estourar | todas as peças nascem no mesmo ponto, já no tamanho inteiro | começar em escala 0 e crescer em 0,25 s, enquanto se espalham |
| motion: número nasce dentro da barra | ele e a barra têm tempos diferentes | mover os dois com a mesma mola e o mesmo começo |
| motion: contorno não aparece em letra ou tubo | `outline` pede malha | `outline(to_mesh(peca))` |
| motion: linha de horizonte cortando o fundo | chão e parede separados | `sweep(material)` |
| motion: primeiro quadro vazio | as peças ainda não entraram | começar a cena mais tarde: `--range 0.3s-3.4s`, ou `first` no `filme.json` |
| motion: texto encosta na borda do cartão por um instante | cada um tem a sua mola | `texto.parent = cartao`: balançam juntos |
| motion: a cor da marca sai lavada ou mais escura | curva de cinema ligada | `flat(S, cor)` no começo da cena |
| o vídeo com a peça por cima tem fundo preto ou cinza | foi usado o `preview.mp4` ou um `.mp4` | usar o `final.mov` |

As linhas que mandam mexer em `studio_world` valem para cena de estúdio. Em cena com `place(...)`, use `area(...)`.

## Pegadinhas do Blender 5

- Curvas de animação não estão em `action.fcurves`; use `curves(objeto)` da biblioteca.
- Troca de material com uma frente subindo: já está pronta em `swap(...)`.
- Onda na água não precisa de simulação: relevo no material, com um nó Value animado como relógio.
- Objeto inclinado que gira no próprio eixo: `rotation_mode = 'ZYX'`, ou um vazio (empty) para inclinar e outro para girar.
- Emendar duas cenas: termine a primeira e comece a segunda com a mesma forma, no mesmo tamanho e no mesmo lugar do quadro (tampa redonda → mostrador).
- `--python-exit-code 1` já está no comando: sem ele, script com erro termina como se tivesse dado certo.
- Placa de vídeo que trava: em algumas placas AMD integradas o motor padrão trava e o `opengl` funciona. O `check` guarda o primeiro que passar no teste. Se ele passar e a cena travar mesmo assim, force o outro: `blend.py check --backend opengl` (ou `default`).

## Tempo

Varia muito com a placa. Num notebook de placa integrada, vertical 1080 x 1920, conte de 6 a 15 s por quadro no final: dez segundos de vídeo (240 quadros) levam de 25 minutos a uma hora. Use sempre `estimate` no computador da pessoa.

Cycles no mesmo notebook, sábado 26/12/2027, num doce no pote girando (a cena de que o `food_jar.py` nasceu; 1080 x 1920, com borrão de movimento, média de 3 quadros). A comparação a olho foi feita na massa, no creme e no granulado, em tamanho real:

| Amostras e tamanho | Segundos por quadro | 5 s de vídeo | Diferença a olho |
|---|---|---|---|
| 48, tamanho cheio | 63 | 2 h 05 | referência |
| 24, tamanho cheio | 32 | 1 h 05 | não vi |
| 24, 75 % | 18 | 36 min | não vi |
| **16, 75 % (o padrão do `final`)** | **13 a 16** | **26 a 33 min** | não vi |
| 16, 67 % | 11 a 13 | 21 a 27 min | não vi nesses pontos |

Os dois motores, pelo `estimate`, com os padrões do `final`: `food_jar.py` 10 s por quadro no Eevee e 14 s no Cycles; `real_place.py`, 7 s e 10 s. Letra miúda é a primeira a sofrer com o tamanho menor: com texto pequeno em cena, `--set pct=100`.

---
*v0.2 · quarta 23/12/2027.*
*v0.3 · quarta 23/12/2027 · realismo, tecido, imagem em sequência, canto fixo.*
*v0.4 · quarta 23/12/2027 · janela estourada, mesa listrada, câmera que engasga no corte.*
*v0.5 · quarta 23/12/2027 · tela com letras em dobro (testado), ouro que parece marrom (sugestão, ainda sem teste).*
*v0.6 · sábado 26/12/2027 · comida, pote, disco de sombra, objeto que flutua, e os tempos medidos do Cycles.*
*v0.7 · sábado 26/12/2027 · motion.*
*v0.8 · sábado 26/12/2027 · texto preso no cartão, achado numa conversa como aluno.*
*v0.9 · domingo 27/12/2027 · borrão em fatias, letra encostada, confete e número do gráfico, vistos no teste no Mac; `mb` e `steps` também no `ready` (revisão independente).*
