---
tipo: formato
skill: estudio-video
usado_por: editor-cortes (VSL de venda) · editor-reels (regras de tela e som valem também)
origem: "Método próprio, nascido da VSL v2 do BLACK UNLEASHED (27/10/2027): 15:51 de vídeo, 30 peças, 35 regras, aprovado em 2 rodadas."
versao: 1.0.0
---
# VSL de venda (método Unleashed)

> **O que é:** o vídeo longo que vende a oferta (página de vendas, anúncio de VSL). Pessoa falando, **peças de marca** desenhadas pelo Designer de Página, b-roll, prova real, trilha por ato e som macio. **Não** é aula nem corte de live (esses ficam no plano limpo de `formatos/cortes.md`).
> **Quem faz:** o **Editor** dirige (corte, plano de cenas, som, montagem, legenda). O **Designer de Página** faz as peças de marca em HyperFrames. O **dono** aprova parte a parte. Contrato entre os dois: `reference/direcao-de-arte.md` (D1 a D8, com a seção v2).
> **Regra de ouro:** **uma parte por vez, aprovada pelo dono, antes da próxima.** A próxima parte já nasce com o aprendizado da anterior.

---

## 1. Gravação (o que pedir ao dono antes)
- Vertical 1080×1920 (ou 4K deitado com folga), tripé, câmera na altura dos olhos, olhar na lente, rosto a ~40 % do topo, ombros inteiros, espaço acima da cabeça para o título.
- Gravar **em partes** (um take por bloco do roteiro), com 1 s de silêncio no começo e no fim de cada take. O roteiro já vem dividido em partes (P1…Pn).
- Áudio no microfone dedicado, ganho com a voz no amarelo do medidor.
- Formato de gravação robusto (MP4 fragmentado ou MKV), 20 Mbps ou mais.

## 2. O fluxo, parte a parte
| # | Etapa | Quem | Saída |
|---|---|---|---|
| 1 | **Receber os brutos** e conferir a lista inteira (nenhum arquivo faltando no ambiente de montagem: sons, clipes, prints) | Editor | `brutos/parte N.mp4` + checklist |
| 2 | **Transcrição palavra a palavra** (timestamps) e **correção** contra o áudio: o reconhecimento troca a ordem em pausa e come palavras curtas ("não", "de", "eu", "pro") e nomes ("nome do produto") | Editor | `tx/pNN.json` corrigido |
| 3 | **Cortes só em silêncio e erro.** Nunca corta negação nem pausa dramática | Editor | `cortes.json` (quadros a 60 fps) |
| 4 | **Base em alta** de cada parte (seção 7) | Editor | `base/pNN.mov` |
| 5 | **Plano de cenas** da parte (D2 v2): gatilho, até, layout, peça, texto literal, posição, cor, som, entrada/saída, prova | Editor | `saida/plano-de-cenas.json` |
| 6 | **Pedido ao Designer de Página** (D3): plano + `marca.json` + 1 quadro do bruto por cena + JSON de palavras | Editor → Página | ticket |
| 7 | **Peças:** um projeto HyperFrames **por bloco de ~55–70 s**, relógio próprio começando em 0, e a **folha de quadros** sobre o quadro do bruto | Página | `pecas/pNN<letra>/` + `folha-vNNN.jpg` |
| 8 | **Crítica** pelos 6 critérios (D5 v2), **no máximo 2 voltas**; na 3ª a cena sobe ao dono com as duas versões | Editor | ok ou lista de ajustes |
| 9 | **Render** das peças em WebM VP9 com alfa | Página | `pecas/render/pNN<letra>-overlay-vNNN.webm` |
| 10 | **Montagem da parte:** base + overlays + legenda + b-roll + som + trilha + loudness | Editor | `pNN-vNNN.mp4` |
| 11 | **Aprovação do dono** da parte (ele aponta o segundo de cada ajuste) | dono | ok ou apontamentos |
| 12 | **Junção** das partes e **vinheta final**; versões de preço (seção 6) | Editor | VSL final + variantes |
| 13 | **Revisão final** do dono com a lista de apontamentos por segundo; cada apontamento vira regra no `Playbook` se se repetir | Editor | VSL aprovada |

**Parte longa (> 1 min) é editada e aprovada em blocos de ~1 min.** O gancho (parte 1) é a parte que mais merece rodadas: é onde o padrão do vídeo inteiro é decidido.

## 3. Ritmo e densidade
- **R1.** Algo novo na tela a cada **2,2–2,9 s**; rosto do apresentador ~**55 %** do tempo.
- **R2.** Densidade por ato:

| Ato | Como fica |
|---|---|
| **Gancho** | densidade máxima; transformações do próprio apresentador (seção 9) se houver orçamento |
| **Dor** | b-roll em **P&B** colado, trocando a cada ~2 s |
| **Explicação / mecanismo** | **SPLIT**: painel de peça em cima (0–960) + apresentador embaixo |
| **Prova** | print real do número, total destacado |
| **Emoção** | b-roll **quente** em tela cheia + frase grande, **sem pop** |
| **Oferta** | pilha de valor + comparação riscada |
| **Preço e CTA** | preço parcelado grande + botão + seta |
| **Fechamento** | b-roll em tela cheia traduzindo o cenário que ele descreve; vinheta |

- **R3.** Parte > 1 min: blocos de ~1 min.
- **R4.** Uma animação marcante entra **uma vez só** no vídeo.
- **R5.** Quando o apresentador descreve um cenário ("daqui a um mês…"), o painel nunca fica vazio: b-roll em tela cheia **por frase**, uma frase grande por cena.

## 4. Texto na tela
- **R6.** Tipografia em 2 níveis: frase pequena (44–52 px, fonte de apoio 600) em cima + **palavra gigante** (120–200 px, fonte de título 800, degradê das duas cores de destaque do `marca.json`) embaixo; ícone redondo do agente ou do tema acima quando a fala é sobre ele.
- **R7.** Legenda: 1 linha, fonte de apoio 700, 44 px, top 1470, até 5 palavras, a palavra mais longa na cor de destaque; quebra em pausa > 0,3 s ou pontuação.
- **R8.** Legenda conferida **palavra a palavra** contra a fala antes do render.
- **R9.** **Zonas proibidas:** nada sobre a legenda (y 1430–1580), sobre o título do topo, nem sobre olhos e boca.
- **R10.** Item que faz parte de outro entra recuado, ligado ao pai por uma linha, e recolhe antes do próximo.
- **R11.** Ferramentas e bônus aparecem com **nome e categoria**, nunca como quadradinhos genéricos.
- **R12.** Nome e logo do produto só **na primeira vez** que o apresentador fala o nome.
- **R13.** Preço só **parcelado** ("12x de R$ X"), grande no topo ("O VALOR DE HOJE"), **no segundo** em que ele fala o valor; CTA com seta longe do queixo (CTA top 1300, seta 1165).
- **R14.** Texto sobre fundo claro vira escuro com contorno na cor de destaque.
- **R15.** **Número dito pelo apresentador = print real dele** (faturamento, painel, rede social), total destacado na cor de destaque, 3–4 s, fundo escurecido; nomes de terceiros: pergunte ao dono uma vez se ele tem autorização para mostrar e anote a resposta (sem autorização, tampados com a cor do fundo). Nunca mock de número real.
- **R16.** Vocabulário da oferta igual ao da página (nome do produto, quantidade de profissionais, uma garantia só). O que a página não promete, o vídeo não promete.

## 5. Entrada, saída, transição e corte
- **R17.** b-rolls seguidos encostam; se o apresentador volta entre eles, fica no mínimo **0,5 s** (nada de "flash" de 1–2 quadros).
- **R18.** Peça sai **junto** com o layout que a contém; quando volta para o apresentador, não sobra nada por cima.
- **R19.** Elementos que cercam o apresentador somem **antes** da frase final dele.
- **R20.** Entradas por tipo: lista = pop x:-60 · título grande = scale 1,35→1 em 0,22 s · emoção = fade 0,4–0,5 s sem pop · cards = bounce y:-160 · preço = scale 1,3→1 + brilho.
- **R21.** Corte de volta ao apresentador cai **na palavra da virada** ("Acabou."); dor em P&B, o alívio é a cor voltando no corte seco.
- **R22.** Página do produto rola sempre para baixo, dobra a dobra, sem voltar ao topo e sem mostrar preço antes da hora.
- **R23.** Conceito de "cérebro/central" = centro + elementos em volta, ponto viajando do elemento ao centro e do centro para todos (2 ondas).
- **R24.** **Fim de cada parte:** nunca cortar no fim da última palavra. Medir o nível do áudio (janelas de 50 ms) e cortar no fim da cauda da voz **+ ~0,35 s**. O detector de silêncio corta cedo demais.
- **R25.** Final do vídeo: fala inteira → fade para preto 0,6 s → logo no centro com brilho 2,3 s → fade da logo 0,5 s.
- **R26.** Corte só em silêncio e erro.

## 6. Versões de preço (teste A/B de preço)
A parte com o preço é dividida em **A** (comum) + **B** (~18 s com o preço). Só o **B** é renderizado de novo para cada preço (`__PRECO__` no projeto da peça). As partes, a junção e o loudness são reaproveitados. Três preços custam ~20 min a mais, não três vídeos.

## 7. Som (quais, quantos, volume)
- **R27. Paleta macia só:** centróide espectral < 1500 Hz e energia acima de 4 kHz < 12 % (medido por arquivo em `sons-brilho.json`). **Banidos:** riser fino, bip, glitch, HUD, clique fino, cintilante, pop fino.
- **R28.** Cada arquivo de som no máximo **2 vezes** no vídeo inteiro (livro de sons `ledger.json` por parte; a montagem recusa o 3º uso).
- **R29.** Densidade ~**8–16 sons por minuto**, nenhum acima da voz; pop só em entrada importante.
- **R30.** Ganho por grupo (alvo de pico, descontando o pico do arquivo): impacto -21 dB · whoosh -24 · transição -25 · subida -26 · pop -27 · dinheiro -30; ajuste fino por cue de -1 a -10 dB.
- **R31.** Voz "veludada": highpass 80 Hz → compressor (limiar 0,08, razão 4, ganho 2) → compressor (limiar 0,25, razão 8).
- **R32.** Barramento de efeitos: lowpass 7 kHz, highpass 60 Hz, compressor leve, **sidechain com a voz**.
- **R33.** Trilha: -22 dB (-19 no bloco emocional), lowpass 9 kHz, sidechain com a voz, fade-in 0,3–0,4 s, fade-out 0,6–2,5 s.
- **R34.** **Trilha por ato:** abertura e explicação = balanço/hip-hop leve · revelação e oferta = corporativa · emoção e preço = emocional (cruzamento de 1 s) · fechamento = alegre, ficando por baixo da vinheta.
- **R35.** Loudness final por parte: `loudnorm I=-16 TP=-1.5 LRA=7`; conferir picos > +6 dB acima da mediana ≈ 0 e LRA ~2.

## 8. Export sem perda
| Etapa | Configuração |
|---|---|
| Base (corte do bruto) | x264 `-preset fast -crf 10 -pix_fmt yuv420p`, áudio PCM 48 kHz, seleção de quadros a 60 fps → 30 fps |
| Overlays | HyperFrames `render --format webm --fps 30` (VP9 com alfa, yuva420p) |
| Montagem por parte | x264 `-preset medium -crf 10 -x264-params aq-mode=3:deblock=-1,-1 -pix_fmt yuv420p -r 30`, AAC 256 kbps 48 kHz |
| Loudness | `loudnorm=I=-16:TP=-1.5:LRA=7` (só o áudio; vídeo copiado) |
| Junção | `concat -c copy -movflags +faststart` (todas as partes com os **mesmos** parâmetros; senão recodificar antes) |
| Final | 1080×1920, 30 fps, H.264 High, ~14 Mbps, AAC 256k; conferir A/V em sincronia |

## 9. Geração com IA (só com o ok do custo)
- **O que mais vale:** `video_modify` (Kling) sobre o **próprio trecho** do apresentador (3D, luz, quadrinho, letras, ouro, 2D), 3–4,5 s, mantendo boca e gesto. Dois modifies do mesmo instante emendam com crossfade de 0,3 s. ~990 créditos a cada 3 s.
- **b-roll da dor/emoção:** imagem base + vídeo curto; **um clipe de 5 s rende 2–3 cortes** em trechos diferentes.
- **Sequência de 3–4 tomadas curtas:** multishot (mais barato que clipes soltos).
- **Animação de revelação** (o "momento uau" do produto): uma vez só no vídeo.
- Ordem de grandeza de uma VSL de ~15 min completa: ~20 mil créditos. Mostre o orçamento por item antes e peça o ok.

## 10. Gargalos conhecidos (planeje)
- Render de HyperFrames é lento (~1,5 quadro/s por processo): blocos de ~1 min e 2 processos em paralelo.
- Arquivos grandes entre máquinas: entregue em pedaços com conferência de hash.
- Antes de montar, confira se **todo** som, clipe e print do plano está no ambiente de montagem.

## Erros conhecidos (não repita)
- Cortar no fim da última palavra da parte.
- Repetir a mesma animação marcante; peça por cima da legenda ou do título; bullet sobrando quando o layout volta ao apresentador.
- Legenda do reconhecimento de voz sem conferir palavra a palavra.
- Uma composição por cena (render 10× mais lento e transição sem continuidade): use um projeto por bloco de ~1 min.
- Som fino/brilhante ou o mesmo som 3 vezes.
- Número sem print real.
