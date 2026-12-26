// OPR-483 (F): lista UNICA dos tipos de item que o motor (render_edicao.mjs) renderiza. O validar_edicao.mjs usa a mesma:
// antes ele tinha uma lista propria sem "motion" e recusava o que o motor desenha.
export const TIPOS_HF = ['efeito', 'peca', 'legenda', 'motion', 'carrossel'];
export const TIPOS_ARQUIVO = ['lut', 'textura', 'moldura', 'overlay', 'transicao', 'trilha', 'som', 'icone-3d', 'icone-traco', 'objeto-3d', 'broll', 'fonte'];
export const TIPOS_DO_MOTOR = [...new Set([...TIPOS_HF, ...TIPOS_ARQUIVO])];
