# CHAVES.md · como criar as chaves da video-to-text (para iniciantes)

A skill precisa de pelo menos **uma chave de áudio** para funcionar. Aqui estão as duas que recomendamos:

| Chave | Para que serve | Custo |
|---|---|---|
| **Groq** (`GROQ_API_KEY`) | Transcreve o que é falado no vídeo. É a primeira opção da skill. | Grátis, com limite diário generoso |
| **OpenAI** (`OPENAI_API_KEY`) | Assume a transcrição quando o limite grátis do Groq acaba. | Paga por uso: cerca de US$ 0,36 por hora de vídeo |

Comece pelo Groq. A OpenAI só vale a pena se você for transcrever muitos vídeos por dia.

> **Segurança, leia antes:** uma chave de API é como uma senha. Nunca cole a chave no chat com o Claude, em grupo de WhatsApp ou em print. Se ela vazar, apague a chave no site e crie outra.

---

## 1. Chave grátis do Groq (uns 3 minutos)

1. Abra **https://console.groq.com** no navegador.
2. Clique em **Sign in** (ou **Log in**) e entre com a sua conta do Google. Não precisa de cartão.
3. No menu da esquerda, clique em **API Keys**. (Ou abra direto: https://console.groq.com/keys)
4. Clique no botão **Create API Key**.
5. Dê um nome qualquer, por exemplo `video-to-text`, e confirme.
6. Vai aparecer uma chave que começa com **`gsk_`**. Clique em **Copy**.
   - ⚠️ Ela só aparece **uma vez**. Se fechar a janela sem copiar, é só apagar e criar outra.
7. Guarde a chave no lugar certo seguindo a parte 3 abaixo.

## 2. Chave da OpenAI (paga, uns 5 minutos)

1. Abra **https://platform.openai.com** no navegador.
2. Clique em **Sign up** (criar conta) ou **Log in**. Pode entrar com o Google.
3. **Coloque crédito:** clique na engrenagem (**Settings**) no canto de cima, depois em **Billing**, e em **Add payment details** (ou **Add to credit balance**). Cadastre o cartão e coloque o valor mínimo (US$ 5 costumam durar muito para transcrição).
   - Sem crédito a chave existe, mas a OpenAI recusa o uso.
   - Dica: em **Billing › Usage limits** dá para pôr um teto de gasto por mês.
4. Vá em **API keys** no menu da esquerda. (Ou abra direto: https://platform.openai.com/api-keys)
5. Clique em **Create new secret key**, dê um nome (`video-to-text`) e clique em **Create secret key**.
6. Vai aparecer uma chave que começa com **`sk-proj-`**. Clique em **Copy**.
   - ⚠️ Também só aparece **uma vez**.
7. Guarde a chave seguindo a parte 3.

## 3. Onde colar cada chave

As chaves ficam guardadas no seu computador, num arquivo de configuração do Terminal. A skill lê de lá sozinha.

### No Mac

1. Abra o app **Terminal** (aperte `Cmd + Espaço`, digite `Terminal` e dê Enter).
2. Cole este comando e aperte Enter. Ele cria o arquivo (se ainda não existir) e abre no Editor de Texto:
   ```bash
   touch ~/.zshrc && open -e ~/.zshrc
   ```
3. Vá até o **final do arquivo** e cole estas linhas, trocando o texto entre aspas pela sua chave:
   ```bash
   export GROQ_API_KEY='cole-aqui-a-chave-gsk_'
   export OPENAI_API_KEY='cole-aqui-a-chave-sk-proj-'
   ```
   - Mantenha as **aspas simples** em volta da chave.
   - Se ainda não criou a da OpenAI, deixe só a linha do Groq.
   - Sem espaço antes ou depois do `=`.
4. Salve (`Cmd + S`) e feche o Editor de Texto.
5. **Feche o Terminal e o Claude Code e abra de novo.** Janelas que já estavam abertas não enxergam a chave nova.

### No Windows

1. Abra o **PowerShell** (clique no menu Iniciar, digite `PowerShell` e abra).
2. Cole um comando por vez, trocando o texto entre aspas pela sua chave, e aperte Enter:
   ```powershell
   setx GROQ_API_KEY "cole-aqui-a-chave-gsk_"
   setx OPENAI_API_KEY "cole-aqui-a-chave-sk-proj-"
   ```
   Deve aparecer `ÊXITO: o valor especificado foi salvo.`
3. **Feche o PowerShell e o Claude Code e abra de novo.**

## 4. Conferir se deu certo

Peça ao Claude: *"rode o check_setup da skill video-to-text"*, ou rode você mesmo, na pasta do BLACK UNLEASHED:

```bash
python3 .claude/skills/video-to-text/scripts/check_setup.py
```

Na seção **CHAVES**, a chave que você colou deve aparecer com ✅ e `definida`. O começo e o fim aparecem mascarados (por exemplo `gsk_ab…xyz9`), e isso é normal.

### Deu errado?

| O que aparece | O que fazer |
|---|---|
| A chave aparece como ausente | Você não abriu um Terminal ou Claude Code novo depois de salvar. Feche tudo e abra de novo. |
| Ainda ausente no Mac | Confira se salvou no `~/.zshrc` (e não num arquivo com outro nome) e se a linha começa com `export`. |
| Erro 401 ou "invalid api key" | A chave foi copiada pela metade ou com espaço. Crie outra e cole de novo. |
| Erro 429 no Groq | Acabou o limite grátis do dia. Com a chave da OpenAI configurada, a skill troca sozinha. |
| Erro de crédito na OpenAI | Falta saldo em **Billing**. Coloque crédito e tente de novo. |

## Quer ler também o que aparece na tela do vídeo?

O Groq e a OpenAI só cuidam do **áudio**. Para a skill ler slides, fórmulas, código e textos que aparecem na tela, crie também a chave grátis do **Gemini** (`GEMINI_API_KEY`, em https://aistudio.google.com/apikey) e cole do mesmo jeito. Existe ainda a **OpenRouter** (`OPENROUTER_API_KEY`), opcional, que funciona como reserva de emergência. O passo a passo das duas está em `CONFIGURACAO.md`.

## As mesmas chaves também dão voz aos vídeos animados

A skill **estudio-video** consegue gerar a narração de um vídeo animado a partir de um roteiro em texto, com narrador e personagens. Ela usa as chaves que você já criou aqui:

| Chave | Papel na voz | Custo |
|---|---|---|
| **Gemini** (`GEMINI_API_KEY`) | Primeira opção: 30 vozes, fala bem em português e aceita o jeito de falar escrito em texto. | Tem camada grátis; acima dela, cerca de US$ 9 por 1 milhão de tokens de áudio (25 tokens por segundo de fala), preço válido até 31/12/2027 |
| **OpenAI** (`OPENAI_API_KEY`) | Reserva, quando não há chave do Gemini. As vozes soam melhor em inglês. | Paga por uso: cerca de US$ 12 por 1 milhão de tokens de saída |

Não precisa de chave nova: é a mesma chave do Gemini da leitura de tela e a mesma da OpenAI da transcrição.
