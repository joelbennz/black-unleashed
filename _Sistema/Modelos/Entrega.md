# Modelo de entrega: use o molde da peça

O modelo de toda peça é um só: **`_Sistema/Modelos/Projetos/Peca.md`** (cabeçalho com `tipo:`, `status:`, `projeto:`, `funil:`, `produto:`, `canais:`, `midia:` e os campos de resultado; seções Peça, Resultado e Ajustes). Várias peças geradas juntas: `_Sistema/Modelos/Projetos/Lote.md`.

Este arquivo é só o ponteiro, para não existirem dois modelos da mesma coisa.

- A peça nasce em `02-Projetos/<Negocio>/<projeto>/4-Entregas/<tipo>/AAAA-MM-DD-<assunto>.md`.
- Status no cabeçalho: `rascunho → em-revisao → aprovado → no-ar → pausado`, e `validado`. Aprovar muda o status; a peça não muda de pasta.
- Mudança depois de aprovada: uma linha datada na seção "Ajustes" da peça.
- O caminho completo de um trabalho: `_Sistema/Protocolo.md`.
