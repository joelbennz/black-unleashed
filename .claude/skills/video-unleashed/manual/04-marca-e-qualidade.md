# Marca, portão de qualidade e entrega

## Antes de editar: ler a marca

1. Abre o negócio em `02-Projetos/<Negocio>/` e lê `Marca/Identidade.md`, `Marca/Ficha-DNA.md` e o `CLAUDE.md` do projecto.
2. Traduz a marca para `marca.json` na pasta da peça (`trabalho/marca.json`). Se o projecto já tem um, usa esse.
3. Sem marca nenhuma: usa o exemplo BLACK UNLEASHED (`video-unleashed/marca.exemplo.json`) e di-lo uma vez.

```json
{
  "nome": "BLACK UNLEASHED",
  "fundo": "#070708",
  "magma": "#FF2D3A",
  "texto": "#F4F3EE",
  "fonte_titulo": "Impact",
  "fonte_legenda": "Impact",
  "fonte_rotulo": "Consolas"
}
```

- `magma` é a cor de destaque (a única cor de alerta). Se a marca não tiver destaque, usa a cor principal.
- Fontes do sistema garantidas no motor: `Impact`, `Georgia`, `Arial`, `Consolas`, `Segoe UI`. Se a marca tem fonte própria, instala-a e usa o nome da família; sem ela, o fallback é o par acima.
- Nada de Montserrat/Inter nem verde de check por hábito. A marca manda.

## Zona segura e leitura

- 1080×1920: **x 140–940, y 230–1530**.
- Título no terço de cima; legenda em baixo (y ~ 1390–1415 no motor); rosto no centro, livre.
- Limites de legenda do motor: Impacto 2 palavras/13 caracteres; Editorial 3/20; Limpo 5/30. Em excesso, o portão reclama.
- Contraste: texto claro sobre fundo escuro ou preto sobre magma; nunca magenta sobre vermelho.

## O portão de qualidade (`bv.py conferir`)

Corre sozinho dentro de `estilizar` e também à mão:

```bash
python .claude/skills/video-unleashed/scripts/bv.py conferir \
  --palavras trabalho/transcricao/palavras.json --edl trabalho/edl.json \
  --ass trabalho/legenda.ass --final final/anuncio-9x16-impacto.mp4 --estilo impacto
```

Verificações automáticas:

| Verificação | Reprova quando |
|---|---|
| Formato vertical | Impacto não sai 1080×1920 (com margem de 2 px) |
| Duração final > 0 | Render vazio |
| Pausas medidas e cortadas | Duração final maior que a original ou EDL inconsistente |
| Nenhuma palavra perdida | O corte engoliu palavras |
| Negrações preservadas | `não`, `nunca`, `sem`, `nem` mudam de quantidade |
| Sincronia da última palavra | A última palavra termina depois do vídeo |
| Legenda curta e legível | Maior bloco acima do limite do estilo |
| Legenda presente | Nenhum bloco de legenda no ASS |

**Verificações humanas (também contam):**

- [ ] Abri a folha/quadros e olhei: rosto e olhos livres, legenda fora do microfone.
- [ ] Tudo o que aparece na tela foi dito ou é marca.
- [ ] Cor e letra são da marca; um estilo só (sem mistura).
- [ ] Nenhuma negação ou ressalva sumiu; pausa dramática pedida ficou.
- [ ] Som: na medida certa (Impacto 1 por peça; Editorial macio; Limpo sem som).
- [ ] Se houve cena paga: foto aprovada, dentro do teto, recibo no `trabalho/`.

## Entrega e versões

```
<media>/02-Projetos/<Negocio>/<projeto>/4-Entregas/<tipo>/<AAAA-MM-DD-assunto>/
  bruto/
  trabalho/
    corte.mp4 · legenda.ass · legenda.srt · palavras.json · edl.json
    relatorio.json · plano-de-direcao.md · marca.json · recibos/
  final/
    <assunto>-9x16-impacto.mp4
```

- O bruto nunca se altera nem se apaga.
- Só vai para `final/` o que vai ao ar. Versões anteriores ficam em `trabalho/` com nome de data/hora; nunca `v2`, `v3`, `final-final`.
- A peça em Markdown vive no projecto (`4-Entregas/<tipo>/AAAA-MM-DD-assunto.md`) com `midia:` a apontar para a pasta.
- Nome do ficheiro final: `<assunto>-<formato>-<estilo>.mp4` (`anuncio-9x16-impacto.mp4`).

## O que o motor come (e o que não come)

O `bv.py` v1.1 faz:

- transcrição com palavras no tempo (Whisper local);
- corte de pausas por onda sonora;
- legendas Impacto, Editorial e Limpo;
- animado 100% em código (Padrão e Mascote geométrico), com portão de 5 verificações (formato, duração, fala reconhecida, cenas, áudio);
- orçamento, leitura de vídeo, desmonte por números e listagem da BANCADA (`bv.py pecas`).

Não faz sozinho: recorte fino de cabelo para texto atrás da pessoa, geração de imagem/vídeo paga (isso é `video-cena-unleashed` com Higgsfield/Magnific), tradução de legendas, multigião. Quando a peça pede isso, diz na linha do "Pronto quando": foi feito à mão onde?

## Erros conhecidos

- Correr `estilizar` sem `palavras.json` quando o Whisper não está instalado: mostra o erro claro; instala o Whisper ou passa `--palavras`.
- Editar a legenda e esquecer-se do `relatorio.json`: re-renderiza para o relatório e a versão final coincidirem.
- Usar `marca.json` com números inteiros em vez de `#RRGGBB`.
- Levar o título de gancho para fora da zona segura com palavras gigantes; o motor parte sozinho, mas nomes de marca longos pedem `--titulo` curto.
- Prometer no relatório o que não foi verificado. "Não verificado" não é "aprovado".
