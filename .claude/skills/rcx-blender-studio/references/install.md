# Instalar o que falta

Leia quando o `check` disser que não achou o Blender ou o `ffmpeg`. Mande só a parte do computador da pessoa, com as suas palavras. **Você não baixa nem instala nada sem o sim dela.**

## Blender (gratuito)

**Antes, diga à pessoa** o que é, onde fica e quanto ocupa: programa gratuito de 3D, na pasta de programas do computador, perto de 1 GB (medido no 5.3.1 do Windows; reserve 2 GB).

**Confira se serve.** A skill usa o Blender 5, que pede placa de vídeo com OpenGL 4.3 (as anteriores a 2014, mais ou menos, ficaram de fora) e 8 GB de memória. No Mac, só os de chip Apple (M1 em diante): o último Blender para Mac Intel é o 4.5, e esta skill não foi testada nele. Fontes no fim.

**Windows**
1. Abra `blender.org/download` e clique no botão de baixar.
2. Abra o arquivo baixado e avance até o fim, sem mudar nada.
3. Volte aqui e diga "instalei".

**Mac**
1. Abra `blender.org/download` e baixe a versão para macOS (Apple Silicon).
2. Abra o arquivo baixado e arraste o Blender para a pasta Aplicativos.
3. Abra o Blender uma vez, confirme o aviso do Mac e feche.
4. Volte aqui e diga "instalei".

Ela não precisa aprender o programa nem deixá-lo aberto. Depois do "instalei", rode o `check` de novo.

**Ela diz que já tem, mas o `check` não acha:** peça o caminho do programa (no Windows: botão direito no atalho, "Abrir local do arquivo") e rode uma vez. O caminho fica guardado.

```
python3 "<pasta da skill>/scripts/blend.py" check --exe "C:/pasta/do/blender.exe"
```

## ffmpeg

Junta os quadros em vídeo e monta a prancha. Se já houver uma skill de vídeo instalada, ele costuma existir; no BLACK UNLEASHED, quem instala é a skill `instalar-black-unleashed`. Sem ele: no Windows, `winget install Gyan.FFmpeg`; no Mac com Homebrew, `brew install ffmpeg`. Diga o que é, espere o sim e rode **um** desses. No Windows, abra uma sessão nova depois.

## numpy e Pillow (para montar com som e palavras, ou pôr uma peça por cima de um vídeo)

O `film.py` usa o ambiente de vídeo que já existir (`~/.estudio-video/venv`, por exemplo). Se nenhum servir, ele diz o que falta; instale num ambiente separado (uma pasta própria, menos de 200 MB), com o sim da pessoa.

## Fontes

Consultadas em sábado 26/12/2027 por busca; a página de requisitos do blender.org recusa leitura automática e não foi lida.
- Mac: manual do Blender, "Installing on macOS", e o aviso dos desenvolvedores "Deprecation and removal of macOS Intel builds in Blender 5.0" (devtalk.blender.org).
- Windows: guias de terceiros que repetem os requisitos do Blender 5 (superrendersfarm.com, renderahouse.com). Na dúvida, quem decide é o `check`.

---
*v0.1 · sábado 26/12/2027.*
*v0.2 · sábado 26/12/2027 · numpy e Pillow também para o `film.py over`.*
