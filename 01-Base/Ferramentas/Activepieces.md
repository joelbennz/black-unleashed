---
tipo: ferramenta
area: automacao-dados
licenca: MIT
fonte: https://github.com/activepieces/activepieces
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Activepieces

**Em uma frase:** uma plataforma de automação visual, no estilo do Zapier, que você pode rodar no seu próprio computador ou servidor.

## Para quem serve
Para quem quer ligar ferramentas sem programar: lead que chega do formulário vai para a planilha e dispara um e-mail, compra aprovada avisa no WhatsApp ou no Slack, post novo vira tarefa. Você monta o fluxo arrastando blocos. As integrações também podem ser usadas pelo Claude como servidores MCP.

> **Atenção à licença:** o núcleo (a edição Community) é MIT. As pastas `packages/ee/` e `packages/server/api/src/app/ee` têm **licença comercial própria** e são recursos pagos da edição Enterprise. **Não use** nada dessas pastas. A instalação de uso pessoal abaixo já roda a edição gratuita.

## Como instalar
Precisa do **Docker** (Docker Desktop no Mac ou no Windows) e de nada mais. Este é o modo de uso pessoal, num computador só, com o banco de dados embutido. Para uso de equipe ou em servidor, o projeto recomenda outro modo (Docker Compose): conferir no guia de instalação em activepieces.com/docs.

1. Abra o Docker Desktop e deixe ele ligado.
2. **No Mac**, rode no terminal:
   ```bash
   docker run -d --name activepieces -p 8080:80 \
     -v ~/.activepieces:/root/.activepieces \
     -e AP_DB_TYPE=PGLITE \
     -e AP_REDIS_TYPE=MEMORY \
     -e AP_FRONTEND_URL="http://localhost:8080" \
     activepieces/activepieces:latest
   ```
3. **No Windows**, rode no PowerShell (mesmo comando, numa linha só):
   ```powershell
   docker run -d --name activepieces -p 8080:80 -v "$HOME\.activepieces:/root/.activepieces" -e AP_DB_TYPE=PGLITE -e AP_REDIS_TYPE=MEMORY -e AP_FRONTEND_URL="http://localhost:8080" activepieces/activepieces:latest
   ```
4. Espere um ou dois minutos para o programa subir.

Se a porta 8080 já estiver em uso, troque o número nos dois lugares (`-p` e `AP_FRONTEND_URL`).

**Como saber que deu certo:** abra http://localhost:8080 no navegador. A primeira conta que você criar vira a administradora (não existe senha padrão).

Para receber gatilhos de fora (webhook de formulário, de checkout), seu computador precisa de um endereço público. Para teste, o projeto sugere o ngrok. Para uso de verdade, use um servidor.

## Primeiro uso
Crie um fluxo simples: gatilho "agendado, todo dia às 9h" e ação "enviar e-mail para mim" com um lembrete. Depois troque o gatilho por um webhook e teste com um formulário de captura.

## Pedido pronto para o Arquiteto
> Arquiteto, instale a ferramenta **Activepieces** (https://github.com/activepieces/activepieces) e me mostre um primeiro uso: monte um fluxo que pega cada lead novo de um formulário, grava numa planilha e me manda um e-mail de aviso. Use só a edição gratuita, sem nada das pastas ee. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença
MIT no núcleo · permite uso comercial, modificar e redistribuir, pedindo que o aviso de copyright e a licença acompanhem as cópias. As pastas `packages/ee/` e `packages/server/api/src/app/ee` ficam fora da MIT e seguem uma licença comercial: não use. [Arquivo de licença](https://github.com/activepieces/activepieces/blob/main/LICENSE) · [Licença comercial das pastas ee](https://github.com/activepieces/activepieces/blob/main/packages/ee/LICENSE)
