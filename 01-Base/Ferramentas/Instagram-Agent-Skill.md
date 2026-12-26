---
tipo: ferramenta
area: skills-claude
licenca: MIT
fonte: https://github.com/Jakeschincariol/instagram-agent-skill
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Instagram Agent Skill

**Em uma frase:** um conjunto de treze skills para o Instagram que escrevem roteiro de Reels, legenda, carrossel, stories, resposta de comentário e DM, e avaliam o seu perfil.

## Para quem serve
Para quem cuida de um perfil (seu ou de cliente) e quer acelerar a parte de escrever e planejar. Tem skill para criar ganchos e dar nota a eles, cronometrar o roteiro antes de gravar, ver como a legenda aparece cortada no feed, planejar a semana e analisar o que já foi postado. Ela **não publica nada**: entrega o texto pronto e quem posta é você. O material é em inglês; peça a saída em português.

> **Uso responsável:** respeite os termos de uso do Instagram e de cada plataforma. Use só conteúdo que você tem direito de usar: o seu, o do cliente com autorização ou o liberado pelo autor. Nome, contato e perfil de pessoas são dados pessoais e caem na LGPD: não colete nem guarde sem base legal e finalidade clara.

## Como instalar
Precisa do Git. Para as ferramentas de nota de gancho, legenda e "humanizador", precisa também do Python 3 (confira com `python3 --version`; no Windows, baixe em python.org).

1. Abra o terminal na pasta do cofre.
2. Baixe o repositório numa pasta temporária, fora do cofre (Mac):
   ```bash
   git clone https://github.com/Jakeschincariol/instagram-agent-skill.git /tmp/instagram-agent-skill
   ```
   No Windows (PowerShell):
   ```powershell
   git clone https://github.com/Jakeschincariol/instagram-agent-skill.git $env:TEMP\instagram-agent-skill
   ```
3. Copie as skills para o cofre (Mac):
   ```bash
   mkdir -p .claude/skills
   cp -r /tmp/instagram-agent-skill/skills/ig-* .claude/skills/
   ```
   No Windows (PowerShell):
   ```powershell
   Copy-Item -Recurse $env:TEMP\instagram-agent-skill\skills\ig-* .claude\skills\
   ```

Alternativa por plugin (vale para o seu usuário inteiro). Dentro do Claude Code:
```
/plugin marketplace add Jakeschincariol/instagram-agent-skill
/plugin install instagram-agent
```

O autor pede um passo extra que faz diferença: preencher o arquivo de voz (`templates/voice.md`). O README indica copiar para `~/.claude/instagram/voice.md`, que fica fora do cofre; conferir no README antes de decidir onde guardar.

**Como saber que deu certo:** feche e abra o Claude Code na pasta do cofre e digite `/ig-reel`. A skill deve responder pedindo a ideia do Reel.

## Primeiro uso
Rode `/ig-reel` com uma ideia simples do seu produto. Ela devolve três ganchos com nota, o roteiro e o tempo de cada trecho. Depois teste `/ig-caption` com a legenda desse Reel para ver o corte do feed.

## Pedido pronto para o Arquiteto
> Arquiteto, instale a ferramenta **Instagram Agent Skill** (https://github.com/Jakeschincariol/instagram-agent-skill) e me mostre um primeiro uso: escreva três ganchos com nota e um roteiro de Reel de 30 segundos sobre o meu produto, em português. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença
MIT · permite usar, inclusive comercialmente, e modificar; pede só que o aviso de copyright e a licença fiquem junto de cópias do código. [LICENSE](https://github.com/Jakeschincariol/instagram-agent-skill/blob/main/LICENSE)
