# Trocar e gerar imagens desta página

Este guia orienta a pessoa ou o agente de IA a substituir imagens do topo e de outras seções por fotos próprias ou imagens geradas com IA, com composição adequada ao desktop e ao mobile.

O arquivo é genérico e igual em todas as páginas que o acompanham. Os arquivos, as dimensões, as cores, os campos editáveis e o posicionamento próprios desta página devem ser identificados no `index.html` e no CSS que ele usa.

**Agente de IA:** siga as etapas abaixo. Antes de gerar, confirme o que ainda não estiver definido sobre personagem, ferramenta e direção visual. Aproveite as escolhas e autorizações já dadas na conversa; não repita perguntas respondidas. Não invente identidade, depoimento ou resultado real. Só considere a troca concluída depois de conferir a imagem aplicada à página.

## 1. Leia a página e entenda o espaço da imagem

Abra o `index.html`, os estilos relacionados e a página no navegador. Localize a seção solicitada, inclusive quando não for o topo, e identifique como a imagem funciona:

**A · Imagem integrada ao fundo.** Ocupa a seção ou parte dela, com conteúdo sobreposto. Pode ser um `background-image` no CSS ou um `<picture>` posicionado atrás do texto. Precisa reservar uma área de leitura e integrar suas bordas à seção.

**B · Imagem em bloco próprio.** Um `<img>` ou `<picture>` fica ao lado, acima ou abaixo do conteúdo: retrato, mockup, ilustração ou capa de vídeo. O texto externo não precisa ser gerado dentro da imagem. Uma mesma seção pode ser do tipo A no desktop e do tipo B no mobile.

Anote antes de gerar:

- Os arquivos em `src`, `srcset` e `url()` do CSS; procure também as versões mobile nas media queries.
- As dimensões reais dos arquivos e os atributos `width` e `height`. Confira a proporção do espaço exibido, que pode ser diferente da proporção do arquivo.
- Onde ficam título, parágrafos, formulário e botões em desktop, tablet e celular.
- A largura e a altura da seção com o conteúdo real, seu fundo e o espaço disponível para a pessoa ou objeto.
- Os pontos de troca de imagem, `object-fit`, `object-position`, `background-size`, `background-position`, máscaras e degradês existentes.
- Os atributos `data-campo` que precisam ser preservados.

Diga brevemente qual composição encontrou e quais versões serão necessárias. Não trate o enquadramento antigo como correto se ele já corta a pessoa ou deixa o texto sobre o rosto.

### Deixe a orientação de troca junto de cada imagem personalizável no HTML

Ao montar ou revisar a página, rastreie **todas as seções**, não apenas a primeira. Identifique imagens que o usuário precisará adaptar: hero, especialista, professores, equipe, avatares ilustrativos, capas, mockups, produto e marca. Inclua imagens em `picture`, versões em `source`, fundos no CSS e SVGs que representem conteúdo personalizável.

Insira um comentário de orientação próximo de cada imagem ou bloco que precise de troca. Para desktop/mobile do mesmo bloco, um comentário pode cobrir os dois arquivos. Para um asset repetido, indique que a troca deve alcançar todas as ocorrências; grupos puramente repetitivos podem ter uma orientação conjunta. Não marque ícones funcionais, texturas e elementos decorativos genéricos como se precisassem obrigatoriamente de substituição.

O comentário deve identificar a função da imagem, os arquivos e versões envolvidos, apontar para `gerar-imagens.md` desta pasta e orientar a preservar proporção, campos editáveis e comportamento responsivo. Diferencie uma sugestão de personalização de uma troca obrigatória de conteúdo real da origem. Não reintroduza alertas `data-substituir` em imagens ilustrativas já aprovadas.

**Especialistas, professores e equipe também podem ser gerados ou adaptados com IA, se a pessoa quiser.** Para representar alguém real, use referências e autorização dessa pessoa, preservando sua identidade. Um personagem de catálogo só deve substituir uma pessoa real quando autorizado como ilustração, sem assumir a identidade ou as credenciais dela. Remova comentários antigos que proíbam IA de forma geral e substitua perguntas obrigatórias por perguntas sobre o que ainda não estiver definido.

Exemplo de comentário; adapte a função, os arquivos e as versões à imagem real:

```html
<!-- ORIENTAÇÃO DE TROCA · Foto do especialista.
     Arquivos: img/especialista.webp e img/especialista-celular.webp.
     Para personalizar, siga gerar-imagens.md desta pasta. Pode usar foto pronta
     ou gerar/adaptar com IA, se desejar; para pessoa real, usar referência
     e autorização, preservando identidade. Confirme apenas o que ainda faltar.
     Preserve proporção, data-campo e versões desktop/mobile; confira o resultado na página. -->
```

## 2. Defina a imagem com a pessoa

Pergunte apenas o que ainda faltar para escolher entre:

1. **Gerar com IA usando uma pessoa real:** usar fotos fornecidas ou autorizadas pela pessoa.
2. **Gerar com IA sem pessoa:** cenário, objeto, mockup ou ilustração.
3. **Usar uma foto própria pronta:** ajustar o arquivo sem gerar uma nova imagem.
4. **Usar um personagem ilustrativo de catálogo:** somente quando solicitado ou autorizado, com direito de uso compatível. Não apresente esse personagem como um especialista ou cliente real.

Para uma pessoa real, peça uma ou mais fotos com rosto nítido, boa luz, de frente ou levemente de lado, e confirmação de autorização de uso. Sem referência, não invente o rosto de uma pessoa real. Confirme roupa, pose e expressão quando isso não estiver definido. Para personagem de catálogo autorizado, use a referência desse personagem e preserve sua identidade nas versões.

Defina também o tema, o ambiente, a sensação desejada e as cores. A imagem não precisa repetir a paleta da página: use a direção pedida. Se a pessoa delegar essas escolhas, proponha uma solução coerente com o conteúdo e prossiga dentro dessa autorização.

## 3. Confira a ferramenta e prepare a geração

Identifique qual gerador será usado e se está integrado ao agente. Não pergunte novamente quando isso já estiver estabelecido.

- **Ferramenta integrada:** confira saldo e custo de cada geração e informe antes de executar. Considere desktop e mobile no total. Se o plano bloquear a configuração, explique e ofereça uma alternativa com o custo dela; não troque por uma opção mais cara sem autorização.
- **Ferramenta não integrada:** entregue prompts completos para copiar, um por versão, indicando exatamente quais referências anexar e a função de cada uma. Depois que a pessoa enviar os resultados, confira as imagens antes de aplicar.
- **Foto pronta:** avalie se há resolução e espaço suficientes para o layout. Se não houver, explique a limitação antes de cortar elementos importantes.

Separe a função de cada referência: identidade, composição, cenário, luz ou estilo. Uma referência de rosto não obriga copiar o fundo ou o enquadramento dela.

Verifique os formatos aceitos pelo gerador. Se ele alterar a proporção ou as dimensões pedidas, informe e reavalie a composição. Não estique a imagem nem faça um recorte que elimine os respiros para encaixá-la.

## 4. Planeje as dimensões e as duas composições

Use o espaço real da seção como referência. Estes valores são pontos de partida, não tamanhos obrigatórios:

| Aplicação | Proporção inicial | Exemplo |
|---|---|---|
| Fundo panorâmico no desktop | 2,4:1 a 2,8:1 | 2560 × 1080, aproximadamente 2,37:1, ou 2048 × 800 |
| Imagem mobile em bloco próprio | 1,2:1 a 1,5:1 | 1440 × 1080, ou 4:3 |
| Fundo cobrindo toda a seção mobile | Conforme imagem, texto e espaçamentos | Medir a seção antes de definir |
| Retrato, mockup ou capa de vídeo | Conforme o bloco existente e o pedido | 4:5, 4:3 ou 16:9 |

Mobile não significa necessariamente imagem vertical: um bloco visual abaixo do texto pode funcionar melhor em 4:3. Um fundo que cobre texto e imagem exige outra altura.

**Se a pessoa mudar de posição, de escala ou de relação com o texto entre desktop e mobile, gere duas imagens distintas.** A segunda é uma nova composição da mesma pessoa, no mesmo ambiente e com luz coerente; não é apenas o desktop reduzido ou recortado. Gere uma única versão somente quando ela realmente funcionar nos dois layouts ou quando o pedido limitar a entrega; avise se essa limitação impedir um bom enquadramento.

### Desktop: conteúdo e personagem com espaço próprio

- Posicione a pessoa no lado oposto ao texto. Se o texto estiver acima, planeje a pessoa abaixo e preserve a região de leitura superior.
- Reserve cerca de **45% a 55% da largura** para o conteúdo quando ele ocupar uma lateral. Essa área deve ter pouco detalhe, contraste adequado e nenhum rosto, mão ou objeto importante.
- Separe a **silhueta inteira** da área do texto: considere cabelo, ombros, braços e acessórios, não apenas o centro do rosto.
- Mantenha **8% a 15% acima da cabeça** e **5% a 10% nas laterais dos elementos essenciais**. Para evitar que a pessoa pareça colada à ponta, pode ser necessário pedir **10% a 15% de margem externa**, considerando o enquadramento e a aplicação na página.
- Peça margens concretas no prompt. Exemplo: “texto na metade esquerda, pessoa no terço direito, ombro direito terminando antes dos últimos 12% da imagem”. Não escreva só “pessoa à direita”: isso pode colocá-la encostada à borda.
- Não aumente o rosto até perder o espaço do texto. Evite cortes em articulações e tangências entre ombro e borda; cortes no corpo devem parecer intencionais.

### Mobile: composição própria conforme a ordem do conteúdo

- Se a imagem ficar **abaixo do texto**, centralize a pessoa no bloco visual, com rosto legível, ombros preservados e respiro acima e dos lados. Não reserve uma grande área lateral vazia como no desktop.
- Se ficar **acima do texto**, planeje a transição inferior para o conteúdo e a altura do bloco sem cortar a cabeça.
- Se o texto ficar **sobre a imagem**, reserve uma região simples e com contraste adequado na posição real do conteúdo. Não coloque o rosto atrás dele.
- Reduza detalhes secundários e mantenha identidade, ambiente e iluminação coerentes com a versão desktop.
- Confira também o tablet: ele pode usar a composição mobile inteira, em vez de um desktop estreito que corta a pessoa.

## 5. Faça cenário, luz e bordas trabalharem com a página

O cenário deve contextualizar a pessoa e sustentar a leitura. Quando o pedido for um retrato natural, um escritório ou estúdio com **fundo sutilmente desfocado**, poucos elementos e luz suave pode funcionar bem. Isso é uma opção, não uma obrigação para todo nicho.

- Mantenha a pessoa nítida, com pele natural e luz compatível com a do ambiente. Evite aparência de recorte colado, iluminação artificial exagerada ou efeitos não pedidos.
- Concentre os detalhes longe do texto. Na área de leitura, reduza contraste e textura sem transformar obrigatoriamente tudo em fundo preto ou branco chapado.
- Faça a transição entre ambiente e área de leitura de forma gradual. As bordas devem se aproximar da cor da seção quando necessário.
- Em seção clara, transicione para um tom claro compatível; em seção escura, para o tom escuro correspondente. Não escureça automaticamente toda imagem.
- Evite faixas brancas, retângulos aparentes e mudanças bruscas entre o bloco do texto e a imagem mobile.
- Se usar máscara ou degradê no CSS, não esconda rosto, cabelo, mãos ou partes importantes da roupa. Não use efeitos para disfarçar um enquadramento incorreto.
- Não gere texto, logo, botão, interface ou marca d'água, salvo solicitação explícita. O conteúdo editável continua no HTML.

**Mockups sem fundo:** quando solicitado, entregue transparência real no canal alfa. Fundo preto, branco ou desenho de quadriculado não são transparência. Preserve as telas e os detalhes do objeto ao remover o cenário.

## 6. Escreva um prompt completo para cada versão

Substitua todos os colchetes. Use a mesma orientação ao gerar diretamente ou ao entregar o prompt à pessoa. Inclua o papel das referências e as áreas seguras em cada prompt; não dependa de o gerador lembrar a geração anterior.

### Modelo para desktop com texto em uma lateral

> Imagem de fundo para seção de site, [largura × altura e proporção medidas no layout]. Use [referência] somente para preservar [identidade: rosto, idade, cabelo, barba e proporções]. Mantenha [roupa, pose e expressão combinadas].
> O texto ficará na [esquerda/direita], ocupando aproximadamente [45% a 55%] da largura. Essa região tem fundo [cor e luminosidade compatíveis], pouco detalhe e nenhum elemento importante. A pessoa fica no lado oposto, com separação clara entre a silhueta inteira e o texto.
> Deixe [8% a 15%] de respiro acima da cabeça e [margem externa definida, por exemplo 12%] entre o ombro mais próximo da borda e a lateral da imagem. Não encoste a pessoa à ponta. Preserve cabeça e ombros, sem cortes acidentais.
> Cenário: [ambiente escolhido], com [desfoque e detalhes combinados]. Luz [direção escolhida], coerente entre pessoa e ambiente, pele natural. Transição suave do cenário para a área de leitura e bordas próximas de [cor da seção]. Sem textos, logos, botões, marcas d'água ou elementos não solicitados.

### Modelo para mobile com imagem abaixo do texto

> Nova composição mobile para bloco visual de site abaixo do texto, [largura × altura e proporção, por exemplo 1440 × 1080, 4:3]. Use [referência] para a mesma identidade da versão desktop: [traços, roupa e expressão]. Preserve o mesmo ambiente e a mesma iluminação.
> Pessoa centralizada, enquadramento [peito/meio corpo], rosto legível, ombros inteiros com margem lateral [definida] e [8% a 15%] de respiro acima da cabeça. Não copie a área lateral vazia do desktop e não recorte a composição desktop.
> Cenário [ambiente escolhido], sutilmente desfocado, com poucos detalhes. A borda superior deve integrar-se suavemente a [cor do bloco de texto acima], sem faixa ou mudança brusca de luminosidade. Preserve o rosto fora da transição. Sem textos, logos, botões, marcas d'água ou elementos não solicitados.

Se o texto estiver acima ou sobre a imagem de outra forma, adapte explicitamente a área livre, a direção da transição e o enquadramento. Para imagem sem pessoa, retire as instruções de identidade e descreva o objeto, o espaço dele e o cenário. Para foto pronta, não gere: aplique os ajustes combinados.

## 7. Aplique sem perder a composição

1. Veja o resultado gerado antes de usá-lo. Confira identidade, anatomia, margem externa, área de leitura e cenário. Se faltar respiro, corrija a geração; não aceite só porque ela terminou.
2. Salve em **`.webp` dentro de `img/`**, com os nomes já usados ou nomes descritivos em português. Preserve a proporção, a qualidade e a transparência quando houver. Evite ampliar uma imagem pequena para simular resolução.
3. Preserve a versão anterior na Lixeira ou em uma cópia de segurança fora dos arquivos entregues. Não deixe a página apontando para URLs temporárias do gerador.
4. Atualize `src`, `srcset` ou `url()` e as dimensões reais. Preserve `data-campo`; se o projeto tiver um catálogo desses campos, atualize-o quando adicionar campos novos.
5. Com duas versões, prefira um `<picture>` com seleção por media query e um `data-campo` em cada versão. Respeite o breakpoint do projeto; o exemplo abaixo não impõe 1023 px a toda página.

```html
<picture class="imagem-secao">
    <source media="(max-width: 1023px)"
            srcset="img/fundo-celular.webp" width="1440" height="1080"
            data-campo="secao_imagem_celular">
    <img src="img/fundo.webp" width="2560" height="1080"
         alt="" loading="lazy" data-campo="secao_imagem">
</picture>
```

Use `alt` descritivo quando a imagem transmitir conteúdo; use vazio se for apenas decorativa. Para imagem principal no topo, avalie carregamento prioritário em vez de `loading="lazy"`.

**Cuidado com o CSS:** `cover` preenche o bloco cortando a imagem quando as proporções diferem. Ajuste `object-position` ou `background-position` e confira o resultado, mas não suponha que isso cria margem inexistente. Se preservar todo o enquadramento for essencial, prefira uma imagem no fluxo com `width: 100%` e `height: auto`, ou reveja a proporção do bloco. No desktop, uma imagem pode ficar atrás do conteúdo sem ser ampliada até cortar os ombros. No mobile, um bloco de imagem abaixo do texto costuma preservar melhor a composição do que um fundo com espaço reservado por padding fixo.

Não distorça a pessoa com largura e altura incompatíveis. Não mude a ordem do conteúdo nem cubra botões e formulários para acomodar a imagem.

## 8. Confira a página pronta e corrija o que faltar

Abra a página com imagens carregadas, de preferência em uma prévia local quando disponível. Confira **360, 768, 1024 e 1440 px**, além das larguras imediatamente antes e depois da troca entre desktop e mobile. Inclua 1200 px quando houver texto ou formulário ao lado da pessoa; teste telas maiores se a seção se expandir nelas.

- A imagem correta aparece em cada versão, sem arquivo quebrado ou versão antiga em cache?
- Cabeça, ombros, mãos e objetos importantes estão preservados? Há respiro real entre silhueta e bordas?
- O rosto tem boa escala, sem ficar enorme no desktop ou pequeno demais no celular?
- Texto, formulário e botões continuam legíveis, sem sobrepor rosto ou objetos?
- O fundo tem pouca complexidade na área de leitura e o desfoque ajuda a hierarquia?
- As bordas e a transição mobile se integram à seção, sem faixas ou retângulos aparentes?
- As duas versões mantêm a mesma identidade e funcionam como composições próprias?
- O layout respeita a proporção, não cria espaços vazios exagerados e não rola para os lados?
- Se foi pedido fundo removido, o arquivo tem transparência real e o CSS não acrescenta um retângulo ou sombra indesejada?

Se algum item falhar, ajuste o enquadramento, o CSS ou gere novamente a versão necessária e confira de novo. Informe o que foi aplicado e verificado. Se não conseguir conferir no navegador, diga essa limitação e não afirme ter validado visualmente.

Fotos de outras pessoas na página, como professor, equipe e depoimentos, também exigem referência e autorização correspondentes. Não transforme um personagem ilustrativo em evidência de um depoimento ou resultado real.
