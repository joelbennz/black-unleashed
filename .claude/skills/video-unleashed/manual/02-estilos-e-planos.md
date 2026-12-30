# Estilos (DNAs) e plano de direção

## A regra que resolve quase tudo

**A tela tem de dizer o que está a ser falado, na cor e na letra da marca.** Não é para "ficar bonito": é para quem vê sem som entender, e para quem vê com som receber a mesma mensagem duas vezes. O plano de direção existe para apanhar isto antes do render.

## Os estilos da suíte

| Estilo / DNA | Vive em | Sensação | Ritmo | Proibido |
|---|---|---|---|---|
| **Impacto** | `video-reels-unleashed` | Anúncio que para o dedo; texto grande e directo | Algo novo a cada 2–3 s (vão máximo 3,2 s) | Serifa, vídeo calmo, peça sem som |
| **Editorial** | `video-reels-unleashed` | Revista, calma, premium; uma ideia visual por vídeo | 1 efeito forte a cada 5–8 s | Grito atrás da pessoa, carimbo, glitch, P&B de choque, flare |
| **Cinema** | Editorial + `video-cena-unleashed` | Editorial com cenas que nunca foram gravadas nas frases fortes | Como Editorial, com cena de IA onde a frase pede | Cena em todas as frases; cena sem aprovação da foto |
| **Limpo** | `video-cortes-unleashed` | Aula, podcast, live, VSL | Peça nova a cada 4–6 s no máximo; poucas | Música e efeito sonoro sem pedido; texto atrás da pessoa |
| **Animado · Padrão** | `video-animacao-unleashed` | Tudo desenhado em código e preso à palavra dita | Uma tela por frase (1–2 palavras), fundo muda | Imagem da gravação; texto que ninguém disse |
| **Animado · Mascote** | `video-animacao-unleashed` | Boneco da marca a viver cada frase | Uma pose por frase; 3 palavras por tela no máximo | Boneco parado; pose que não combina; fundo sempre igual |

### Editorial vs Impacto lado a lado

| | **Editorial** | **Impacto** |
|---|---|---|
| Legenda | Serifada itálica, 2–4 palavras, caixa normal, fade suave | Impacto em maiúsculas, 1–2 palavras, palavra forte em magma, pop |
| Títulos | Serifa, uma linha, fio magma | Barra magma, letra preta, contagem de cena no canto |
| Cor | Fundo escuro + texto claro + magma com parcimónia | Fundo escuro + magma e amarelo em quase toda a peça |
| Peças | 2 a 4 no vídeo inteiro, calmas e fortes | Texto atrás, carimbo, barras, números, listas, punch-in |
| Som | Poucos, macios (máx. 3 "faísca") | 20 a 25 por criativo (1 por peça), impacto, whoosh, moeda, pulso |
| Quando | Marca premium, mentoria, ticket alto, autoridade calma | Tráfego frio, venda directa, oferta, dor e desejo |

**Trava anti-mistura:** escolhido o DNA, peça, som, fonte e transição só de dentro dele. Se o evento não está na lista do estilo, não entra nem "só uma vez".

## Amostra de 10 s (só quando o DNA não está definido)

Se o projecto ainda não tem DNA salvo e a pessoa não escolheu, faz o mesmo gancho nos dois estilos (10 s cada, lado a lado) e a pessoa escolhe vendo. Grava a escolha em `_Sistema/config.md` (`dna_reels: editorial | impacto`) e no projecto. Próximos vídeos já saem nesse DNA.

## Regra de gravação (vai no briefing, antes de gravar)

Tripé · plano médio (cintura para cima) · espaço livre em volta da cabeça e dos ombros · luz de frente e suave · fundo sem desordem · 1080p ou mais, vertical, 30 fps · som limpo (lapela ou perto da boca).

**Selfie fechada** (rosto a encher a tela, câmara na mão): avisar antes. As peças grandes não cabem; o vídeo sai com o que a câmara permite ou a pessoa regrava.

## Zona segura e rosto

- Vertical 1080×1920: zona segura **x 140–940, y 230–1530**.
- Nada sobre olhos e boca em vídeo de venda (nada que esconda o rosto mais de 0,4 s).
- Legenda em baixo, dentro da zona, nunca em cima do microfone.
- Uma ideia visual por vídeo. Se uma peça não cabe ao lado do rosto, encolhe ou sai; não se atropela.

## O plano de direção oficial

Ficheiro `trabalho/plano-de-direcao.md` (ou no chat, se a pessoa olhar em tempo real). Colunas:

`Tempo | Frase dita | Texto na tela | Peça (código) | Estilo | Som | Porquê`

Exemplo (Editorial + Cinema):

| Tempo | Frase dita | Texto na tela | Peça | Som | Porquê |
|---|---|---|---|---|---|
| 0,0–2,6 s | "Tudo isto foi feito com esta tecnologia." | TUDO FEITO COM ISTO | `bancada:legenda:revista` + manchete | faísca | Promessa a abrir |
| 2,7–5,2 s | "Uma agência inteira nasce no teu computador." | UMA AGÊNCIA NO TEU PC | cena de IA (clone na sala) | — | A frase pede mundo novo |
| 5,3–8,0 s | "O roteiro, a edição, os efeitos…" | ROTEIRO · EDIÇÃO · EFEITOS | `bancada:legenda:revista` | faísca leve | Enumeração dita |

### Cinco filtros antes de mandar o plano

1. **Diz o que é falado?** Se a coluna "frase dita" e "texto na tela" não se tocam, reescreve.
2. **O número é real?** Gráfico, barra ou número só entram quando a fala tem um número ou comparação medida. Número inventado leva `[INVENTADO]`.
3. **Cabe no rosto e na zona segura?** Título em cima, legenda em baixo, rosto livre.
4. **Marca?** Cor, letra e logo do projecto; sem marca, usa `marca.exemplo.json` e avisa.
5. **Cabe no bolso?** Se há cena paga, o teto está escrito e a foto vem antes do vídeo.

## Densidade certa por estilo

- **Impacto:** vão entre peças ≤ 3,2 s; 6 ou mais tipos de peça; som em cada peça; "texto atrás" apenas como peça do plano.
- **Editorial:** 1 a 4 peças fortes no total; uma legenda só; sons macios, 6 a 10 no máximo; nada de banco de transição.
- **Limpo:** limpo é limpo. Sem música nem efeito sonoro sem pedido; 2 a 3 letreiros por minuto; uma transição no vídeo todo.
- **Animado:** cada frase tem tela própria; nada de ecrã parado mais de 1 s; no Mascote, cada frase troca pose ou fundo.

## O que nunca se corta

Negação (`não`, `nunca`, `sem`, `nem`, `ninguém`, `nada`), ressalva e pausa dramática pedida. Se a fala é "não é caro", cortar o "não" vende o contrário. O portão `bv.py conferir` compara as negações antes e depois do corte.
