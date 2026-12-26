---
tipo: ferramenta
area: video-voz
licenca: MIT
fonte: https://github.com/jamiepine/voicebox
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Voicebox

**Em uma frase:** um estúdio de voz que roda no seu computador: gera narração a partir de texto, clona uma voz a partir de poucos segundos de áudio e ainda transcreve o que você fala.

## Para quem serve

Para narrar vídeo animado, anúncio, aula ou VSL sem gravar tudo de novo a cada mudança no roteiro. Você escreve o texto e escolhe a voz (uma pronta ou a sua clonada). Também tem uma linha do tempo para montar conversas com mais de uma voz, útil para podcast curto ou diálogo de anúncio. Tudo fica no seu computador.

> **Uso responsável da voz:** para clonar a voz de outra pessoa, o agente pergunta uma vez ("Você tem autorização para usar a voz de <quem>?"), segue a sua resposta e anota no projeto. Sem resposta, entrega com a linha "uso da voz de <quem>: autorização a confirmar por você". Usar a voz de outra pessoa sem permissão pode dar problema legal e derrubar o anúncio na plataforma.

## Como instalar

É um aplicativo comum, com instalador. Não precisa de terminal. Em computador com placa de vídeo ou Mac com chip Apple (M1 em diante), fica bem mais rápido; sem isso funciona, só que mais devagar.

**No Mac:**

1. Baixe o instalador certo para o seu Mac:
   chip Apple (M1 em diante): https://voicebox.sh/download/mac-arm
   chip Intel: https://voicebox.sh/download/mac-intel
2. Abra o arquivo `.dmg` e arraste o Voicebox para a pasta Aplicativos.
3. Abra o app e aceite as permissões que ele pedir (microfone e, para o ditado, acessibilidade).

**No Windows:**

1. Baixe o instalador: https://voicebox.sh/download/windows
2. Abra o arquivo `.msi` e siga os passos.
3. Abra o app e aceite as permissões que ele pedir.

Na primeira vez, o app baixa os modelos de voz, o que pode levar alguns minutos.

**Para conectar ao Claude Code** (opcional, com o Voicebox aberto):

```bash
claude mcp add voicebox \
  --transport http \
  --url http://127.0.0.1:17493/mcp \
  --header "X-Voicebox-Client-Id: claude-code"
```

**Como saber que deu certo:** escreva uma frase curta no app, escolha uma voz pronta e clique para gerar. Se o áudio tocar, está funcionando.

## Primeiro uso

Gere a narração de um roteiro curto com uma das vozes prontas. Depois, se quiser, grave uns segundos da sua voz para criar um perfil e gere o mesmo texto com ela. Compare as duas. Nem todo motor de voz do app fala português: teste qual soa melhor antes de usar num vídeo (conferir no README a lista de idiomas de cada motor).

## Pedido pronto para o Arquiteto

> Arquiteto, instale a ferramenta **Voicebox** (https://github.com/jamiepine/voicebox) e me mostre um primeiro uso: gerar em português a narração de um roteiro de anúncio de 30 segundos com uma voz pronta do app, e salvar o áudio na `00-Entrada` da pasta de mídia. Antes de instalar, me diga o que vai ser instalado e onde, e espere o meu ok.

## Licença

MIT · pode usar em trabalho pago, modificar e redistribuir; só pede que o aviso de copyright e a licença acompanhem o código. Os modelos de voz que o app baixa podem ter licença própria (conferir no README antes de usar em anúncio pago). [Ver a licença](https://github.com/jamiepine/voicebox/blob/main/LICENSE)
