/* Origem: projeto "HyperFrames · animado" (21/10/2027), feito com o kit Motion Studio de Augusto Fonte (MIT).
   Separado em sistema / telas / fechamento para virar o pipeline do formato animado da estudio-video. */
/* SISTEMA do formato animado: tokens, fundo vivo, cenas com corte seco na palavra, títulos por palavra,
   rótulo mono que decodifica, contador de itens e desenhos reutilizáveis. Carregado antes do telas.js. */
/* 1) TOKENS: degradê Talk Unleashed sobre quase-preto, sem logo */
const C = { bg: '#0c0c0c', surf: '#171514', line: '#2a2624', ink: '#F5F1EA', muted: '#8C8580', y: '#FFC351', o: '#FF4B29', p: '#FF0296', b: '#3562DD' };
const E = M.ease, cx = 540;
const st = M.$('#stage');
const root = M.el('div', { id: 'root', style: { transform: `scale(${M.W / 1080})` } }, st);


/* 3) FUNDO: dois brilhos (laranja em cima, azul embaixo) que trocam de lugar a cada cena */
const bg = M.el('div', { class: 'layer' }, root);
const glowA = M.el('div', { class: 'abs', style: { width: '1500px', height: '1500px', left: '-750px', top: '-750px', background: 'radial-gradient(circle, rgba(255,75,41,.30) 0%, rgba(255,2,150,.10) 35%, rgba(12,12,12,0) 65%)' } }, bg);
const glowB = M.el('div', { class: 'abs', style: { width: '1500px', height: '1500px', left: '-750px', top: '-750px', background: 'radial-gradient(circle, rgba(53,98,221,.32) 0%, rgba(53,98,221,.08) 38%, rgba(12,12,12,0) 65%)' } }, bg);
const dots = M.el('div', { class: 'layer', style: { backgroundImage: 'radial-gradient(rgba(245,241,234,.07) 1.6px, transparent 1.6px)', backgroundSize: '36px 36px' } }, bg);

/* defs SVG globais (degradês) */
const defs = M.el('svg', { width: 0, height: 0 }, root);
defs.innerHTML = `<defs>
<linearGradient id="gr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFC351"/><stop offset=".45" stop-color="#FF4B29"/><stop offset="1" stop-color="#FF0296"/></linearGradient>
<linearGradient id="gr4" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFC351"/><stop offset=".35" stop-color="#FF4B29"/><stop offset=".7" stop-color="#FF0296"/><stop offset="1" stop-color="#3562DD"/></linearGradient>
<linearGradient id="grU" gradientUnits="userSpaceOnUse" x1="110" y1="0" x2="970" y2="0"><stop offset="0" stop-color="#FFC351"/><stop offset=".45" stop-color="#FF4B29"/><stop offset="1" stop-color="#FF0296"/></linearGradient>
<radialGradient id="iris"><stop offset="0" stop-color="#FFC351"/><stop offset=".45" stop-color="#FF4B29"/><stop offset=".8" stop-color="#FF0296"/><stop offset="1" stop-color="#3562DD"/></radialGradient>
</defs>`;

/* 4) SISTEMA DE CENAS: corte seco na palavra, entrada com "empurrão" e push-in contínuo */
const SC = [], FIT = [];
let uid = 0;
function add(a, b, build) {
  const L = M.el('div', { class: 'layer' }, root);
  const g = M.el('svg', { width: 1080, height: 1920, viewBox: '0 0 1080 1920' }, L);
  const U = [];
  build(L, g, U, a, b);
  SC.push({ a, b, L, U });
  M.cue(a, 'whoosh', { len: 0.22 });
}
const sv = (tag, attrs, parent) => M.el(tag, attrs, parent);

// título em palavras: lines = [[[palavra, t, 'g'|'m'|''], ...], ...]; y = centro do bloco
function txt(parent, U, lines, { y, size = 150, maxW = 800, lh = 0.98, pops = true }) {
  const box = M.el('div', { class: 'tb', style: { top: y + 'px', fontSize: size + 'px', lineHeight: lh } }, parent);
  const items = [];
  lines.forEach(line => {
    const ln = M.el('div', { class: 'ln' }, box);
    line.forEach(([w, t0, s], k) => {
      const m = M.el('span', { class: 'wm' }, ln);
      const i = M.el('span', { class: 'wi' + (s === 'g' ? ' g' : s === 'm' ? ' mt' : '') }, m, w);
      if (k < line.length - 1) ln.appendChild(document.createTextNode(' '));
      items.push({ i, t0 });
      if (pops) M.cue(t0, 'pop');
    });
  });
  FIT.push({ box, size, maxW });
  U.push(t => items.forEach(({ i, t0 }) => {
    const q = E.outExpo(M.seg(t, t0 - 0.03, t0 + 0.4));
    i.style.transform = `translateY(${(1 - q) * 112}%) rotate(${(1 - q) * 5}deg)`;
  }));
  return box;
}
// rótulo mono que "decodifica"
function mono(parent, U, text, { x = cx, y, size = 30, t0, dur = 0.45, align = 'center', color = C.muted, w = 900 }) {
  const left = align === 'center' ? x - w / 2 : align === 'right' ? x - w : x;
  const d = M.el('div', { class: 'mono abs', style: { left: left + 'px', width: w + 'px', top: y + 'px', fontSize: size + 'px', textAlign: align, color, transform: 'translateY(-50%)' } }, parent);
  U.push(t => { const ft = M.frameT(t); const p = M.seg(ft, t0, t0 + dur); d.textContent = ft < t0 ? '' : p >= 1 ? text : M.scramble(text, Math.min(1, p * 1.25), { tick: Math.floor(ft * 24) }); });
  return d;
}
// número de item 01/04 + barrinha de progresso
function counter(parent, U, n, t0) {
  mono(parent, U, `${String(n).padStart(2, '0')}/04`, { y: 300, size: 34, t0, dur: 0.3, color: C.ink });
  const g = M.el('svg', { width: 1080, height: 1920 }, parent);
  for (let i = 0; i < 4; i++) {
    sv('rect', { x: 380 + i * 84, y: 338, width: 72, height: 8, rx: 4, fill: C.line }, g);
    if (i < n) { const r = sv('rect', { x: 380 + i * 84, y: 338, width: 0, height: 8, rx: 4, fill: 'url(#gr)' }, g); const tt = i === n - 1 ? t0 : t0 - 1; U.push(t => r.setAttribute('width', 72 * E.outExpo(M.seg(t, tt, tt + 0.5)))); }
  }
}
const pop = (t, t0, k = 'snappy') => Math.max(0, M.springAt(t, t0, k)) * (t >= t0 ? 1 : 0);

/* ---------- desenhos reutilizáveis ---------- */
function eyeG(parent, x, y, k) {
  const G = sv('g', { transform: `translate(${x} ${y}) scale(${k})` }, parent);
  const id = 'ec' + (++uid);
  const cp = sv('clipPath', { id }, G), cpp = sv('path', {}, cp);
  const white = sv('path', { fill: C.ink }, G);
  const IG = sv('g', { 'clip-path': `url(#${id})` }, G);
  const iris = sv('circle', { r: 120, fill: 'url(#iris)' }, IG);
  const ring = sv('circle', { r: 84, fill: 'none', stroke: '#0c0c0c', 'stroke-width': 4, opacity: 0.25 }, IG);
  const pupil = sv('circle', { r: 50, fill: '#0c0c0c' }, IG);
  const hl = sv('circle', { r: 17, fill: '#fff' }, IG);
  const lid = sv('path', { fill: 'none', stroke: C.ink, 'stroke-width': 12, 'stroke-linejoin': 'round' }, G);
  return (open, lx = 0, ly = 0, dil = 1) => {
    const h = 230 * Math.max(0.015, open), d = `M -330 0 Q 0 ${-h} 330 0 Q 0 ${h} -330 0 Z`;
    cpp.setAttribute('d', d); white.setAttribute('d', d); lid.setAttribute('d', d);
    M.attr(iris, { cx: lx, cy: ly }); M.attr(ring, { cx: lx, cy: ly }); M.attr(pupil, { cx: lx, cy: ly, r: 50 * dil }); M.attr(hl, { cx: lx + 36, cy: ly - 40 });
  };
}
function lockG(parent) {   // cadeado com a alça separada (para abrir)
  const G = sv('g', {}, parent);
  const sh = sv('path', { d: 'M -70 0 L -70 -70 A 70 70 0 0 1 70 -70 L 70 0', fill: 'none', stroke: C.ink, 'stroke-width': 30, 'stroke-linecap': 'round' }, G);
  sv('rect', { x: -120, y: -10, width: 240, height: 190, rx: 30, fill: 'url(#gr4)' }, G);
  sv('circle', { cx: 0, cy: 70, r: 22, fill: '#0c0c0c' }, G);
  sv('rect', { x: -9, y: 75, width: 18, height: 52, rx: 9, fill: '#0c0c0c' }, G);
  return { G, sh };
}
function gearD(r1, r2, n) { let d = ''; for (let i = 0; i < n * 4; i++) { const a = (i / (n * 4)) * Math.PI * 2 - Math.PI / (n * 4); const r = (i % 4 === 1 || i % 4 === 2) ? r2 : r1; d += (i ? 'L' : 'M') + (Math.cos(a) * r).toFixed(1) + ' ' + (Math.sin(a) * r).toFixed(1) + ' '; } return d + 'Z'; }
function starD(r1, r2) { let d = ''; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? r2 : r1; d += (i ? 'L' : 'M') + (Math.cos(a) * r).toFixed(1) + ' ' + (Math.sin(a) * r).toFixed(1) + ' '; } return d + 'Z'; }

