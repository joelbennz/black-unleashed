---
tipo: ferramenta
area: design-paginas
licenca: Apache-2.0
fonte: https://github.com/pbakaus/impeccable
status: ativo
criado: 2027-10-22
atualizado: 2027-10-26
---

# Design Unleashed

**Em uma frase:** uma skill que dá ao Claude olho de designer, para a página sair com direção visual própria e sem a cara repetida de "feito por IA".

## Para quem serve
Para quem monta landing page, página de vendas ou site com o Claude e quer um resultado com acabamento profissional. Ela critica o layout, ajusta tipografia, cor e espaçamento, aponta exageros e faz o polimento final antes de você publicar.

## Já vem instalada
A skill está no seu cofre, em `.claude/skills/design-unleashed`. Não precisa instalar nada. A **pagina-foda** já usa a Design Unleashed por dentro, e você também pode chamar a skill sozinha.

Na primeira vez que roda, a skill baixa o motor dela (um programa pequeno, da página oficial de versões do projeto) e guarda no computador. Não precisa de Node.

Observação: na primeira vez que for montar um visual novo, a skill consulta o site do projeto para sortear direções visuais e envia um registro anônimo de qual opção você escolheu. Se não quiser esse registro, avise o Claude antes ("não mande o registro da escolha").

## Primeiro uso
Abra uma página que você já tem e peça `/design-unleashed critique` para receber uma revisão completa do design. Depois rode `/design-unleashed polish` para a limpeza final. Você pode focar num pedaço, por exemplo `/design-unleashed audit o topo da página`.

## Pedido pronto para o Arquiteto
> Arquiteto, use a **design-unleashed** (já vem no cofre) e faça uma crítica de design da minha landing page atual. Liste as 5 mudanças que mais melhoram a primeira dobra.

## Licença
Apache-2.0 · permite uso comercial, modificar e redistribuir. Pede que você mantenha o aviso de copyright e a licença (o `LICENSE` está dentro da pasta da skill) e que indique o que mudou se distribuir uma versão modificada. [Arquivo de licença](https://github.com/pbakaus/impeccable/blob/main/LICENSE)
