# Sinais de "cara de IA"

> Usado na etapa 7 (checagem) e resumido na entrega (etapa 8). Complementa o detector do design-unleashed, que é em inglês e pega regras de código. Esta lista é a **olhada de quem visita**: o que faz alguém pensar "isso foi feito por IA" em dois segundos.
>
> Como usar: com os prints de 1440 e 390 px abertos, passe sinal por sinal. Cada sinal achado vira uma linha "sinal · onde · troca feita". Sinal que ficou por decisão do usuário (ou do padrão da casa) entra na entrega como **escolha**, não como falha.

## Visual

| # | Sinal | Por que entrega | Troca |
|--:|---|---|---|
| 1 | Degradê roxo-azul ou roxo-rosa de fundo, sem motivo de marca | é a paleta padrão de todo gerador | cor vinda da marca ou da referência do usuário (`DESIGN.md`) |
| 2 | Todo card igual: mesmo raio, mesma sombra, ícone em círculo colorido em cima, título e duas linhas | grade de cards genérica, sem hierarquia | variar tamanho e peso; um card de destaque; ícone desenhado ou nenhum |
| 3 | Selo genérico no topo do hero ("✨ Novo", "Powered by AI", pílula com brilho) | enfeite que não informa nada | tirar, ou trocar por um fato real (data, número, nome do método) |
| 4 | Emoji como ícone de seção ou de lista | atalho de quem não desenhou ícone | ícones do padrão (Lucide ou desenhados), um estilo só |
| 5 | Tudo centralizado, do hero ao rodapé | sem ritmo, parece modelo | alternar alinhamentos; texto longo alinhado à esquerda |
| 6 | Espaço igual entre todas as seções | página sem respiração própria | ritmo: seções densas e seções de respiro, de propósito |
| 7 | Fonte Inter (ou a padrão do sistema) em tudo, um peso só | a escolha que ninguém fez | par de fontes do `DESIGN.md`, com contraste de peso e tamanho |
| 8 | Foto de banco com sorriso genérico ou pessoa "gerada" sem identidade | ninguém acredita | foto do usuário, do produto real, ou ilustração no idioma do padrão |
| 9 | Brilho, vidro e sombra em tudo ao mesmo tempo | excesso de efeito sem foco | um efeito de destaque por dobra; o resto limpo (`LENTES-APPLE.md`) |
| 10 | Logos de clientes cinza, inventados ou vazios ("Logo 1, Logo 2") | prova falsa é pior que nenhuma | só logos reais (pergunte ao dono uma vez se ele tem autorização e anote a resposta); sem eles, a seção não existe |
| 11 | No celular: botão espremido, texto quebrando sílaba, card cortado | foi pensado só no computador | conferir em 360/390 px e corrigir antes (etapa 6) |

> **Exceção do padrão da casa:** a palavra do título em degradê é escolha do padrão (`PLAYBOOK.md`). Não remova; na entrega, diga em uma linha que o degradê ficou por decisão de marca.

## Texto visível

| # | Sinal | Troca |
|--:|---|---|
| 12 | Travessão (—) no texto da página | vírgula, ponto ou dois-pontos. Se a copy do usuário trouxer travessão, **não mude**: anote na entrega como sugestão |
| 13 | Lista de exatamente três adjetivos ou três itens em toda frase ("rápido, simples e eficiente") | só sugira à copy; não reescreva sozinho (a copy é literal) |
| 14 | Frases-moldura vazias ("No mundo de hoje…", "Descubra o poder de…", "Eleve seu…") | sugestão na entrega, com o trecho |
| 15 | Texto de exemplo esquecido: `seu@email.com`, `exemplo.com`, `Lorem`, `Powered by`, `© 2024 Empresa` | trocar pelo dado real ou marcador `[...]` visível |
| 16 | Rodapé genérico (links "Sobre / Blog / Carreiras" que não existem) | só links que existem; o resto sai |

> A copy é do usuário: nos sinais 13 e 14 você **aponta**, não reescreve.

## Comportamento

| # | Sinal | Troca |
|--:|---|---|
| 17 | Formulário que "envia" sem mandar para lugar nenhum | ligar ao destino real ou deixar o botão como marcador e avisar |
| 18 | Botão com `#` ou que não leva a nada | destino real ou marcador `[LINK]` na entrega |
| 19 | Animação que entra em tudo, ao mesmo tempo, igual | animação com função: uma assinatura por dobra (`padrao/animacoes/README.md`) |
| 20 | Contador regressivo ou "só restam 3 vagas" falso | só escassez verdadeira (`ANATOMIA-POR-TIPO.md`) |

## Busca rápida no código (texto e rascunho)

```sh
grep -rn -E "—|seu@email|example\.com|exemplo\.com|Powered by|lorem|Lorem|Logo [0-9]" app components lib public 2>/dev/null
```

O resultado vai para a lista da checagem. O travessão que estiver dentro da copy do usuário fica (só vira sugestão); o que você mesmo escreveu (rótulos, `alt`, metadados) sai.

## Na entrega (etapa 8)

Uma linha só, por exemplo: "Sinais de cara de IA: 6 achados, 5 trocados, 1 mantido por escolha (degradê do título)."
