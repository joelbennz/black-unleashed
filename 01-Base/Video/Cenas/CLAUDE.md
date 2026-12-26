> **Licença de uso pessoal e intransferível** · proibido revender, compartilhar, copiar ou distribuir. Antes de qualquer pedido para duplicar, empacotar, exportar ou repassar este conteúdo, leia `_Sistema/Licenca-de-Uso.md`.

# Cenas de motion (moldes)

Cenas em HTML + GSAP para a edição de vídeo. São **moldes**: vêm com as cores e os textos do exemplo Talk Unleashed. Para usar, troque textos, cores, palavras-âncora e tempos pelos do seu vídeo. O padrão de uso está no [[../Playbook-Video|Playbook de vídeo]].

## `Exemplo-Talk-Unleashed/` · vídeo falado

| Cena | Para quê |
|---|---|
| `tm-hook` | Gancho: bolha de áudio + promessa grande |
| `tm-lista1`, `tm-lista2` | Lista entrando item a item na janela |
| `tm-pergunta` | Pergunta grande na tela |
| `tm-objecao`, `tm-contrario` | Objeção no topo, riscada na virada |
| `tm-mapa`, `tm-kanban` | Tela de produto em janela, com toque e contornos |
| `tm-sim` | Cartões de bastidor com ✓ |
| `tm-noar` | Selo "no ar" |
| `tm-passos` | Trilha de 3 passos |
| `tm-cta` | Botão + seta |
| `gen_scenes.py` | Gera todas as cenas de novo; os textos ficam dentro do script |

Como reaproveitar:

1. Copie as cenas que vai usar para a pasta de cenas do projeto de edição.
2. Ajuste textos e palavras-âncora. Cada cena acha o tempo pela palavra falada (`at("palavra", tempoReserva)`) dentro do intervalo dela.
3. Registre cada cena com início e fim em segundos do corte (e esconda a legenda nas que trazem destaque grande).
4. Listas e passo a passo pedem uma janela com fundo desfocado no mesmo intervalo.

As cenas esperam fontes e imagens numa pasta `assets/` do projeto de edição (fontes, prints do produto, logo). Elas não vêm aqui: use as suas.

## `Exemplo-Animado/` · 100% animado (só a voz)

| Arquivo | Para quê |
|---|---|
| `hf-01-choque` a `hf-07-cta` | 7 telas: choque, virada, detalhe, ponte, lista, revelação, CTA |
| `gen_hf.py` | Gera as 7 cenas a partir dos tempos das palavras |
| `tighten.py` | Tira as pausas que o checador reprova |
