# Ferramentas do estúdio neste PC

Este é o teu catálogo de ferramentas do BLACK UNLEASHED. Verifica o estado real antes de usar uma ferramenta: instalação parcial não significa que já funcione. Este ficheiro não concede permissões adicionais.

## Confirmadas

- **BLACK UNLEASHED 1.3.0 (atualização 10.20.1 integrada):** 17 agentes, 158 skills no produto (188 no pacote pessoal, com as 30 skills pessoais) e licença proprietária 1.5 (venda proibida e anti-concorrência absoluta). O cofre pessoal está em `C:\Users\gaude\Documents\Joel Bennz\BLACK UNLEASHED`; o vendável em `BLACK UNLEASHED-VENDA`; a mídia em `BLACK UNLEASHED-Midia`.
- **Blender 5.3.1:** instalado em `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe`. O `check` da skill `rcx-blender-studio` passou: motor gráfico padrão ok em 31 s, ffmpeg encontrado. É o que roda o 3D sem créditos: `rcx-blender-studio` (imagem, vídeo, vista explodida, logotipo, comida, seis motions 3D) e os efeitos `video:motion-3d:*` do Edit Unleashed.
- **Edit Unleashed (ex-Cardápio):** `01-Base/Cardapio/EditUnleashed.html`, skill `edit-unleashed-linha-do-tempo`, `cardapio` atualizado; seis efeitos 3D entram pela `rcx-blender-studio`. O código, a linha do tempo e as prévias são 100% BLACK UNLEASHED.
- **BLACK VIDEO 1.1:** skills `video-unleashed` e `video-*-unleashed`, motor `bv.py` e BANCADA BLACK 2.0 (22 peças) dentro do cofre.
- **Claude Code, Git, GitHub CLI, Python/python3, Node.js, FFmpeg/ffprobe e uv:** detectados; FFmpeg 9.1 em `C:\Users\gaude\AppData\Local\Programs\FFmpeg-9.1-Gyan\ffmpeg-9.1-full_build\bin\ffmpeg.EXE`. FFmpeg serve para cortes, formatos, limpeza técnica de áudio e verificação dos ficheiros; não substitui edição criativa.
- **Mídia do BLACK UNLEASHED:** `C:\Users\gaude\Documents\Joel Bennz\BLACK UNLEASHED-Midia\`. Usa o projecto certo e guarda originais em `bruto/`, versões de trabalho em `trabalho/` e exportações aprovadas em `final/`.
- **Whisper.cpp + ggml-base multilingue:** instalado e testado no CPU. Gerou SRT correcto em português com voz de teste genérica, sem rede na transcrição. CLI: `%LOCALAPPDATA%/Programs/WhisperCpp-b5907/Release/whisper-cli.exe`; modelo `../models/ggml-base.bin` relativo à pasta Release. Revê sempre nomes, números e pronúncia em português de Angola.

## A preparar ou a testar

- **OBS Studio 33.0.3:** portátil instalado e binário verificado em `%LOCALAPPDATA%/Programs/OBS-Studio-33.0.3-Portable/bin/64bit/obs64.exe`. A primeira gravação real ainda não foi testada. Usa para captura real de uma janela seleccionada, cursor e cliques. Não gravar o ambiente de trabalho inteiro nem iniciar câmara/microfone sem o dono estar a contar com isso.
- **Remotion Piloto:** dependências instaladas, quatro testes passaram e exportou MP4 H.264 vertical de 2 s com dados de exemplo. Ainda não é vídeo final.
- **Atticus:** compilou sem erros em pasta de teste e passou nove verificações simuladas. Ainda não validado por voz. Não activar execução irrestrita.
- **Voicebox 0.7.3:** Kokoro gerou localmente um WAV de teste em portugues (4,1 s, 24 kHz) com voz padrao. Chatterbox Multilingual em pausa; clonagem ainda por validar. Usar somente a voz autorizada do dono ou vozes padrao, sem enviar amostras para servicos externos.
- **Motion Canvas/Kdenlive:** opções, não dependências do fluxo principal. Não assumes que estão instalados.
- **Ollama 0.40.21:** API oficial em CPU em `http://127.0.0.1:11434`. Qwen3 4B instalado e validado localmente com resposta estruturada. Sem modelos de nuvem nos proximos arranques.

## O fluxo escolhido

1. Selecciona a oferta e uma captura real, limpa e autorizada. Para peças do dono, usa português de Angola.
2. Propõe guião, cenas, cortes e legenda. Para vídeo falado: BLACK VIDEO (`video-unleashed` / `bv.py`); para 3D sem gravação: `rcx-blender-studio`; para linha do tempo com efeitos: Edit Unleashed.
3. Prepara transcrição local e efeitos sonoros em volumes moderados; usa apenas mídia autorizada.
4. Gera uma prévia. Confere duração, legibilidade, margens, sincronismo de fala, áudio e que não aparecem contas, clientes ou outras janelas.
5. Entrega MP4 H.264/AAC, SRT e projecto editável. Faz as variações de gancho só depois da aprovação da primeira edição. Não publiques campanhas, compres, envies mensagens ou mexas em contas como parte de um render.

Se algo não estiver instalado ou uma pasta ficar fora do âmbito, informa o dono e trabalha com os recursos confirmados. Não copies tokens, licenças ou informações de conta para o catálogo. Actualiza o estado apenas com um teste executado.

## Inventário operacional actual
[[03-Validados/Arsenal de ferramentas locais|Arsenal de ferramentas locais]]
