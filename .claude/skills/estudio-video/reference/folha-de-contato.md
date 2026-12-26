# Folha de contato e aprovação no storyboard (todos os formatos)

> Camada de `reference/`. Ideia vista no Montage Unleashed, reescrita por nós; nada do código dele (AGPL) entra aqui.

**Regra (protocolo obrigatório, `SKILL.md`):** antes do render final, o usuário vê **uma folha de contato cena a cena ao lado da referência** e dá o ok. Sem ok gravado, não renderiza o final. A exceção é o pedido explícito do usuário, registrado com `protocolo.py $P --automatico "<frase>"`.

## O que a folha mostra

Uma faixa de cartões, **um por cena**, com a largura proporcional à duração. Cada cartão:
- `SC 04 · 0:09` (número da cena e onde começa);
- a miniatura (um quadro do meio da cena);
- um selo com a ferramenta e o custo (`nativo · R$ 0`, `hyperframes · R$ 0`, `gerar-video · R$ 4,20`);
- embaixo, o trecho da fala ou da narração que cai na cena.

Ao lado (ou em `saida/tabela-telas.md`), duas colunas:
- **DECISÕES:** o que foi escolhido, por quê, e as opções descartadas riscadas (~~fundo trocado~~ "a pessoa já está bem iluminada").
- **ATIVIDADE:** ferramenta, tempo gasto e ✓ ou ✗ de cada etapa até aqui.

## Como cada formato faz hoje

| Formato | Folha | Aprovar |
|---|---|---|
| Falado (direção: criativo, lote, clone) | `direcao_auto.py $P --so-plano` (ou `direcao_<video>.py $P --so-plano`): `saida/plano-direcao.md` + `saida/folha-estilo.jpg` | `protocolo.py $P --aprovar-plano <assinatura> --ok "<frase do usuário>"` (a direção recusa plano não aprovado ou mudado) |
| Falado (plano) | `montar.py $P --folha` | `montar.py $P --aprovar` |
| Animado | `animado/finalizar.py $P --folha` | `animado/finalizar.py $P --aprovar` |
| Lote | plano de uma amostra (`--so-plano`) e depois a `folha-lote.jpg` (uma prévia por vídeo) | `protocolo.py $L/<amostra> --aprovar-plano <assinatura> --ok "<frase do usuário>" --lote`, depois o dono aprova a lista de uma vez |
| Filme animado (Film Unleashed) | quadros por cena do projeto (stills) montados numa folha | ok escrito antes do render final |
| Gerado (pago) | o quadro de referência de cada clipe + o orçamento (`reference/custo.md`) | ok do dono **antes de gastar** |

Onde o script ainda não desenha os selos de custo e as colunas DECISÕES e ATIVIDADE, escreva-as na mensagem ao usuário junto com a folha. O estado do portão fica `aguardando_humano` até o ok; não siga sem ele.
