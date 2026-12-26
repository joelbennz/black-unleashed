# Conectar as ferramentas (opcional, guiado pelo Arquiteto)

Use quando a pessoa disser "vamos conectar as ferramentas", "conectar agora", "liga a transcrição", "conecta o Meta" ou quando o `conferir` mostrar um aviso de conexão. Tudo aqui é opcional: o cofre, os 14 profissionais, as skills, o banco de mídia e o editor de vídeo já funcionam sem nenhuma conexão.

## Regras

- **Uma por vez, na ordem abaixo.** Para cada uma: diga em uma frase para que serve e quem usa, e pergunte "conecta agora ou pula?". "Pular" é sempre resposta válida: siga para a próxima sem insistir.
- **Chave nunca passa pelo chat.** Você mostra o comando; a pessoa cola numa **janela nova do Terminal** (no Windows, do PowerShell), não aqui. Se ela colar uma chave no chat, avise que a chave ficou exposta, peça para apagar essa chave no site e criar outra, e não use nem repita a chave.
- **Você não lê** `~/.zshrc`, variáveis de ambiente nem arquivo de chave. Quem confere é o `conferir`.
- Conta e cobrança são da pessoa. Não crie conta, não aceite termos e não ative cobrança por ela.

## As cinco conexões

### 1. Groq (transcrição da fala) · grátis, login com o Google

Usa: `video-to-text` e a legenda do editor de vídeo. Sem ela, a transcrição não roda.

1. Ela abre https://console.groq.com/keys, entra com o Google e cria uma chave (Create API Key). Copia a chave.
2. Ela cola numa janela nova do Terminal o comando do sistema dela, aperta Enter, cola a chave quando ele pedir e aperta Enter de novo (a chave não aparece na tela):
   - Mac: `read -rs "k?Cole a chave do Groq e aperte Enter: " && echo "export GROQ_API_KEY='$k'" >> ~/.zshrc && unset k && echo ok`
   - Windows: `[Environment]::SetEnvironmentVariable('GROQ_API_KEY', (Read-Host 'Cole a chave do Groq'), 'User')`

### 2. Gemini (leitura do que aparece na tela) · grátis, login com o Google

Usa: `video-to-text` (slides, textos e código na tela). Sem ela, a transcrição sai só com a fala.

1. Ela abre https://aistudio.google.com/apikey, entra com o Google e cria uma chave (Create API key). Copia a chave.
2. Mesmo jeito do Groq:
   - Mac: `read -rs "k?Cole a chave do Gemini e aperte Enter: " && echo "export GEMINI_API_KEY='$k'" >> ~/.zshrc && unset k && echo ok`
   - Windows: `[Environment]::SetEnvironmentVariable('GEMINI_API_KEY', (Read-Host 'Cole a chave do Gemini'), 'User')`

### 3. Meta (Biblioteca de Anúncios e Gestor de Tráfego) · com a conta do Facebook dela

Usa: o Espião (anúncios dos concorrentes) e o Gestor de Tráfego (campanhas). Sem ela, o Espião segue com Google Ads, Reddit e a busca na web.

1. É um **conector personalizado** (não aparece pronto na lista). Ela abre o app do Claude › Configurações › Conectores › **Adicionar conector personalizado**. Nome: **Meta Ads**. URL: **https://mcp.facebook.com/ads**. Depois clica em **Conectar** e entra com o Facebook que tem acesso às contas de anúncio dela.
2. Nenhuma chave aqui: o login fica na conta do Claude dela.

### 4. Apify (coletas grandes: Instagram, TikTok, Google Maps) · conta própria, cobra pelo uso

Usa: o Espião, só quando a coleta é grande. A Apify cobra pelo uso na conta dela: diga isso antes.

1. Ela cria a conta em https://apify.com.
2. Ela cola numa janela nova do Terminal (no Windows, do PowerShell): `claude mcp add --scope user --transport http apify https://mcp.apify.com`
3. Depois de reabrir o Claude, ela digita `/mcp`, escolhe **apify** e entra com a conta dela. Nenhum token fica em arquivo do cofre.

### 5. Pixabay ou Pexels (B-roll grátis de banco) · grátis, com a conta dela

Usa: a `gerar-video`, para buscar e baixar vídeo de apoio sem custo (`gerar-video/conectores/banco-gratis.md`). Basta um dos dois; com os dois, um cobre o outro quando um sai do ar.

1. Pixabay: ela cria a conta em https://pixabay.com, abre https://pixabay.com/api/docs/ com a conta aberta e copia a chave que aparece na própria página. Pexels: ela pede a chave em https://www.pexels.com/api/ com a conta dela.
2. Mesmo jeito do Groq, uma variável por banco:
   - Mac: `read -rs "k?Cole a chave do Pixabay e aperte Enter: " && echo "export PIXABAY_API_KEY='$k'" >> ~/.zshrc && unset k && echo ok` (para o Pexels, troque `Pixabay` por `Pexels` e `PIXABAY_API_KEY` por `PEXELS_API_KEY`)
   - Windows: `[Environment]::SetEnvironmentVariable('PIXABAY_API_KEY', (Read-Host 'Cole a chave do Pixabay'), 'User')` (para o Pexels, `PEXELS_API_KEY`)
3. Se nenhum dos dois liberar chave no dia, siga o caminho manual do `banco-gratis.md` (ela baixa o vídeo no site e você escreve o recibo).

## Fechamento

1. Peça para ela fechar este Claude e abrir de novo na pasta do cofre (só assim ele enxerga as chaves novas).
2. Rode a conferência: `python3 .claude/skills/instalar-black-unleashed/scripts/instalar.py conferir` (em instalação antiga, `bash instalador/conferir.sh` na pasta do instalador), ou só confirme que a skill que precisava da conexão funciona com um teste curto.
3. O que ficou pulado aparece no `conferir` como **aviso, nunca como erro**. Diga em uma linha o que ficou ligado, o que ficou para depois e que basta dizer "vamos conectar as ferramentas" quando quiser.
