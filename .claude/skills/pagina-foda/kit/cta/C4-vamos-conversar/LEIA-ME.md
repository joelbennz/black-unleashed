# C4 · vamos conversar

**O que faz.** Bloco de duas colunas: frase grande à esquerda; à direita, o e-mail (link que abre o programa de e-mail) e um botão de WhatsApp. No celular as colunas empilham.

**Quando usar.** Fechamento de página de serviço, agência ou consultoria, em que a venda acontece numa conversa.

## Props
| Prop | Tipo | Obrigatória | Para quê |
|---|---|---|---|
| `titulo` | string | sim | frase grande |
| `email` | string | sim | e-mail de contato |
| `whatsapp` | string | sim | número com DDI e DDD (pode ter símbolos; só os dígitos contam) |
| `mensagem` | string | não | texto já preenchido no WhatsApp |
| `textoWhatsapp` | string | não | texto do botão (padrão "Chamar no WhatsApp") |

## Cuidados
- O WhatsApp abre em nova aba pelo link `wa.me`.
- Conferir o número com DDI (55 para Brasil).

## Decisões
- O texto padrão do botão é um rótulo funcional, trocável pela prop.
