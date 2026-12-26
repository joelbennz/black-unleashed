<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# foco-no-titulo · O foco passa da pessoa para o título

**Saída:** cena cheia 1080 × 1920 com o bruto dentro (primeiro e último quadro = bruto intocado), 30 fps. Mudo. Sem recorte.

## Quando usar
Título de capítulo, gancho com frase de efeito, "a regra número 1 é…".

## O que faz
O título aparece primeiro como manchas de luz desfocadas, como bolhas de lente, na cor do título (palavra `aparece`, ou 0,9 s antes do foco). Na palavra `foco` o foco "puxa" num movimento só, contínuo e sem pulo: o título fica nítido enquanto a pessoa e a sala desfocam juntas e puxam um pouco para o `bg` da marca. Na palavra `volta` o foco volta para a pessoa, o título se desmancha em luz de novo e as luzes somem subindo. As manchas são sorteadas com semente fixa: o desenho é o mesmo em toda rodada.

## O que precisa do bruto
A caixa do rosto da cena (`rosto.json`). O título vai para a faixa maior fora do rosto (acima da cabeça ou abaixo do queixo, dentro da zona segura), ou para onde a cena mandar (`lugar` ou `area`). Sem recorte, porque a pessoa e a sala desfocam juntas. Qualquer câmera.

## Marca
Título em `titulo` (família, peso, espaçamento e entrelinha da marca) na cor `ink` ou `destaque` (`cor`), com o brilho da marca. Manchas de luz na cor do título; escurecimento em `bg`. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC §24, viraram o bloco `precisa`)
- **Espaço:** com o rosto ocupando a tela não há onde pôr o título. O efeito avisa no console quando o corpo do título cai abaixo de 72 px. `checa-bruto`: aberto e médio = ENTRA · close = OLHAR · colado = FORA.
- **Tempo:** o título tem de ficar nítido o bastante para ser lido uma vez. Aviso no console se o tempo entre o foco pronto e a volta for menor que a leitura (0,5 s + 0,3 s por palavra).
- Até 5 palavras (aviso se passar). Quebra sozinho em 2 linhas equilibradas.

## Som sugerido (o Editor põe na montagem)
um "shimmer" leve nas luzes; um whoosh grave e suave na troca de foco; o mesmo, ao contrário, na volta.

## Conferir na folha
título desfocado (luzes) · foco no título · volta (desmanchando).

## Ritmo
Os tempos são do Dev (não vêm do original) e ficam no objeto `RITMO` (`acende`, `puxa`, `solta`, `some`, `desfoque_titulo`). A cena ajusta com `ritmo`. `desfoque` (pessoa) e `escurece` ficam no `parametros.json`.

## Como montar

```bash
python3 $S/efeitos/_base/montar.py foco-no-titulo --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C02> [--de <início da cena>]
```

Ensaio: `$PY _base/teste_lote3.py --folha`.

## Como desligar
É uma cena: tire a linha `efeito:foco-no-titulo` do plano de cenas (ou apague a pasta `compositions/<id>/` do projeto e refaça o `index.html` com o montador).
