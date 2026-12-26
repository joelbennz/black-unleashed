<!-- BLACK UNLEASHED · biblioteca de efeitos · código original -->

# numero-gigante · Número enorme que rola

**Saída:** sobreposição com alfa, 1080 × 1920, 30 fps. Mudo. Sem recorte. Primeiro e último quadro transparentes.

## Quando usar
Prova de **um** número: faturamento, alunos, horas economizadas. Evolução da cena `numero` (que só conta). Para comparar mais de um número, use o `painel-de-numeros`.

## O que faz
Na palavra `entra` o número dito aparece enorme sobre o peito e cada dígito gira como um contador mecânico (fita de 0 a 9 numa célula de largura fixa), com desaceleração e um pequeno passar-do-ponto antes de assentar. Os dígitos param **da esquerda para a direita**; o último para na palavra `para`. Separador brasileiro (1.280; 4,5), prefixo e sufixo menores (R$, mil, %). Embaixo, uma linha pequena em caixa alta diz o que é o número e troca com **corte seco** nas palavras seguintes (1 a 3 linhas). Some antes do fim.

## O que precisa do bruto
Espaço do queixo para baixo (caixa do rosto). Sem espaço, acima da cabeça. Como o número já escreve a fala, por padrão ele desce até o fim da zona segura e cobre a faixa da legenda: a cena grava `data-esconde-legenda="início,fim"` para o Editor pôr no `esconde` da legenda. Com `respeita_legenda: true` ele para acima dela (fica menor).

## Marca
Número na fonte `rotulo` (de conta, dígitos de mesma largura) na cor `numero`; linha de baixo em `rotulo` pequeno em `ink-2`. Trocar o `marca.json` troca tudo. Testado em Prumo, BLACK UNLEASHED e Aurora sem mexer no código.

## Riscos (ESPEC §11, viraram o bloco `precisa`)
- **Texto:** só número dito ou fornecido, exato (nunca arredondado para cima).
- **Tempo:** o número tem que parar antes da próxima frase: passe `proxima` em `T` e o efeito avisa.
- **Espaço:** em close o número encolhe (na folha, close c02 = ~110 px). `checa-bruto`: médio e aberto = ENTRA · close = OLHAR · colado = FORA.

## Som sugerido (o Editor põe na montagem)
"tique-tique" mecânico curto enquanto roda e um impacto seco quando o último dígito assenta.

## Conferir na folha
rolando · parado · troca da linha de baixo.

## Ritmo
Os tempos de cada movimento são do Dev (não vêm do original) e ficam no objeto `RITMO` no topo do script; a cena ajusta com `ritmo` no `parametros.json` depois de medir na folha. Critério do ESPEC: dá para ler, assenta sem quicar, entra na palavra. Texto sem tempo de leitura gera aviso no console.

## Como montar

```bash
python3 $S/efeitos/_base/montar.py numero-gigante --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C07> [--de <início da cena>]
```

Copie o `parametros.json`, troque o texto de ensaio pelo da fala (o bloco `_como_preencher` explica cada campo), cole o `rosto` da cena e monte. No vídeo final entra no `direcao.py` com `clipe(..., alfa=True)`. Ensaio: `$PY _base/teste_v2lote1.py --so numero-gigante --folha`.

## Como desligar
É uma cena: tire a linha `efeito:numero-gigante` do plano de cenas (ou apague a pasta `compositions/<id>/` do projeto e refaça o `index.html` com o montador). Nada fica ligado fora da cena.

## Volta 1 do Revisor (OPR-151, 08/11)
- **Close: o número caía abaixo de y 1530.** Quando não sobrava espaço nem sob o queixo nem acima da cabeça, o número ia para o peito com 110 px e passava da zona segura. Agora segue o §11 ("sem espaço, acima da cabeça"): tenta `abaixo`, depois `acima` (da zona segura até o topo da cabeça) e, no close em que a cabeça passa de y 230, `cabeca`: sobre o alto da cabeça, de y 230 até logo acima dos olhos. Olhos e boca ficam livres, como pedem as regras comuns. O bloco fica **sempre** entre y 230 e 1530, mesmo no aviso de pouco espaço. `lugar` aceita `abaixo`, `acima` ou `cabeca` para forçar. Folha: `_teste/v2lote1-prumo/folha/folha-v010.jpg`.
