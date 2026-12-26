---
tipo: ferramenta
area: design-paginas
licenca: MIT
fonte: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
status: ativo
criado: 2027-10-22
atualizado: 2027-10-26
---

# UX Unleashed

**Em uma frase:** uma skill com um banco de estilos, paletas, pares de fontes e regras de usabilidade que o Claude consulta para decidir como uma página deve ser organizada e parecer.

## Para quem serve
Para quem precisa sair do zero numa página ou num app e não sabe que estilo, cores e fontes combinam com o nicho. Você descreve o negócio (por exemplo "clínica de estética" ou "curso de finanças") e ela monta uma base de design coerente, além de lembrar regras de leitura, contraste e celular.

## Já vem instalada
A skill está no seu cofre, em `.claude/skills/ux-unleashed`. Não precisa instalar nada. A **pagina-foda** já usa a UX Unleashed por dentro, e você também pode chamar a skill sozinha.

Ela roda um pequeno script de busca em **Python 3**, que o instalador do cofre já conferiu. Para conferir de novo:
```bash
python3 --version
```
No Windows, se `python3` não responder, tente `python --version`.

## Primeiro uso
Peça algo como: "use a ux-unleashed e me gere um sistema de design para uma landing de mentoria de vendas". Ela devolve estilo, paleta, fontes e regras. Leve isso para a página que você está montando.

## Pedido pronto para o Arquiteto
> Arquiteto, use a **ux-unleashed** (já vem no cofre) e gere um sistema de design (estilo, cores e fontes) para a landing page de um curso online de tráfego pago.

## Licença
MIT · permite uso comercial, modificar e redistribuir à vontade. Só pede que o aviso de copyright e a licença acompanhem cópias do código (o `LICENSE` está dentro da pasta da skill). [Arquivo de licença](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/LICENSE)
