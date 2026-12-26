---
tipo: ferramenta
area: skills-claude
licenca: MIT
fonte: https://github.com/blader/humanizer
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Human Unleashed

**Em uma frase:** uma skill que reescreve texto com cara de IA para soar como gente, sem mudar o que ele diz.

## Para quem serve
Para quem usa o Claude para escrever post, legenda, e-mail ou página e acha que o texto sai "de robô". Ela caça os vícios típicos (frase de efeito no fim, "não é só X, é Y", introdução que enrola) e troca por algo direto. Também aceita uma amostra do seu texto para imitar o seu jeito de escrever.

Dois avisos honestos: as regras foram pensadas para o inglês, então em português ela ajuda, mas confira o resultado. E o objetivo é agradar quem lê, não enganar detector de IA.

## Como instalar
Precisa do Claude Code atualizado. Para o caminho do `npx`, precisa também do Node.js 22.20 ou mais novo.

**Caminho A, só neste cofre (recomendado):**
1. Abra o terminal na pasta do cofre.
2. Rode:
   ```bash
   npx skills add blader/humanizer --agent claude-code
   ```
   Sem o `--global`, a skill vai só para `.claude/skills/` do cofre. O comando é igual no Mac e no Windows.

**Caminho B, como plugin para o seu usuário inteiro** (precisa do Claude Code 2.1.142 ou mais novo). Dentro do Claude Code:
```
/plugin marketplace add blader/humanizer
/plugin install humanizer@humanizer
```
Nesse caso o comando vira `/humanizer:humanizer`.

**Como saber que deu certo:** feche e abra o Claude Code na pasta do cofre, digite `/skills` e procure por humanizer.

## Primeiro uso
Digite `/humanizer`, cole uma legenda que o Claude escreveu e veja a versão nova. Para soar como você, cole antes dois ou três parágrafos seus e diga que é a amostra de voz.

## Pedido pronto para o Arquiteto
> Arquiteto, instale a ferramenta **Human Unleashed** (https://github.com/blader/humanizer) e me mostre um primeiro uso: pegue uma legenda de Instagram que você escrever sobre o meu produto e reescreva com a Human Unleashed para tirar a cara de IA, mostrando o antes e o depois. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença
MIT · permite usar, inclusive comercialmente, e modificar; pede só que o aviso de copyright e a licença fiquem junto de cópias do código. [LICENSE](https://github.com/blader/humanizer/blob/main/LICENSE)
