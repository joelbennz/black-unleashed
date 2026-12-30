# Vídeo: a pasta de mídia e os bancos de mídia

> **Resumo:** Os arquivos pesados (vídeos, áudios, imagens grandes) não ficam na pasta do BLACK UNLEASHED. Ficam na pasta de mídia, que mora ao lado dela e repete os mesmos caminhos. O banco de mídia essencial do editor de vídeo é baixado pela própria instalação.
> Este arquivo responde "onde coloco o vídeo para editar?", "onde foi parar o vídeo pronto?", "o que é a pasta com -Midia no nome?", "o banco de mídia vem na instalação?", "o banco de mídia não foi achado", "a conferência mostra o editor de vídeo como aviso" e "o Claude faz vídeo em 3D?".

**Importante para quem atende:** esta base ainda não traz o passo a passo da edição de vídeo. Dúvida ou erro durante uma edição vai para o suporte humano, com as informações do fim deste arquivo.

## A pasta de mídia

A instalação cria uma pasta **ao lado** da pasta do BLACK UNLEASHED (que o Claude chama de "cofre"), com o mesmo nome e `-Midia` no fim. Exemplo: se a sua pasta se chama `BLACK-UNLEASHED`, a de mídia se chama `BLACK-UNLEASHED-Midia`.

- A pasta do BLACK UNLEASHED fica só com texto, leve. Vídeo nunca fica nela.
- A pasta de mídia **espelha** a pasta do BLACK UNLEASHED: a mídia de uma peça mora no mesmo caminho do arquivo da peça, sem o `.md` no fim. Achou um, achou o outro.
- No aplicativo do Claude você escolhe só a pasta do BLACK UNLEASHED. A de mídia entra sozinha.
- O endereço da pasta de mídia está no arquivo `CLAUDE.local.md`, dentro da pasta do BLACK UNLEASHED.

### O que há dentro dela

```
BLACK-UNLEASHED-Midia/
├── 00-Entrada/       ← você joga aqui; o Claude arruma
├── 02-Projetos/
│   └── <Negocio>/
│       ├── Marca/    ← logo, fontes, arquivos de marca
│       └── <projeto>/4-Entregas/<tipo>/<AAAA-MM-DD-assunto>/
│           ├── bruto/      ← a gravação original
│           ├── trabalho/   ← as versões intermediárias
│           └── final/      ← só o que vai ao ar
├── Bancos/           ← os bancos de mídia do editor
├── _Arquivo/
└── _Sistema/         ← código de página, coletas e arquivos de apoio
```

### As regras da pasta de mídia

1. **Você só joga na `00-Entrada`.** Um arquivo por vídeo ou áudio, com nome que diga o que é. Organizar é trabalho do Claude: ele leva cada arquivo para a pasta da peça. Se não souber de qual peça é, ele pergunta.
2. **Cada peça tem três pastas:** `bruto/` (a gravação original), `trabalho/` (as versões) e `final/` (o que vai ao ar).
3. **As versões ficam em `trabalho/`.** Cada versão sai com um número no fim do nome (`-v001`, `-v002`, `-v003`). A anterior fica guardada.
4. **Em `final/` entra só a versão que você aprovou,** com o formato no nome (por exemplo `<assunto>-9x16.mp4`).
5. **O vídeo original nunca é alterado.**
6. **`Bancos/` guarda só o que se reutiliza.** Gravação de uma peça nunca vai para lá.

### Pasta em Google Drive, iCloud, OneDrive ou Dropbox

O editor de vídeo precisa dos arquivos no computador. Se as pastas ficam na nuvem, há dois caminhos:

- deixar a pasta do BLACK UNLEASHED e a pasta de mídia como "disponível offline"; ou
- mover as duas para fora da nuvem. Depois de mover, abra o Claude na pasta nova e diga "confere a instalação".

## Como colocar um vídeo para editar

1. Passe o vídeo (ou o áudio) para o computador.
2. Coloque o arquivo na `00-Entrada` da pasta de mídia.
3. No pedido, diga o nome do arquivo, que ele está na Entrada da mídia e de qual projeto é.

Os pedidos prontos de edição estão dentro da pasta do BLACK UNLEASHED, em `00-Comece-Aqui/03-Como-Pedir.md`, na parte de edição de vídeo.

### Trazer o vídeo do celular

- iPhone para Mac: AirDrop.
- Qualquer celular: cabo USB, ou um serviço de nuvem baixando o arquivo **original**.
- Evite mandar pelo WhatsApp: ele comprime o vídeo.

## Os bancos de mídia

O banco de mídia são os sons, as trilhas, os objetos, as transições, as sobreposições, as molduras, as texturas e os ajustes de cor que o editor de vídeo usa. Ele **não vem no zip** da instalação.

- **Banco essencial:** a instalação baixa sozinha, logo depois de preparar o editor de vídeo. São cerca de 560 MB, baixados do repositório do BLACK UNLEASHED com a sua conta do GitHub. Ele traz as trilhas, os efeitos sonoros, os objetos e as fontes, mais as transições, as sobreposições, as molduras, as texturas e os ajustes de cor: uma seleção de cada família.
- **O resto do banco:** no Edit Unleashed, a peça que faltar baixa sozinha quando a pessoa a escolhe. O editor de vídeo usa só o que está no computador. Quem quer mais variedade diz ao Claude **"baixa o banco de mídia completo"**. O Claude mostra o tamanho e o espaço livre necessário antes: só o que falta ou, quando falta muito, o pacote inteiro, de cerca de 1 GB. O banco completo traz todos os efeitos sonoros, transições, sobreposições, molduras, texturas e ajustes de cor. **Não traz** boa parte dos ícones 3D nem algumas trilhas: essas o Edit Unleashed baixa uma a uma. Quem instalou antes da 10.16.0 atualiza primeiro; para quem tem o banco anterior, esse pedido também atualiza o banco: as peças novas entram no lugar das antigas, que saem do computador e não voltam. Pede uns 3 GB livres.
- **Onde ele fica:** em `Bancos/Banco-Estudio`, dentro da pasta de mídia. Quem instalou antes da versão 10.16.0 pode ter também a pasta `Bancos/Banco-Premium`: ela continua funcionando, e dizer ao Claude "troca as peças antigas do banco de mídia" põe as novas e tira do computador as antigas que elas substituem. Essa atualização do banco baixa cerca de 1 GB, pede uns 3 GB livres, e as antigas não voltam, nem desfazendo a atualização do BLACK UNLEASHED. Saem também as fichas de página das versões 6 e 7, que o produto não usa mais. O que a pessoa mudou ou pôs nessas pastas fica, e os vídeos prontos não são tocados.
- **Peças que ficaram melhores numa versão nova:** o Claude oferece a atualização do banco de mídia no fim da atualização do BLACK UNLEASHED; o pedido é o mesmo, "troca as peças antigas do banco de mídia". O projeto passa a usar a versão melhor sozinho. A partir da 10.16.2, quem já tem o banco renovado baixa só as peças que mudaram: quem vem da 10.16.1, cerca de 2 MB (41 MB com o banco completo); quem vem da 10.16.0, cerca de 84 MB (294 MB com o completo). O Claude mostra o tamanho antes e só atualiza com o ok da pessoa. Se a internet cair, basta pedir de novo: ele continua de onde parou. A partir da 10.17.1, também vale pedir "atualiza o banco de mídia".
- **Não baixou na instalação** (a internet caiu, por exemplo)? Diga ao Claude: **"baixa o banco de mídia"**. Ele continua de onde parou. Pasta de banco que já existe não é tocada.
- **Pacotes maiores da área de membros:** são do banco anterior e não fazem mais falta. As sobreposições, as texturas e os sons de acabamento já vêm no banco essencial.
- **A pasta `catalogo` fica direto dentro dela:** `Bancos/Banco-Estudio/catalogo`, sem outra pasta no meio do caminho.
- **Não precisa configurar nada.** O editor acha o banco sozinho.
- **Como conferir:** abra o Claude na pasta do BLACK UNLEASHED e diga "confere a instalação". O esperado é o banco de mídia aparecer como `ok`. Se aparecer a linha "Banco de mídia de uma versão anterior", é só informação, não é erro: a edição funciona, e "troca as peças antigas do banco de mídia" põe as novas.

Sem o banco de mídia, o editor para na primeira edição.

## Imagem e vídeo em 3D

A partir da versão 10.20.0, o Claude faz imagem e vídeo em 3D no seu computador, sem gastar crédito de geração. Você descreve, aprova os quadros e recebe o vídeo pronto. Quem está numa versão anterior atualiza primeiro: "atualiza a agência".

- **O que dá para fazer:** o seu produto girando ou se abrindo em partes, comida servida num pote e logotipo em 3D. No Edit Unleashed online, seis efeitos novos: letras que caem, celular com cartões, gráfico que cresce, mascote em desenho, fundo em laço e selo por cima da gravação.
- **Como pedir:** "faz o meu produto girando em 3D, num vídeo para Reels".
- **O que é o Blender?** É o programa gratuito que monta a cena. A pessoa instala uma vez e não precisa aprender a usar nem deixar aberto. Ele ocupa perto de 1 GB; reserve 2 GB.
- **Em qual computador funciona?** Windows com 8 GB de memória e placa de vídeo com OpenGL 4.3 (as anteriores a 2014, mais ou menos, ficam de fora). Mac com chip Apple, do M1 em diante: menu Apple, **Sobre este Mac**. O Claude confere o computador antes de começar.
- **Como instalar o Blender:** abra `blender.org/download`. No Windows, baixe, abra o arquivo e avance até o fim. No Mac, baixe a versão para Apple Silicon, arraste o Blender para a pasta Aplicativos, abra uma vez, confirme o aviso do Mac e feche. Depois, diga ao Claude: "instalei".
- **Quanto demora?** Um vídeo de 5 segundos leva de 12 a 30 minutos num notebook comum. Os seis efeitos do Edit Unleashed ficam prontos em poucos minutos. O Claude diz o tempo antes de começar.
- **Objeto para fabricar** (expositor, embalagem, suporte ou brinde): o Claude faz as perguntas, escreve o pedido para o Claude 3D Builds, uma área do claude.ai ainda em teste, e confere com você o que voltou. Precisa do plano Pro, Max ou Ultra do Claude.
- **De quem são os vídeos?** Os vídeos e as imagens que você faz são seus.

## O ambiente do editor de vídeo

Além do banco, o editor precisa de um ambiente próprio (programas de apoio), que também não vem no zip.

- A instalação prepara esse ambiente sempre, sem perguntar. Ele baixa uns 400 MB e leva de 3 a 8 minutos.
- Se essa parte falhar duas vezes, a instalação segue, e a conferência mostra o item "Editor de vídeo preparado" como aviso. Aviso não impede o uso do resto.
- Viu esse aviso na conferência, ou instalou antes da versão 10.2.4? Peça ao Claude para preparar o editor de vídeo.

## Problemas

### "O editor não achou o banco de mídia" ou a conferência mostra o banco como aviso

1. Está numa versão anterior à 10.16.0, ou apareceu "o banco essencial ainda não está publicado no repositório"? Atualize primeiro ("tem atualização?"): essa versão procura o banco anterior, que não se baixa mais.
2. Peça ao Claude: "baixa o banco de mídia". Ele baixa o banco essencial e, se o download já tinha começado, continua de onde parou.
3. Diga "confere a instalação" e veja se o item passou.
4. Se você colocou um pacote à mão, confira o lugar: `Bancos/Banco-Estudio`, dentro da pasta de mídia, com a pasta `catalogo` direto dentro.
5. Não passou: suporte humano, com o print da conferência.

### A conferência mostra "Editor de vídeo preparado" como aviso

Peça ao Claude para preparar o editor de vídeo. Ele baixa uns 400 MB e leva de 3 a 8 minutos. Depois diga "confere a instalação".

### "Não acho a pasta de mídia"

Ela fica ao lado da pasta do BLACK UNLEASHED, com o mesmo nome e `-Midia` no fim. O endereço exato está no arquivo `CLAUDE.local.md`. Se você moveu a pasta do BLACK UNLEASHED de lugar, abra o Claude na pasta nova e diga "confere a instalação".

### "O Claude não consegue ler a pasta de mídia" (leituras fora das pastas de trabalho bloqueadas)

**Sintoma:** o Claude diz que não pode ler a pasta de mídia (`BLACK-UNLEASHED-Midia`) porque as leituras fora das pastas de trabalho estão bloqueadas. O `/add-dir` não resolve de vez, mesmo reiniciando.

**Causa:** a opção `blockReadsOutsideWorkingDirectories` está ligada na configuração geral do Claude Code da pessoa (`~/.claude/settings.json`; no Windows, `C:\Users\<usuário>\.claude\settings.json`). Ela não vem do BLACK UNLEASHED: costuma ser gravada quando, no terminal, a pessoa responde "No, and block reads outside the working directories from now on". Com ela ligada, a pasta liberada no `.claude/settings.local.json` do cofre não vale, porque o cofre não é um repositório git.

**Saída (uma das duas, e depois fechar e abrir o Claude Code):**
1. Pedir ao Claude para tirar a linha `"blockReadsOutsideWorkingDirectories": true` (ou trocar para `false`) nesse arquivo geral.
2. Para manter a proteção: pedir ao Claude para pôr a pasta de mídia em `"permissions": { "additionalDirectories": ["<caminho da pasta de mídia>"] }` nesse mesmo arquivo geral (não no do cofre).

**Da versão 10.14.2 em diante**, o próprio Claude percebe a trava: ao pedir **"confere a instalação"**, ele mostra o caso e oferece liberar só as pastas do BLACK UNLEASHED (o recomendado) ou tirar a trava, guardando uma cópia da configuração antes. A instalação e as atualizações seguintes também oferecem. Quem está em versão anterior usa as duas saídas acima.

Se continuar bloqueado, peça um print da mensagem e encaminhe ao suporte humano.

### "Coloquei o vídeo e o Claude não achou"

Confira se o arquivo está na `00-Entrada` da **pasta de mídia** (não na `00-Entrada` da pasta do BLACK UNLEASHED) e diga o nome exato do arquivo no pedido.

### "Onde está o vídeo pronto?"

Na pasta da peça, dentro da pasta de mídia: as versões em `trabalho/` e a aprovada em `final/`. O arquivo da peça, em `4-Entregas/`, traz o caminho na linha `midia:` do cabeçalho.

### O Obsidian ficou lento

Pode haver vídeo ou arquivo grande dentro da pasta do BLACK UNLEASHED. Peça `/arrumar-cofre`: ele mostra o que está fora do lugar e só move com o seu ok.

### "O editor disse que uma peça não está instalada" (trilha, som, ícone, textura)

O banco deste computador pode não ter uma peça que o editor conhece, porque a instalação traz só uma seleção de cada família, ou porque o banco é de uma versão anterior. A partir da versão 10.4.0, quando o pedido usa uma peça que falta, o Edit Unleashed baixa sozinho só essa peça, na hora de montar a prévia, com o login do GitHub que a instalação já fez. Não existe chave para definir. O outro editor (`estudio-video`) usa só o que está no computador: nele, a saída é "baixa o banco de mídia completo", que resolve sons, transições, molduras e texturas; para um ícone ou uma trilha que não venha nele, aceitar a peça parecida.

Se o download não der certo, o Claude diz o motivo em uma linha e oferece uma peça parecida que já está instalada. As duas saídas funcionam: aceitar a parecida ou seguir sem a peça.

- Está numa versão anterior à 10.16.0, ou apareceu "Esta peça não está disponível para baixar agora"? Atualize ("tem atualização?") e aceite a atualização do banco de mídia que o Claude oferece no fim. O banco foi renovado nessa versão, e as peças antigas não se baixam mais: o projeto passa a usar a nova sozinho.
- Já atualizou e a peça continua faltando? Som, transição, moldura ou textura: "baixa o banco de mídia completo". Ícone ou trilha: aceitar a parecida ou mandar ao suporte humano, com o nome da peça. Não mande baixar o banco completo por causa de um ícone: ele pode não estar lá.
- Se o Claude falar em "chave", "token" ou em definir algo no Terminal para baixar a peça, a versão está desatualizada: atualize. Não existe chave para o aluno.
- Algumas trilhas do catálogo ainda não estão disponíveis para download. Nesse caso, o Claude oferece outra.

### "O Claude avisou que falta o modelo de recorte" (texto atrás da pessoa)

Quando o vídeo pede texto atrás da pessoa e o modelo de recorte ainda não está no computador, o Claude avisa antes de montar e oferece baixar. São uns 105 MB, uma vez só. Aceite: sem ele, o recorte da pessoa sai pior.

### "Instalei o Blender e o Claude não acha"

Diga ao Claude onde o programa está. No Windows: botão direito no atalho do Blender, **Abrir local do arquivo**, e copie o caminho. O Claude guarda o caminho e não pergunta de novo. Se continuar, mande o print ao suporte humano.

### As prévias do catálogo do Edit Unleashed ficam cinzas ou pretas

O catálogo visual do Edit Unleashed (`01-Base/Cardapio/EditUnleashed.html`) abre, mas as imagens e os vídeos de amostra das peças ficam cinzas ou pretos, e o navegador mostra erros 404. É uma falha conhecida: as prévias do catálogo ainda não vêm na instalação (os sons de amostra também não). A correção depende de publicar o pacote de prévias e ainda não tem data.

- **Não impede editar.** Na aba Code, com a pasta do BLACK UNLEASHED escolhida, peça a edição e diga o nome ou o código da peça que aparece no catálogo.
- **Não rode o "gerar"** para tentar criar as prévias.
- Não adianta servir a página por um servidor local nem procurar a pasta das prévias: ela não está no computador.

### Erro durante a edição de vídeo

Não tente consertar por conta própria. Mande ao suporte humano o que está na lista abaixo.

## O que mandar ao suporte em problema de vídeo

1. Mac ou Windows, e a versão do sistema.
2. A versão do BLACK UNLEASHED (a primeira linha da conferência, ao dizer "confere a instalação").
3. O pedido que você fez, copiado.
4. Print da mensagem de erro inteira.
5. O formato e o tamanho do vídeo.

---

*v2.11 · domingo 27/12/2027*
