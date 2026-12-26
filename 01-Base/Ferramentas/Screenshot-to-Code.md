---
tipo: ferramenta
area: design-paginas
licenca: MIT
fonte: https://github.com/abi/screenshot-to-code
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Screenshot to Code

**Em uma frase:** um aplicativo que transforma um print, um rascunho ou uma gravação de tela num código de página que funciona.

## Para quem serve
Para quem tem uma referência visual (um print de página, um layout do Figma, um rabisco) e quer um ponto de partida em código em vez de começar do zero. Gera em HTML com Tailwind, React, Vue e outros formatos. Bom para protótipo rápido de landing para mostrar ao cliente.

> **Custa crédito:** a ferramenta é grátis, mas ela chama um modelo de IA pago. Você precisa de pelo menos **uma chave de API** (OpenAI, Anthropic ou Gemini), e cada geração gasta crédito dessa conta. O projeto recomenda também uma chave do Replicate para editar imagens. Acompanhe o gasto no painel do provedor.

## Como instalar
Roda no seu computador com duas partes (o motor e a tela). O caminho mais simples para quem não programa é pelo **Docker**.

**Caminho com Docker** (precisa do Docker Desktop instalado, Mac ou Windows):
1. Baixe o projeto:
   ```bash
   git clone https://github.com/abi/screenshot-to-code.git
   cd screenshot-to-code
   ```
2. Crie o arquivo com a sua chave (troque pelo valor real):
   ```bash
   echo "OPENAI_API_KEY=sk-sua-chave" > .env
   ```
   No lugar da OpenAI você pode usar `ANTHROPIC_API_KEY` ou `GEMINI_API_KEY`.
3. Suba o aplicativo:
   ```bash
   docker-compose up -d --build
   ```

**Caminho sem Docker** (precisa do **Python 3.10 ou mais novo**, do **Poetry** e do **Node** com **pnpm**):
1. Motor, num terminal:
   ```bash
   cd backend
   echo "ANTHROPIC_API_KEY=sua-chave" > .env
   poetry install
   poetry run playwright install chromium
   poetry run uvicorn main:app --reload --port 7001
   ```
2. Tela, em outro terminal:
   ```bash
   cd frontend
   pnpm install
   pnpm dev
   ```
No Windows, se aparecer erro de acentuação (UTF-8) ao rodar o motor, salve o arquivo `.env` com codificação UTF-8. Detalhes de outros erros: conferir no README.

**Como saber que deu certo:** abra http://localhost:5173 no navegador. A tela do aplicativo deve carregar. As chaves também podem ser coladas pela engrenagem de configurações dessa tela.

Quer só testar sem instalar? O autor mantém uma versão hospedada (paga à parte) em screenshottocode.com.

## Primeiro uso
Tire um print de uma seção simples (por exemplo uma faixa de depoimentos), arraste para a tela do aplicativo, escolha HTML com Tailwind e gere. Compare o resultado com o original e peça ajustes. Use referência para estudar estrutura, não para clonar a página de outra empresa.

## Pedido pronto para o Arquiteto
> Arquiteto, instale a ferramenta **Screenshot to Code** (https://github.com/abi/screenshot-to-code) e me mostre um primeiro uso: transforme este print de uma seção de depoimentos em HTML com Tailwind, para eu adaptar à minha marca. Antes de instalar, me diga o que vai ser instalado e onde, quanto crédito de API isso deve gastar, e espere o meu ok.

## Licença
MIT · permite uso comercial, modificar e redistribuir. Pede que o aviso de copyright e a licença acompanhem as cópias do código. [Arquivo de licença](https://github.com/abi/screenshot-to-code/blob/main/LICENSE)
