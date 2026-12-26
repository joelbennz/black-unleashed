/* animado.js · estudio-video
   Formato 100% animado (só narração): a cena "quadro" é uma tela com título gigante (1 a 3 palavras, uma em
   degradê), rótulo mono e uma ilustração em SVG/CSS feita em código. Cada quadro dura até o próximo (corte seco).
   Todas as ilustrações são originais desta skill; usam o runtime motion.js (MIT, kit Motion Studio).
   Tempos: c.t.<nome> vêm das âncoras do plano (palavras medidas no corte).
   Som: cada entrada, abertura, voo e troca de tela registra um cue (M.cue) no instante exato do movimento;
   o som.py usa os sons do Banco-Estudio (e sintetiza com o sound.py do kit só o que faltar no banco).
   Ritmo: nada fica mais de 0,7 s sem algo novo; o que sobra de vão é preenchido por enfeites em cascata. */
(window.ESTUDIO_EXTRA = window.ESTUDIO_EXTRA || []).push((TIPOS, A) => {
  'use strict';
  const { tx, mascara, traco, desenha, conta, digita, GRAD, GRAD4, grad, K, W, Z, E } = A;
  const el = M.el, ROSA = grad[grad.length - 1], CREME = '#f3efe8', ESCURO = '#161616';
  const pop = (t, t0, d = 0.32, s = 1.9) => E.outBack(M.seg(t, t0, t0 + d), s);
  const ent = (t, t0, d = 0.45) => E.outExpo(M.seg(t, t0, t0 + d));
  const cx = W / 2;
  const svg = (lay, x, y, w, h, vb) => el('svg', { width: w, height: h, viewBox: vb || `0 0 ${w} ${h}`, style: { position: 'absolute', left: x + 'px', top: y + 'px', overflow: 'visible' } }, lay);
  const gradSVG = (s, id, cores = grad) => { const d = el('defs', {}, s), g = el('linearGradient', { id, x1: 0, y1: 0, x2: 1, y2: 1 }, d); cores.forEach((c2, i) => el('stop', { offset: i / (cores.length - 1), 'stop-color': c2 }, g)); return `url(#${id})`; };
  let uid = 0;
  const ILU = {};

  /* olho que abre, olha em volta e pisca */
  ILU.olho = (o, lay, cy, c, som) => {
    const w = 460, h = 240, s = svg(lay, cx - w / 2, cy - h / 2, w, h), id = 'o' + uid++;
    const fill = o.cor === 'rosa' ? ROSA : gradSVG(s, id, ['#FFC351', '#FF4B29', '#FF0296']);
    const g = el('g', {}, s);
    el('path', { d: `M 10 ${h / 2} Q ${w / 2} -40 ${w - 10} ${h / 2} Q ${w / 2} ${h + 40} 10 ${h / 2} Z`, fill: CREME }, g);
    const iris = el('g', {}, g);
    el('circle', { cx: w / 2, cy: h / 2, r: 78, fill }, iris);
    el('circle', { cx: w / 2, cy: h / 2, r: 34, fill: '#111' }, iris);
    el('circle', { cx: w / 2 + 14, cy: h / 2 - 16, r: 10, fill: '#fff' }, iris);
    g.style.transformOrigin = `${w / 2}px ${h / 2}px`;
    som(c.de + 0.02, 'whoosh', { len: 0.25 }); som(c.de + 0.3, 'pop');
    if (c.t.pisca) som(c.t.pisca, 'tick', { note: 'A4' });
    return t => {
      const abre = E.outBack(M.seg(t, c.de, c.de + 0.35), 1.4), pisca = c.t.pisca ? M.pulse(t, c.t.pisca, 0.12) : 0;
      g.style.transform = `scaleY(${Math.max(0.02, abre * (1 - 0.95 * pisca))})`;
      iris.setAttribute('transform', `translate(${Math.sin((t - c.de) * 2.2) * 26} ${Math.cos((t - c.de) * 1.7) * 6})`);
    };
  };

  /* ponto de interrogação girando + régua de tempo correndo no rodapé */
  ILU.interrogacao = (o, lay, cy, c, som) => {
    const q = el('div', { class: 'abs g', style: { left: 0, width: W + 'px', top: (cy - 170) + 'px', textAlign: 'center', fontFamily: K.fonte_titulo, fontWeight: 900, fontSize: '340px', lineHeight: 1 } }, lay, '?');
    const regua = el('div', { class: 'abs', style: { left: '220px', top: (cy + 560) + 'px', width: '640px', height: '34px' } }, lay);
    for (let i = 0; i < 33; i++) el('div', { class: 'abs', style: { left: (i * 20) + 'px', top: i % 4 ? '10px' : 0, width: '4px', height: i % 4 ? '24px' : '34px', borderRadius: '2px', background: 'rgba(255,255,255,.18)' } }, regua);
    const cur = el('div', { class: 'abs', style: { top: '-6px', width: '6px', height: '46px', borderRadius: '3px', background: ROSA } }, regua);
    som(c.de + 0.02, 'pop'); som(c.de + 0.25, 'whoosh', { len: 0.2 });
    return t => {
      const p = pop(t, c.de, 0.4);
      M.css(q, { transform: `perspective(900px) rotateY(${Math.sin((t - c.de) * 3) * 28}deg) scale(${0.6 + 0.4 * p})`, opacity: M.seg(t, c.de, c.de + 0.1) });
      cur.style.left = (640 * M.loop((t - c.de) * 0.45, 1)) + 'px';
    };
  };

  /* servidor com cadeado que abre e caixas de código saindo */
  ILU.servidor = (o, lay, cy, c, som) => {
    const box = el('div', { class: 'abs', style: { left: (cx - 110) + 'px', top: (cy - 120) + 'px', width: '220px', height: '280px', borderRadius: '22px', background: '#1d1d1d', boxShadow: '0 0 0 2px rgba(255,255,255,.08)' } }, lay);
    for (let i = 0; i < 7; i++) el('div', { class: 'abs', style: { left: '40px', top: (70 + i * 26) + 'px', width: '140px', height: '8px', borderRadius: '4px', background: 'rgba(255,255,255,.12)' } }, box);
    const s = svg(lay, cx - 45, cy - 210, 90, 110);
    const arco = el('path', { d: 'M 22 50 L 22 32 A 23 23 0 0 1 68 32 L 68 50', fill: 'none', stroke: CREME, 'stroke-width': 11, 'stroke-linecap': 'round' }, s);
    el('rect', { x: 8, y: 48, width: 74, height: 58, rx: 12, fill: CREME }, s);
    el('circle', { cx: 45, cy: 74, r: 9, fill: '#222' }, s);
    const nome = o.rotulo ? el('div', { class: 'abs mono', style: { left: 0, width: W + 'px', top: (cy + 182) + 'px', textAlign: 'center', fontSize: '26px', color: 'rgba(255,255,255,.75)' } }, lay, o.rotulo) : null;
    const chips = (o.chips || ['</>', '{ }', '.js', 'html']).map((txt, i) => ({ e: el('div', { class: 'abs mono', style: { left: (cx - 45) + 'px', top: (cy - 10) + 'px', width: '90px', height: '90px', borderRadius: '20px', background: GRAD4, color: '#fff', fontSize: '28px', fontWeight: 800, lineHeight: '90px', textAlign: 'center' } }, lay, txt), dx: [-270, 250, -250, 265][i % 4], dy: [-170, -150, 210, 190][i % 4], r: [-14, 12, 10, -12][i % 4] }));
    const ta0 = c.t.abre ?? c.de + 0.6;
    som(c.de + 0.02, 'pop');
    if (c.t.abre != null) som(ta0, 'click');
    chips.forEach((q, i) => som(ta0 + 0.1 + i * 0.08, 'pop', { pan: q.dx > 0 ? 0.4 : -0.4 }));
    return t => {
      const ta = c.t.abre ?? c.de + 0.6, pa = E.outBack(M.seg(t, ta, ta + 0.3), 2.2);
      arco.setAttribute('transform', `translate(0 ${-16 * pa}) rotate(${-24 * pa} 68 50)`);
      if (nome) nome.style.opacity = M.seg(t, ta, ta + 0.2);
      chips.forEach((q, i) => { const p = ent(t, ta + 0.1 + i * 0.08, 0.55); M.css(q.e, { opacity: M.seg(t, ta + 0.1 + i * 0.08, ta + 0.2 + i * 0.08), transform: { x: q.dx * p, y: q.dy * p, r: q.r * p, s: 0.4 + 0.6 * p } }); });
    };
  };

  /* print real numa janela + contador (ex.: estrelas) */
  ILU.print = (o, lay, cy, c, som) => {
    const w = 800, rec = o.recorte, k = w / rec[2], h = rec[3] * k;
    const jan = el('div', { class: 'abs', style: { left: (cx - w / 2) + 'px', top: (cy - h / 2) + 'px', width: w + 'px', height: h + 'px', borderRadius: '24px', overflow: 'hidden', boxShadow: '0 0 0 2px rgba(255,255,255,.1),0 30px 70px rgba(0,0,0,.6)' } }, lay);
    el('img', { class: 'abs', src: o.src, style: { left: (-rec[0] * k) + 'px', top: (-rec[1] * k) + 'px', width: (o.largura * k) + 'px' } }, jan);
    const url = o.url ? el('div', { class: 'abs mono', style: { left: (Z[0] + 24) + 'px', top: (cy - h / 2 - 50) + 'px', fontSize: '24px', color: 'rgba(255,255,255,.55)' } }, lay, o.url) : null;
    const cont = el('div', { class: 'abs', style: { left: 0, width: W + 'px', top: (cy + h / 2 + 50) + 'px', textAlign: 'center', fontFamily: K.fonte_rotulo, fontWeight: 800, fontSize: '64px', color: '#fff', fontVariantNumeric: 'tabular-nums' } }, lay);
    const estrela = el('div', { class: 'abs', style: { left: (cx - 220) + 'px', top: (cy + h / 2 + 140) + 'px', width: '440px', textAlign: 'center', fontFamily: K.fonte_titulo, fontWeight: 900, fontSize: '40px', color: '#fff' } }, lay, `<span style="color:${ROSA}">★</span> ${o.rotulo_contador || 'ESTRELAS'}`);
    const tc0 = c.t.conta ?? c.de + 0.3;
    som(c.de + 0.02, 'whoosh', { len: 0.3 }); som(tc0, 'type', { len: o.dura || 1.4, rate: 14 }); som(tc0 + 0.4, 'pop'); som(tc0 + (o.dura || 1.4), 'brilho');
    return t => {
      const pj = ent(t, c.de, 0.5);
      M.css(jan, { transform: { y: (1 - pj) * 90, s: 0.92 + 0.08 * pj } });
      if (url) url.style.opacity = M.seg(t, c.de + 0.1, c.de + 0.3);
      const tc = c.t.conta ?? c.de + 0.3;
      cont.textContent = conta(t, tc, o.dura || 1.4, o.valor, { dec: o.decimais ?? 1 }) + (o.sufixo || '');
      cont.style.opacity = M.seg(t, tc - 0.05, tc + 0.05);
      M.css(estrela, { opacity: M.seg(t, tc + 0.4, tc + 0.5), transform: { s: pop(t, tc + 0.4) } });
    };
  };

  /* caixa de texto digitando (prompt) */
  ILU.caixa = (o, lay, cy, c, som) => {
    const b = el('div', { class: 'abs', style: { left: (cx - 380) + 'px', top: (cy - 55) + 'px', width: '760px', height: '110px', borderRadius: '24px', background: '#1b1b1b', boxShadow: '0 0 0 2px rgba(255,255,255,.1)', fontFamily: K.fonte_rotulo, fontWeight: 600, fontSize: '36px', color: '#fff', lineHeight: '110px', padding: '0 34px', boxSizing: 'border-box', whiteSpace: 'nowrap', overflow: 'hidden' } }, lay);
    { const d0 = digita(o.texto, 1e9, c.t.digita ?? c.de + 0.2, o.cps || 22); som(c.de + 0.02, 'pop'); som(c.t.digita ?? c.de + 0.2, 'type', { len: d0.end - (c.t.digita ?? c.de + 0.2), rate: o.cps || 22 }); }
    return t => { const d = digita(o.texto, t, c.t.digita ?? c.de + 0.2, o.cps || 22); b.innerHTML = d.text.replace(/</g, '&lt;') + `<span style="opacity:${d.caret};color:${ROSA}">|</span>`; M.css(b, { transform: { s: 0.9 + 0.1 * pop(t, c.de) } }); };
  };

  /* terminal com código digitando */
  ILU.terminal = (o, lay, cy, c, som) => {
    const w = 780, h = 70 + 62 * o.linhas.length;
    const b = el('div', { class: 'abs', style: { left: (cx - w / 2) + 'px', top: (cy - h / 2) + 'px', width: w + 'px', height: h + 'px', borderRadius: '24px', background: '#141414', boxShadow: '0 0 0 2px rgba(255,255,255,.1),0 24px 60px rgba(0,0,0,.5)' } }, lay);
    ['#ff5f57', '#febc2e', '#28c840'].forEach((cor, i) => el('div', { class: 'abs', style: { left: (26 + i * 30) + 'px', top: '24px', width: '16px', height: '16px', borderRadius: '50%', background: cor } }, b));
    const ls = o.linhas.map((l, i) => el('div', { class: 'abs', style: { left: '34px', top: (62 + i * 62) + 'px', fontFamily: K.fonte_rotulo, fontWeight: 600, fontSize: '34px', color: i % 2 ? '#fff' : ROSA, whiteSpace: 'pre' } }, b));
    { let t1 = c.t.digita ?? c.de + 0.15; som(c.de + 0.02, 'whoosh', { len: 0.2 }); o.linhas.forEach(l => { const d = digita(l, 1e9, t1, o.cps || 30); som(t1, 'type', { len: d.end - t1, rate: o.cps || 30 }); t1 = d.end + 0.1; }); }
    return t => {
      M.css(b, { transform: `translateY(${(1 - ent(t, c.de, 0.4)) * 60}px) perspective(1200px) rotateY(${Math.sin((t - c.de) * 2.6) * 6}deg) rotateX(${Math.cos((t - c.de) * 2.1) * 4}deg)` });
      let t0 = c.t.digita ?? c.de + 0.15;
      o.linhas.forEach((l, i) => { const d = digita(l, t, t0, o.cps || 30); ls[i].textContent = d.text; t0 = d.end + 0.1; });
    };
  };

  /* barra de render enchendo */
  ILU.barra = (o, lay, cy, c, som) => {
    const rot = el('div', { class: 'abs mono', style: { left: (cx - 320) + 'px', top: (cy - 60) + 'px', fontSize: '26px', color: 'rgba(255,255,255,.6)' } }, lay, o.rotulo || 'render');
    const trilho = el('div', { class: 'abs', style: { left: (cx - 320) + 'px', top: cy + 'px', width: '640px', height: '28px', borderRadius: '14px', background: 'rgba(255,255,255,.1)', overflow: 'hidden' } }, lay);
    const ench = el('div', { class: 'abs', style: { left: 0, top: 0, height: '28px', width: '640px', background: GRAD4, transformOrigin: '0 50%' } }, trilho);
    som(c.de + 0.02, 'pop'); som(c.de + 0.1, 'notes', { notes: ['D4', 'F4', 'A4', 'D5'], step: Math.max(0.12, ((c.t.fim ?? c.ate) - c.de - 0.3) / 4) });
    return t => { rot.style.opacity = M.seg(t, c.de, c.de + 0.15); ench.style.transform = `scaleX(${E.inOutCubic(M.seg(t, c.de + 0.1, (c.t.fim ?? c.ate) - 0.1))})`; };
  };

  /* arquivo caindo (ex.: .MP4) */
  ILU.arquivo = (o, lay, cy, c, som) => {
    const f = el('div', { class: 'abs', style: { left: (cx - 90) + 'px', top: (cy - 110) + 'px', width: '180px', height: '220px', borderRadius: '18px', background: CREME, fontFamily: K.fonte_titulo, fontWeight: 900, fontSize: '50px', color: '#111', lineHeight: '220px', textAlign: 'center', boxShadow: '0 20px 50px rgba(0,0,0,.5)' } }, lay, o.texto || '.MP4');
    const sombra = el('div', { class: 'abs', style: { left: (cx - 110) + 'px', top: (cy + 130) + 'px', width: '220px', height: '20px', borderRadius: '50%', background: 'rgba(0,0,0,.6)', filter: 'blur(8px)' } }, lay);
    som((c.t.cai ?? c.de), 'whoosh', { len: 0.25 }); som((c.t.cai ?? c.de) + 0.22, 'impacto');
    return t => { const tc = c.t.cai ?? c.de; const p = E.outBounce(M.seg(t, tc, tc + 0.6)); M.css(f, { transform: { y: (1 - p) * -340, r: (1 - p) * 12 } }); sombra.style.opacity = p; };
  };

  /* moeda com valor + selo */
  ILU.moeda = (o, lay, cy, c, som) => {
    const m = el('div', { class: 'abs', style: { left: (cx - 160) + 'px', top: (cy - 160) + 'px', width: '320px', height: '320px', borderRadius: '50%', background: CREME, boxShadow: `0 0 0 14px #2a2a2a, 0 0 0 18px ${ROSA}`, fontFamily: K.fonte_titulo, fontWeight: 900, fontSize: '92px', color: '#111', lineHeight: '320px', textAlign: 'center' } }, lay, o.texto || 'R$ 0');
    const selo = o.selo ? el('div', { class: 'abs mono', style: { left: (cx - 120) + 'px', top: (cy + 190) + 'px', width: '240px', height: '52px', borderRadius: '26px', background: GRAD4, fontSize: '24px', fontWeight: 800, color: '#fff', lineHeight: '52px', textAlign: 'center' } }, lay, o.selo) : null;
    som(c.de + 0.02, 'whoosh', { len: 0.35 }); som(c.de + 0.5, 'tick', { note: 'D5' }); if (o.selo) som(c.t.selo ?? c.de + 0.6, 'sucesso');
    return t => { const p = M.seg(t, c.de, c.de + 0.7); m.style.transform = `scaleX(${Math.cos((1 - E.outCubic(p)) * Math.PI * 3)}) scale(${0.7 + 0.3 * E.outBack(p)})`; if (selo) M.css(selo, { opacity: M.seg(t, c.t.selo ?? c.de + 0.6, (c.t.selo ?? c.de + 0.6) + 0.1), transform: { s: pop(t, c.t.selo ?? c.de + 0.6) } }); };
  };

  /* barras crescendo no ritmo da fala */
  ILU.barras = (o, lay, cy, c, som) => {
    const alt = o.alturas || [120, 190, 150, 260, 330], n = alt.length;
    const bs = alt.map((h, i) => el('div', { class: 'abs', style: { left: (cx - n * 50 + i * 100 + 12) + 'px', top: (cy + 170 - h) + 'px', width: '76px', height: h + 'px', borderRadius: '14px 14px 6px 6px', background: GRAD4, transformOrigin: '50% 100%' } }, lay));
    bs.forEach((b, i) => som(c.t['b' + i] ?? (c.t.cresce ?? c.de + 0.2) + i * 0.18, 'tick', { note: ['D4', 'F4', 'A4', 'C5', 'D5'][i % 5] }));
    return t => bs.forEach((b, i) => { const t0 = c.t['b' + i] ?? (c.t.cresce ?? c.de + 0.2) + i * 0.18; b.style.transform = `scaleY(${E.outBack(M.seg(t, t0, t0 + 0.4), 1.6)})`; });
  };

  /* página de artigo que vira um player */
  ILU.artigo_player = (o, lay, cy, c, som) => {
    const pg = el('div', { class: 'abs', style: { left: (cx - 170) + 'px', top: (cy - 200) + 'px', width: '340px', height: '420px', borderRadius: '14px', background: CREME } }, lay);
    for (let i = 0; i < 11; i++) el('div', { class: 'abs', style: { left: '36px', top: (40 + i * 32) + 'px', width: (i % 4 === 3 ? 170 : 268) + 'px', height: '12px', borderRadius: '6px', background: 'rgba(0,0,0,.22)' } }, pg);
    const pl = el('div', { class: 'abs', style: { left: (cx - 260) + 'px', top: (cy - 150) + 'px', width: '520px', height: '300px', borderRadius: '22px', background: '#141414', boxShadow: '0 0 0 2px rgba(255,255,255,.1)' } }, lay);
    el('div', { class: 'abs', style: { left: '225px', top: '100px', width: 0, height: 0, borderLeft: '80px solid #fff', borderTop: '50px solid transparent', borderBottom: '50px solid transparent' } }, pl);
    const pr = el('div', { class: 'abs', style: { left: '30px', top: '262px', width: '460px', height: '8px', borderRadius: '4px', background: GRAD4, transformOrigin: '0 50%' } }, pl);
    { const tv0 = c.t.vira ?? (c.de + c.ate) / 2; som(c.de + 0.02, 'pop'); som(tv0 - 0.1, 'whoosh', { len: 0.3 }); som(tv0 + 0.25, 'click'); }
    return t => {
      const tv = c.t.vira ?? (c.de + c.ate) / 2, p = E.inOutCubic(M.seg(t, tv - 0.15, tv + 0.25));
      M.css(pg, { opacity: 1 - p, transform: `perspective(900px) rotateY(${-80 * p}deg) scale(${1 - 0.2 * p})` });
      M.css(pl, { opacity: p, transform: `perspective(900px) rotateY(${80 * (1 - p)}deg)` });
      pr.style.transform = `scaleX(${M.seg(t, tv + 0.2, c.ate)})`;
    };
  };

  /* grade de cartões acendendo */
  ILU.grade = (o, lay, cy, c, som) => {
    const cols = 3, rows = o.linhas || 4, cw = 230, ch = 70, gx = 20, gy = 24, x0 = cx - (cols * cw + (cols - 1) * gx) / 2, y0 = cy - (rows * ch + (rows - 1) * gy) / 2;
    const cs = [];
    for (let r = 0; r < rows; r++) for (let k = 0; k < cols; k++) cs.push(el('div', { class: 'abs mono', style: { left: (x0 + k * (cw + gx)) + 'px', top: (y0 + r * (ch + gy)) + 'px', width: cw + 'px', height: ch + 'px', boxSizing: 'border-box', borderRadius: '14px', background: '#151515', border: '2px solid rgba(255,255,255,.08)', fontSize: '22px', color: 'rgba(255,255,255,.35)', lineHeight: (ch - 4) + 'px', textAlign: 'center' } }, lay, o.texto || '/skill'));
    cs.forEach((b, i) => { if (i % 2 === 0) som((c.t.acende ?? c.de + 0.2) + M.staggerGrid(i % cols, Math.floor(i / cols), cols, rows, 0.07, 'corner'), 'pop', { pan: (i % cols - 1) * 0.4 }); });
    return t => cs.forEach((b, i) => { const t0 = (c.t.acende ?? c.de + 0.2) + M.staggerGrid(i % cols, Math.floor(i / cols), cols, rows, 0.07, 'corner'); const on = M.seg(t, t0, t0 + 0.12); b.style.borderColor = on > 0.5 ? ROSA : 'rgba(255,255,255,.08)'; b.style.color = on > 0.5 ? '#fff' : 'rgba(255,255,255,.35)'; b.style.boxShadow = on > 0.5 ? `0 0 24px ${ROSA}55` : 'none'; b.style.transform = `scale(${1 + 0.06 * M.pulse(t, t0 + 0.06, 0.12)})`; });
  };

  /* mosaico rápido de lembranças */
  ILU.mosaico = (o, lay, cy, c, som) => {
    const it = o.itens || ['●', '</>', '68,9k', 'R$ 0', '.MP4', '01/04', '▮▮▮', '★', '▶'], cols = 3, s = 190, g = 18, x0 = cx - (cols * s + (cols - 1) * g) / 2, y0 = cy - (3 * s + 2 * g) / 2;
    const ts = it.map((txt, i) => el('div', { class: 'abs', style: { left: (x0 + (i % cols) * (s + g)) + 'px', top: (y0 + Math.floor(i / cols) * (s + g)) + 'px', width: s + 'px', height: s + 'px', borderRadius: '22px', background: i % 4 === 0 ? CREME : '#181818', color: i % 4 === 0 ? '#111' : (i % 3 === 2 ? ROSA : '#fff'), fontFamily: K.fonte_titulo, fontWeight: 900, fontSize: '40px', lineHeight: s + 'px', textAlign: 'center' } }, lay, txt));
    ts.forEach((b, i) => som(c.de + 0.05 + i * 0.07, 'pop', { pan: (i % 3 - 1) * 0.4 }));
    return t => ts.forEach((b, i) => { const t0 = c.de + 0.05 + i * 0.07; M.css(b, { opacity: M.seg(t, t0, t0 + 0.05), transform: { s: pop(t, t0, 0.25) } }); });
  };

  /* microfone com onda */
  ILU.microfone = (o, lay, cy, c, som) => {
    const s = svg(lay, cx - 70, cy - 190, 140, 220);
    el('rect', { x: 35, y: 0, width: 70, height: 130, rx: 35, fill: CREME }, s);
    el('path', { d: 'M 12 95 Q 12 165 70 165 Q 128 165 128 95', fill: 'none', stroke: CREME, 'stroke-width': 12, 'stroke-linecap': 'round' }, s);
    el('rect', { x: 64, y: 165, width: 12, height: 40, fill: CREME }, s);
    const bs = Array.from({ length: 34 }, (_, i) => el('div', { class: 'abs', style: { left: (cx - 340 + i * 20) + 'px', top: (cy + 110) + 'px', width: '8px', height: '90px', borderRadius: '4px', background: i % 2 ? '#2dd4bf' : ROSA, transformOrigin: '50% 50%' } }, lay));
    som(c.de + 0.02, 'pop'); som(c.de + 0.2, 'pulse', { n: 3, every: 0.4 });
    return t => bs.forEach((b, i) => { b.style.transform = `scaleY(${0.12 + 0.88 * Math.abs(Math.sin((t - c.de) * 7 + i * 0.55) * Math.sin(i * 0.31 + 1))})`; });
  };

  /* linha do tempo montando sozinha */
  ILU.linha_do_tempo = (o, lay, cy, c, som) => {
    const w = 720, x0 = cx - w / 2, y0 = cy - 150;
    el('div', { class: 'abs mono', style: { left: x0 + 'px', top: (y0 - 50) + 'px', fontSize: '24px', color: 'rgba(255,255,255,.55)' } }, lay, o.rotulo || 'timeline');
    el('div', { class: 'abs', style: { left: (x0 - 20) + 'px', top: (y0 - 16) + 'px', width: (w + 40) + 'px', height: '300px', borderRadius: '22px', background: '#141414', boxShadow: '0 0 0 2px rgba(255,255,255,.08)' } }, lay);
    const clips = [[0, 0, 200], [0, 220, 180], [0, 420, 300], [1, 0, 330], [1, 350, 370], [2, 0, 720]].map(([r, x, w2], i) => el('div', { class: 'abs', style: { left: (x0 + x) + 'px', top: (y0 + 16 + r * 88) + 'px', width: w2 + 'px', height: '60px', borderRadius: '10px', background: GRAD4, transformOrigin: '0 50%' } }, lay));
    clips.forEach((b, i) => som((c.t.monta ?? c.de + 0.15) + i * 0.16, 'pop', { pan: (i % 3 - 1) * 0.3 }));
    return t => clips.forEach((b, i) => { const t0 = (c.t.monta ?? c.de + 0.15) + i * 0.16; b.style.transform = `scaleX(${E.outExpo(M.seg(t, t0, t0 + 0.4))})`; b.style.opacity = M.seg(t, t0, t0 + 0.05); });
  };

  /* palavras que aparecem e são riscadas */
  ILU.riscados = (o, lay, cy, c, som) => {
    const its = o.itens.map((txt, i) => {
      const y = cy - 120 + i * 190;
      const e = el('div', { class: 'big', style: { top: y + 'px', fontSize: '84px' } }, lay, tx(txt));
      return { e, y };
    });
    its.forEach((q, i) => { const t0 = c.t['r' + i] ?? c.de + i * 0.8; som(t0, 'impacto', { s: 0.6 }); som(t0 + 0.4, 'whoosh', { len: 0.2 }); });
    const riscos = its.map(q => traco(lay, `M ${Z[0] + 60} ${q.y + 50} L ${Z[2] - 60} ${q.y + 42}`, ROSA, 12));
    return t => its.forEach((q, i) => {
      const t0 = c.t['r' + i] ?? c.de + i * 0.8;
      M.css(q.e, { opacity: M.seg(t, t0 - 0.05, t0 + 0.05), transform: { s: 0.85 + 0.15 * pop(t, t0 - 0.05) } });
      desenha(riscos[i], E.outCubic(M.seg(t, t0 + 0.4, t0 + 0.65)));
    });
  };

  /* notebook aberto */
  ILU.notebook = (o, lay, cy, c, som) => {
    const tela = el('div', { class: 'abs', style: { left: (cx - 230) + 'px', top: (cy - 170) + 'px', width: '460px', height: '290px', borderRadius: '18px', background: '#141414', boxShadow: `0 0 0 8px ${CREME}` } }, lay);
    [[40, 200], [40, 300], [40, 240], [40, 160]].forEach(([x, w2], i) => el('div', { class: 'abs', style: { left: x + 'px', top: (44 + i * 50) + 'px', width: w2 + 'px', height: '18px', borderRadius: '9px', background: i ? 'rgba(255,255,255,.2)' : GRAD4 } }, tela));
    const base = el('div', { class: 'abs', style: { left: (cx - 300) + 'px', top: (cy + 130) + 'px', width: '600px', height: '34px', borderRadius: '6px 6px 22px 22px', background: CREME } }, lay);
    som(c.de + 0.02, 'whoosh', { len: 0.25 }); som(c.de + 0.35, 'click');
    return t => { const p = E.outBack(M.seg(t, c.de, c.de + 0.45), 1.5); tela.style.transformOrigin = '50% 100%'; tela.style.transform = `perspective(900px) rotateX(${(1 - p) * 80}deg)`; base.style.opacity = M.seg(t, c.de, c.de + 0.1); };
  };

  /* caixa de comentário digitando + seta + botão seguir */
  ILU.comentario = (o, lay, cy, c, som) => {
    const b = el('div', { class: 'abs', style: { left: (cx - 360) + 'px', top: (cy - 50) + 'px', width: '720px', height: '100px', borderRadius: '50px', background: '#1b1b1b', boxShadow: '0 0 0 2px rgba(255,255,255,.1)' } }, lay);
    el('div', { class: 'abs', style: { left: '22px', top: '22px', width: '56px', height: '56px', borderRadius: '50%', background: GRAD4 } }, b);
    const txt = el('div', { class: 'abs', style: { left: '100px', top: 0, lineHeight: '100px', fontFamily: K.fonte_rotulo, fontWeight: 800, fontSize: '40px', color: '#fff' } }, b);
    const seta = el('div', { class: 'abs', style: { left: (cx - 35) + 'px', top: (cy + 90) + 'px', width: '70px', height: '70px' } }, lay, '<svg viewBox="0 0 24 24" width="70" height="70"><path d="M6 6l6 6 6-6M6 13l6 6 6-6" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>');
    const seg = el('div', { class: 'abs', style: { left: (cx - 170) + 'px', top: (cy + 220) + 'px', width: '340px', height: '84px', borderRadius: '42px', background: GRAD4, fontFamily: K.fonte_titulo, fontWeight: 900, fontSize: '36px', color: '#fff', lineHeight: '84px', textAlign: 'center' } }, lay, o.botao || 'SEGUINDO ✓');
    const nota = o.nota ? el('div', { class: 'abs mono', style: { left: 0, width: W + 'px', top: (cy + 330) + 'px', textAlign: 'center', fontSize: '26px', color: 'rgba(255,255,255,.6)' } }, lay, o.nota) : null;
    { const td = c.t.digita ?? c.de + 0.15, d0 = digita(o.texto, 1e9, td, 9); som(c.de + 0.02, 'pop'); som(td, 'type', { len: d0.end - td, rate: 9 }); som(c.t.seta ?? c.de + 0.9, 'pop'); som(c.t.segue ?? c.de + 1.4, 'sucesso'); if (o.nota) som((c.t.segue ?? c.de + 1.4) + 0.25, 'tick', { note: 'A4' }); }
    return t => {
      M.css(b, { transform: { s: 0.9 + 0.1 * pop(t, c.de) } });
      const d = digita(o.texto, t, c.t.digita ?? c.de + 0.15, 9);
      txt.innerHTML = d.text + `<span style="opacity:${d.caret}">|</span>`;
      const ts = c.t.seta ?? c.de + 0.9;
      M.css(seta, { opacity: M.seg(t, ts, ts + 0.1), transform: { y: Math.abs(Math.sin((t - ts) * 6)) * 18 } });
      const tg = c.t.segue ?? c.de + 1.4;
      M.css(seg, { opacity: M.seg(t, tg, tg + 0.08), transform: { s: pop(t, tg) } });
      if (nota) nota.style.opacity = M.seg(t, tg + 0.2, tg + 0.4);
    };
  };

  /* palavras caindo uma a uma, uma por linha */
  ILU.palavras = (o, lay, cy, c, som) => {
    const n = o.itens.length, alt = 118, y0 = cy - (n * alt) / 2;
    const ws = o.itens.map((w, i) => el('div', { class: 'big' + (i === n - 1 ? ' g' : ''), style: { top: (y0 + i * alt) + 'px', fontSize: '104px' } }, lay, w));
    ws.forEach((w, i) => som((c.t['w' + i] ?? c.de + 0.2 + i * 0.3) + 0.2, 'impacto', { s: 0.5 }));
    return t => ws.forEach((w, i) => { const t0 = c.t['w' + i] ?? c.de + 0.2 + i * 0.3; const p = E.outBounce(M.seg(t, t0, t0 + 0.5)); M.css(w, { opacity: M.seg(t, t0, t0 + 0.05), transform: { y: (1 - p) * -120 } }); });
  };

  /* ---------- enfeites: preenchem vãos com algo novo em cascata ---------- */
  const ENF = [
    (lay, x, y) => el('div', { class: 'abs', style: { left: (x - 14) + 'px', top: (y - 14) + 'px', width: '28px', height: '28px', borderRadius: '50%', background: GRAD4 } }, lay),
    (lay, x, y) => el('div', { class: 'abs', style: { left: (x - 22) + 'px', top: (y - 22) + 'px', width: '44px', height: '44px', fontSize: '44px', lineHeight: '44px', textAlign: 'center', color: ROSA } }, lay, '✦'),
    (lay, x, y) => el('div', { class: 'abs mono', style: { left: (x - 60) + 'px', top: (y - 20) + 'px', width: '120px', height: '40px', borderRadius: '20px', border: `2px solid ${ROSA}`, fontSize: '20px', lineHeight: '36px', textAlign: 'center', color: '#fff', boxSizing: 'border-box' } }, lay, ['✓', '●', '★', '+1', '▶', '</>'][Math.floor(x + y) % 6]),
    (lay, x, y) => el('div', { class: 'abs', style: { left: (x - 26) + 'px', top: (y - 26) + 'px', width: '52px', height: '52px', boxSizing: 'border-box', borderRadius: '50%', border: '4px solid ' + grad[0] } }, lay),
    (lay, x, y) => el('div', { class: 'abs', style: { left: (x - 40) + 'px', top: (y - 4) + 'px', width: '80px', height: '8px', borderRadius: '4px', background: GRAD4 } }, lay),
  ];
  const VAGAS = [[200, 500], [880, 470], [190, 1400], [890, 1430], [250, 960], [830, 990], [380, 1430], [700, 420], [160, 760], [920, 760]];

  /* ---------- a tela ---------- */
  TIPOS.quadro = (c, lay) => {
    const pos = c.posicao || (c.ilustra ? 'baixo' : 'centro');
    const ty = c.y ?? (pos === 'baixo' ? 1130 : pos === 'cima' ? 340 : 820);
    const iy = c.ilustra_y ?? (pos === 'baixo' ? 700 : pos === 'cima' ? 960 : 900);
    const tempos = [];
    const som = (tt, tipo, o = {}) => { if (tt >= c.de - 0.01 && tt < c.ate - 0.02) { M.cue(+tt.toFixed(3), tipo, o); tempos.push(tt); } };
    som(c.de, 'troca');
    // movimento contínuo atrás de tudo: anel tracejado girando e brilho que respira
    const fundo = el('div', { class: 'lay' }, lay);
    const anel = el('div', { class: 'abs', style: { left: (cx - 330) + 'px', top: ((c.ilustra ? iy : ty + 60) - 330) + 'px', width: '660px', height: '660px', boxSizing: 'border-box', borderRadius: '50%', border: '4px dashed rgba(255,255,255,.16)' } }, fundo);
    const halo = el('div', { class: 'abs', style: { left: (cx - 360) + 'px', top: ((c.ilustra ? iy : ty + 60) - 360) + 'px', width: '720px', height: '720px', borderRadius: '50%', background: `radial-gradient(closest-side, ${ROSA}22, transparent)` } }, fundo);
    const rot = c.rotulo ? el('div', { class: 'abs mono', style: { left: (Z[0] + 24) + 'px', top: (Z[1] + 40) + 'px', fontSize: '26px', color: c.rotulo_rosa ? ROSA : 'rgba(255,255,255,.55)' } }, lay, c.rotulo) : null;
    if (rot) som(c.de + 0.04, 'tick', { note: 'D5', s: 0.6 });
    const tit = el('div', { class: 'big', style: { top: ty + 'px', fontSize: (c.tamanho || 112) + 'px' } }, lay);
    const ws = mascara(tit, tx(c.titulo || ''));
    const t0 = (c.t.titulo ?? c.de + 0.08) - 0.05;
    const tw = ws.map((w, i) => c.t['p' + i] != null ? c.t['p' + i] - 0.05 : t0 + i * 0.12);
    tw.forEach((ti, i) => som(ti + 0.06, i === ws.length - 1 && ws.length > 1 ? 'impacto' : 'tick', { note: ['D4', 'F4', 'A4', 'D5'][i % 4], s: i === ws.length - 1 ? 0.45 : 0.7 }));
    // ilustração numa camada própria: maior, entra em cascata e nunca fica parada (deriva)
    const camada = el('div', { class: 'lay', style: { transformOrigin: `${cx}px ${iy}px` } }, lay);
    const ilu = c.ilustra ? (ILU[c.ilustra.tipo] || (() => () => 0))(c.ilustra, camada, iy, c, som) : null;
    const COMPACTA = ['olho', 'interrogacao', 'servidor', 'arquivo', 'moeda', 'barras', 'artigo_player', 'mosaico', 'microfone', 'notebook'];
    const escala = c.escala ?? (c.ilustra && COMPACTA.includes(c.ilustra.tipo) ? 1.22 : 1);   // as largas não crescem (zona segura)
    // enfeites: onde houver vão maior que 0,6 s sem nada novo, entra um enfeite (com som)
    const enf = [];
    const ts = [c.de, ...tempos, c.ate].sort((a, b) => a - b);
    let k = Math.floor(c.de * 7);
    for (let i = 1; i < ts.length; i++) {
      for (let x = ts[i - 1] + 0.5; x < ts[i] - 0.2; x += 0.5) {
        const [vx, vy] = VAGAS[k % VAGAS.length], f = ENF[k % ENF.length];
        enf.push({ e: f(lay, vx, vy), t: x }); som(x, k % 3 === 0 ? 'tick' : 'pop', { pan: vx > cx ? 0.4 : -0.4, s: 0.6, note: 'A4' }); k++;
      }
    }
    return t => {
      const lt = t - c.de;
      anel.style.transform = `rotate(${lt * 40}deg) scale(${0.9 + 0.1 * E.outCubic(M.seg(t, c.de, c.de + 0.4))})`;
      halo.style.transform = `scale(${1 + 0.1 * Math.sin(lt * 3.2)})`;
      tit.style.transform = c.ilustra ? `translateY(${Math.sin(lt * 2.4) * 5}px)` : `scale(${1 + 0.035 * Math.sin(lt * 2.2)})`;
      if (rot) rot.style.opacity = M.seg(t, c.de, c.de + 0.12);
      ws.forEach((w, i) => { w.style.transform = `translateY(${(1 - E.outExpo(M.seg(t, tw[i], tw[i] + 0.45))) * 110}%)`; });
      const larga = escala === 1 && !!c.ilustra;                      // ilustração larga já ocupa a zona: não desloca
      const dr = M.drift(t, larga ? 5 : 14, 1.0, Math.floor(c.de * 10));
      const lento = larga ? 1 : 1 + 0.035 * M.seg(t, c.de, c.ate);                 // aproximação lenta durante a tela
      camada.style.transform = `translate(${dr.x}px,${dr.y}px) scale(${escala * lento * (0.92 + 0.08 * E.outBack(M.seg(t, c.de, c.de + 0.35), 1.6))})`;
      if (ilu) ilu(t);
      enf.forEach(q => { const p = pop(t, q.t, 0.3); M.css(q.e, { opacity: M.seg(t, q.t, q.t + 0.06), transform: { s: p, r: (1 - p) * -40, y: Math.sin((t - q.t) * 2.5) * 6 } }); });
    };
  };
  TIPOS.quadro.ilustracoes = Object.keys(ILU);
});
