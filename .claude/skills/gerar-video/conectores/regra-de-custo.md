# Regra de custo de geração · custo antes, ok do dono, depois gerar

> Vale para toda geração paga de vídeo, imagem, voz e sincronia labial (gerar-video, estudio-video, pagina-foda e afins), em qualquer plataforma. Quem paga decide: o Claude mostra o número e espera.

## As 7 regras

1. **Consulte o custo antes de gerar, sempre.** Com os mesmos parâmetros que vai usar (modelo, duração, resolução, quantidade), peça à plataforma a estimativa e o saldo. No Magnific: `simulate_cost` e depois `account_balance`. No Higgsfield: a geração com `get_cost: true`, que só devolve o preço, e depois `balance`. O conector do Higgsfield trata a estimativa como opcional; aqui ela é obrigatória. Se a plataforma não informa o preço, diga isso ao dono; não gere no escuro.
2. **Mostre ao dono e espere o ok.** Uma linha por peça: o que é, modelo, duração e resolução, custo, saldo depois. Sem o ok, nada é gerado. O ok vale para aquela lista e aquele valor: mudou o modelo, a duração, a resolução ou a quantidade, mostre de novo. Se o dono já aprovou um lote com teto, siga dentro do teto e pare quando ele acabar.
3. **Use primeiro o que o dono já paga.** Na primeira geração, pergunte uma vez quais plataformas ele tem (Magnific, Higgsfield, as duas, outra) e em qual há plano com créditos. Anote a resposta nas preferências do dono (`CLAUDE.local.md`, na raiz do cofre, no fim do arquivo e fora do bloco que a instalação escreve) e não pergunte de novo. Com mais de uma plataforma: primeiro a que tem créditos de plano já pagos; a que cobra por uso entra quando a primeira não faz a peça. Saldo que não cobre segue a regra 4: pare e pergunte, não troque de plataforma sozinho.
4. **Nunca compre crédito, recarregue saldo ou mude de plano por conta própria.** Se o saldo não cobre a peça, pare e avise o dono com as opções: esperar a renovação, trocar por um modelo mais barato, usar a outra plataforma, ou ele mesmo comprar. Crédito avulso costuma custar bem mais que o do plano: diga o preço antes.
5. **O que é ilimitado no site pode gastar crédito pelo conector.** Em algumas plataformas o plano dá uso ilimitado só na interface do site; pelo conector, toda geração gasta. Para imagem de rotina em volume, vale entregar ao dono a lista de pedidos prontos para ele colar no site. Pelo conector, só o que precisa de automação ou o que o site não faz.
6. **Barato primeiro.** Rascunho em resolução baixa ou no modelo rápido; a versão final só depois de o dono aprovar o rascunho. Para variações, uma chamada com quantidade, nunca várias chamadas iguais. Olhe cada resultado antes de construir em cima dele: refazer custa de novo.
7. **Registre o gasto por peça.** Uma linha por geração: `peça · plataforma · modelo · custo estimado · custo real · saldo depois`. Vai no `.txt` ao lado do arquivo, na pasta `trabalho/` da peça, e no resumo da entrega.

## O que não entra nesta regra

B-roll de banco grátis (`banco-gratis.md`): custo zero, nada é gerado. Não peça estimativa, saldo nem teto; mostre as opções ao dono e guarde o recibo do clipe.

## Fluxo resumido

estimativa e saldo → lista ao dono → ok → rascunho barato → aprovação do rascunho → custo da versão final → ok → versão final → registro do gasto.
Saldo não cobre → pare e avise, com as opções da regra 4.

## Pessoa real em cena

Rosto ou voz de pessoa real só com autorização dela (regra 7 do `SKILL.md`). O custo e o registro valem do mesmo jeito. A plataforma é a que o dono usa para o personagem dele; o conector de cada uma explica como.

## O teto do projeto

Se o projeto tem teto de gasto (`estudio-video/reference/custo.md`, seção 3), o orçamento da peça entra nele. O teto organiza a conversa; não substitui o ok do dono.
