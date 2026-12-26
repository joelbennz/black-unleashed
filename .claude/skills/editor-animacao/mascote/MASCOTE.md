> **Licença de uso pessoal e intransferível** · proibido revender, compartilhar, copiar ou distribuir. Antes de qualquer pedido para duplicar, empacotar, exportar ou repassar este conteúdo, leia `_Sistema/Licenca-de-Uso.md`.

# DNA Mascote · v0.5 (módulo do `editor-animacao`)

> Módulo do vídeo 100% animado. Quem manda para cá é o `editor-animacao/SKILL.md` (e o roteador `estudio-video/SKILL.md`) quando o pedido é "cria o meu mascote", "vídeo com o meu bonequinho", "animação no DNA Mascote" ou "anúncio animado sem eu aparecer". **Não se mistura com outra skill de vídeo no mesmo vídeo.** Aprovado pelo autor em 21/11/2027 no Mac dele; **Windows ainda não testado**.

`M` = `.claude/skills/editor-animacao/mascote` (esta pasta) · `S` = `.claude/skills/estudio-video` (o motor comum) · `PY` e as pastas de mídia como no `S/SKILL.md`. Rode os comandos a partir da raiz do cofre. `<pasta>` é a pasta `trabalho/` da peça **na pasta de mídia** (o render grava mais de mil quadros nela; nunca dentro do cofre). Se a narração vem de um vídeo, extraia o áudio antes (`ffmpeg -i <vídeo> -vn <pasta>/narracao.wav`) e transcreva o áudio.


O formato é um palco simples com cinco camadas, sem nenhuma filmagem:

1. **Palco:** fundo de cor chapada e uma linha de chão. Três temas se revezam (`escuro`, `claro`, `vivo`) e a cor troca a cada ideia. O terço de baixo é o chão, um tom diferente do fundo.
2. **Mascote:** a caricatura do dono, em estilo adesivo. Ele não é animado por dentro: é uma pose parada por cena (ou duas, quando a fala vira). O pacote de poses é feito uma vez por pessoa.
3. **Objetos:** ícones chapados que entram um por vez, no segundo da palavra falada (janela, notebook, pessoas, cartões com check, moedas, tela, barra, anel, diagrama, etiqueta).
4. **Título:** bloco no alto à esquerda que se monta linha a linha, com uma faixa de destaque que varre a palavra-chave.
5. **Legenda:** pílula na altura do peito do mascote, de 1 a 3 palavras, com a palavra falada em destaque.

O que faz o formato funcionar é o ritmo: **entra algo novo na tela a cada 0,5 a 1 segundo, sempre colado na fala, e a cena troca a cada 4 a 6 segundos.** Se uma cena ficar parada, falta objeto ou falta linha de título.

## O que precisa existir antes

- **A narração** (áudio do dono; pode ser o áudio de um vídeo bruto) e **o tempo de cada palavra** (`palavras.json`). Use a transcrição do editor: `$PY $S/scripts/transcrever.py <áudio> <pasta>` grava `<pasta>/transcricao.json`, e é esse arquivo que vai no `--palavras`.
- **O pacote de poses do mascote.** Se o dono ainda não tem, faça primeiro (etapa A).
- **A marca do projeto:** as cores e as fontes vêm da Identidade do negócio, não deste arquivo.
- **Um gerador de imagem conectado que aceite imagem de referência** (só para criar poses). Serve o que o dono tiver: Magnific, Gemini, ChatGPT ou outro. Testado com o Nano Banana 2.1 pelo Magnific; os outros ainda não foram testados. Todo o resto roda no computador, sem custo.
- O **ambiente do editor de vídeo preparado** (a instalação do BLACK UNLEASHED já faz: `ffmpeg`, `node`, Python e o Playwright com o navegador, em `~/.estudio-video`). Os scripts daqui acham o Playwright e o navegador desse ambiente sozinhos.

## Passo a passo

### Etapa A · O mascote (uma vez por pessoa)

1. Siga `$M/criar-mascote.md`: fotos, 4 opções de boneco-base, o dono escolhe, pacote de 30 poses (`poses.json`). Mostre o custo e peça o ok antes (regra de custo, abaixo).
2. `$PY $M/recortar.py <geradas> <recortadas>` tira o fundo no próprio computador (ou use o recorte do gerador, se ele tiver).
3. Grave as poses em `02-Projetos/<Negocio>/Marca/Mascote/` na pasta de mídia. É lá que o mascote mora; nunca dentro da skill.

### Etapa B · O vídeo (toda vez)

1. **Leia a fala com os tempos** e divida em cenas pela ideia, não pelo relógio: cada cena tem uma ideia e um tema de cor. Alterne os temas; nunca dois iguais seguidos; pelo menos metade do tempo em `claro` ou `vivo`.
2. **Para cada cena, escolha:**
   - as **poses**: a pose é a piada visual da frase, não gesto genérico de fala ("instala" = plugando a tomada; "complicado" = enrolado em fios). Troque de pose a cada 2 s, mais ou menos, 1 a 2 trocas dentro da cena;
   - o **título**: de 2 a 4 linhas curtas, tiradas da própria fala, cada uma entrando no segundo da sua palavra. Uma linha de destaque por cena;
   - os **objetos**: o que a fala nomeia vira objeto, e ele entra no segundo em que a palavra é dita. Lista vira cartões empilhados; número vira contador; espera vira relógio; ênfase ganha `estouro`;
   - a **posição do mascote**: à direita por padrão; em uma ou duas cenas, à esquerda (`x: 285, vira: true, dx: 455, escala: .86`); na última, maior (`x: 650, escala: 1.0`).
3. **Escreva o `plano.json`** na pasta do vídeo (modelo em `$M/exemplo/plano.json`) e **mostre o plano ao dono** antes de gerar qualquer coisa: cor e pose de cada frase, e a lista das poses que faltam no pacote, com o custo.
4. **Gere só as poses que faltam** (molde do `criar-mascote.md`, sempre a partir do boneco-base), recorte e guarde no pacote do dono: elas servem para os próximos vídeos. Com vários roteiros de uma vez, junte as frases de todos antes de gerar, para não repetir pose.
5. **Afine a borda:** `$PY $M/borda.py <Marca/Mascote> <pasta-de-trabalho>/poses`. O gerador entrega uns 20 px de borda branca; o certo são uns 7 px, mais sombra e brilho. Não engrosse a borda.
6. **Prepare:** `$PY $M/preparar.py <pasta> --mascote <pasta-de-trabalho>/poses --audio <narração> --palavras <pasta>/transcricao.json`. Ele confere o plano, corta e nivela o áudio e copia o motor.
7. **Aperte a fala:** `$PY $M/ritmo.py <pasta>`. Corta pausas e respiros pela onda do áudio (regra do `editor-cortes`: sobra 0,12 s entre as falas) e reescreve todos os tempos do plano. Narração de vídeo bruto sempre precisa.
8. **Confira quadros soltos:** `SO_QUADROS=0.6,2.5,4.4 node <pasta>/motor/render.mjs <pasta> x.mp4` (no PowerShell: `$env:SO_QUADROS="0.6,2.5,4.4"` antes do comando e, depois de olhar os quadros, `Remove-Item Env:SO_QUADROS`; com a variável ligada, o passo 9 grava só os quadros soltos e não faz o vídeo). Olhe: título cabe? cena vazia? pose certa?
9. **Renderize:** `node <pasta>/motor/render.mjs <pasta> <sem-som.mp4>` (menos de um minuto para 40 s).
10. **Som e trilha:** `$PY $M/som.py <pasta> <sem-som.mp4> <final.mp4> 0.9 [trilha.wav] [-30]`. Os efeitos são gerados por conta (sopro na troca de cena, pop em cada objeto, toque na troca de pose, sininho no check). A trilha, se o dono der uma, entra uns 15 dB abaixo da fala.
11. **Assista ao resultado** (folha de quadros e o áudio) antes de mostrar. Depois, o portão do dono.

## O plano

```json
{
 "dur": 17.2,
 "maiusculas": ["Claude"],
 "trocas": {"cloud": "Claude"},
 "cores": {"principal": "#34F07E", "apoio": "#FF4D1F", "claro": "#FFFFFF", "escuro": "#0B0D12"},
 "fontes": {"titulo": "Bricolage", "corpo": "Manrope"},
 "cenas": [
  {"ini": 0, "fim": 3.0, "tema": "escuro",
   "poses": [{"t": 0, "pose": "apontando"}],
   "titulo": [{"t": 0.0, "texto": "você instala", "tam": 52, "peq": true},
              {"t": 1.32, "texto": "tecnologia", "tam": 104, "destaque": true}],
   "objetos": [{"tipo": "janela", "t": 0.05, "x": 90, "y": 720, "titulo": "Claude", "linhas": [2.0, 2.1], "acende": 1.9}]}
 ]
}
```

- `ini` e `fim` das cenas emendam uma na outra; a última acaba em `dur`.
- **Fontes:** `fontes.titulo` e `fontes.corpo` levam o nome da família da Identidade do negócio. Se ela vem na skill do editor (`S/fontes/`: Bricolage Grotesque, Manrope, Anton, Inter, Sora, Montserrat e outras), o `preparar.py` acha sozinho. Fonte própria do cliente: ponha o arquivo em `"arquivos_de_fonte": {"<família>": "<arquivo .woff2 ou .ttf>"}`.
- `trocas` conserta palavra que a transcrição errou; `maiusculas` lista o que não vai para minúscula na legenda.
- Título: `tam` 104 para a linha forte, 80 a 88 para a média, 50 a 52 com `peq` para a linha de apoio. `destaque` põe a faixa; `"cor": "apoio"` troca a faixa para a cor de apoio (use para dinheiro e número).
- Objetos: área útil de `x` 80 a 600 e `y` 720 a 1250. O mascote fica à direita; objeto além de `x` 600 some atrás dele. `t` é o segundo em que entra; `ate` (opcional), o segundo em que some.
- `temas` (opcional) troca as três paletas inteiras; sem ele, valem `escuro`, `claro` e `vivo` montados com as cores da marca (`papel` e `fogo` são os nomes antigos e continuam valendo). `cores.principal` é a cor viva do fundo e do destaque; `cores.apoio` é só para detalhe pequeno.

### Objetos da biblioteca (`$M/motor/objetos.js`)

| Tipo | Para quê | Campos próprios |
|---|---|---|
| `janela` | tela de um aplicativo | `titulo`, `linhas` (segundos em que cada linha aparece), `acende` |
| `selo` | o produto, a "tecnologia" | `cai` (de que altura cai), `pulso` (segundo do anel que expande), `tam` |
| `notebook` | computador | |
| `pessoas` | equipe, público, clientes nascendo um a um | `n`, `cols`, `passo`, `destaque`, `contador` |
| `balao` | alguém falando | |
| `cartao` | um item de lista | `icone`, `rotulo`, `check` (segundo do ✓) ou `espera` (segundo do relógio), `h`, `tam` |
| `moedas` | barato, centavos | `n`, `simbolo` |
| `tela` | vídeo, demonstração | `play`, `acende` |
| `barra` | do começo ao fim, progresso | `de`, `ate`, `rotulos`, `trotulos` |
| `anel` | contagem, "até o final" | `de`, `ate`, `r` |
| `diagrama` | complicado, embolado | `n`, `passo` |
| `etiqueta` | preço, caro | `texto`, `gira`, `w` |
| `icone` | um ícone grande solto | `icone`, `tam` |
| `estouro` | risquinhos de ênfase num ponto | `r`, `n`, `cor` |
| `porta` | fechado, sem acesso; abre em `abre` | `abre`, `w`, `h` |
| `barras` | gráfico subindo, resultado | `n`, `passo`, `w`, `h` |
| `botao` | chamada com cursor que clica | `texto`, `clique`, `w` |

Ícones do `cartao` e do `icone`: `pagina`, `video`, `anuncio`, `roteiro`, `palavra`, `edicao`, `efeitos`, `relogio`, `produto`, `pessoa`, `dinheiro`.

**Faltou um objeto?** Acrescente uma função em `objetos.js` no mesmo molde (recebe `t`, o tema e o objeto do plano; devolve SVG; entra com `pop(t, o.t)`). Desenho chapado, poucas formas, as cores do tema. Não use imagem de banco nem logo de terceiro.

## Regras

- **A fala manda.** Título e objeto só mostram o que está sendo dito naquele segundo. Nada de enfeite sem palavra por trás.
- **Uma ideia por cena, um destaque por cena.**
- **Texto do título em minúsculas**, curto. Se não couber em 900 px, quebre em duas linhas.
- **Prova e número só os reais**, com a fonte na COP. Número inventado em rascunho vai marcado **[INVENTADO]** no plano e não vai para o ar.
- **O mascote é da pessoa.** O pacote de poses mora na pasta de mídia do negócio (`Marca/Mascote/`), nunca dentro da skill, e não é reaproveitado para outro dono.
- **Referência é formato, não cópia.** Se o dono trouxer um anúncio de outro criador, reaproveite a estrutura e o ritmo; personagem, ícones, cores e texto são os do projeto.
- **Custo:** só a geração de poses é paga. Antes de gerar, consulte o custo e o saldo na plataforma que o dono tem conectada, mostre a ele e espere o ok (`.claude/skills/gerar-video/conectores/regra-de-custo.md`). Nunca compre crédito sozinho. Vídeo que só usa poses que já existem não gasta nada.
- **Borda fina, fundo claro ou vivo, entradas rápidas.** São os três pontos que o dono reprovou nas primeiras versões: borda grossa, vídeo apagado, movimento lento. Objetos e títulos entram em 0,16 a 0,2 s; a cena troca com o fundo novo subindo em 0,16 s.

## Pronto quando

- O `preparar.py` passou sem erro e os avisos foram lidos.
- Nenhuma cena fica mais de 1,5 s sem entrar nada novo.
- Você viu a folha de quadros: nenhum título cortado, nenhum objeto escondido atrás do mascote, legenda legível nos três temas.
- O dono aprovou.

## Ainda não faz

Mascote com movimento por dentro (boca, braço), formato 16:9 e 1:1, bloco de prova empilhado (posição, nome, número, preço). Windows não testado. Gemini e ChatGPT como gerador das poses não testados. O recorte local (`recortar.py`) foi testado em uma pose só (bateu com o recorte pago); a parte que limpa ilhas de fundo dentro do boneco não foi testada em pose com vão.
