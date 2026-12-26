/* pecas-vitrine.js · estudio-video
   Peças extras do vídeo vitrine "escala residual". Carregadas com "extras": ["pecas-vitrine.js"].
   Cada tipo recebe a cena (c, com c.t = âncoras resolvidas) e a camada; devolve fn(t), função pura do tempo.
     casa_residual  casa que "paga" todo mês: fichas R$ saem dela na faixa de cima; no peito, UMA VEZ → PARA SEMPRE
     pilha          itens que empilham (caem um a um, com um tique) e depois a pilha toda cai
     contador       odômetro de 10 para 100, com giro, batida, flash e tremida no 100 (pico do vídeo)
     rede           nós que se multiplicam a partir de um ponto (modo "rede"), ou semente que vira rede (modo "semente");
                    cena em janela; a legenda continua, logo acima da janelinha
   Só desenho e tempo: nenhum número é inventado (os números vêm do plano, que os pega da fala). */
(window.ESTUDIO_EXTRA = window.ESTUDIO_EXTRA || []).push((TIPOS, A) => {
  const { tx, pop, K, W, H, Z, E, st, mascara, sobe, desenha, traco } = A;
  const OURO = '#FFC83D', OURO2 = '#FF9F1C', ESCURO = '#17120a';
  const F = K.fonte_titulo, FM = K.fonte_rotulo;
  const vcss = document.createElement('style');
  vcss.textContent = `
  .v-pill{position:absolute;box-sizing:border-box;border-radius:26px;background:rgba(18,16,12,.9);box-shadow:0 0 0 2px rgba(255,200,61,.28),0 14px 34px rgba(0,0,0,.5);
          font-family:${F};font-weight:900;color:#fff;text-transform:uppercase;display:flex;align-items:center;white-space:nowrap}
  .v-ouro{color:${OURO}}
  .v-chip{position:absolute;width:150px;height:104px;border-radius:24px;background:linear-gradient(160deg,#FFE08A,${OURO} 45%,${OURO2});
          box-shadow:0 0 0 3px rgba(255,255,255,.35),0 10px 26px rgba(0,0,0,.45),0 0 34px rgba(255,200,61,.55);color:${ESCURO};text-align:center}
  .v-chip b{display:block;font-family:${F};font-weight:900;font-size:50px;line-height:60px}
  .v-chip i{display:block;font-family:${FM};font-style:normal;font-weight:800;font-size:21px;letter-spacing:.06em;line-height:24px}
  .v-tag{position:absolute;font-family:${FM};font-weight:800;font-size:25px;letter-spacing:.07em;color:#fff;background:rgba(18,16,12,.82);
         padding:7px 14px;border-radius:12px;box-shadow:0 0 0 2px rgba(255,200,61,.55);white-space:nowrap;text-transform:uppercase}
  .v-num{position:absolute;font-family:${F};font-weight:900;line-height:1;overflow:hidden}
  .lay[style*="visibility: hidden"] *{visibility:hidden!important}
  .v-num .col{position:absolute;top:0;overflow:hidden}
  .v-num .strip{position:absolute;left:0;top:0;width:100%;text-align:center}
  `;
  document.head.appendChild(vcss);
  const sai = (t, c, d = 0.22) => 1 - M.seg(t, c.ate - d, c.ate);
  const ouroTxt = { background: `linear-gradient(100deg,#FFE08A,${OURO},${OURO2})`, WebkitBackgroundClip: 'text', backgroundClip: 'text', color: 'transparent' };
  const svg = (parent, w, h, vb) => M.el('svg', { width: w, height: h, viewBox: vb, style: { position: 'absolute', left: 0, top: 0, overflow: 'visible' } }, parent);
  const leg = () => document.getElementById('leg');

  const imgV = () => document.querySelector('#stage > .abs > img');
  // y do queixo na tela, já com o zoom da câmera do instante (rosto.py mede o rosto de cada trecho)
  function queixoNaTela(t) {
    const i = imgV(); const P = window.PLANO;
    const r = (P.rostos || []).find(r => t >= r.de - 1e-3 && t < r.ate && r.caixa);
    if (!i || !r) return null;
    const ri = i.getBoundingClientRect(), sr = st.getBoundingClientRect(), k = ri.width / 1080;
    const qy = r.queixo != null ? r.queixo : r.caixa[1] + r.caixa[3];
    return ri.top - sr.top + qy * k;
  }

  /* ---------- casa_residual ---------- */
  TIPOS.casa_residual = (c, lay) => {
    // faixa de cima (acima da cabeça): casa à esquerda, fichas R$ saindo dela para a direita, uma por mês
    const casa = M.el('div', { class: 'abs', style: { left: '96px', top: '252px', width: '210px', height: '196px' } }, lay);
    const s = svg(casa, 210, 196, '0 0 210 196');
    const roof = M.el('path', { d: 'M18 98 L105 22 L192 98', fill: 'none', stroke: OURO, 'stroke-width': 13, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, s);
    const wall = M.el('path', { d: 'M40 86 V176 H170 V86', fill: 'none', stroke: '#fff', 'stroke-width': 11, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, s);
    const door = M.el('path', { d: 'M90 176 V124 H120 V176', fill: 'none', stroke: OURO, 'stroke-width': 10, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, s);
    const chamine = M.el('path', { d: 'M146 56 V30 H166 V74', fill: 'none', stroke: '#fff', 'stroke-width': 10, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, s);
    const brilho = M.el('div', { class: 'abs', style: { left: '-40px', top: '-30px', width: '290px', height: '260px', borderRadius: '50%', background: 'radial-gradient(closest-side,rgba(255,200,61,.5),rgba(255,200,61,0))', opacity: 0 } }, casa);
    const t0 = c.t.casa ?? c.de, tf = c.t.fluxo ?? t0 + 1.2, tFim = c.t.uma ?? c.ate - 3;
    const PER = 0.82, VEL = 190, N = Math.max(0, Math.floor((tFim - tf) / PER) + 1);
    const fichas = Array.from({ length: N }, (_, i) => {
      const el = M.el('div', { class: 'v-chip', style: { left: 0, top: '300px' } }, lay, `<b>R$</b><i>MÊS ${i + 1}</i>`);
      return { el, t: tf + i * PER };
    });
    return t => {
      const pc = pop(t, t0, 0.4), ent = M.seg(t, t0, t0 + 0.12);
      M.css(casa, { opacity: Math.min(ent, sai(t, c)), transform: { s: 0.5 + 0.5 * pc, y: (1 - pc) * 30 } });
      desenha(roof, E.outCubic(M.seg(t, t0, t0 + 0.35)));
      desenha(wall, E.outCubic(M.seg(t, t0 + 0.12, t0 + 0.5)));
      desenha(door, E.outCubic(M.seg(t, t0 + 0.28, t0 + 0.6)));
      desenha(chamine, E.outCubic(M.seg(t, t0 + 0.2, t0 + 0.55)));
      let pulso = 0;
      fichas.forEach(f => {
        const age = t - f.t, vis = age >= 0 && age < 2.45;
        if (age >= 0 && age < 0.35) pulso = Math.max(pulso, 1 - age / 0.35);
        if (!vis) { f.el.style.opacity = 0; return; }
        const p = E.outBack(M.seg(age, 0, 0.32), 2.1);
        const x = 322 + age * VEL + (1 - E.outCubic(M.seg(age, 0, 0.4))) * -90;
        const caiu = E.outBounce(M.seg(age, 0, 0.42));
        M.css(f.el, { left: x + 'px', opacity: Math.min(M.seg(age, 0, 0.08), 1 - M.seg(age, 1.95, 2.4), sai(t, c)),
          transform: { s: 0.3 + 0.7 * p, y: (1 - caiu) * -64, r: (1 - p) * -18 } });
      });
      M.css(brilho, { opacity: Math.min(1, pulso * 0.9) * sai(t, c) });
    };
  };


  /* ---------- palavra_chave: UMA VEZ ↓ PARA SEMPRE, grande, na área da janela ---------- */
  TIPOS.palavra_chave = (c, lay) => {
    const l1 = M.el('div', { class: 'big', style: { top: '400px', fontSize: '128px', whiteSpace: 'nowrap' } }, lay);
    const w1 = mascara(l1, tx(c.linha1 || 'uma vez'));
    const seta = M.el('div', { class: 'abs', style: { left: '470px', top: '590px', width: '140px', height: '110px' } }, lay);
    const ss = svg(seta, 140, 110, '0 0 140 110');
    M.el('path', { d: 'M70 6 V84 M30 48 L70 92 L110 48', fill: 'none', stroke: OURO, 'stroke-width': 16, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, ss);
    const l2 = M.el('div', { class: 'big', style: { top: '730px', fontSize: '86px', whiteSpace: 'nowrap' } }, lay);
    const w2 = mascara(l2, tx(c.linha2 || '[para sempre]'));
    const ta = c.t.uma ?? c.de, tb = c.t.sempre ?? ta + 1.2;
    return t => {
      const L = leg(); if (L) L.style.top = (c.leg_y || 905) + 'px';
      sobe(t, ta - 0.06, w1, c.ate - 0.3, 0.08);
      const ps = E.outBack(M.seg(t, ta + 0.25, ta + 0.55), 2);
      M.css(seta, { opacity: Math.min(M.seg(t, ta + 0.25, ta + 0.37), sai(t, c, 0.3)), transform: { y: (1 - ps) * -30 + Math.sin((t - ta) * 6) * 4 * ps } });
      sobe(t, tb - 0.06, w2, c.ate - 0.3, 0.1);
    };
  };

  /* ---------- pilha ---------- */
  TIPOS.pilha = (c, lay) => {
    // faixa de cima (acima da cabeça): os itens caem um a um e empilham de baixo para cima; no fim a pilha sai de lado
    const ALT = c.alt || 70, PASSO = c.passo || 80, BASE = c.base || (262 + 2 * PASSO);
    const itens = c.itens.map((it, k) => {
      const el = M.el('div', { class: 'v-pill', style: { left: '150px', width: '780px', height: ALT + 'px', paddingLeft: '30px', fontSize: '42px', borderRadius: '20px' } }, lay,
        `<span style="display:inline-block;width:12px;height:42px;border-radius:6px;background:${OURO};margin-right:22px"></span><span>${tx(it.texto).replace(/<span class="g">/g, '<span class="v-ouro">')}</span>`);
      return { el, k, y: BASE - k * PASSO };
    });
    const tCai = c.t.cai ?? c.ate - 0.5;
    return t => {
      itens.forEach(({ el, k, y }) => {
        const t0 = c.t['item' + k] - 0.12, age = t - t0;
        if (age < 0) { el.style.opacity = 0; return; }
        const queda = E.outBack(M.seg(age, 0, 0.34), 2.4);
        let dy = (1 - queda) * -26, esc = 0.8 + 0.2 * queda, op = M.seg(age, 0, 0.08);
        const ac = t - (tCai + k * 0.06);
        if (ac > 0) { const g = E.inCubic(M.seg(ac, 0, 0.35)); dy += g * 34; esc *= 1 - 0.12 * g; op *= 1 - M.seg(ac, 0.12, 0.38); }
        const bate = itens.some((o, j) => j === k + 1 && (t - (c.t['item' + j] - 0.12 + 0.3)) > 0 && (t - (c.t['item' + j] - 0.12 + 0.3)) < 0.18) ? 4 : 0;
        M.css(el, { top: y + 'px', opacity: Math.min(op, sai(t, c, 0.05)), transform: { y: dy + bate * Math.sin(t * 70), s: esc } });
      });
    };
  };

  /* ---------- contador (odômetro de 10 para 100) ---------- */
  TIPOS.contador = (c, lay) => {
    const A0 = c.de0 ?? 10, A1 = c.ate_valor ?? 100, TAM = c.tamanho || 250, CW = Math.round(TAM * 0.7), CELL = Math.round(TAM * 1.02);
    const Y = c.y || 255;
    const flash = M.el('div', { class: 'lay', style: { background: '#fff', opacity: 0 } }, lay);
    const aura = M.el('div', { class: 'abs', style: { left: '90px', top: (Y - 60) + 'px', width: '900px', height: (TAM + 160) + 'px', borderRadius: '50%', background: 'radial-gradient(closest-side,rgba(255,200,61,.55),rgba(255,200,61,0))', opacity: 0 } }, lay);
    const box = M.el('div', { class: 'v-num', style: { left: '0px', top: Y + 'px', width: W + 'px', height: CELL + 'px', overflow: 'visible' } }, lay);
    const mkCol = (entradas, x) => {
      const col = M.el('div', { class: 'col', style: { left: x + 'px', top: Math.round(CELL * 0.1) + 'px', width: CW + 'px', height: Math.round(CELL * 0.8) + 'px', fontSize: TAM + 'px' } }, box);
      const strip = M.el('div', { class: 'strip', style: { top: -Math.round(CELL * 0.1) + 'px' } }, col);
      entradas.forEach(e => M.el('div', { style: { height: CELL + 'px', lineHeight: CELL + 'px', ...ouroTxt } }, strip, e === '' ? '&nbsp;' : e));
      return strip;
    };
    const ouros = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0'];
    const x0 = (W - 3 * CW) / 2;
    const sH = mkCol(['', '1'], x0), sT = mkCol(ouros, x0 + CW), sU = mkCol(ouros, x0 + 2 * CW);
    const rot = M.el('div', { class: 'abs', style: { left: 0, width: W + 'px', top: (Y + CELL + 22) + 'px', textAlign: 'center', fontFamily: FM, fontWeight: 800, fontSize: '38px', letterSpacing: '.08em', color: '#fff', textShadow: '0 4px 16px rgba(0,0,0,.7)' } }, lay);
    const tIni = c.t.mostra ?? c.de, tRoda = c.t.roda, tBate = c.t.bate;
    const valor = t => A0 + (A1 - A0) * E.inCubic(M.seg(t, tRoda, tBate));
    const vid = () => st.querySelector(':scope > .abs');
    return t => {
      const L0 = leg(); if (L0) L0.style.top = (c.leg_y || 905) + 'px';
      const v = valor(t), vp = valor(t - 1 / 30), vel = Math.abs(v - vp) * 30;
      const oH = Math.max(0, Math.min(1, (v - (A1 - 10)) / 10));
      const oT = v / 10, oU = v % 10;
      const blur = Math.min(10, vel * 0.04);
      sH.parentElement.style.visibility = oH < 0.03 ? 'hidden' : 'visible';
      sH.style.transform = `translateY(${-oH * CELL}px)`;
      sT.style.transform = `translateY(${-oT * CELL}px)`; sT.style.filter = blur > 0.4 ? `blur(${blur.toFixed(1)}px)` : 'none';
      sU.style.transform = `translateY(${-oU * CELL}px)`; sU.style.filter = blur > 0.4 ? `blur(${(blur * 1.3).toFixed(1)}px)` : 'none';
      const bate = t - tBate;
      const golpe = bate >= 0 ? E.outBack(M.seg(bate, 0, 0.3), 3.2) : 0;
      const ent = E.outBack(M.seg(t, tIni - 0.05, tIni + 0.35), 2);
      const esc = (0.82 + 0.18 * ent) * (bate >= 0 ? 1 + 0.09 * (1 - golpe) : 1);
      M.css(box, { opacity: Math.min(M.seg(t, tIni - 0.05, tIni + 0.05), sai(t, c)),
        transform: { x: -(1 - oH) * CW / 2, s: esc, y: bate >= 0 && bate < 0.4 ? Math.sin(bate * 90) * 6 * (1 - bate / 0.4) : 0 } });
      M.css(aura, { opacity: Math.min(sai(t, c), bate >= 0 ? 0.9 * (1 - M.seg(bate, 0, 1.2)) + 0.2 : 0) });
      M.css(flash, { opacity: bate >= 0 && bate < 0.14 ? 0.5 * (1 - bate / 0.14) : 0 });
      // tremida da imagem na batida (só o vídeo, não a cena)
      const v0 = vid();
      if (v0) v0.style.translate = (bate >= 0 && bate < 0.35) ? `${Math.sin(bate * 140) * 14 * (1 - bate / 0.35)}px ${Math.cos(bate * 120) * 11 * (1 - bate / 0.35)}px` : '';
      const txt = t < tRoda ? 'VENDAS · NO PRIMEIRO MÊS' : (bate < 0 ? 'DAQUI UM ANO…' : 'VENDAS · POR SEMANA');
      if (rot.textContent !== txt) rot.textContent = txt;
      M.css(rot, { opacity: Math.min(M.seg(t, tIni + 0.15, tIni + 0.3), sai(t, c)), transform: { y: (1 - ent) * 20 } });
    };
  };

  /* ---------- rede ---------- */
  const CENTRO = [540, 545], RX = 1.5;                         // rede elíptica, mais larga que alta
  const raios = [0, 88, 168, 238, 300];
  function geraNos() {
    // geração 0: 1 nó; 1: 3; 2: 9; 3: 18; 4: 36. Ângulos fixos (nenhum acaso: o mesmo quadro sai igual sempre).
    const nos = [{ g: 0, x: CENTRO[0], y: CENTRO[1], pai: null, ang: 0 }];
    const ang1 = [-90, 30, 150];
    let ant = ang1.map((a, i) => ({ g: 1, ang: a, pai: 0 }));
    nos.push(...ant);
    const filhos = (pais, n, abre, g) => {
      const out = [];
      pais.forEach(p => { const k = nos.indexOf(p); for (let i = 0; i < n; i++) out.push({ g, ang: p.ang + (i - (n - 1) / 2) * abre, pai: k }); });
      return out;
    };
    const g2 = filhos(ant, 3, 38, 2); nos.push(...g2);
    const g3 = filhos(g2, 2, 17, 3); nos.push(...g3);
    const g4 = filhos(g3, 2, 8.5, 4); nos.push(...g4);
    nos.forEach(n => { if (n.g > 0) { const r = raios[n.g], a = n.ang * Math.PI / 180; n.x = CENTRO[0] + Math.cos(a) * r * RX; n.y = CENTRO[1] + Math.sin(a) * r; } });
    return nos;
  }
  const TAMANHO = [58, 40, 30, 21, 14];
  TIPOS.rede = (c, lay) => {
    const semente = c.modo_rede === 'semente';
    const nos = geraNos();
    const ger = [c.t.g0 ?? c.de, c.t.g1, c.t.g2, c.t.g3, c.t.g4 ?? c.t.g3 + 0.7];
    const rotulos = c.rotulos || ['', '', '', '', ''];
    const camada = M.el('div', { class: 'lay' }, lay);
    const sl = svg(camada, W, H, `0 0 ${W} ${H}`);
    const linhas = nos.map(n => n.pai == null ? null : M.el('path', { fill: 'none', stroke: n.g <= 2 ? OURO : 'rgba(255,255,255,.55)', 'stroke-width': n.g <= 1 ? 5 : n.g === 2 ? 3.5 : 2.4, 'stroke-linecap': 'round' }, sl));
    const els = nos.map(n => {
      const d = TAMANHO[n.g];
      const cor = n.g <= 2 ? `radial-gradient(circle at 35% 30%,#FFF1B8,${OURO} 55%,${OURO2})` : `radial-gradient(circle at 35% 30%,#fff,#e9e2d0)`;
      return M.el('div', { class: 'abs', style: { width: d + 'px', height: d + 'px', borderRadius: '50%', background: cor, boxShadow: n.g <= 2 ? `0 0 ${14 + d / 2}px rgba(255,200,61,.65)` : '0 0 14px rgba(255,255,255,.4)', left: 0, top: 0, opacity: 0 } }, lay);
    });
    // semente: gota dourada com um broto, no lugar do nó 0
    let broto = null, anel = null;
    if (semente) {
      broto = M.el('div', { class: 'abs', style: { left: (CENTRO[0] - 60) + 'px', top: (CENTRO[1] - 90) + 'px', width: '120px', height: '150px' } }, lay);
      const sb = svg(broto, 120, 150, '0 0 120 150');
      M.el('path', { d: 'M60 36 C98 66 98 126 60 140 C22 126 22 66 60 36 Z', fill: `url(#g)`, stroke: '#fff', 'stroke-width': 4 }, sb).style.fill = OURO;
      M.el('path', { d: 'M60 40 C60 24 64 14 78 6 M60 30 C54 18 44 14 32 12', fill: 'none', stroke: '#9BE564', 'stroke-width': 7, 'stroke-linecap': 'round' }, sb);
    }
    anel = M.el('div', { class: 'abs', style: { width: '90px', height: '90px', borderRadius: '50%', border: `4px solid ${OURO}`, left: (CENTRO[0] - 45) + 'px', top: (CENTRO[1] - 45) + 'px', opacity: 0 } }, lay);
    const tags = rotulos.map((txt, g) => {
      if (!txt) return null;
      const alvo = nos.find(n => n.g === g && n.g > 0) || nos[0];
      const el = M.el('div', { class: 'v-tag', style: { left: 0, top: 0, opacity: 0 } }, lay, txt);
      return { el, alvo, g };
    });
    const lugar = (n, t) => {                                 // posição com flutuação leve e "nascimento" a partir do pai
      const fl = [Math.sin(t * 0.9 + n.x * 0.013) * 3.5, Math.cos(t * 0.8 + n.y * 0.017) * 3.5];
      if (n.g === 0) return [n.x + fl[0] * 0.4, n.y + fl[1] * 0.4];
      const p = nos[n.pai], q = E.outBack(M.seg(t, ger[n.g], ger[n.g] + 0.55), 1.6);
      return [M.lerp(p.x, n.x, q) + fl[0], M.lerp(p.y, n.y, q) + fl[1]];
    };
    return t => {
      const L = leg(); if (L) L.style.top = (c.leg_y || 905) + 'px';          // a legenda fica logo acima da janelinha
      const fim = sai(t, c, 0.55);
      lay.style.opacity = 1;
      const cache = nos.map(n => lugar(n, t));
      nos.forEach((n, i) => {
        const el = els[i], d = TAMANHO[n.g], tg = ger[n.g];
        const q = E.outBack(M.seg(t, tg, tg + 0.5), 2.2), vis = n.g === 0 ? (semente ? 0 : M.seg(t, tg, tg + 0.1)) : M.seg(t, tg, tg + 0.05);
        const [x, y] = cache[i];
        // uma pulsação viaja de um geração para a seguinte logo depois que ela nasce
        const pulso = 1 + 0.35 * Math.max(0, 1 - Math.abs(t - (tg + 0.5)) / 0.25) * (n.g ? 1 : 0.4);
        M.css(el, { left: (x - d / 2) + 'px', top: (y - d / 2) + 'px', opacity: Math.min(vis, fim), transform: { s: Math.max(0.01, q) * pulso } });
        if (linhas[i]) {
          const p = cache[n.pai];
          linhas[i].setAttribute('d', `M ${p[0].toFixed(1)} ${p[1].toFixed(1)} L ${x.toFixed(1)} ${y.toFixed(1)}`);
          desenha(linhas[i], E.outCubic(M.seg(t, tg + 0.02, tg + 0.45)));
          linhas[i].style.opacity = fim;
        }
      });
      if (broto) {
        const bq = E.outBack(M.seg(t, c.de, c.de + 0.5), 2), bs = 1 + 0.06 * Math.sin((t - c.de) * 5);
        const some = 1 - E.inOutCubic(M.seg(t, ger[1] - 0.1, ger[1] + 0.35));
        M.css(broto, { opacity: Math.min(some, fim) * M.seg(t, c.de, c.de + 0.1), transform: { s: bq * bs, y: (1 - bq) * 50 } });
        els[0].style.opacity = Math.min(M.seg(t, ger[1] - 0.05, ger[1] + 0.1), fim);
      }
      const ta = ger[1];
      M.css(anel, { opacity: fim * (t >= ta - 0.05 && t < ta + 0.7 ? 1 - M.seg(t, ta - 0.05, ta + 0.7) : 0), transform: { s: 1 + 4.2 * E.outCubic(M.seg(t, ta - 0.05, ta + 0.7)) } });
      tags.forEach(tg => {
        if (!tg) return;
        const t0 = ger[tg.g] + 0.3, p = pop(t, t0, 0.3), [x, y] = cache[nos.indexOf(tg.alvo)];
        void x; void y;
        M.css(tg.el, { left: '150px', top: (258 + (tg.g - 1) * 52) + 'px', opacity: Math.min(M.seg(t, t0, t0 + 0.08), fim) * (t < ger[tg.g + 1] - 0.0 ? 1 : 1), transform: { s: 0.7 + 0.3 * p } });
      });
    };
  };

  /* ---------- legenda_cor: palavras-chave da legenda em ouro; legenda maior no gancho ---------- */
  TIPOS.legenda_cor = (c, lay) => {
    const chaves = new Set((c.palavras || []).map(w => w.toLowerCase()));
    const limpa = w => w.toLowerCase().replace(/[^0-9a-zà-ú]/g, '');
    const naTelaC = c4 => { const i = imgV(); if (!i) return null; const ri = i.getBoundingClientRect(), sr = st.getBoundingClientRect(), k = ri.width / 1080;
      return [ri.left - sr.left + c4[0] * k, ri.top - sr.top + c4[1] * k, ri.left - sr.left + c4[2] * k, ri.top - sr.top + c4[3] * k]; };
    return t => {
      const L = leg(); if (!L) return;
      [...L.children].forEach(sp => { sp.style.color = chaves.has(limpa(sp.textContent)) ? OURO : ''; });
      for (const k of window.PLANO.cenas) {
        if (k.modo !== 'janela' && k.modo !== 'cheia') continue;
        if ((t > k.de - 0.12 && t < k.de + 0.34) || (t > k.ate - 0.36 && t < k.ate + 0.06)) { L.style.opacity = 0; return; }
      }
      if (+L.style.opacity === 0) return;
      // a legenda desvia dos olhos e da boca do instante (rosto do trecho + zoom da câmera)
      const r = (window.PLANO.rostos || []).find(r => t >= r.de - 1e-3 && t < r.ate && r.olhos_boca);
      if (!r || c.sem_desvio) return;
      const o = naTelaC(r.olhos_boca); if (!o) return;
      const h = L.offsetHeight || 96, top = parseFloat(L.style.top) || 0;
      if (top < o[3] + 20 && top + h > o[1] - 20) {
        const abaixo = o[3] + 26;
        L.style.top = (abaixo + h <= 1525 ? abaixo : Math.max(236, o[1] - h - 30)) + 'px';
      }
    };
  };

  /* ---------- capa: o último quadro vira capa de revista (foto congelada + logotipo + chamada) ---------- */
  TIPOS.capa = (c, lay) => {
    const tf = c.t.congela ?? c.de + 0.2;
    const q = Math.max(0, Math.min(window.PLANO.quadros.n - 1, Math.floor(tf * window.PLANO.fps)));
    const url = `${window.PLANO.quadros.pasta}/q${String(q + 1).padStart(5, '0')}.jpg`;
    const pag = M.el('div', { class: 'lay', style: { background: 'linear-gradient(180deg,#F6F0E2,#E9DFC9)' } }, lay);
    M.el('div', { class: 'abs', style: { left: '34px', top: '34px', right: '34px', bottom: '34px', border: '3px solid #17120a', pointerEvents: 'none' } }, pag);
    const mast = M.el('div', { class: 'abs', style: { left: '140px', width: '800px', top: '252px', textAlign: 'center', fontFamily: "'DM Serif Display','Playfair Display',serif", fontSize: '150px', lineHeight: '1', color: '#17120a', letterSpacing: '6px', whiteSpace: 'nowrap' } }, pag, c.logo || 'NEXACOS INTELLIGENCE');
    const foto = M.el('div', { class: 'abs', style: { left: '70px', top: '444px', width: '940px', height: '800px', overflow: 'hidden', boxShadow: '0 20px 50px rgba(0,0,0,.35)' } }, pag);
    const rf = (window.PLANO.rostos || []).find(r => tf >= r.de - 1e-3 && tf < r.ate && r.caixa);
    const SC = 1.0, fcx = rf ? rf.caixa[0] + rf.caixa[2] / 2 : 520, fcy = rf ? rf.caixa[1] + rf.caixa[3] * 0.45 : 800;
    const esq = Math.min(0, Math.max(940 - 1080 * SC, 470 - fcx * SC)), topo = Math.min(0, Math.max(820 - 1920 * SC, 340 - fcy * SC));
    const im = M.el('img', { class: 'abs', src: url, style: { left: esq + 'px', top: topo + 'px', width: (1080 * SC) + 'px', transformOrigin: '50% 40%' } }, foto);
    const grad = M.el('div', { class: 'abs', style: { left: 0, right: 0, bottom: 0, height: '320px', background: 'linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.78))' } }, foto);
    const tagE = M.el('div', { class: 'v-tag', style: { left: '150px', top: '468px', opacity: 0 } }, pag, c.etiqueta_e || '');
    const tagD = M.el('div', { class: 'v-tag', style: { right: '150px', top: '468px', opacity: 0 } }, pag, c.etiqueta_d || '');
    const man = M.el('div', { class: 'abs', style: { left: '150px', width: '780px', top: '1066px', textAlign: 'left', fontFamily: "'Playfair Display',serif", fontStyle: 'italic', fontWeight: 600, fontSize: '78px', lineHeight: '1.04', color: '#fff', textShadow: '0 4px 18px rgba(0,0,0,.6)' } }, pag, tx(c.manchete || '').replace(/<span class="g">/g, `<span style="color:${OURO}">`));
    const cta = M.el('div', { class: 'abs', style: { left: '170px', width: '740px', top: '1330px', height: '112px', borderRadius: '56px', background: 'linear-gradient(180deg,#FFD66B,#FFB020)', boxShadow: '0 16px 40px rgba(0,0,0,.35)', fontFamily: F, fontWeight: 900, fontSize: '50px', lineHeight: '112px', textAlign: 'center', color: '#17120a', letterSpacing: '.02em' } }, pag, c.cta || '');
    const seta = M.el('div', { class: 'abs', style: { left: '505px', top: '1458px', width: '70px', height: '60px' } }, pag, '<svg viewBox="0 0 24 24" width="70" height="60"><path d="M12 3v15M5 12l7 7 7-7" stroke="#17120a" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>');
    return t => {
      const e = E.outExpo(M.seg(t, c.de, c.de + 0.45));
      im.style.transform = `scale(${1.04 - 0.04 * E.outCubic(M.seg(t, c.de, c.de + 2.4))})`;
      M.css(pag, { transform: { y: (1 - e) * 60 }, opacity: M.seg(t, c.de, c.de + 0.12) });
      M.css(mast, { opacity: M.seg(t, c.de + 0.1, c.de + 0.25), transform: { y: (1 - E.outBack(M.seg(t, c.de + 0.1, c.de + 0.5), 1.6)) * -36, s: 1 } });
      const pt = E.outBack(M.seg(t, c.de + 0.35, c.de + 0.7));
      M.css(tagE, { opacity: M.seg(t, c.de + 0.35, c.de + 0.45), transform: { s: 0.7 + 0.3 * pt } });
      M.css(tagD, { opacity: M.seg(t, c.de + 0.45, c.de + 0.55), transform: { s: 0.7 + 0.3 * pt } });
      const tm = c.t.manchete ?? c.de + 0.6, pm = E.outCubic(M.seg(t, tm, tm + 0.45));
      M.css(man, { opacity: pm, transform: { y: (1 - pm) * 40 } });
      const tc = c.t.cta ?? c.de + 1.4, pc = pop(t, tc, 0.4);
      M.css(cta, { opacity: M.seg(t, tc, tc + 0.1), transform: { s: 0.7 + 0.3 * pc } });
      M.css(seta, { opacity: M.seg(t, tc + 0.2, tc + 0.35), transform: { y: Math.abs(Math.sin((t - tc) * 6)) * 14 } });
    };
  };
});
