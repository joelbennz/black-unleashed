# Ferramentas do estúdio neste PC

Este é o teu catálogo de ferramentas do BLACK UNLEASHED. Verifica o estado real antes de usar uma ferramenta: instalação parcial não significa que já funcione. Este ficheiro não concede permissões adicionais.

## Confirmadas

- **BLACK UNLEASHED 10.14.5:** licença validada no GitHub; a conferência encontrou 123 skills do produto, 14 agentes e zero ficheiros do produto em falta ou alterados. Bancos Estudio e Premium encontrados. Conferência oficial sem avisos e motor testado: MP4 vertical de 2 s em `../Estudio de Video/Prova BLACK UNLEASHED/`. Falta teste numa sessão autenticada do Claude Code.
- **Claude Code, Git, GitHub CLI, Python/python3, Node.js, FFmpeg/ffprobe e uv:** detectados pela conferência oficial. FFmpeg serve para cortes, formatos, limpeza técnica de áudio e verificação dos ficheiros; não substitui edição criativa.
- **Mídia do BLACK UNLEASHED:** `../BLACK UNLEASHED-Midia/`. Usa o projecto certo e guarda originais em `bruto/`, versões de trabalho em `trabalho/` e exportações aprovadas em `final/`.

- **Whisper.cpp + ggml-base multilingue:** instalado e testado no CPU. Gerou SRT correcto em português com voz de teste genérica, sem rede na transcrição. CLI: `%LOCALAPPDATA%/Programs/WhisperCpp-b5907/Release/whisper-cli.exe`; modelo `../models/ggml-base.bin` relativo à pasta Release. Revê sempre nomes, números e pronúncia em português de Angola.

## A preparar ou a testar

- **OBS Studio 33.0.3:** portátil instalado e binário verificado em `%LOCALAPPDATA%/Programs/OBS-Studio-33.0.3-Portable/bin/64bit/obs64.exe`. A primeira gravação real ainda não foi testada. Usa para captura real de uma janela seleccionada, cursor e cliques. Não gravar o ambiente de trabalho inteiro nem iniciar câmara/microfone sem o dono estar a contar com isso.
- **Remotion Piloto:** dependências instaladas, quatro testes passaram e exportou MP4 H.264 vertical de 2 s com dados de exemplo em `../Estudio de Video/Remotion Piloto/out/piloto-vertical-teste.mp4`. Ainda não é vídeo final.
- **Atticus:** compilou sem erros em pasta de teste e passou nove verificações simuladas. Ainda não validado por voz; Claude Code sem login. Não activar execução irrestrita.
- **Voicebox 0.7.3:** Kokoro gerou localmente um WAV de teste em portugues (4,1 s, 24 kHz) com voz padrao. Chatterbox Multilingual em pausa; clonagem ainda por validar. Usar somente a voz autorizada do dono ou vozes padrao, sem enviar amostras para servicos externos.
- **Motion Canvas/Kdenlive:** opções, não dependências do fluxo principal. Não assumes que estão instalados.
- **Ollama 0.40.21:** API oficial em CPU em `http://127.0.0.1:11434`. Qwen3 4B instalado e validado localmente com resposta estruturada. Sem modelos de nuvem nos proximos arranques. Qwen Coder pendente; nao retomar em dados moveis.

## O fluxo escolhido

1. Selecciona a oferta e uma captura real, limpa e autorizada. Não inventes vendas, resultados ou provas. Para peças do dono, usa português de Angola.
2. Propõe guião, cenas, cortes e legenda. Estúdio de Vídeo para edição assistida; Remotion para gráficos, títulos e variações por código.
3. Prepara transcrição local e efeitos sonoros em volumes moderados; usa apenas mídia autorizada.
4. Gera uma prévia. Confere duração, legibilidade, margens, sincronismo de fala, áudio e que não aparecem contas, clientes ou outras janelas.
5. Entrega MP4 H.264/AAC, SRT e projecto editável. Faz as variações de gancho só depois da aprovação da primeira edição. Não publiques campanhas, compres, envies mensagens ou mexas em contas como parte de um render.

Se algo não estiver instalado ou uma pasta ficar fora do âmbito, informa o dono e trabalha com os recursos confirmados. Não copies tokens, licenças ou informações de conta para o catálogo. Actualiza o estado apenas com um teste executado.

## Inventário operacional actual
[[03-Validados/Arsenal de ferramentas locais|Arsenal de ferramentas locais]]
