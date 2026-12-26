// BLACK UNLEASHED · biblioteca de efeitos · código original
//
// Motor das legendas L1 a L16 (Unleashed v3). O montador cola este arquivo no lugar de /*@MOTOR_LEGENDA*/
// dentro do <script> de cada legendas/<chave>/efeito.html, depois das linhas T, P, M, ID, DUR e FX.
//
// Entrada igual à da `legenda` (mesmo arquivo de palavras, mesmo tempo por palavra):
//   T.falas   = [[texto, inicio, fim?], ...]  relativo ao início da cena, do JSON de palavras JÁ CORRIGIDO
//   P.chaves  = ["palavra", ...]             as que o plano de cenas marcou (no máximo 1 por grupo)
//   P.chave_auto = true                      grupo sem chave marcada destaca a palavra mais longa que não é de ligação
//   P.esconde = [[t0, t1], ...]              trechos sem legenda (peça que já escreve a fala, layout sem rosto)
//   P.rosto   = rosto.json do vídeo          queixo, topo_cabeca, olhos_boca: a legenda nunca cobre olhos e boca
//   P.ritmo   = {pausa, max_palavras, max_car, sobra, sobra_fim}   ajuste por cena
//
// LEG(tl, estilo) agrupa as palavras (fecha o grupo na pausa, na pontuação, no limite de palavras ou de letras),
// escolhe a palavra-chave de cada grupo, cria um <div> por grupo com um <span> por palavra e chama os ganchos do
// estilo: { classe, ritmo, chave(w), monta(el, g), lugar(caixa, geo), entra(tl, el, g), palavra(tl, span, w, g),
// sai(tl, el, g) }. Devolve { grupos, caixa, geo }.
const LEG = (tl, estilo) => {
  const RIT = Object.assign({ pausa: 0.3, max_palavras: 5, max_car: 30, sobra: 0.5, sobra_fim: 0.3 }, estilo.ritmo || {}, P.ritmo || {});
  const ANTES = 2 / 30;
  const PARADAS = new Set((P.paradas || "o a os as e de do da dos das no na nos nas um uma uns umas que se eu te tu você vocês seu sua seus suas com por pra pro para é isso isto até em ao aos ou já me mas mais nem lhe ele ela eles elas não sim tá tem").split(" "));
  const limpa = (s) => String(s).replace(/[,.?!;:…"“”]/g, "");
  const norm = (s) => limpa(s).toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  const fixas = new Set((Array.isArray(P.chaves) ? P.chaves : Object.values(P.chaves || {})).map(norm));

  // ---------- palavras e grupos ----------
  const W = (T.falas || []).map(([texto, t0, t1], i, a) => ({ texto: String(texto), t: t0, fim: t1 }));
  W.forEach((w, i) => { if (w.fim == null) w.fim = W[i + 1] ? Math.min(W[i + 1].t, w.t + 0.6) : w.t + 0.45; });
  const grupos = [];
  let cur = [], car = 0;
  W.forEach((w, i) => {
    const l = limpa(w.texto).length;
    if (cur.length && car + 1 + l > RIT.max_car) { grupos.push(cur); cur = []; car = 0; }
    cur.push(w); car += (car ? 1 : 0) + l;
    const prox = W[i + 1];
    const pausa = prox ? prox.t - w.fim : 1;
    if (cur.length >= RIT.max_palavras || pausa > RIT.pausa || /[,.?!;:…]$/.test(w.texto) || !prox) { grupos.push(cur); cur = []; car = 0; }
  });
  const G = grupos.map((g, gi) => {
    const ini = g[0].t, ult = g[g.length - 1];
    const prox = grupos[gi + 1];
    const fim = Math.min(prox ? Math.min(prox[0].t, ult.fim + RIT.sobra) : ult.fim + RIT.sobra_fim, DUR - 2 / 30);
    // palavra-chave: a do estilo (ex.: número dito), senão a marcada pelo plano, senão (chave_auto) a mais longa
    let k = -1;
    if (estilo.chave) k = g.findIndex((w) => estilo.chave(w));
    if (k < 0 && !estilo.soChaveDoEstilo) k = g.findIndex((w) => fixas.has(norm(w.texto)));
    if (k < 0 && !estilo.soChaveDoEstilo && !estilo.soChaveMarcada && P.chave_auto !== false) {
      let melhor = 3;
      g.forEach((w, i) => { const p = norm(w.texto); if (!PARADAS.has(p) && p.length > melhor) { melhor = p.length; k = i; } });
    }
    g.forEach((w, i) => { w.chave = i === k; w.limpa = limpa(w.texto); });
    return { i: gi, palavras: g, ini, fim, k, chave: k >= 0 ? g[k] : null };
  }).filter((g) => !(P.esconde || []).some(([a, b]) => g.ini < b && g.fim > a));

  // ---------- geometria: rosto do vídeo inteiro e zona segura ----------
  const Z = FX.ZONA, r = P.rosto || {};
  const cx = r.caixa ? r.caixa[0] + r.caixa[2] / 2 : 540;
  const geo = {
    Z, cx,
    queixo: r.queixo != null ? r.queixo : FX.R.queixo,          // queixo mais baixo do vídeo (rosto.json resume o vídeo)
    topo: r.topo_cabeca != null ? r.topo_cabeca : FX.R.topo,
    boca: r.olhos_boca || FX.R.olhos_boca,
    // y do topo de um bloco de altura h logo abaixo do queixo (dentro da zona segura; se não cabe, cola no fim da zona)
    abaixo: (h, folga) => Math.round(Math.min(Math.max((r.queixo != null ? r.queixo : FX.R.queixo) + (folga == null ? 60 : folga), Z.y0), Z.y1 - h)),
  };

  const caixa = FX.cria("div", "lg3 " + (estilo.classe || ""));
  Object.assign(caixa.style, { position: "absolute", left: Z.x0 + "px", width: Z.x1 - Z.x0 + "px", top: "0px", textAlign: "center" });
  if (estilo.lugar) estilo.lugar(caixa, geo);

  G.forEach((g) => {
    const el = FX.cria("div", "lg3-grupo", null, caixa);
    el.id = `${ID}-g${g.i}`;
    Object.assign(el.style, { position: "absolute", left: 0, right: 0, top: 0, opacity: 0 });
    if (estilo.monta) estilo.monta(el, g);
    else g.palavras.forEach((w, i) => {
      w.span = FX.cria("span", "lg3-p" + (w.chave ? " lg3-k" : ""), FX.esc(estilo.caixa ? estilo.caixa(w.limpa, w) : w.limpa), el);
      if (i < g.palavras.length - 1) el.appendChild(document.createTextNode(" "));
    });
    const t0 = Math.max(1 / 30, g.ini - ANTES);
    if (estilo.entra) estilo.entra(tl, el, g, t0);
    else tl.fromTo(el, { opacity: 0 }, { opacity: 1, duration: 0.08, ease: "none", immediateRender: false }, t0);
    g.palavras.forEach((w) => { if (estilo.palavra && w.span) estilo.palavra(tl, w.span, w, g, Math.max(1 / 30, w.t - ANTES)); });
    if (estilo.sai) estilo.sai(tl, el, g);
    else tl.set(el, { opacity: 0 }, g.fim);
  });
  return { grupos: G, caixa, geo };
};

// Cabe na largura: põe o maior tamanho (px) entre min e max em que o elemento (white-space: nowrap) não passa de larg.
// Mede agora e de novo quando as fontes da marca terminam de carregar (a medida antes delas usa a fonte de reserva).
const LEG_CABE = (el, larg, max, min) => {
  const mede = () => {
    let px = max;
    el.style.fontSize = px + "px";
    for (let n = 0; n < 40 && el.scrollWidth > larg && px > min; n++) { px = Math.max(min, Math.floor(px * Math.max(0.8, larg / el.scrollWidth))); el.style.fontSize = px + "px"; }
    return px;
  };
  const px = mede();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(mede);
  return px;
};

// Estilo L3 (minuscula-gigante) aqui no motor: L4 e L15 caem para ele quando o bruto não serve.
const LEG_MINUSCULA_GIGANTE = (opc) => ({
  classe: "lg-mg",
  ritmo: Object.assign({ max_palavras: 3, max_car: 18, pausa: 0.22 }, (opc || {}).ritmo),
  lugar: (caixa, geo) => { caixa.style.top = geo.abaixo(300, 40) + "px"; caixa.style.height = "300px"; },
  monta: (el, g) => {
    const linha = FX.cria("div", "lg-mg-linha", null, el);
    g.palavras.forEach((w, i) => {
      w.span = FX.cria("span", "lg3-p" + (w.chave ? " lg3-k" : ""), FX.esc(w.limpa.toLowerCase()), linha);
      if (i < g.palavras.length - 1) linha.appendChild(document.createTextNode(" "));
    });
    LEG_CABE(linha, (opc || {}).largura || 800, 220, 96);
  },
  entra: (tl, el, g, t0) => tl.fromTo(el, { opacity: 0, scale: 0.94, y: 10 }, { opacity: 1, scale: 1, y: 0, duration: 0.14, ease: "power3.out", immediateRender: false }, t0),
  palavra: (tl, s, w, g, t) => { if (w !== g.palavras[0]) tl.fromTo(s, { opacity: 0.35 }, { opacity: 1, duration: 0.08, ease: "none", immediateRender: false }, t); },
});
const LEG_MINUSCULA_GIGANTE_CSS = `
  .lg-mg .lg-mg-linha { white-space: nowrap; font-family: var(--f-titulo), sans-serif; font-weight: 800; line-height: .92;
    letter-spacing: -0.045em; color: var(--ink); text-shadow: 0 6px 30px rgba(var(--bg-rgb), .55), 0 2px 6px rgba(var(--bg-rgb), .5); }
  .lg-mg .lg3-k { color: var(--destaque); }`;

// Tom quente da marca (L10 filme, L11 serifa-alta): o ink puxado k para a cor mais quente que a marca tem (maior
// vermelho menos azul entre destaque, numero e assuntos). Nenhuma cor de fora da marca.
const LEG_QUENTE = (k) => {
  const cands = [M.cores.destaque, M.cores.numero, ...Object.values(M.cores.assuntos || {})].filter(Boolean);
  const calor = (h) => { const [r, , b] = FX.rgb(h); return r - b; };
  const quente = cands.reduce((a, b) => (calor(b) > calor(a) ? b : a), cands[0]);
  return FX.mistura(M.cores.ink, quente, k == null ? 0.22 : k);
};

// Brilho de quatro pontas (desenho nosso, SVG) na cor pedida.
const LEG_BRILHO = (px, cor) => `<svg viewBox="0 0 24 24" width="${px}" height="${px}" style="overflow:visible"><path d="M12 0 C13 8 16 11 24 12 C16 13 13 16 12 24 C11 16 8 13 0 12 C8 11 11 8 12 0 Z" fill="${cor}"/></svg>`;
