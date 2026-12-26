---
tipo: playbook
area: video
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Playbook · edição de vídeo

> O padrão de edição do cofre. A skill de edição (`estudio-video`) lê isto antes de editar qualquer vídeo. As regras abaixo não têm marca: as cores, fontes e logo vêm do `CLAUDE.md` do projeto. Para ver as regras aplicadas numa marca real, abra [[Exemplos/Talk-Unleashed]] (é só um exemplo, não é o padrão).

## Como pedir uma edição

1. Grave e jogue o vídeo original na `00-Entrada` da pasta de mídia (a pasta ao lado do cofre; o agente arruma na pasta da peça, em `bruto/`), um vídeo por arquivo, com nome que diga o que é (ex.: `anuncio-objecao-preco.mp4`). Se for de um projeto, diga qual.
2. Peça com suas palavras: *"edita esse vídeo no padrão do Playbook, com música e efeitos"*. Se quiser música e efeitos, **diga com todas as letras**: "estilo dinâmico" sozinho não basta.
3. Se o vídeo mostra o seu produto, coloque os prints em `02-Projetos/<Negocio>/<projeto>/Materiais/` e diga em que fala cada um entra.
4. **Antes de renderizar, você aprova.** A edição mostra uma folha com os quadros principais e a tabela de cenas (em que segundo entra cada cena e o que aparece escrito) e só segue com o seu ok. Se não quiser essa parada, diga "pode fazer direto".
5. A edição confere o próprio trabalho (uma conferência medida no arquivo final) e só exporta se passar. O corte nunca pode engolir um "não", "nunca", "sem" ou "nem": tirar uma negação inverte o sentido da frase, e a conferência reprova. Se você fizer uma pausa de propósito antes de uma virada, diga onde: ela fica.
6. O vídeo final sai em `final/` da pasta da peça, na pasta de mídia, com o formato no nome (`<assunto>-9x16.mp4`). Assista antes de aprovar: a nota não mede gosto. Cada ajuste vira uma versão nova e a anterior fica guardada em `trabalho/`.

> A skill `estudio-video` (v1) faz os **dois formatos**: o Formato 1 (vídeo falado vertical) e o Formato 2 (100% animado, só a voz), este com o pipeline do Motion Studio. Ainda não faz vídeo deitado (16:9) nem várias câmeras.

## Formato 1 · vídeo falado (rosto na câmera)

Para anúncio, Reels e criativo gravado no celular.

| Elemento | Como fazer |
|---|---|
| **Corte** | Tirar pausas, respirações, erros e repetições. Nenhuma pausa de 0,25 s ou mais entre frases. |
| **Legenda** | Palavra por palavra, até 3 palavras e no máximo 12 caracteres por linha, abaixo do rosto (em 1080×1920, por volta de y 1400). |
| **Gancho (0 a 4 s)** | Um elemento visual que represente o assunto (ex.: bolha de áudio com ondinha, notificação, número) + a promessa em letra grande, com **uma palavra-chave na cor da marca** + aproximação de câmera. |
| **Enumerações** ("quem / o quê / onde") | O vídeo vira janela com fundo desfocado do próprio vídeo, e a lista entra item a item, presa à palavra falada. A lista repete as palavras ditas, porque a legenda some dentro da janela. |
| **Pergunta ou objeção** | Frase grande na tela, ou a objeção no topo **riscada** na virada ("é justamente o contrário"), com aproximação de câmera. |
| **Prova de produto** | Tela real do produto numa janela arredondada dentro da área segura, com toque animado e contornos seguindo a fala. Nunca tela cheia. |
| **Bastidor** ("testei", "simulei") | Cartões com ✓ aparecendo; um ✕ que vira ✓ na palavra certa. Sem números inventados. |
| **"Está no ar" / "funciona"** | Selo simples (ex.: ● NO AR), igual ao que aparece no produto. |
| **Passo a passo** | Trilha de 3 passos numerados que acendem conforme a fala. |
| **CTA** | Botão na cor da marca com a ação ("CLICA AQUI EMBAIXO") + seta quicando. A legenda dá lugar ao botão. |
| **Fechamento** | Logo animado cerca de 1,7 s depois da última palavra. |
| **Música** | Trilha de fonte livre (CC0 ou licença comercial), uns 20 dB abaixo da voz, com saída suave no logo. |
| **Efeitos sonoros** | Um som curto em **cada movimento**, no quadro exato em que ele acontece: *pop* em cada palavra de título e em cada item, *swish* nas trocas de tela, *success* no ✓, *click* no toque e no CTA, brilho nos destaques. Densidade do Motion Studio: **~2,5 sons por segundo**. |
| **Ritmo** | Algum motion ou movimento a cada 3 a 5 s. Nunca mais de ~10 s de tela sem o rosto. Tela cheia entra por íris (nunca crossfade), com um empurrão de câmera na entrada. |

## Formato 2 · 100% animado (só a voz)

Para conteúdo explicativo sem aparecer na câmera. A `estudio-video` faz este formato com o **pipeline do Motion Studio** (de Augusto Fonte, MIT), o mesmo processo do primeiro vídeo animado aprovado.

| Elemento | Como fazer |
|---|---|
| **Entrada** | Você grava **só o áudio** (m4a, mp3 ou wav) e entrega direto. Não precisa de vídeo de base. |
| **Corte** | A voz é apertada: pausa de 0,24 s ou mais vira 0,16 s. Os tempos de cada palavra são medidos na voz já apertada. |
| **Roteiro** | Um roteiro com tempo, fala, texto da tela e o que aparece. Cada frase vira uma tela. |
| **Legenda** | Desligada. O texto gigante de cada tela (1 a 3 palavras, palavra-chave em destaque) faz o papel de legenda. Cada palavra sobe no instante em que é dita. |
| **Ritmo** | Corte seco de tela a cada ~2 s e algo novo entrando a cada ~1 s (palavra, objeto, número, rótulo). **Nada fica parado**: cada tela tem um empurrão de câmera na entrada e uma aproximação lenta, os brilhos do fundo trocam de lugar a cada tela e há grão de filme leve. Nunca mais de 0,7 s sem movimento. |
| **Prova** | Print real (site, app, repositório) numa janela dentro da área segura, com um número subindo ou um contorno no ponto que importa. |
| **Ilustração** | Vetor chapado feito em código, grande e preenchido com a cor da marca (olho, cadeado, engrenagem, estrela, cartões, gráficos). Sem imagem gerada que gaste crédito sem ok. |
| **Som** | Trilha e efeitos sintetizados pelo Motion Studio: **um som em cada movimento** (*pop* nas palavras e itens, *whoosh* nas trocas, digitação no texto que aparece, impacto nas revelações), **~2,5 sons por segundo**, uns 13,6 dB abaixo da voz. Clima padrão "tech". |
| **Conferência** | Volume -14 LUFS, imagem e som do mesmo tamanho, nenhum quadro preto, densidade de som entre 2,0 e 3,2 por segundo e nenhum trecho parado acima de 0,7 s. |

## Identidade visual (preencha por projeto)

Vem do `CLAUDE.md` do projeto. Se faltar, pergunte antes de editar.

- **Cores:** a cor principal (ou o degradê) da marca vai nos destaques e no CTA. Em texto sobre fundo escuro, use só as cores claras e quentes (azul escuro some).
- **Fundo das telas:** escuro e quase preto, com um ou dois brilhos suaves da cor da marca nos cantos.
- **Fontes:** uma fonte bem grossa (peso 900) nos destaques e uma mono nos rótulos. Use só fontes que você tem o arquivo completo e licença para usar.
- **Logo:** versão vertical, em alta, com fundo transparente.

## Telas do produto

- Capture em alta (2× ou 3×). Tela pequena ampliada fica borrada.
- Recorte só o app: nada de barra do navegador, aviso ou dado pessoal de cliente (borre nomes e números).
- Ao gravar, diga o nome da tela ("o mapa", "o painel", "a caixa de entrada"): a edição prende a tela a essa palavra.

## Cenas prontas

Em [[Cenas/CLAUDE|Cenas/]] há dois conjuntos de cenas de motion para usar como **molde**: troque textos, cores, palavras-âncora e tempos. Os dois vêm com as cores e os textos do exemplo Talk Unleashed e precisam ser adaptados à sua marca.

## Regras técnicas (o checador reprova se ignorar)

- Texto sempre dentro da área segura (em 1080×1920: x 140 a 940, y 230 a 1530). Tela cheia de produto reprova: use janela.
- Grave em 1080×1920. Vídeo em 720×1280 deixa motions e telas menos nítidos.
- Nas cenas: nada de `querySelector` com template literal; monte o seletor com concatenação.
- Não animar `letterSpacing`, `left` ou `top`; use `x`, `y` e `scale`.
- Título que "entra grande" no máximo em `scale 1.2`, senão passa da área segura no primeiro quadro.
- A duração fecha em quadro inteiro sozinha; a conferência compara imagem e som pela contagem de quadros.

## Dicas de gravação

- Respire entre as frases: pausa curta vira corte limpo.
- Feche com um CTA falado claro ("clica aqui embaixo"): ele vira botão e seta.
- Um vídeo, uma ideia. Se quiser testar ganchos, grave vários começos para o mesmo meio.

## Evitar

- Contorno em degradê feito com `border` + `background` (sai como bloco cheio). Use máscara.
- Palavra em degradê com sombra de texto (o texto fica apagado). Tire a sombra só nesses trechos.
- Lista dentro de `display:flex` com trechos coloridos (quebra de linha errada). Envolva o texto num bloco.
- Emoji como ícone (renderiza mal). Use número ou forma desenhada.
- Música ou efeito de origem desconhecida.

## Regras validadas

> As regras que nascem dos seus resultados ficam no seu playbook: `03-Validados/Meu-Playbook-Video.md`. O `/guardar-resultado` cria esse arquivo na primeira linha e acrescenta as seguintes, sempre com o seu ok. Quem lê este playbook lê também o seu; onde os dois discordam, vale o seu. Este arquivo é do produto: uma atualização pode trocá-lo, o seu nunca. Formato da linha: `_Sistema/Modelos/Linha-Playbook.md`.

