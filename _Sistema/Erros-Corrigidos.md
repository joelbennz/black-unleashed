---
tipo: sistema
status: ativo
criado: 2027-10-22
atualizado: 2027-10-25
---

# Erros corrigidos

> O que já deu errado e a regra que saiu da correção, para não repetir. **O Arquiteto lê a seção da skill antes de usá-la, junto com o Mapa** (`_Sistema/Mapa-Skills.md`).
>
> Diferença para o playbook: o playbook do dono (`03-Validados/Meu-Playbook-<Área>.md`) guarda **o que funcionou, com número**. Aqui fica **o que deu errado e como evitar**, e não precisa de número: basta a pessoa ter corrigido.

## Como uma linha entra

1. **A pessoa corrige o Arquiteto ou uma skill** ("não é assim", "errou", "de novo isso", ou refaz o que foi entregue). Depois de consertar, o Arquiteto pergunta: *"Quer que eu anote isso para não repetir?"*
2. **Erro de um projeto só** (o nome do cliente, um preço, uma palavra proibida daquela marca) vai no `CLAUDE.md` do projeto, na seção "Erros corrigidos neste projeto". **Erro que vale para qualquer projeto** vem para cá, na seção da skill.
3. O Arquiteto mostra a linha no chat e só grava com ok. A linha entra **no fim da seção**, sem mexer no que já estava.
4. Se já existe uma linha parecida, ele sugere completar a que existe em vez de criar outra.
5. Nunca se apaga uma linha. Se ela deixar de valer, acrescente no fim dela: `(não vale mais desde AAAA-MM-DD: motivo)`.

Formato de cada linha:

```markdown
- **AAAA-MM-DD · {{regra curta, no imperativo}}.** O que deu errado: {{o que aconteceu}}. Projeto: {{pasta do projeto, ou "geral"}}.
```

Exemplo:

```markdown
- **2027-10-22 · Pergunte o preço antes de escrever a oferta.** O que deu errado: a copy saiu com um preço inventado entre colchetes no meio do texto. Projeto: geral.
```

Quando um erro corrigido vira acerto com número, o `/guardar-resultado` cita esta linha na regra nova do playbook. A linha daqui continua onde está.

---

## Arquiteto (organização, gravação, conversa)

## copy-unleashed (copy)


## pagina-foda (páginas)

## video-to-text (transcrição)

## estudio-video (edição de vídeo)

- **2027-10-25 · Música e efeito sem pedido só valem no criativo de venda.** O que deu errado: a regra genérica "não põe música sem pedido" contradizia a densidade do criativo. Regra: VSL, aula e corte vão limpos (caminho plano); criativo de venda leva trilha e som por peça. Projeto: geral.
- **2027-10-25 · Não confie na autoavaliação do Film Unleashed sobre música.** O que deu errado: o filme animado disse ter trilha e não tinha. Regra: confira no ouvido ou pelo volume (`formatos/filme-animado.md`). Projeto: geral.
- **2027-10-25 · Som do criativo não repete e sai do banco inteiro.** O que deu errado: o automático tocava sempre os mesmos 14 sons (o `kenney-glitch-2` e o `whoosh-fino-05` 4 vezes no mesmo vídeo) e `tick`, `click` e `type` estavam comentados por engano no `SONS_PADRAO`. Regra: rodízio medido por tipo (`base/rodizio-sons.json`, `rodizio_sons.py`), nenhum som repetido no vídeo (`som.json` → `repetidos: {}`), som casado com o que entra na tela; na direção, peça o som pelo tipo (`tipo="hud"`), não pelo nome. Projeto: geral.

## Comandos do cofre (novo-projeto, guardar-resultado, arrumar-cofre)
