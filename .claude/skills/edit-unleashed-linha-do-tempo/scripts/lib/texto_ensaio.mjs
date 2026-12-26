// OPR-483 (B): texto de EXEMPLO (de ensaio) dos modelos nunca vaza para o vídeo do aluno.
// Os parametros.json da biblioteca trazem textos de ensaio ("3 treinos que cabem no seu dia", "pão que não cresce"...). O pedido do
// aluno só troca o que ele escreveu; o resto ficava com o exemplo. Regras (aplicadas a P, que já é uma cópia de `base`):
//  1. legenda: o título (pílula) é do pedido, por params.titulo. Sem ele, sai sem título.
//  2. efeito com lista (`itens[].texto`, ex.: lista-x-check): os itens vêm do pedido (it.itens, lista de textos ou {tipo,texto}; ou
//     it.params.itens). Sem eles o motor PARA com a explicação, em vez de desenhar os itens de exemplo. O título de exemplo sai
//     quando o pedido não deu texto.
//  3. qualquer outro campo de texto que sobrou com o valor do exemplo vira AVISO (avisos-*.json), nunca silêncio.
// Devolve { erro?: string, avisos: string[] }.
const CAMPOS_TEXTO = ['pequena', 'texto', 'frase', 'titulo', 'rotulo', 'kicker', 'chamada', 'nome', 'cabecalho'];
const CAMPOS_GRANDE = ['grande', 'palavra_texto', 'palavra', 'valor', 'numero'];
const temItens = (b) => Array.isArray(b && b.itens) && b.itens.length && b.itens.every((x) => x && typeof x === 'object' && typeof x.texto === 'string');

export function aplicaTextoDoPedido(P, base, it, modoLib) {
  const avisos = [];
  const pedidoTexto = typeof it.texto === 'string' && it.texto.trim() !== '';
  const pedidoParams = (it.params && typeof it.params === 'object') ? it.params : {};

  if (modoLib === 'legenda') {
    // o `texto` de um item de legenda vem da linha do tempo (é a legenda ou um texto de lugar), não é título: o título só vem de params.titulo
    if ('titulo' in base) P.titulo = typeof pedidoParams.titulo === 'string' ? pedidoParams.titulo : '';
    return { avisos };
  }

  if (temItens(base)) {
    const doPedido = Array.isArray(it.itens) ? it.itens : (Array.isArray(pedidoParams.itens) ? pedidoParams.itens : null);
    if (!doPedido || !doPedido.length) {
      return { avisos, erro: `${it.code}: este efeito é uma lista e precisa dos itens no pedido ("itens": ["primeiro", "segundo", ...]). Sem eles sairia o texto de exemplo do modelo ("${base.itens[0].texto}"). Nada foi desenhado no lugar.` };
    }
    if (!Array.isArray(pedidoParams.itens)) {   // it.itens (texto simples ou {tipo,texto}) -> molde dos itens do modelo (tipo, palavra)
      const usa = doPedido.slice(0, base.itens.length);
      if (doPedido.length > base.itens.length) avisos.push(`a lista do modelo tem ${base.itens.length} lugares; ${doPedido.length - base.itens.length} item(ns) a mais ficaram de fora`);
      P.itens = usa.map((x, i) => {
        const molde = base.itens[i], novo = typeof x === 'string' ? { texto: x } : x;
        return { ...molde, ...novo };
      });
    }
    if ('titulo' in base && !pedidoTexto && typeof pedidoParams.titulo !== 'string') P.titulo = '';
    return { avisos };
  }

  // resto: campo de texto que continua igual ao exemplo, sem o aluno ter dado texto -> aviso
  if (!pedidoTexto && !it.textoGrande) {
    const sobrou = [...CAMPOS_TEXTO, ...CAMPOS_GRANDE].filter((c) => typeof base[c] === 'string' && base[c].trim() !== '' && P[c] === base[c] && typeof pedidoParams[c] !== 'string');
    if (sobrou.length) avisos.push(`ficou o texto de exemplo do modelo em ${sobrou.map((c) => `"${c}"`).join(', ')}: passe "texto"/"textoGrande" no item (ou "params") para trocar`);
  }
  return { avisos };
}
