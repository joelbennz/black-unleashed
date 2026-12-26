# CLAUDE.md de entrega (modelo)

> Toda página entregue pela pagina-foda sai com um `CLAUDE.md` na raiz da **pasta da página** (dentro de um cofre: `<gemea_dir>/codigo/<projeto>/CLAUDE.md`, na pasta de mídia; nunca o `CLAUDE.md` do cofre nem o do projeto). Ele é para **a próxima IA** (ou a próxima conversa) que for mexer na página: diz onde fica cada coisa e o que não pode quebrar. Sem ele, a próxima rodada de ajuste refaz o que já estava decidido.
>
> Escreva na etapa 8, **preenchido com o projeto real** (caminhos, nomes e decisões que de fato existem). Curto: uma tela. Abaixo, as seções e o que vai em cada uma. Não copie os textos de exemplo; troque pelo que vale para este projeto.

---

## Seções do arquivo

### 1. O que é este projeto
Uma frase: o que a página vende, para quem e qual a ação principal (comprar, cadastro, WhatsApp). Tipo de página (`ANATOMIA-POR-TIPO.md`).

### 2. Onde mora cada coisa
Lista curta com caminho:
- copy de cada seção (arquivo e componente);
- imagens e logo (`public/...`);
- cores, fontes e raios (variáveis do tema e o `DESIGN.md`);
- links, IDs e interruptores (`lib/config.ts`);
- metadados, `llms.txt`, JSON-LD (`lib/site.ts`, `app/layout.tsx`).

### 3. O que nunca trocar sem o dono pedir
- O texto da copy (é literal do dono).
- A assinatura visual (diga qual é: o efeito do hero, o par de fontes, a palavra em degradê etc.).
- Preço, garantia, prazos e provas: só com a fonte.
- Os blocos travados por aprovação de terceiro (ficam desligados no `lib/config.ts` até o ok).

### 4. Como personalizar sem refazer
Personalizar é **trocar conteúdo dentro da estrutura**, não reconstruir. Diga como trocar o mais comum: texto de um botão, uma foto, uma cor do tema, um depoimento novo.

### 5. Regras do visual
Ponteiro para o `DESIGN.md` e as 3 regras que mais quebram neste projeto (ex.: "um efeito de destaque por dobra", "nada de cor solta no código", "conferir em 390 px").

### 6. Antes de publicar de novo
Rodar a conferência da etapa 6 (jornada clicável e primeira dobra), a checagem de `SINAIS-CARA-DE-IA.md` e o `CHECKLIST-PUBLICACAO.md`. Subir a meta `site-versao`.

### 7. Decisões já tomadas
Lista de 3 a 6 linhas, com data: o que foi escolhido e por quê (mundo visual, ordem de seção proposta e recusada, item mantido por escolha). Evita que a próxima rodada reabra o que já foi decidido.

---

## No DESIGN.md do projeto

Ao gravar o `DESIGN.md` (etapa 2), além das seções do design-unleashed, inclua três curtas:
- **Assinatura visual:** o que torna esta página reconhecível (1 a 3 itens).
- **Onde mora o conteúdo:** onde fica a copy e a mídia, para quem for editar.
- **Regras ao editar:** o que não mexer e como manter o padrão ao acrescentar uma seção.
