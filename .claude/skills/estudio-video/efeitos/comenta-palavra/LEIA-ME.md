<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# comenta-palavra · O comentário sendo feito

**Saída:** sobreposição com alfa, 1080 × 1920, 30 fps. Mudo. Sem recorte. Primeiro e último quadro transparentes.

## Quando usar
CTA de anúncio e reel que leva para o direct ou para a automação de comentário ("comenta TREINO que eu te mando"). Fim do vídeo.

## O que faz
Na palavra `entra` ("comenta") sobe, sob o queixo, uma caixa de comentário de rede social **genérica** (sem logo de rede real). Na palavra `palavra` a palavra X se digita letra a letra com cursor, num ritmo irregular de gente (com semente: igual em todo render), e acelera se for preciso para acabar antes do fim da frase (`fim_frase`). O botão de enviar acende com pulso, o comentário sobe para a vaga de cima com um avatar neutro e o campo de digitar dá lugar à **resposta do perfil do cliente** (nome e foto da marca, ou a inicial na cor de destaque), que chega deslizando como notificação, com uma linha curta e um chip de link. Some tudo junto antes do fim.

## O que precisa do bruto
Espaço do queixo para baixo (caixa do rosto do `rosto.json`). Sem espaço, a caixa sobe para acima da cabeça. Sem nenhum dos dois (close colado), **o efeito não entra**: ele ainda monta no peito na escala mínima, mas avisa no console e grava `data-nao-cabe` na cena.

## Marca
Caixa em `panel` com o raio e o fio da marca, palavra digitada na fonte `titulo` em `destaque`, resposta em `apoio`, chip com fio `destaque`, avatar do perfil na cor de destaque (ou `midia.avatar`). Trocar o `marca.json` troca tudo. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC §9, viraram o bloco `precisa`)
- **Tempo:** a palavra tem que terminar de digitar antes do fim da frase dela: passe `fim_frase` e a digitação se ajusta (aviso se nem acelerando dá).
- **Espaço:** close no rosto. `checa-bruto`: médio e aberto = ENTRA · close = OLHAR · colado = FORA.
- **Texto:** só a palavra dita e a copy aprovada. Nada de contador de curtidas, nome ou logo de rede real.

## Som sugerido (o Editor põe na montagem)
tique de teclado leve em cada letra (ou um só, curto, no meio); pop no envio; "notificação" curta na resposta.

## Conferir na folha
meio da digitação · comentário postado · resposta chegando · saída (`_base/folha.py` já tem esses momentos).

## Ritmo
Os tempos de cada movimento são do Dev (não vêm do original) e ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json` depois de medir na folha. Critério do ESPEC: dá para ler, assenta sem quicar, entra na palavra. Texto sem tempo de leitura gera aviso no console.

## Como montar

```bash
python3 $S/efeitos/_base/montar.py comenta-palavra --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C07> [--de <início da cena>]
```

Copie o `parametros.json`, troque o texto de ensaio pelo da fala (o bloco `_como_preencher` explica cada campo), cole o `rosto` da cena e monte. No vídeo final entra no `direcao.py` com `clipe(..., alfa=True)`. Ensaio: `$PY _base/teste_v2lote1.py --so comenta-palavra --folha`.

## Como desligar
É uma cena: tire a linha `efeito:comenta-palavra` do plano de cenas (ou apague a pasta `compositions/<id>/` do projeto e refaça o `index.html` com o montador). Nada fica ligado fora da cena.
