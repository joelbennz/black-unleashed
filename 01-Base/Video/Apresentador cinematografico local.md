---
tipo: procedimento
responsavel: Video
revisao: Revisor
estado: experimental
---
# Apresentador cinematográfico local
[[Playbook-Video]] · [[Voicebox]] · [[Whisper]]

**Entrada:** fotografia autorizada, gravação de voz autorizada, guião original e mapa de planos da referência. **Saída:** vídeo vertical editável e MP4, com voz PT-AO, legendas e mistura sonora. A fotografia, o áudio de referência e os pesos de clonagem nunca entram no arsenal partilhado.

## Processo
1. Espião: decupar a referência por tempo, escala de plano, movimento, luz, som e viradas. Não incorporar as imagens, a voz ou a marca do anúncio de referência.
2. Copy + Vídeo: escrever falas novas para o produto e montar a sequência abertura visual → apresentador → investigação física → prova do produto → sala de operações → fecho. A cena de equipa deve mostrar trabalho e profundidade, não cartões flutuantes.
3. Voz: separar uma amostra de 15–30 s sem música, cortes ou clipping. Fazer clone local autorizado; testar primeiro uma frase com pronúncia angolana. Gravação autobiográfica não substitui a locução do guião.
4. Rosto: testar 3–5 s de movimento orientado por áudio; confirmar identidade, sincronização, pausa de boca, olhos e cabeça. Foto com zoom, lábios em recorte ou corpo falso não passam como take cinematográfico. SadTalker CPU é candidato de teste, não garantia de qualidade nem autorização comercial.
5. Montagem: usar planos falados intercalados com percurso no cenário, trabalho da equipa e demonstração real; evitar recompor toda a história em plano fixo. Alinhar cortes e efeitos ao significado, não a cada batida. Dar espaço à voz, usar som ambiente e efeitos de transição próprios ou licenciados.
6. Revisor: comparar frames com a foto original, ouvir a locução, rever sílabas e pausas, legendas, movimento e autoria/licenças. Validar descodificação do vídeo exportado, resolução, áudio e duração. A voz e a imagem privadas só saem da máquina conforme autorizado.
7. Arquivar no arsenal apenas método, presets, testes e exemplos fictícios/licenciados. Marcar como validado somente depois de medir uma geração real, sem cloud, e inspeccionar o resultado.

## Gates
- **Protótipo local:** demonstra que a foto se move com o áudio, não que o filme está pronto.
- **Lançamento:** voz PT-AO aprovada, apresentação convincente, encenação fiel à referência na estrutura, assets com direitos, entrega editável e export revisto.
- **Se falhar:** registar a causa exacta. Não substituir o rosto ou a voz e chamar à saída “final”.

## Registo do ensaio local
- Código da versão oficial SadTalker v0.0.2-rc obtido; ambiente isolado Python 3.12 criado.
- Controlo de Aplicações do Windows bloqueou o executável Python desse ambiente no teste de versão. Sem execução do motor, sem clonagem de voz e sem animação facial confirmada. A transferência de pesos foi interrompida para não gastar dados sem um executor autorizado.
- Retomar só com ambiente explicitamente permitido pela política de segurança. Primeiro validar o executável e renderizar 3–5 s com dados de teste; só depois movimentar dentro da máquina os ficheiros autorizados para o ensaio do projecto. Não desactivar o Controlo de Aplicações.

- Bibliotecas CPU validadas no Python gerido permitido: torch 2.5.1+cpu, torchvision, librosa e OpenCV importaram sem erro. Nenhuma política do Windows foi alterada. Voicebox não abriu a partir deste contexto. Modelos faciais ainda em transferência retomável; sem ensaio facial confirmado.
