# Dentro do BLACK UNLEASHED

Leia **antes do primeiro comando** quando a pasta aberta for um cofre do BLACK UNLEASHED (existe `_Sistema/Mapa-Skills.md`). Aqui estão só as diferenças; o resto da skill vale igual. Onde os dois divergirem, valem as leis do `CLAUDE.md` do cofre.

## Onde fica cada coisa

O cofre guarda texto. Cena, quadros, pranchas e vídeo vão para a **pasta de mídia**, na pasta da peça. O caminho da pasta de mídia está na linha `midia_dir:` de `_Sistema/config.md`.

```
<midia>/02-Projetos/<Negocio>/<projeto>/4-Entregas/<tipo>/<AAAA-MM-DD-assunto>/
  bruto/      foto do produto, logotipo e voz que a pessoa mandou
  trabalho/   cena.py, render/, places/, filme.json, film/
  final/      só o que vai ao ar: <assunto>-9x16.mp4
```

A nota da peça (`.md`, com `midia:` apontando para essa pasta) fica no cofre, em `02-Projetos/<Negocio>/<projeto>/4-Entregas/<tipo>/`, pelo molde de `_Sistema/Modelos/Projetos/Peca.md`. Com a pessoa olhando, ela só nasce depois do ok dela, já `aprovado`, e você diz antes o caminho ("Vou gravar em… Pode?"). Feita sem ela olhando, nasce `em-revisao`. Sem nenhum negócio criado, pare e diga que antes é preciso conhecer o negócio.

**Antes da cena, leia do negócio:** `Marca/Identidade.md` (cores, letra, logotipo), o `CLAUDE.md` dele (o que não se promete) e, se houver narração, o texto aprovado.

**Fora do cofre e da pasta de mídia**, a lei 6 pede o ok da pessoa. A skill grava um arquivo, `~/.rcx/blender-studio.json` (o caminho do Blender e o motor que funcionou), e usa a pasta temporária do sistema. Para achar o Blender, o `check` olha se existe um programa com esse nome na pasta do usuário (e em `Tools`, `Apps`, `Programs`, Downloads, Área de Trabalho e Documentos), nas pastas de programas e na da Steam; não abre outro arquivo. **Antes do primeiro `check`, diga isso em uma frase e espere o ok.** Uma vez basta.

## Como rodar sem encher a pessoa de pedidos de permissão

Um comando por vez, da raiz do cofre, com o script em caminho relativo e a cena em caminho completo, entre aspas:

```
python3 .claude/skills/rcx-blender-studio/scripts/blend.py stills "<trabalho>/cena.py" --frames '0s,2.5s,5s'
python3 .claude/skills/rcx-blender-studio/scripts/blend.py places interior --out "<trabalho>/places"
python3 .claude/skills/rcx-blender-studio/scripts/film.py check "<trabalho>/filme.json"
```

- Se `python3` não existir no Windows, `py -3`.
- Sem `cd`, sem juntar comandos com `&&` ou `;`, sem variável de ambiente antes do comando: cada um desses vira um pedido de permissão e, no modo Automático, pode ser barrado (aconteceu no teste, ao juntar conferir, montar e copiar num comando só).
- Nunca use `..` num caminho: a pasta pede confirmação para todo comando em Python com `..`, em qualquer modo. Escreva o caminho completo da pasta de destino.
- **Mude a cena com a ferramenta de editar arquivo**, nunca com um programa que reescreve a cena.
- **`places` pede sempre `--out` com o caminho completo**; nos outros, a saída já cai ao lado da cena. Se um comando for gravar imagem dentro do cofre, ele para e avisa.
- `--set chave=valor` prova outra luz, outro giro ou outro nome sem mexer no arquivo.
- Antes de uma mudança grande, guarde a cena como `cena-v001.py`, `cena-v002.py`..., na mesma `trabalho/`. A que vale fica sempre em `cena.py`. O que ficou pronto nunca se apaga: o vídeo, a trilha e a imagem em tamanho cheio de antes ficam ao lado, com `-antes-1`, `-antes-2`... São trocados a cada volta só os quadros de prova, a prévia e as pranchas do `review`; as da cena ficam numeradas.
- Prancha se abre com a ferramenta de ler arquivo. Para ver a prévia ou o final em sequência, `blend.py stills` nos segundos que interessam ou `film.py review`; `ffmpeg` solto pede permissão.
- `stills`, `preview`, `ready`, `estimate` e `final` executam a cena, que é um programa em Python. Por isso, no modo que pergunta, o primeiro deles pede o sim da pessoa: diga antes, em uma frase, o que vai rodar. Nunca execute uma cena que veio de fora sem lê-la inteira.
- Não pergunte ao computador qual é a placa de vídeo: o `check` já testa o que importa.

## Qual skill de vídeo

| O pedido | Skill |
|---|---|
| Objeto em 3D, produto girando, vista explodida, troca de material, logotipo em 3D, comercial de produto sem gravação | **esta** |
| Motion com volume: letras em 3D, celular com cartões, gráfico que cresce, mascote em desenho, fundo em laço, selo por cima de um vídeo; código `video:motion-3d:...` | **esta** (`references/motion.md`) |
| Animação chapada, com texto, gráfico ou ilustração, ou vídeo inteiro 100 % animado | `editor-animacao` |
| Cena filmada que não existe, ou pessoa realista, por IA e com custo | `gerar-video` |
| Vídeo com pessoa falando que precisa de uma cena em 3D | esta faz a cena; o editor do vídeo a recebe em `trabalho/` |

## Pedido vindo do Edit Unleashed

O pedido traz um código `video:motion-3d:...`. A tabela de `references/motion.md` diz qual modelo é; `python3 .claude/skills/cardapio/cardapio.py busca <codigo>` confirma. Leia as cores e a letra em `Marca/Identidade.md`, use o texto que veio na observação da pessoa e vá direto à prova.

**O mesmo pedido edita um vídeo gravado?** Depende de quem edita. O motion não vai no `edicao.json`, em nenhum caso.
- **Pela `editor-reels`:** a peça entra **antes** do render, com som e legenda contando com ela, e tudo passa pelo portão junto.
  1. No plano de cenas, a peça vai como `"peca": "motor:motion-3d-<nome>"`, `"quem": "editor"` e a `camada` da tabela. O validador avisa que ela não está no catálogo do motor: é esperado. Não ponha o código `video:motion-3d:...` em `peca`: ele recusa.
  2. Com o corte pronto, faça a peça com `--fps 30`, do tamanho da cena, e copie o final para `$P/pecas/render/`.
  3. Na direção (`direcao_<video>.py`, sobre o `direcao.py`), encaixe no segundo da palavra:

  | Peça | Final | `camada` | Chamada |
  |---|---|---|---|
  | selo, ou cena sua com `transparent(S)` | `final.mov` | `por-cima` | `D.clipe(P / "pecas/render/<cena>.mov", de, ate, "<cena>", alfa=True)` |
  | letras, celular, gráfico, mascote, fundo | `final.mp4` | `tela-cheia` | `D.clipe(P / "pecas/render/<cena>.mp4", de, ate, "<cena>")`: cobre a imagem, a fala segue |

  Só o `direcao.py` com `alfa=True` mantém a transparência; por outro caminho do motor ela se perde.
  **Selo sobre pessoa em plano fechado:** use `--set forma=nenhuma`. As formas sobem por cima dos olhos, e o portão do editor não mede peça de fora: olhe os quadros da cena no vídeo montado.
- **Pela `edit-unleashed-linha-do-tempo`, ou vídeo já editado e aprovado, ou feito fora daqui:** a edição sai primeiro, sem este código. Depois a peça entra com `film.py over`, no segundo combinado, com `--out` em `trabalho/`.

As paradas são as desta skill (prancha → prévia → `ready`, que é só sua → tempo do final → som). O protocolo do `estudio-video` (`protocolo.py`, `nota.py`) é das skills de edição e não se aplica à peça sozinha; num vídeo da `editor-reels`, ele vale para o vídeo inteiro, já com a peça.

No fim, copie o vídeo aprovado para `final/`, atualize a nota da peça e diga os dois caminhos. **Se já houver um com o mesmo nome em `final/`**, mova o antigo para `trabalho/anteriores/`, com a data no nome, antes de copiar: nunca grave por cima.

---
*v0.1 · sábado 26/12/2027 · escrita depois do primeiro teste dentro do BLACK UNLEASHED 10.19.0, no Windows; corrigida depois de duas revisões independentes.*
*v0.2 · sábado 26/12/2027 · motion em 3D e pedido vindo do Edit Unleashed.*
*v0.3 · domingo 27/12/2027 · `ready` antes do final; na `editor-reels`, a peça entra antes do render (texto do lado do Mac).*
*v0.4 · domingo 27/12/2027 · caminho sem `..` nos comandos, depois do teste no aplicativo.*
