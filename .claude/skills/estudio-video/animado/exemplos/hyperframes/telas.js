/* TELAS do vídeo "HyperFrames · animado" (aprovado em 21/10/2027). Tempos tirados de audio/words.json
   (voz apertada). Exemplo de referência para escrever o telas.js de um vídeo novo. */
const DUR = 44.6;

/* =================== CENAS =================== */

// 1 · PRESTA ATENÇÃO: olho gigante abre
add(0, 2.10, (L, g, U, a) => {
  const ring = sv('circle', { cx, cy: 760, r: 410, fill: 'none', stroke: C.line, 'stroke-width': 3, 'stroke-dasharray': '6 18' }, g);
  const ring2 = sv('circle', { cx, cy: 760, r: 460, fill: 'none', stroke: 'url(#gr)', 'stroke-width': 4, opacity: 0.6 }, g);
  const eye = eyeG(g, cx, 760, 1.15);
  mono(L, U, '● REC  // render.mp4', { y: 330, t0: 0.05, dur: 0.5, size: 30, color: C.o });
  const tc = mono(L, U, '', { y: 1530, t0: 99, size: 28 });
  txt(L, U, [[['Presta', 0.12, '']], [['atenção', 0.39, 'g']]], { y: 1250, size: 175 });
  U.push(t => {
    const o = E.outBack(M.seg(t, 0.02, 0.45), 1.4) * (1 - 0.92 * M.pulse(t, 1.6, 0.09));
    const look = E.inOutCubic(M.seg(t, 0.9, 1.25)) - E.inOutCubic(M.seg(t, 1.7, 2.05));
    eye(o, -70 * look + 6 * Math.sin(t * 3), 10 * look, 1 + 0.45 * E.outExpo(M.seg(t, 1.07, 1.4)));
    ring.setAttribute('transform', `rotate(${t * 25} ${cx} 760)`);
    M.draw(ring2, E.outExpo(M.seg(t, 0.2, 1.4)), 0.25);
    const f = Math.round(M.frameT(t) * 30); tc.textContent = `00:00:${String(Math.floor(f / 30)).padStart(2, '0')}:${String(f % 30).padStart(2, '0')}`;
  });
});

// 2 · QUEM FEZ?: interrogação gira, régua de tempo corre até "no final"
add(2.10, 3.70, (L, g, U, a) => {
  const q = M.el('div', { class: 'tb g', style: { top: '700px', fontSize: '560px', lineHeight: 1 } }, L, '?');
  const rx0 = 150, rx1 = 930, ry = 1520;
  sv('line', { x1: rx0, y1: ry, x2: rx1, y2: ry, stroke: C.line, 'stroke-width': 4 }, g);
  for (let i = 0; i <= 26; i++) sv('line', { x1: rx0 + i * 30, y1: ry - (i % 5 ? 12 : 26), x2: rx0 + i * 30, y2: ry, stroke: i % 5 ? C.line : C.muted, 'stroke-width': 3 }, g);
  const fill = sv('line', { x1: rx0, y1: ry, x2: rx0, y2: ry, stroke: 'url(#grU)', 'stroke-width': 6 }, g);
  const ph = sv('g', {}, g); sv('path', { d: 'M -14 -48 L 14 -48 L 14 -30 L 0 -16 L -14 -30 Z', fill: C.ink }, ph); sv('line', { x1: 0, y1: -16, x2: 0, y2: 18, stroke: C.ink, 'stroke-width': 4 }, ph);
  mono(L, U, 'fim', { x: rx1, y: ry + 46, t0: 2.4, size: 26, w: 120, align: 'center', color: C.ink });
  mono(L, U, '> autor: ••••••••', { y: 1590, t0: 2.5, dur: 0.6, size: 30 });
  txt(L, U, [[['Quem', 3.15, ''], ['fez?', 3.31, 'g']]], { y: 1220, size: 190 });
  M.blur(2.12, 2.75, 6);
  U.push(t => {
    const s = pop(t, 2.12, 'bouncy'), spin = E.outExpo(M.seg(t, 2.12, 2.8));
    q.style.transform = `translateY(-50%) perspective(1200px) rotateY(${(1 - spin) * 540}deg) scale(${0.3 + 0.7 * s}) rotate(${Math.sin(t * 2.4) * 4}deg)`;
    const p = E.inOutCubic(M.seg(t, 2.17, 3.55)), x = M.lerp(rx0, rx1, p);
    fill.setAttribute('x2', x); ph.setAttribute('transform', `translate(${x} ${ry})`);
  });
});

// 3 · EMPRESA DE VÍDEO + IA: servidor com cadeado
add(3.70, 5.85, (L, g, U, a) => {
  const racks = [];
  for (let i = 0; i < 3; i++) {
    const G = sv('g', {}, g);
    sv('rect', { x: -240, y: -58, width: 480, height: 116, rx: 22, fill: C.surf, stroke: C.line, 'stroke-width': 4 }, G);
    for (let k = 0; k < 4; k++) sv('rect', { x: -190 + k * 36, y: -10, width: 22, height: 20, rx: 4, fill: C.line }, G);
    const leds = [0, 1, 2].map(k => sv('circle', { cx: 130 + k * 36, cy: 0, r: 10, fill: C.o }, G));
    racks.push({ G, leds });
  }
  const lk = lockG(g);
  mono(L, U, '// empresa de vídeo', { y: 330, t0: 3.78, size: 30 });
  txt(L, U, [[['Empresa', 3.90, '']], [['de', 4.18, ''], ['vídeo', 4.36, 'g']]], { y: 1250, size: 160 });
  const ai = M.el('div', { class: 'mono abs', style: { left: '340px', width: '400px', top: '1450px', height: '76px', lineHeight: '72px', fontSize: '34px', textAlign: 'center', color: '#0c0c0c', background: 'linear-gradient(90deg,#FFC351,#FF4B29,#FF0296)', borderRadius: '38px', fontWeight: 700 } }, L, '+ INTELIGÊNCIA ARTIFICIAL');
  ai.style.width = '600px'; ai.style.left = '240px';
  M.cue(4.72, 'pop');
  U.push(t => {
    racks.forEach((r, i) => {
      const q = E.outExpo(M.seg(t, 3.70 + i * 0.08, 4.25 + i * 0.08));
      r.G.setAttribute('transform', `translate(${cx + (1 - q) * (i % 2 ? 700 : -700)} ${600 + i * 136})`);
      r.leds.forEach((l, k) => l.setAttribute('fill', M.hash(Math.floor(t * 8), i * 3 + k, 4) > 0.45 ? (k === 2 ? C.p : C.y) : C.line));
    });
    const s = pop(t, 4.0, 'bouncy');
    lk.G.setAttribute('transform', `translate(${cx} ${880}) scale(${0.62 * s})`);
    const k = pop(t, 4.72, 'bouncy');
    ai.style.transform = `scale(${k}) rotate(${(1 - k) * -8}deg)`; ai.style.opacity = t >= 4.72 ? 1 : 0;
  });
});

// 4 · A HEYGEN ABRIU O CÓDIGO: cadeado abre, caixas de código voam
add(5.85, 8.15, (L, g, U, a) => {
  const lk = lockG(g);
  const tags = ['</>', '{ }', '.html', 'gsap', '.css', '<div>', 'ffmpeg', '.mp4'];
  const boxes = tags.map((s, i) => {
    const ang = -Math.PI * 0.95 + (i / (tags.length - 1)) * Math.PI * 0.9 + (M.hash(i, 1, 3) - 0.5) * 0.25, R = 300 + M.hash(i, 2, 3) * 90;
    const d = M.el('div', { class: 'mono abs', style: { left: 0, top: 0, padding: '14px 22px', fontSize: '32px', color: C.ink, background: C.surf, border: '2px solid ' + (i % 3 === 0 ? C.p : i % 3 === 1 ? C.y : C.b), borderRadius: '16px', fontWeight: 700 } }, L, s);
    const hex = M.el('div', { class: 'mono abs', style: { left: 0, top: 0, fontSize: '20px', color: C.muted } }, L, '0x' + Math.floor(M.hash(i, 9, 2) * 65535).toString(16).toUpperCase().padStart(4, '0'));
    return { d, hex, ang, R, t0: 6.97 + i * 0.05 };
  });
  mono(L, U, '// heygen-com', { y: 330, t0: 5.96, size: 32, color: C.ink });
  txt(L, U, [[['A', 5.90, 'm'], ['HeyGen', 5.96, '']], [['abriu', 6.44, '']], [['o código', 6.97, 'g']]], { y: 1300, size: 140 });
  M.cue(6.44, 'click'); M.blur(6.95, 7.5, 6);
  U.push(t => {
    const s = 1 + 0.06 * M.pulse(t, 6.5, 0.15);
    lk.G.setAttribute('transform', `translate(${cx} 760) scale(${0.95 * s})`);
    const o = E.outBack(M.seg(t, 6.44, 6.75), 2.2);
    lk.sh.setAttribute('transform', `translate(${-70 * 0} ${-70 * o}) rotate(${-28 * o} -70 0)`);
    boxes.forEach(b => {
      const q = E.outExpo(M.seg(t, b.t0, b.t0 + 0.7)), dr = M.drift(t, 10, 0.5, b.ang * 10);
      const x = cx + Math.cos(b.ang) * b.R * q + dr.x, y = 800 + Math.sin(b.ang) * b.R * q * 1.05 + dr.y;
      b.d.style.transform = `translate(${x}px,${y}px) translate(-50%,-50%) scale(${q}) rotate(${(1 - q) * 40}deg)`;
      b.d.style.opacity = q > 0 ? 1 : 0;
      b.hex.style.transform = `translate(${x}px,${y + 46}px) translate(-50%,-50%)`; b.hex.style.opacity = M.seg(t, b.t0 + 0.3, b.t0 + 0.5);
    });
  });
});

// 5 · HYPERFRAMES: nome decodifica, quadros em leque atrás
add(8.15, 9.40, (L, g, U, a) => {
  const frames = [0, 1, 2, 3, 4].map(i => sv('rect', { x: -130, y: -230, width: 260, height: 460, rx: 22, fill: i === 2 ? 'url(#gr4)' : C.surf, stroke: i === 2 ? 'none' : C.line, 'stroke-width': 4, opacity: i === 2 ? 0.9 : 1 }, g));
  const play = sv('path', { d: 'M -30 -44 L 50 0 L -30 44 Z', fill: '#0c0c0c' }, g);
  mono(L, U, '// open source · Apache 2.0', { y: 330, t0: 8.20, size: 30 });
  const name = M.el('div', { class: 'tb g', style: { top: '1270px', fontSize: '150px' } }, L, '');
  FIT.push({ box: name, size: 150, maxW: 860, text: 'HYPERFRAMES' });
  mono(L, U, 'Write HTML. Render video.', { y: 1420, t0: 8.75, size: 32, color: C.ink, dur: 0.4 });
  M.cue(8.47, 'big'); M.blur(8.15, 8.6, 6);
  U.push(t => {
    const sp = E.outExpo(M.seg(t, 8.17, 8.75));
    frames.forEach((f, i) => { const k = i - 2; f.setAttribute('transform', `translate(${cx + k * 120 * sp} ${780 + Math.abs(k) * 30 * sp}) rotate(${k * 12 * sp + Math.sin(t * 2 + i) * 1.5}) scale(${(0.5 + 0.5 * sp) * (1 - Math.abs(k) * 0.08)})`); });
    play.setAttribute('transform', `translate(${cx} 780) scale(${pop(t, 8.47, 'bouncy')})`);
    const ft = M.frameT(t), sk = M.shake(t, 8.47, { amp: 10, dur: 0.3 });
    const np = M.seg(ft, 8.40, 8.85); name.textContent = ft < 8.40 ? '' : np >= 1 ? 'HYPERFRAMES' : M.scramble('HYPERFRAMES', Math.min(1, np * 1.25), { tick: Math.floor(ft * 24) });
    name.style.transform = `translate(${sk.x}px, calc(-50% + ${sk.y}px)) scale(${1 + 0.08 * M.pulse(t, 8.5, 0.2)})`;
  });
});

// 6 · ESTRELAS: print real do GitHub + contador
add(9.40, 11.70, (L, g, U, a) => {
  const card = M.el('div', { class: 'card', style: { left: '90px', top: '300px', width: '900px', height: '640px', background: '#000', boxShadow: '0 40px 80px rgba(0,0,0,.6)' } }, L);
  const img = M.el('img', { src: 'assets/github.png', style: { position: 'absolute', left: 0, top: 0, width: '2560px', height: '2200px', transformOrigin: '0 0' } }, card);
  const hi = M.el('div', { class: 'abs', style: { border: '5px solid #FFC351', borderRadius: '14px', boxShadow: '0 0 0 9999px rgba(0,0,0,.0)' } }, card);
  // regiões do print (px do arquivo 2560×2200): página inteira → botão Star
  const views = [[9.40, [0, 0, 2560]], [10.30, [0, 0, 2560]], [10.95, [1700, 330, 860]]];
  const star = sv('path', { d: starD(70, 30), fill: 'url(#gr)' }, g);
  const num = M.el('div', { class: 'tb g', style: { top: '1180px', fontSize: '200px', fontVariantNumeric: 'tabular-nums' } }, L, '0');
  mono(L, U, 'estrelas no GitHub', { y: 1330, t0: 10.69, size: 36, color: C.ink });
  mono(L, U, 'github.com/heygen-com/hyperframes', { y: 1400, t0: 11.17, size: 26 });
  M.cue(9.99, 'pulse', { n: 4, every: 0.18 }); M.cue(10.95, 'notes', { notes: ['A4', 'E5'], step: 0.06 });
  U.push(t => {
    const cin = E.outExpo(M.seg(t, 9.40, 9.85));
    card.style.transform = `translateY(${(1 - cin) * 500}px) rotate(${(1 - cin) * 6}deg)`;
    const z = E.inOutCubic(M.seg(t, 10.3, 10.95));
    const [x0, y0, w0] = views[0][1], [x1, y1, w1] = views[2][1];
    const w = M.expLerp(w0, w1, z), x = M.lerp(x0, x1, z), y = M.lerp(y0, y1, z) + (1 - z) * 40 * Math.sin(t);
    const k = 900 / w;
    img.style.transform = `scale(${k}) translate(${-x}px,${-y}px)`;
    // moldura no botão Star (arquivo: x 2295..2490, y 385..440)
    const ho = M.seg(t, 10.95, 11.2);
    M.css(hi, { left: ((2290 - x) * k) + 'px', top: ((380 - y) * k) + 'px', width: (210 * k) + 'px', height: (64 * k) + 'px', opacity: ho });
    const v = 69023 * E.outExpo(M.seg(M.frameT(t), 9.99, 10.95));
    num.textContent = M.fmt(v);
    num.style.transform = `translateY(-50%) scale(${1 + 0.07 * M.pulse(t, 10.95, 0.18)})`;
    const s = pop(t, 10.69, 'bouncy');
    star.setAttribute('transform', `translate(${cx} 1030) scale(${s}) rotate(${(1 - E.outExpo(M.seg(t, 10.69, 11.3))) * -180})`);
  });
});

// 7 · VOCÊ DESCREVE: caixa de pedido digitando
add(11.70, 13.00, (L, g, U, a) => {
  const box = M.el('div', { class: 'card', style: { left: '110px', top: '560px', width: '860px', height: '330px', borderRadius: '36px', border: '3px solid #2a2624' } }, L);
  const tx = M.el('div', { class: 'abs', style: { left: '44px', top: '40px', width: '760px', fontFamily: 'Montserrat', fontWeight: 600, fontSize: '42px', lineHeight: 1.3, color: C.ink } }, box);
  const send = M.el('div', { class: 'abs', style: { right: '30px', bottom: '28px', width: '86px', height: '86px', borderRadius: '43px', background: 'linear-gradient(135deg,#FFC351,#FF4B29,#FF0296)' } }, box, '<svg viewBox="0 0 86 86" width="86" height="86"><path d="M43 62 L43 26 M28 40 L43 25 L58 40" stroke="#0c0c0c" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>');
  mono(box, U, '> descreva o seu vídeo', { x: 44, y: 280, t0: 11.72, size: 26, align: 'left', w: 600 });
  const msg = 'Um vídeo animado de 40 s sobre o HyperFrames, com ritmo de trailer';
  txt(L, U, [[['Você', 11.73, '']], [['descreve', 11.88, 'g']]], { y: 1230, size: 170 });
  M.cue(11.78, 'type', { len: 0.75, rate: 18 }); M.cue(12.56, 'click');
  U.push(t => {
    const q = E.outExpo(M.seg(t, 11.70, 12.1));
    box.style.transform = `translateY(${(1 - q) * 80}px) scale(${0.92 + 0.08 * q})`;
    const tw = M.typewriter(msg, M.frameT(t), 11.78, { cps: 85, jitter: 0.25 });
    tx.innerHTML = tw.text + (tw.caret ? '<span style="color:#FF4B29">▍</span>' : '');
    send.style.transform = `scale(${1 - 0.15 * M.pulse(t, 12.58, 0.08) + 0.12 * M.pulse(t, 12.7, 0.15)})`;
  });
});

// 8 · A IA ESCREVE COMO SE FOSSE UM SITE: código vira título
add(13.00, 15.05, (L, g, U, a) => {
  const ed = M.el('div', { class: 'card', style: { left: '110px', top: '330px', width: '860px', height: '360px' } }, L);
  M.el('div', { class: 'abs', style: { left: '28px', top: '24px' } }, ed, '<svg width="90" height="20"><circle cx="10" cy="10" r="9" fill="#FF4B29"/><circle cx="40" cy="10" r="9" fill="#FFC351"/><circle cx="70" cy="10" r="9" fill="#3562DD"/></svg>');
  M.el('div', { class: 'mono abs', style: { left: '130px', top: '18px', fontSize: '24px' } }, ed, 'index.html');
  const code = M.el('div', { class: 'mono abs', style: { left: '40px', top: '86px', fontSize: '38px', lineHeight: 1.45, color: C.ink } }, ed);
  const src = '<div class="titulo">\n  HyperFrames\n</div>';
  const br = M.el('div', { class: 'card', style: { left: '170px', top: '740px', width: '740px', height: '330px', background: '#F5F1EA', border: 'none' } }, L);
  M.el('div', { class: 'abs', style: { left: 0, top: 0, right: 0, height: '52px', background: '#e6e0d6' } }, br, '<svg width="300" height="52"><circle cx="28" cy="26" r="8" fill="#c9c1b4"/><circle cx="54" cy="26" r="8" fill="#c9c1b4"/><circle cx="80" cy="26" r="8" fill="#c9c1b4"/><rect x="110" y="14" width="170" height="24" rx="12" fill="#f5f1ea"/></svg>');
  const h1 = M.el('div', { class: 'abs', style: { left: 0, right: 0, top: '120px', textAlign: 'center', fontFamily: 'Montserrat', fontWeight: 900, fontSize: '92px', letterSpacing: '-0.03em', color: '#0c0c0c' } }, br);
  const letters = 'HyperFrames'.split('').map(c => M.el('span', { style: { display: 'inline-block' } }, h1, c));
  mono(L, U, '> claude escrevendo index.html', { y: 300, t0: 13.12, size: 26, color: C.o });
  txt(L, U, [[['Como se', 13.98, '']], [['fosse um', 14.28, ''], ['site', 14.62, 'g']]], { y: 1300, size: 140 });
  M.cue(13.10, 'type', { len: 0.8, rate: 20 });
  U.push(t => {
    const q = E.outExpo(M.seg(t, 13.0, 13.4));
    ed.style.transform = `translateY(${(1 - q) * -60}px)`;
    const tw = M.typewriter(src, M.frameT(t), 13.10, { cps: 52, jitter: 0.2 });
    code.innerHTML = tw.text.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/(class=)(".*?")/, '$1<span style="color:#FFC351">$2</span>').replace(/HyperFrames/, '<span style="color:#FF0296">HyperFrames</span>') + (tw.caret ? '<span style="color:#FF4B29">▍</span>' : '');
    const b = E.outExpo(M.seg(t, 13.98, 14.4));
    br.style.transform = `translateY(${(1 - b) * 120}px) scale(${0.85 + 0.15 * b})`; br.style.opacity = b > 0 ? 1 : 0;
    letters.forEach((l, i) => { const p = E.outBack(M.seg(t, 14.20 + i * 0.03, 14.55 + i * 0.03), 1.8); l.style.transform = `translateY(${(1 - p) * 70}px) rotate(${(1 - p) * 12}deg)`; l.style.opacity = M.seg(t, 14.20 + i * 0.03, 14.3 + i * 0.03); });
  });
});

// 9 · VIRA UM VÍDEO DE VERDADE: render enche, MP4 cai na pasta
add(15.05, 16.85, (L, g, U, a) => {
  mono(L, U, 'render › index.html → video.mp4', { y: 330, t0: 15.07, size: 28, color: C.ink });
  sv('rect', { x: 140, y: 400, width: 800, height: 36, rx: 18, fill: C.surf, stroke: C.line, 'stroke-width': 3 }, g);
  const bar = sv('rect', { x: 146, y: 406, width: 0, height: 24, rx: 12, fill: 'url(#gr)' }, g);
  const pct = M.el('div', { class: 'mono abs', style: { left: '640px', width: '300px', top: '450px', fontSize: '30px', textAlign: 'right', color: C.ink } }, L);
  const strip = sv('g', {}, g);
  for (let i = 0; i < 12; i++) sv('rect', { x: i * 110, y: 0, width: 96, height: 150, rx: 12, fill: i % 3 === 1 ? 'url(#gr4)' : C.surf, stroke: C.line, 'stroke-width': 3 }, strip);
  const folder = sv('g', {}, g);
  sv('path', { d: 'M -190 -110 L -60 -110 L -30 -80 L 190 -80 Q 205 -80 205 -65 L 205 110 Q 205 125 190 125 L -190 125 Q -205 125 -205 110 L -205 -95 Q -205 -110 -190 -110 Z', fill: '#2a2624' }, folder);
  const file = sv('g', {}, g);
  sv('path', { d: 'M -90 -120 L 50 -120 L 90 -80 L 90 120 L -90 120 Z', fill: C.ink }, file);
  sv('path', { d: 'M 50 -120 L 50 -80 L 90 -80 Z', fill: '#c9c1b4' }, file);
  sv('rect', { x: -70, y: 30, width: 140, height: 56, rx: 12, fill: 'url(#gr)' }, file);
  const front = sv('path', { d: 'M -205 -40 L 205 -40 L 205 110 Q 205 125 190 125 L -190 125 Q -205 125 -205 110 Z', fill: '#3a3431' }, g);
  const lab = M.el('div', { class: 'mono abs', style: { left: '470px', width: '140px', top: '0', fontSize: '30px', fontWeight: 700, textAlign: 'center', color: '#0c0c0c' } }, L, 'MP4');
  txt(L, U, [[['Vídeo de', 16.14, '']], [['verdade', 16.48, 'g']]], { y: 1350, size: 150 });
  M.cue(16.40, 'hit');
  U.push(t => {
    const p = E.inOutCubic(M.seg(M.frameT(t), 15.07, 16.15));
    bar.setAttribute('width', 788 * p); pct.textContent = Math.round(p * 100) + '%';
    strip.setAttribute('transform', `translate(${140 - (t - 15) * 260 % 330} 500) scale(.8)`);
    const fq = M.seg(t, 16.05, 16.42), fy = M.lerp(560, 930, E.inCubic(fq)), land = M.pulse(t, 16.44, 0.1);
    file.setAttribute('transform', `translate(${cx} ${t < 16.05 ? -400 : fy}) scale(${1 + 0.15 * land},${1 - 0.18 * land}) rotate(${(1 - fq) * -10})`);
    lab.style.transform = `translate(0px, ${(t < 16.05 ? -400 : fy) + 58 - 20}px) scale(${1 + 0.15 * land},${1 - 0.18 * land})`;
    const fs = 1 + 0.06 * land;
    folder.setAttribute('transform', `translate(${cx} 1010) scale(${fs})`); front.setAttribute('transform', `translate(${cx} 1010) scale(${fs})`);
  });
});

// 10 · O MOTOR É ABERTO: engrenagem + Apache 2.0
add(16.85, 18.35, (L, g, U, a) => {
  const gear = sv('path', { d: gearD(230, 290, 12), fill: 'url(#gr4)' }, g);
  const hole = sv('circle', { r: 120, fill: '#0c0c0c' }, g);
  const gear2 = sv('path', { d: gearD(95, 125, 9), fill: C.surf, stroke: C.line, 'stroke-width': 4 }, g);
  const tagC = M.el('div', { class: 'mono abs', style: { left: '700px', top: '330px', fontSize: '28px', color: C.ink, border: '2px solid #8C8580', borderRadius: '30px', padding: '8px 22px' } }, L, '</> código aberto');
  const lic = M.el('div', { class: 'mono abs', style: { left: '340px', width: '400px', top: '1060px', fontSize: '40px', fontWeight: 700, textAlign: 'center', color: '#0c0c0c', background: C.ink, borderRadius: '16px', padding: '12px 0' } }, L, 'APACHE 2.0');
  txt(L, U, [[['O motor', 17.23, '']], [['é aberto', 17.77, 'g']]], { y: 1320, size: 150 });
  U.push(t => {
    const s = pop(t, 16.87, 'snappy'), rot = t * 40 + (1 - E.outExpo(M.seg(t, 16.87, 17.5))) * -120;
    gear.setAttribute('transform', `translate(${cx} 700) rotate(${rot}) scale(${s})`);
    hole.setAttribute('transform', `translate(${cx} 700) scale(${s})`);
    gear2.setAttribute('transform', `translate(${cx + 330} 470) rotate(${-rot * 1.33 + 10}) scale(${pop(t, 17.0, 'snappy')})`);
    const k = pop(t, 17.77, 'bouncy'); lic.style.transform = `scale(${k}) rotate(${(1 - k) * 10}deg)`; lic.style.opacity = t >= 17.77 ? 1 : 0;
    tagC.style.opacity = M.seg(t, 17.23, 17.4); tagC.style.transform = `translate(${-200}px,${(1 - E.outExpo(M.seg(t, 17.23, 17.6))) * 30}px)`;
  });
  M.cue(17.77, 'pop');
});

// 11 · NÃO COBRA POR VÍDEO: moeda R$ 0
add(18.35, 19.45, (L, g, U, a) => {
  const coin = M.el('div', { class: 'abs', style: { left: '240px', top: '420px', width: '600px', height: '600px', borderRadius: '50%', background: 'linear-gradient(135deg,#FFC351,#FF4B29 50%,#FF0296)', boxShadow: 'inset 0 0 0 26px rgba(12,12,12,.18), 0 40px 90px rgba(255,75,41,.25)', display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: 'Montserrat', fontWeight: 900, fontSize: '230px', letterSpacing: '-0.05em', color: '#0c0c0c' } }, L, 'R$0');
  mono(L, U, '“no per-render fees”', { y: 330, t0: 18.52, size: 30 });
  txt(L, U, [[['Por', 18.84, ''], ['vídeo', 19.00, 'g']]], { y: 1250, size: 170 });
  M.cue(18.40, 'big'); M.blur(18.36, 18.9, 6);
  U.push(t => {
    const f = E.outExpo(M.seg(t, 18.36, 18.95)), s = pop(t, 18.36, 'bouncy'), sk = M.shake(t, 18.5, { amp: 8, dur: 0.25 });
    coin.style.transform = `translate(${sk.x}px,${sk.y}px) perspective(1400px) rotateY(${(1 - f) * 720}deg) scale(${0.4 + 0.6 * s})`;
  });
});

// 12 · O QUE DÁ PRA FAZER?: tela limpa
add(19.45, 20.42, (L, g, U, a) => {
  txt(L, U, [[['O que dá', 19.61, '']], [['pra', 19.73, ''], ['fazer?', 19.82, 'g']]], { y: 900, size: 175 });
  const ln = sv('line', { x1: 240, y1: 1150, x2: 840, y2: 1150, stroke: 'url(#grU)', 'stroke-width': 8, 'stroke-linecap': 'round' }, g);
  U.push(t => { M.draw(ln, E.outExpo(M.seg(t, 19.9, 20.35))); });
});

// 13 · 01/04 TÍTULO ANIMADO: palavras caindo
add(20.42, 22.70, (L, g, U, a) => {
  counter(L, U, 1, 20.45);
  txt(L, U, [[['Título', 20.45, '']], [['animado', 20.80, 'g']]], { y: 610, size: 160 });
  const ws = [['PALAVRA', 21.46, -7, 980], ['POR', 21.89, 5, 1150], ['PALAVRA', 22.09, -3, 1320]].map(([s, t0, r, y], i) => {
    const d = M.el('div', { class: 'abs', style: { left: 0, top: 0, fontFamily: 'Montserrat', fontWeight: 900, fontSize: '96px', letterSpacing: '-0.03em', padding: '14px 40px', borderRadius: '24px', color: i === 1 ? '#0c0c0c' : C.ink, background: i === 1 ? 'linear-gradient(90deg,#FFC351,#FF4B29,#FF0296)' : C.surf, border: i === 1 ? 'none' : '3px solid #2a2624', whiteSpace: 'nowrap' } }, L, s);
    M.cue(t0 + 0.2, 'pop'); return { d, t0, r, y };
  });
  M.blur(21.38, 22.45, 12);
  U.push(t => ws.forEach(w => {
    const p = M.seg(t, w.t0 - 0.05, w.t0 + 0.22), y = M.lerp(-200, w.y, E.inQuad(p)), land = M.springAt(t, w.t0 + 0.22, 'bouncy');
    const sq = t > w.t0 + 0.22 ? 1 - 0.18 * Math.max(0, 1 - land) * Math.cos((t - w.t0 - 0.22) * 18) * Math.exp(-(t - w.t0 - 0.22) * 6) : 1;
    w.d.style.transform = `translate(${cx}px,${y}px) translate(-50%,-50%) rotate(${w.r * Math.min(1, p * 1.2)}deg) scale(${2 - sq},${sq})`;
    w.d.style.opacity = p > 0 ? 1 : 0;
  }));
});

// 14 · 02/04 GRÁFICO VIVO: barras presas às palavras da fala
add(22.70, 24.40, (L, g, U, a) => {
  counter(L, U, 2, 22.73);
  txt(L, U, [[['Gráfico', 22.73, '']], [['vivo', 23.20, 'g']]], { y: 560, size: 170 });
  const W7 = [['gráfico', 22.73, 0.45], ['que', 23.09, 0.3], ['cresce', 23.20, 0.7], ['no', 23.50, 0.4], ['ritmo', 23.61, 0.85], ['da', 23.84, 0.6], ['fala', 23.96, 1]];
  const base = 1370, bw = 86, gap = 26, x0 = cx - (7 * bw + 6 * gap) / 2;
  sv('line', { x1: x0 - 20, y1: base, x2: x0 + 7 * bw + 6 * gap + 20, y2: base, stroke: C.line, 'stroke-width': 4 }, g);
  const bars = W7.map(([w, t0, h], i) => {
    const r = sv('rect', { x: x0 + i * (bw + gap), width: bw, rx: 14, fill: i === 6 ? 'url(#gr4)' : 'url(#gr)', opacity: 0.35 + 0.65 * (i / 6) }, g);
    const lb = M.el('div', { class: 'mono abs', style: { left: (x0 + i * (bw + gap) - 30) + 'px', width: (bw + 60) + 'px', top: (base + 22) + 'px', fontSize: '24px', textAlign: 'center' } }, L, w);
    M.cue(t0, 'tick'); return { r, lb, t0, h: h * 520 };
  });
  const lp = sv('polyline', { fill: 'none', stroke: C.ink, 'stroke-width': 5, 'stroke-linejoin': 'round' }, g);
  U.push(t => {
    const pts = [];
    bars.forEach((b, i) => {
      const s = Math.max(0, M.springAt(t, b.t0, { stiffness: 260, damping: 16 })) * (t >= b.t0 ? 1 : 0), h = b.h * s;
      M.attr(b.r, { y: base - h, height: Math.max(0, h) }); b.lb.style.color = t >= b.t0 ? C.ink : C.line;
      if (t >= b.t0) pts.push(`${x0 + i * (bw + gap) + bw / 2},${base - h - 30}`);
    });
    lp.setAttribute('points', pts.join(' '));
  });
});

// 15 · 03/04 ARTIGO → VÍDEO: página vira player
add(24.40, 26.60, (L, g, U, a) => {
  counter(L, U, 3, 24.50);
  const pg = M.el('div', { class: 'abs', style: { left: 0, top: 0, background: C.ink, overflow: 'hidden' } }, L);
  const lines = [];
  for (let i = 0; i < 9; i++) lines.push(M.el('div', { class: 'abs', style: { left: '50px', top: (i === 0 ? 50 : 150 + i * 46) + 'px', height: (i === 0 ? 40 : 16) + 'px', width: (i === 0 ? 300 : 260 + M.hash(i, 3, 1) * 160) + 'px', background: i === 0 ? '#0c0c0c' : '#c9c1b4', borderRadius: '8px' } }, pg));
  const pic = M.el('div', { class: 'abs', style: { left: '50px', top: '600px', width: '420px', height: '0px', background: 'linear-gradient(135deg,#FFC351,#FF0296)', borderRadius: '12px', opacity: 0.8 } }, pg);
  const playB = M.el('div', { class: 'abs', style: { left: 0, top: 0 } }, L, '<svg width="160" height="160" viewBox="-80 -80 160 160" style="position:static"><circle r="76" fill="rgba(245,241,234,.95)"/><path d="M -22 -36 L 40 0 L -22 36 Z" fill="#0c0c0c"/></svg>');
  const prog = M.el('div', { class: 'abs', style: { left: 0, top: 0, height: '10px', borderRadius: '5px', background: 'linear-gradient(90deg,#FFC351,#FF4B29,#FF0296)' } }, L);
  mono(L, U, '/faceless-explainer', { y: 1180, t0: 25.82, size: 30, color: C.ink });
  txt(L, U, [[['Artigo', 24.50, ''], ['→', 25.27, 'm'], ['vídeo', 25.82, 'g']]], { y: 1330, size: 130 });
  M.cue(25.27, 'whoosh', { len: 0.4 }); M.blur(25.27, 25.75, 6);
  U.push(t => {
    const m = E.inOutExpo(M.seg(t, 25.27, 25.72));
    const w = M.lerp(520, 860, m), h = M.lerp(700, 484, m), y0 = 760 - 0;
    M.css(pg, { left: (cx - w / 2) + 'px', top: (y0 - h / 2) + 'px', width: w + 'px', height: h + 'px', borderRadius: M.lerp(14, 32, m) + 'px', background: M.mix(C.ink, '#171514', m) });
    const pin = E.outExpo(M.seg(t, 24.42, 24.85));
    pg.style.transform = `translateY(${(1 - pin) * 300}px) rotate(${(1 - pin) * -8 + (1 - m) * Math.sin(t * 2) * 1.2}deg)`;
    lines.forEach((l, i) => { l.style.opacity = 1 - M.seg(t, 25.27 + i * 0.015, 25.45 + i * 0.015); });
    pic.style.height = 60 * E.outExpo(M.seg(t, 24.8, 25.1)) + 'px';
    const pb = pop(t, 25.72, 'bouncy'); playB.style.transform = `translate(${cx - 80}px,${y0 - 80}px) scale(${pb})`;
    const pr = M.seg(t, 26.02, 26.6); M.css(prog, { left: (cx - 400) + 'px', top: (y0 + h / 2 - 40) + 'px', width: 800 * pr + 'px', opacity: pr > 0 ? 1 : 0 });
  });
  M.cue(25.72, 'pop');
});

// 16 · 04/04 +20 SKILLS: grade de cartões acendendo
add(26.60, 29.25, (L, g, U, a) => {
  counter(L, U, 4, 26.62);
  const cols = 7, rows = 3, cw = 100, ch = 124, gp = 14, gx = cx - (cols * cw + (cols - 1) * gp) / 2, gy = 470;
  const cards = [];
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
    const i = r * cols + c, d = M.el('div', { class: 'abs', style: { left: (gx + c * (cw + gp)) + 'px', top: (gy + r * (ch + gp)) + 'px', width: cw + 'px', height: ch + 'px', borderRadius: '16px', background: C.surf, border: '3px solid #2a2624', boxSizing: 'border-box' } }, L, `<div class="mono" style="position:absolute;left:12px;top:10px;font-size:26px;color:#8C8580">/</div><div style="position:absolute;left:12px;right:12px;bottom:16px;height:8px;border-radius:4px;background:#2a2624"></div><div style="position:absolute;left:12px;width:50%;bottom:32px;height:8px;border-radius:4px;background:#2a2624"></div>`);
    cards.push({ d, t0: 26.70 + M.staggerGrid(c, r, cols, rows, 0.045, 'center') });
  }
  const hero = M.el('div', { class: 'mono abs', style: { left: '240px', width: '600px', top: '930px', height: '84px', lineHeight: '84px', borderRadius: '42px', textAlign: 'center', fontSize: '36px', fontWeight: 700, color: '#0c0c0c', background: 'linear-gradient(90deg,#FFC351,#FF4B29,#FF0296)' } }, L, '/hyperframes');
  txt(L, U, [[['+20', 27.20, 'g'], ['skills', 27.50, '']]], { y: 1220, size: 175 });
  mono(L, U, 'prontas pro Claude usar', { y: 1360, t0: 28.36, size: 34, color: C.ink });
  M.cue(27.50, 'notes', { notes: ['E5', 'A5'], step: 0.06 }); M.cue(28.66, 'pop');
  U.push(t => {
    cards.forEach(({ d, t0 }, i) => {
      const s = pop(t, t0, 'snappy'), on = M.seg(t, t0 + 0.15, t0 + 0.3);
      d.style.transform = `scale(${s})`;
      d.style.borderColor = M.mix('#2a2624', i % 3 === 0 ? C.p : i % 3 === 1 ? C.y : C.o, on * (0.6 + 0.4 * Math.sin(t * 4 + i)));
    });
    const k = pop(t, 28.66, 'bouncy'); hero.style.transform = `scale(${k})`; hero.style.opacity = t >= 28.66 ? 1 : 0;
  });
});

// 17 · A PARTE QUE EU PROMETI: o olho volta
add(29.25, 30.70, (L, g, U, a) => {
  const eye = eyeG(g, cx, 760, 1.15);
  const ring2 = sv('circle', { cx, cy: 760, r: 460, fill: 'none', stroke: 'url(#gr)', 'stroke-width': 4, opacity: 0.6 }, g);
  mono(L, U, '● REC  // agora', { y: 330, t0: 29.31, size: 30, color: C.o });
  txt(L, U, [[['A parte que', 29.89, 'm']], [['eu prometi', 30.14, 'g']]], { y: 1260, size: 140 });
  U.push(t => {
    const o = E.outBack(M.seg(t, 29.27, 29.65), 1.4);
    eye(o, 0, 0, 1 + 0.5 * E.outExpo(M.seg(t, 30.14, 30.5)));
    M.draw(ring2, E.outExpo(M.seg(t, 29.3, 30.5)), 0.25);
  });
});

// 18 · LEMBRA?: mosaico das cenas anteriores
add(30.70, 32.05, (L, g, U, a) => {
  const tiles = [];
  const draw = [
    (G) => { sv('path', { d: 'M -90 0 Q 0 -70 90 0 Q 0 70 -90 0 Z', fill: C.ink }, G); sv('circle', { r: 32, fill: 'url(#iris)' }, G); sv('circle', { r: 13, fill: '#0c0c0c' }, G); },
    (G) => { const tx = sv('text', { x: 0, y: 60, 'text-anchor': 'middle', 'font-family': 'Montserrat', 'font-weight': 900, 'font-size': 170, fill: 'url(#gr)' }, G); tx.textContent = '?'; },
    (G) => { const l = lockG(G); l.G.setAttribute('transform', 'scale(.45) translate(0 -40)'); },
    (G) => { sv('path', { d: starD(70, 30), fill: 'url(#gr)' }, G); },
    (G) => { sv('rect', { x: -60, y: -80, width: 120, height: 160, rx: 10, fill: C.ink }, G); sv('rect', { x: -40, y: 10, width: 80, height: 34, rx: 8, fill: 'url(#gr)' }, G); },
    (G) => { sv('circle', { r: 80, fill: 'url(#gr)' }, G); const tx = sv('text', { x: 0, y: 22, 'text-anchor': 'middle', 'font-family': 'Montserrat', 'font-weight': 900, 'font-size': 62, fill: '#0c0c0c' }, G); tx.textContent = 'R$0'; },
    (G) => { [0.4, 0.7, 0.5, 1].forEach((h, i) => sv('rect', { x: -78 + i * 42, y: 70 - 140 * h, width: 30, height: 140 * h, rx: 6, fill: 'url(#gr)' }, G)); },
    (G) => { sv('path', { d: gearD(55, 75, 10), fill: 'url(#gr4)' }, G); sv('circle', { r: 28, fill: '#0c0c0c' }, G); },
    (G) => { for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) sv('rect', { x: -78 + c * 40, y: -58 + r * 40, width: 32, height: 32, rx: 6, fill: (r + c) % 3 ? C.surf : 'url(#gr)', stroke: C.line, 'stroke-width': 2 }, G); },
  ];
  draw.forEach((fn, i) => {
    const c = i % 3, r = Math.floor(i / 3), x = cx + (c - 1) * 270, y = 640 + (r - 1) * 270;
    const T = sv('g', {}, g);
    sv('rect', { x: -122, y: -122, width: 244, height: 244, rx: 26, fill: C.surf, stroke: C.line, 'stroke-width': 3 }, T);
    const G = sv('g', {}, T); fn(G);
    tiles.push({ T, x, y, t0: 30.74 + M.staggerGrid(c, r, 3, 3, 0.05, 'center') });
  });
  txt(L, U, [[['Lembra?', 30.74, 'g']]], { y: 1250, size: 190 });
  mono(L, U, 'das animações deste vídeo', { y: 1390, t0: 31.05, size: 32, color: C.ink });
  M.cue(30.80, 'pulse', { n: 3, every: 0.12 });
  U.push(t => tiles.forEach(({ T, x, y, t0 }, i) => {
    const f = E.outExpo(M.seg(t, t0, t0 + 0.45)), sx = Math.cos((1 - f) * Math.PI / 2);
    T.setAttribute('transform', `translate(${x} ${y + Math.sin(t * 2 + i) * 4}) scale(${Math.max(0.001, sx) * (0.94 + 0.06 * f)}, ${0.94 + 0.06 * f})`);
    T.setAttribute('opacity', f > 0 ? 1 : 0);
  }));
});

// 19 · SÓ GRAVEI O ÁUDIO: microfone pulsa com a voz real
add(32.05, 33.35, (L, g, U, a) => {
  const mic = sv('g', {}, g);
  sv('path', { d: 'M -150 -10 Q -150 160 0 160 Q 150 160 150 -10', fill: 'none', stroke: C.muted, 'stroke-width': 18, 'stroke-linecap': 'round' }, mic);
  sv('line', { x1: 0, y1: 160, x2: 0, y2: 250, stroke: C.muted, 'stroke-width': 18 }, mic);
  sv('rect', { x: -110, y: 240, width: 220, height: 24, rx: 12, fill: C.muted }, mic);
  sv('rect', { x: -100, y: -260, width: 200, height: 360, rx: 100, fill: 'url(#gr4)' }, mic);
  for (let i = 0; i < 5; i++) sv('line', { x1: -60, y1: -170 + i * 44, x2: 60, y2: -170 + i * 44, stroke: '#0c0c0c', 'stroke-width': 10, 'stroke-linecap': 'round', opacity: 0.35 }, mic);
  const rings = [0, 1, 2].map(() => sv('circle', { cx, cy: 640, r: 200, fill: 'none', stroke: 'url(#gr)', 'stroke-width': 4 }, g));
  const N = 36, wave = [];
  for (let i = 0; i < N; i++) wave.push(sv('rect', { x: 150 + i * 22.2, width: 12, rx: 6, fill: i % 2 ? C.o : C.p }, g));
  mono(L, U, '// voz.m4a · só o áudio', { y: 330, t0: 32.09, size: 30, color: C.ink });
  txt(L, U, [[['Só o', 32.17, '']], [['áudio', 32.98, 'g']]], { y: 1330, size: 170 });
  U.push(t => {
    const fi = Math.min(ENV.length - 1, Math.round(t * 30)), e = ENV[fi] || 0, s = pop(t, 32.07, 'snappy');
    mic.setAttribute('transform', `translate(${cx} 640) scale(${0.85 * s * (1 + 0.05 * e)})`);
    rings.forEach((r, i) => { const ph = M.loop(t * 1.1 + i / 3, 1); M.attr(r, { r: 230 + ph * 260, opacity: (1 - ph) * 0.7 * s }); });
    wave.forEach((w, i) => { const k = Math.min(ENV.length - 1, Math.max(0, fi - (N - 1 - i))), h = 14 + 150 * (ENV[k] || 0) * s; M.attr(w, { y: 1030 - h / 2, height: h }); });
  });
});

// 20a · QUEM MONTOU CADA TELA: linha do tempo se monta sozinha
add(33.35, 34.50, (L, g, U, a) => {
  const ed = M.el('div', { class: 'card', style: { left: '90px', top: '420px', width: '900px', height: '520px' } }, L);
  M.el('div', { class: 'mono abs', style: { left: '30px', top: '22px', fontSize: '24px' } }, ed, 'timeline · 24 telas');
  const clips = [];
  const cols = ['linear-gradient(90deg,#FFC351,#FF4B29)', 'linear-gradient(90deg,#FF4B29,#FF0296)', 'linear-gradient(90deg,#FF0296,#3562DD)', '#2f2a28'];
  for (let tr = 0; tr < 3; tr++) {
    M.el('div', { class: 'abs', style: { left: '30px', right: '30px', top: (90 + tr * 130) + 'px', height: '104px', background: '#100f0e', borderRadius: '12px' } }, ed);
    let x = 40;
    for (let k = 0; k < 6; k++) {
      const w = 80 + M.hash(tr, k, 8) * 90; if (x + w > 860) break;
      const d = M.el('div', { class: 'abs', style: { left: x + 'px', top: (100 + tr * 130) + 'px', width: (w - 8) + 'px', height: '84px', borderRadius: '10px', background: cols[(tr + k) % 4] } }, ed);
      clips.push({ d, t0: 33.40 + (k * 3 + tr) * 0.045, dir: M.hash(tr, k, 2) > 0.5 ? 1 : -1 }); x += w;
    }
  }
  const ph = M.el('div', { class: 'abs', style: { left: 0, top: '80px', width: '4px', height: '410px', background: C.ink } }, ed);
  txt(L, U, [[['Quem', 33.38, ''], ['montou', 33.52, '']], [['cada', 33.88, ''], ['tela', 34.23, 'g']]], { y: 1250, size: 150 });
  M.cue(33.42, 'pulse', { n: 6, every: 0.15 });
  U.push(t => {
    clips.forEach(c => { const q = E.outBack(M.seg(t, c.t0, c.t0 + 0.3), 1.3); c.d.style.transform = `translateY(${(1 - q) * -260 * c.dir}px)`; c.d.style.opacity = q > 0 ? 1 : 0; });
    ph.style.left = (40 + 800 * M.seg(t, 33.4, 34.5)) + 'px';
  });
});

// 20b · FOI O CLAUDE: o "drop" de cor nasce do centro
add(34.50, 36.35, (L, g, U, a) => {
  const drop = sv('circle', { cx, cy: 820, r: 0, fill: 'url(#gr4)' }, g);
  const ring = sv('circle', { cx, cy: 820, r: 0, fill: 'none', stroke: C.ink, 'stroke-width': 6 }, g);
  txt(L, U, [[['Foi o', 34.55, '']], [['Claude', 34.84, '']]], { y: 830, size: 200, pops: false });
  const chip = M.el('div', { class: 'mono abs', style: { left: '290px', width: '500px', top: '1290px', height: '76px', lineHeight: '76px', borderRadius: '38px', textAlign: 'center', fontSize: '34px', color: C.ink, border: '2px solid #F5F1EA' } }, L, 'com o HyperFrames');
  M.cue(34.84, 'big'); M.blur(34.8, 35.25, 12);
  U.push(t => {
    const d = E.outExpo(M.seg(t, 34.82, 35.25)), dc = E.inOutCubic(M.seg(t, 35.4, 35.9));
    drop.setAttribute('r', d > 0 ? M.lerp(M.expLerp(10, 1320, d), 330, dc) : 0);
    const rr = M.seg(t, 35.5, 36.2); M.attr(ring, { r: 330 + 160 * E.outExpo(rr), opacity: rr > 0 && rr < 1 ? 1 - rr : 0 });
    const k = pop(t, 35.80, 'bouncy'); chip.style.transform = `scale(${k})`; chip.style.opacity = t >= 35.8 ? 1 : 0;
    L.querySelector('.tb').style.color = M.mix(C.ink, '#0c0c0c', d * (1 - dc));
  });
  M.cue(35.80, 'pop');
});

// 21 · NENHUM EDITOR. NENHUM AFTER EFFECTS.: riscados em sequência
add(36.35, 38.45, (L, g, U, a) => {
  const row = (y, t0, tS, label, icon) => {
    const ic = sv('g', {}, g); icon(ic);
    const tx = M.el('div', { class: 'tb', style: { top: y + 'px', fontSize: '150px', whiteSpace: 'nowrap' } }, L, label);
    FIT.push({ box: tx, size: 150, maxW: 820, text: label, keep: true });
    const top = M.el('svg', { width: 1080, height: 1920 }, L);
    const st = sv('line', { x1: 110, y1: y, x2: 970, y2: y, stroke: 'url(#grU)', 'stroke-width': 20, 'stroke-linecap': 'round' }, top);
    const nb = M.el('div', { class: 'mono abs', style: { left: '640px', top: (y - 210) + 'px', fontSize: '30px', color: C.o } }, L, 'nenhum');
    M.cue(t0, 'pop'); M.cue(tS, 'hit', { s: 0.6 });
    U.push(t => {
      const q = E.outExpo(M.seg(t, t0 - 0.03, t0 + 0.35)), s = E.outExpo(M.seg(t, tS, tS + 0.25));
      ic.setAttribute('transform', `translate(${cx - 40} ${y - 190}) scale(${pop(t, t0, 'snappy')})`); ic.setAttribute('opacity', 1 - 0.65 * s);
      tx.style.transform = `translate(${(1 - q) * 120}px,-50%)`; tx.style.opacity = q > 0 ? 1 - 0.55 * s : 0;
      nb.style.opacity = M.seg(t, t0, t0 + 0.1);
      M.draw(st, s); st.setAttribute('opacity', s > 0 ? 1 : 0);
    });
  };
  row(820, 36.38, 36.92, 'EDITOR', G => { sv('rect', { x: -70, y: -55, width: 140, height: 110, rx: 14, fill: 'none', stroke: C.ink, 'stroke-width': 9 }, G); sv('path', { d: 'M -70 -20 L 70 -20 M -35 -55 L -20 -20 M 5 -55 L 20 -20', stroke: C.ink, 'stroke-width': 9, fill: 'none' }, G); });
  row(1340, 37.62, 38.12, 'AFTER EFFECTS', G => { [-34, 0, 34].forEach((dy, i) => sv('path', { d: `M 0 ${dy - 36} L 70 ${dy} L 0 ${dy + 36} L -70 ${dy} Z`, fill: i === 0 ? C.ink : 'none', stroke: C.ink, 'stroke-width': 7, 'stroke-linejoin': 'round' }, G)); });
});

// 22 · QUER VER COMO?: notebook abre
add(38.45, 39.55, (L, g, U, a) => {
  const lid = M.el('div', { class: 'abs', style: { left: '240px', top: '420px', width: '600px', height: '390px', borderRadius: '24px 24px 6px 6px', background: '#1f1c1a', border: '6px solid #3a3431', boxSizing: 'border-box', transformOrigin: '50% 100%', overflow: 'hidden' } }, L);
  const scr = M.el('div', { class: 'abs', style: { inset: '14px', borderRadius: '10px', background: 'linear-gradient(135deg,#FFC351,#FF4B29 45%,#FF0296 75%,#3562DD)', display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: 'JetBrains Mono', fontWeight: 700, fontSize: '44px', color: '#0c0c0c' } }, lid, '▶ passo a passo');
  M.el('div', { class: 'abs', style: { left: '170px', top: '808px', width: '740px', height: '34px', borderRadius: '6px 6px 30px 30px', background: '#3a3431' } }, L);
  txt(L, U, [[['Quer ver', 38.80, '']], [['como?', 38.92, 'g']]], { y: 1220, size: 175 });
  U.push(t => {
    const o = E.outBack(M.seg(t, 38.47, 38.95), 1.2);
    lid.style.transform = `perspective(1400px) rotateX(${(1 - o) * -88}deg)`;
    scr.style.opacity = M.seg(t, 38.75, 38.95);
  });
});

// 23 · CTA: comenta FRAMES + seguir
add(39.55, DUR, (L, g, U, a) => {
  txt(L, U, [[['Comenta', 39.59, '']], [['“FRAMES”', 40.05, 'g']]], { y: 470, size: 150 });
  const box = M.el('div', { class: 'abs', style: { left: '120px', top: '720px', width: '840px', height: '110px', borderRadius: '55px', background: C.surf, border: '3px solid #2a2624', boxSizing: 'border-box' } }, L);
  M.el('div', { class: 'abs', style: { left: '18px', top: '16px', width: '72px', height: '72px', borderRadius: '50%', background: 'linear-gradient(135deg,#FFC351,#FF0296)' } }, box);
  const field = M.el('div', { class: 'abs', style: { left: '116px', top: '0', lineHeight: '104px', fontFamily: 'Montserrat', fontWeight: 800, fontSize: '44px', color: C.ink } }, box);
  const pub = M.el('div', { class: 'abs', style: { right: '34px', top: '0', lineHeight: '104px', fontFamily: 'Montserrat', fontWeight: 800, fontSize: '34px', color: C.b } }, box, 'Publicar');
  const arrow = sv('path', { d: 'M 0 -60 L 0 40 M -36 6 L 0 42 L 36 6', fill: 'none', stroke: 'url(#gr)', 'stroke-width': 14, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, g);
  mono(L, U, 'aqui embaixo', { y: 905, t0: 40.37, size: 30, color: C.ink });
  const btn = M.el('div', { class: 'abs', style: { left: '290px', top: '1080px', width: '500px', height: '110px', lineHeight: '110px', borderRadius: '24px', textAlign: 'center', fontFamily: 'Montserrat', fontWeight: 900, fontSize: '44px', letterSpacing: '0.02em' } }, L);
  const cur = M.cursor(L, { size: 70 });
  const dm = M.el('div', { class: 'abs', style: { left: 0, top: 0 } }, L, '<svg width="90" height="90" viewBox="-45 -45 90 90" style="position:static"><path d="M -36 -4 L 38 -34 L 16 38 L 2 10 Z M 2 10 L 38 -34" fill="none" stroke="#F5F1EA" stroke-width="7" stroke-linejoin="round"/></svg>');
  mono(L, U, 'te mando o passo a passo no direct', { y: 1380, t0: 42.19, size: 34, color: C.ink, dur: 0.5 });
  M.cue(40.05, 'type', { len: 0.5, rate: 12 }); M.cue(40.62, 'click'); M.cue(41.30, 'click'); M.cue(41.36, 'notes', { notes: ['E5', 'B5'], step: 0.07 }); M.cue(42.78, 'whoosh', { len: 0.35 }); M.cue(43.55, 'end');
  U.push(t => {
    const bi = E.outExpo(M.seg(t, 39.6, 40.0)); box.style.transform = `translateY(${(1 - bi) * 80}px)`; box.style.opacity = bi;
    const tw = M.typewriter('FRAMES', M.frameT(t), 40.05, { cps: 11, jitter: 0.2 });
    field.innerHTML = (tw.text || '<span style="color:#8C8580">Adicione um comentário…</span>') + (t > 40.0 && t < 40.7 && tw.caret ? '<span style="color:#FF4B29">▍</span>' : '');
    pub.style.transform = `scale(${1 - 0.15 * M.pulse(t, 40.64, 0.07)})`; pub.style.opacity = t > 40.6 ? 0.5 + 0.5 * (1 - M.seg(t, 40.7, 40.9)) : 1;
    const ap = M.seg(t, 40.37, 40.6); arrow.setAttribute('transform', `translate(${cx} ${985 + 14 * Math.sin(t * 7)}) scale(${pop(t, 40.37, 'bouncy')})`);
    const bk = pop(t, 41.15, 'bouncy'), fol = t >= 41.32;
    btn.style.transform = `scale(${bk * (1 - 0.1 * M.pulse(t, 41.32, 0.08))})`; btn.style.opacity = t >= 41.15 ? 1 : 0;
    btn.style.background = fol ? '#2a2624' : 'linear-gradient(90deg,#3562DD,#FF0296)'; btn.style.color = C.ink;
    btn.textContent = fol ? 'SEGUINDO ✓' : 'SEGUIR';
    const cp = M.cursorPath(t, [[41.05, [1000, 1500]], [41.28, [560, 1150]], [41.40, [560, 1150]], [41.9, [900, 1560]]]);
    M.css(cur, { transform: { x: cp[0], y: cp[1], s: 1 - 0.15 * M.pulse(t, 41.31, 0.07) } }); cur.style.opacity = t > 41.0 && t < 41.9 ? 1 : 0;
    const fl = E.inCubic(M.seg(t, 42.78, 43.25)), dk = pop(t, 42.19, 'bouncy');
    dm.style.transform = `translate(${495 + fl * 600}px,${1230 - fl * 380}px) scale(${dk}) rotate(${fl * -10}deg)`;
  });
});
