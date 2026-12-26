---
tipo: referencia
area: paginas
status: ativo
criado: 2027-10-22
atualizado: 2027-10-22
---

# Lentes Apple (HIG) para páginas de venda na web

Destilado das diretrizes de interface da Apple, em três skills que a `pagina-foda` pode chamar:

| Skill | Para que a /pagina-foda usa |
|---|---|
| **apple-design** (dickwu) | **Revisão.** As 5 lentes, as severidades e o relatório. Também o guia de Liquid Glass. Carregue 8 a 12 arquivos, nunca a pasta inteira. Sem arquivo de licença (o texto das diretrizes é da Apple): instale direto do GitHub do autor. |
| **apple-hig-designer** (axiaoge2, MIT) | **Tokens.** Curvas e tempos de animação, toque de 44 px, raios concêntricos, retorno ao apertar, e `prefers-contrast` e `prefers-reduced-motion` prontos (`resources/design-tokens.css`). |
| **apple-design-skill** (NutshellEngineering, Apache 2.0) | **Consulta.** Espelho das diretrizes da Apple com índice (`references/topic-index.md`). É a mais útil quando o projeto é app (iOS/macOS). Na web, use as Foundations: cor, tipografia, materiais, movimento e acessibilidade. |

Elas foram feitas para apps nativos. Na página de venda, valem os **princípios e fundamentos**. A direção visual do projeto continua mandando: as lentes **corrigem**, não apagam a personalidade.

## Regras que viraram padrão

1. **Vidro com moderação (camadas).** O liquid glass "de verdade" (blur 24 px, saturação 1.4, fundo ~60%, filete de luz no topo) vai só na **camada funcional**: barra do topo, botão fixo do celular e abas. O conteúdo usa um **material** (degradê translúcido **sem desfoque**). O desfoque no conteúdo fica para no máximo 2 ou 3 blocos de destaque (`.glass-feature`). Num caso real, as superfícies com desfoque caíram de 48 para 8 sem perder o efeito.
2. **Borda de rolagem.** Embaixo da barra fixa, um degradê curto faz o conteúdo sumir suave, em vez de bater na barra.
3. **Alternativas de acessibilidade.**
   - `@supports not (backdrop-filter)` e `prefers-reduced-transparency`: superfícies opacas, sem aurora.
   - `prefers-contrast: more`: bordas e textos secundários mais fortes.
   - `prefers-reduced-motion`: nada se mexe.
4. **Toque de 44 px** em todo controle: botões, abas, links do rodapé e **controles deslizantes** (a trilha continua fina, a área de toque não).
5. **Retorno ao apertar:** `scale(0.97)` em links e botões. Curva padrão `cubic-bezier(.25,.1,.25,1)` e tempos de 100, 200 e 300 ms.
6. **Cor da marca com disciplina:** cor forte no fundo do botão principal e nos estados. Um ou dois botões de destaque por tela, nunca uma fileira. Rótulos sobre vidro em monocromático.
7. **Texto:** mínimo de 12 px em rótulos e ~17–18 px no corpo do celular. Contraste de 4,5:1 (3:1 em títulos grandes ou negrito), **medido**, não estimado.
8. **Raios concêntricos:** raio de dentro = raio de fora − espaçamento (ex.: moldura 28 px com 6 px de folga → imagem 22 px).
9. **Tire um acessório:** antes de entregar, pergunte o que pode sair sem perda.

## Revisão final com as 5 lentes (última etapa da página)

Rode a skill **apple-design** na página pronta, nesta ordem, citando o arquivo e o trecho:

1. **Acessibilidade** (falha = crítica): contraste com números, tamanho de texto, alvos de 44 px, nada só por cor, movimento opcional.
2. **Convenções** (na web, só o que se aplica): navegação previsível, sheets e modais com saída, uma ação principal por tela.
3. **Visual e acabamento:** uma cor = um significado, poucas fontes, uma assinatura por tela. Pergunte se a página tem ponto de vista ou se está "no template".
4. **Interação:** retorno imediato, carregamento visível, nada irreversível sem aviso.
5. **Conteúdo:** botões dizem o que acontece, mesma palavra do começo ao fim, sem jargão. A copy aprovada é literal: aponte, não reescreva.

Para medir de verdade (alvos de toque, fontes pequenas, quantidade de vidro), use as ferramentas do navegador na página pronta: número medido, não estimado.
