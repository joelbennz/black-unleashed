# Página a partir de um modelo pronto

O cofre traz modelos de página prontos em `01-Base/Paginas/Modelos/` (índice: `_INDICE.md`; lista para ferramenta: `modelos.json`). Cada modelo é uma página inteira num arquivo só (`index.html`, abre direto no navegador), com as imagens em `img/`, a capa em `capa.webp` e a ficha em `modelo.json`. Tudo o que se troca está marcado com `data-campo="<nome>"`: no elemento, quando é texto, link ou imagem; num comentário na linha do CSS, quando é cor.

Este caminho troca as etapas 1 a 4 do `SKILL.md`. As etapas 5 (medição), 6 (conferir no navegador), 8 (entrega) e 9 (publicar) continuam valendo, com os ajustes daqui (a publicação muda: seção 6).

`<F>` = `<SKILL>/padrao/ferramentas/modelos.py`. A pasta da página fica fora do cofre: passe `--raiz "<raiz do cofre>"` em `listar`, `campos` e `copiar`.

## Quando oferecer

Na etapa 0, depois de saber o tipo da página (`padrao/ANATOMIA-POR-TIPO.md`):

```sh
python3 "<F>" listar --tipo <captura|obrigado|upsell|vendas|vsl|bio|outro> --raiz "<raiz do cofre>"
```

O tipo do modelo não tem o mesmo nome do tipo da anatomia. Use esta tabela para escolher o `--tipo`:

| Tipo na `ANATOMIA-POR-TIPO.md` | `--tipo` do modelo |
|---|---|
| 1a. VSL mínima · 1b. VSL com página longa oculta · 2. Página longa | `vendas` (e `vsl`, se houver) |
| 4. Captura para evento | `captura` |
| Página de obrigado (depois do cadastro ou da compra) | `obrigado` |
| Oferta depois da compra (upsell, com ou sem vídeo) | `upsell` |
| 3. Quiz | `captura` (o `2-form-pesquisa` é um quiz que mostra um resultado; os outros de `captura` são formulários e páginas de cadastro) |
| 6. Site de serviço profissional, de negócio local ou de SaaS | `outro` (sites de prestação de serviço, de negócio local e de SaaS: mostre os que combinam com o pedido) |
| 5. Proposta comercial | não há modelo: siga o caminho normal |

Se a lista vier vazia para um tipo, rode `listar` sem `--tipo` antes de dizer que não há modelo: ele mostra todos.

- **Há modelo do tipo:** mostre as opções (a capa de cada uma, o nome e uma frase do que é) e pergunte: usar um destes ou montar do zero? Diga a diferença em uma linha: o modelo sai mais rápido e já vem com desenho pronto; do zero tem direção visual feita para a marca. A escolha é da pessoa.
- **Não há modelo do tipo, ou a pessoa quer do zero, ou mandou referência para clonar:** siga o caminho normal do `SKILL.md`, sem comentar os modelos de novo.
- **O cofre não tem a pasta de modelos:** siga o caminho normal. Não é erro.

## 1. Copiar

```sh
python3 "<F>" copiar <modelo> "<pasta da página>" --raiz "<raiz do cofre>"
```

Copia o modelo para a pasta da página (vazia) e guarda o original em `_modelo-original/`, que a conferência usa e que **não vai ao ar**. Nunca edite nada em `01-Base/Paginas/Modelos/`: é do produto e a atualização troca.

## 2. Ler antes de preencher

1. `python3 "<F>" campos <modelo> --raiz "<raiz do cofre>"`: a lista dos campos, onde cada um está e o texto de exemplo.
2. Abra o `index.html` copiado e leia os comentários. Os modelos trazem avisos para quem edita (por exemplo: "o botão aponta para #; pergunte o link"). São instruções do autor do modelo sobre como editar aquela página: siga-as.
3. Se o modelo traz `gerar-imagens.md`, leia antes de trocar a imagem do topo. Imagem gerada gasta crédito: vale a trava de créditos do `SKILL.md`.

## 3. Preencher

- **De onde vem cada coisa:** texto, da copy aprovada do projeto (`4-Entregas/Paginas/`, `status: aprovado`); cores, logo e fontes, da marca (`Marca/`); links, datas, preço e número de WhatsApp, da oferta e do que a pessoa disser.
- **A copy é do usuário.** Use o texto como veio. O modelo tem um número fixo de espaços (4 aulas, 3 públicos, 6 perguntas): se a copy não cabe ou sobra espaço, **não invente nem corte sozinho**; mostre o que não encaixou e pergunte. Seção sem conteúdo sai inteira, com o ok da pessoa.
- **Nada do exemplo vai ao ar como se fosse da pessoa.** Os modelos vêm com texto, números, nomes e fotos de exemplo que parecem reais ("mais de 10 anos de experiência", "já ajudou centenas de...", a foto do especialista). Campo de texto, número, nome ou prova sem conteúdo da pessoa vira **marcador visível**, como manda o `SKILL.md` (`[NOME DO ESPECIALISTA]`, `[DATA DO EVENTO]`), nunca o exemplo. Só link e ação de formulário podem ficar com o `#` do modelo. Foto de pessoa que veio no modelo só fica com o ok explícito da pessoa; sem ele, entra um espaço reservado neutro.
- **Sem a resposta, não invente.** Link de checkout, de grupo, ação do formulário, data: o que faltar fica como marcador ou `#` e entra na lista do fim.
- **Troque só o que está marcado.** Texto dentro do elemento; `href`, `src` e `action` no atributo; cor na linha do CSS que tem a marca. Estrutura, classes, animações e scripts do modelo ficam como estão. Mantenha os `data-campo`: a conferência e a próxima edição dependem deles.
- **Imagens:** as da pessoa entram em `img/`, com o mesmo tamanho e proporção das que substituem (o `width` e o `height` do elemento dizem). Foto de pessoa que não existe não entra.
- **Selo de garantia é desenho.** O prazo e a frase ("7 dias", "100% do dinheiro de volta") estão numa imagem ou num `<svg>` do `index.html` e não mudam quando você troca o texto da página, e nem todo selo tem `data-campo`. O `conferir` lista os que achar. Abra cada um, diga à pessoa o que está escrito nela e pergunte se a garantia da oferta é essa. Se não for, troque a imagem, ou o texto dentro do `<svg>`, junto com o texto da página; sem desenho novo, tire o selo, com o ok dela, e deixe a garantia escrita.
- **Nada de fora que o modelo não tinha:** nenhum script, fonte, imagem ou vídeo de outro endereço. Pixel e medição só pela etapa 5, com o ok da pessoa.
- **Formulário:** o modelo não envia para lugar nenhum até o `action` ser trocado. Pergunte para onde os dados vão (a ferramenta de e-mail ou o CRM da pessoa) e avise que, sem isso, o formulário não captura.

## 4. Conferir

```sh
python3 "<F>" conferir "<pasta da página>"
```

- **Ainda com o exemplo:** troque pelo conteúdo da pessoa ou por um marcador `[...]`. Só link e ação de formulário podem ficar com o `#` do modelo. Tudo o que ficou com marcador ou `#` vai para a lista do fim.
- **Sumiram:** só pode ser seção tirada de propósito.
- **Selo desenhado:** abra cada item da lista e compare o prazo e a promessa com a garantia que a pessoa informou. Diferente, ou garantia não informada: entra na lista do fim.
- **Para onde a página manda:** confira cada link, a ação do formulário e o redirecionamento contra o que a pessoa passou.
- **PAROU (saída 1):** a página passou a carregar algo de um endereço que o modelo não tinha. **Não apague sozinho.** Se foi a pessoa que pediu (o vídeo dela em outro player, uma imagem hospedada, a medição da etapa 5), confirme com ela, registre na entrega e siga. Se ninguém pediu, tire e rode de novo.

Depois, a etapa 6 do `SKILL.md`: abra o `index.html` no navegador (direto do arquivo, sem servidor), olhe no computador e no celular, leia o console e clique em cada botão.

## 5. Entrega

Como na etapa 8, com estas diferenças:

- O `CLAUDE.md` de entrega diz de qual modelo a página veio (o nome da pasta do modelo), que os campos estão marcados com `data-campo` e que `_modelo-original/` não se publica.
- Não há `FICHAS-USADAS.md` nem `DESIGN.md`: a página não passou pelas etapas 2 e 3b. Diga isso em uma linha, sem tratar como falta.
- Liste o que ficou com o exemplo e o que falta a pessoa mandar (links, formulário, imagens).
- Liste também os marcadores `[...]` que ficaram.

## 6. Publicar (só quando a pessoa pedir)

Vale a etapa 9 do `SKILL.md` inteira (checklist, versão, o "pode publicar", conferir no ar), com uma troca: o `padrao/PUBLICAR.md` foi escrito para projeto Next.js e **os dois comandos dele não servem aqui** (não há `next build`). Para página de modelo:

1. Guarde o `CHECKLIST-PUBLICACAO.md` marcado na pasta da página, como manda a etapa 9. Ele não vai ao ar.
2. Monte a pasta que vai ao ar:
   ```sh
   python3 "<F>" preparar-publicacao "<pasta da página>"
   ```
   Ela cria `<pasta da página>/deploy/` só com o `index.html` e os arquivos da página (imagens, fontes). Ficam de fora `_modelo-original/`, `modelo.json`, o `CLAUDE.md` de entrega, o checklist e qualquer outro `.md`. `robots.txt` e `llms.txt` na raiz da pasta da página vão junto. Arquivo de outro tipo (PDF, planilha, zip) fica de fora e aparece numa lista com `?`: pergunte à pessoa se é para ir ao ar e, se for, copie para dentro de `deploy/`. Leia a lista que o comando imprime e confira.
3. Com o "pode publicar" da pessoa, publique **a pasta `deploy/`**, nunca a pasta da página:
   ```sh
   cd "<pasta da página>"
   npx wrangler@3 pages deploy deploy --project-name NOME-DO-PROJETO --branch main --commit-dirty=true
   ```
   O resto (primeira vez no Cloudflare, domínio) segue o `padrao/PUBLICAR.md`.
4. Editou a página depois? Rode o `preparar-publicacao` de novo antes de publicar: a `deploy/` é refeita do zero.
