/* video.js · estudio-video
   Monta o quadro inteiro a partir de window.PLANO (gerado pelo montar.py):
   vídeo cortado (com câmera viva e janela), legenda palavra por palavra e cenas presas às palavras.
   Usa o runtime motion.js (MIT, kit Motion Studio). render(t) é função pura do tempo. */
(function () {
  'use strict';
  const P = window.PLANO, E = M.ease, K = P.marca;
  const ANIMADO = P.formato === 'animado';                       // só narração: sem vídeo, sem câmera, sem legenda
  const W = 1080, H = 1920, Z = P.zona;                          // zona segura [x0, y0, x1, y1]
  const st = M.$('#stage');
  const grad = K.degrade || ['#FFC351', '#FF4B29', '#FF0296'];
  const GRAD = `linear-gradient(100deg,${grad.join(',')})`;
  const GRAD4 = `linear-gradient(135deg,${(K.degrade4 || grad).join(',')})`;
  const css = document.createElement('style');
  css.textContent = `
  #stage{position:relative;width:${W}px;height:${H}px;overflow:hidden;background:${K.fundo}}
  .abs{position:absolute} .lay{position:absolute;inset:0}
  .big{position:absolute;left:${Z[0]}px;width:${Z[2] - Z[0]}px;text-align:center;font-family:${K.fonte_titulo};font-weight:900;
       line-height:1.02;letter-spacing:-1px;text-transform:uppercase;color:#fff;text-shadow:0 8px 30px rgba(0,0,0,.55)}
  .g{background:${GRAD};-webkit-background-clip:text;background-clip:text;color:transparent;text-shadow:none}
  .mono{font-family:${K.fonte_rotulo};font-weight:700;letter-spacing:.04em}
  .card{position:absolute;box-sizing:border-box;border-radius:26px;background:rgba(24,24,24,.94);box-shadow:0 0 0 2px rgba(255,255,255,.07),0 16px 40px rgba(0,0,0,.45)}
  .glow{position:absolute;inset:0;background:radial-gradient(60% 35% at 15% 8%,rgba(255,75,41,.22),rgba(12,12,12,0) 70%),radial-gradient(60% 35% at 90% 95%,rgba(53,98,221,.25),rgba(12,12,12,0) 70%)}
  #leg{position:absolute;left:${Z[0]}px;width:${Z[2] - Z[0]}px;text-align:center;font-family:${K.fonte_legenda};font-weight:900;
       font-size:${(P.legenda || {}).tamanho || 64}px;line-height:1.08;text-transform:uppercase;color:#fff;
       text-shadow:0 4px 18px rgba(0,0,0,.75),0 0 3px rgba(0,0,0,.9)}
  #leg span{display:inline-block;margin:0 .14em}
  #leg.forte{-webkit-text-stroke:10px rgba(0,0,0,.85);paint-order:stroke fill}
  #leg.discreto{font-size:${Math.round(((P.legenda || {}).tamanho || 64) * 0.72)}px;text-transform:none;font-weight:700;text-shadow:none}
  #leg.discreto span{background:rgba(12,12,16,.55);border-radius:12px;padding:.06em .3em}
  `;
  document.head.appendChild(css);
  const tx = s => String(s).replace(/\[([^\]]+)\]/g, '<span class="g">$1</span>');   // [palavra] = degradê

  /* ---------- camadas ---------- */
  const L = { fundo: M.el('div', { class: 'lay' }, st) };
  const brilho = M.el('div', { class: 'glow' }, L.fundo);
  const vid = M.el('div', { class: 'abs', style: { overflow: 'hidden', left: 0, top: 0, width: W + 'px', height: H + 'px' } }, st);
  const img = M.el('img', { class: 'abs', style: { left: 0, top: 0, width: W + 'px', height: H + 'px', transformOrigin: '0 0' } }, vid);
  const winRing = M.el('div', { class: 'abs', style: { borderRadius: '38px', boxShadow: '0 0 0 3px rgba(255,255,255,.10),0 24px 60px rgba(0,0,0,.6)', pointerEvents: 'none' } }, st);
  L.cenas = M.el('div', { class: 'lay' }, st);
  const leg = M.el('div', { id: 'leg', class: (P.legenda && P.legenda.estilo) || 'forte' }, st);

  /* ---------- quadros do vídeo ---------- */
  if (ANIMADO) { vid.style.display = 'none'; winRing.style.display = 'none'; leg.style.display = 'none'; }
  let qAtual = -1;
  const quadro = t => Math.max(0, Math.min(P.quadros.n - 1, Math.floor(t * P.fps + 1e-6)));
  async function poeQuadro(t) {
    if (ANIMADO) return;
    const q = quadro(t);
    if (q === qAtual) return;
    qAtual = q;
    const rec = P.recorte && P.recorte.faixas.some(([a, b]) => q >= a && q <= b);   // fundo trocado: a pessoa recortada
    img.src = rec ? `${P.recorte.pasta}/q${String(q + 1).padStart(5, '0')}.webp` : `${P.quadros.pasta}/q${String(q + 1).padStart(5, '0')}.jpg`;
    try { await img.decode(); } catch (e) { }
  }

  /* ---------- câmera: zoom alternado por trecho + aproximações + janela ---------- */
  // centro do zoom: o rosto do trecho do corte em que o instante cai (rosto.py mede um por trecho); sem ele, o do vídeo
  const centro = cx => [cx[0] + cx[2] / 2, cx[1] + cx[3] * 0.45];
  const RGERAL = P.rosto ? centro(P.rosto) : [W / 2, H / 2];
  const focoEm = t => { const r = (P.rostos || []).find(r => t >= r.de - 1e-3 && t < r.ate); return r && r.caixa ? centro(r.caixa) : RGERAL; };
  // câmera viva (camera.py): um zoom de base por bloco (frase), com troca seca; sem blocos, alterna a cada corte
  function zoomEm(t) {
    let z;
    const bl = P.camera.blocos || [];
    if (bl.length) z = (bl.find(b => t >= b.de && t < b.ate) || bl[bl.length - 1]).zoom;
    else { let k = 0; for (const j of P.camera.emendas) if (t >= j) k++; z = (k % 2) ? P.camera.alterna : 1; }
    for (const a of P.camera.aproxima) {
      const ent = E.outCubic(M.seg(t, a.t, a.t + (a.entra || 0.28))), sai = E.inOutCubic(M.seg(t, a.t + a.dura, a.t + a.dura + (a.volta || 0.35)));
      const p = ent * (1 - sai);
      z = a.absoluto ? Math.max(z, z + (a.nivel - z) * p) : z * (1 + (a.nivel - 1) * p);   // automática: vai até o nível; à mão: multiplica
    }
    return z;
  }
  function modoEm(t) {           // 0..1 de janela e de tela cheia, com transição de 0,35 s
    let jan = 0, cheia = 0;
    for (const c of P.cenas) {
      if (c.modo !== 'janela' && c.modo !== 'cheia') continue;
      const p = E.inOutCubic(M.seg(t, c.de - 0.05, c.de + 0.3)) * (1 - E.inOutCubic(M.seg(t, c.ate - 0.3, c.ate + 0.05)));
      if (c.modo === 'janela') jan = Math.max(jan, p); else cheia = Math.max(cheia, p);
    }
    return { jan, cheia };
  }
  function camera(t) {
    if (ANIMADO) return;
    const z = zoomEm(t), { jan, cheia } = modoEm(t), [fx, fy] = focoEm(t);
    // tela inteira: zoom central na horizontal e na altura do rosto, sem mostrar borda
    let s1 = z, x1 = Math.min(0, Math.max(W - W * z, (W / 2) * (1 - z))), y1 = Math.min(0, Math.max(H - H * z, fy * (1 - z)));
    // janela: vídeo cobre a caixa, rosto no centro
    const [bx, by, bw, bh] = P.janela;
    const s2 = Math.max(bw / W, bh / H) * 1.18;
    const x2 = Math.min(0, Math.max(bw - W * s2, bw / 2 - fx * s2)), y2 = Math.min(0, Math.max(bh - H * s2, bh / 2 - fy * s2));
    const L2 = (a, b) => M.lerp(a, b, jan);
    const box = [L2(0, bx), L2(0, by), L2(W, bw), L2(H, bh)];
    // tela cheia entra por íris (sem crossfade): o vídeo fica inteiro por baixo até a íris cobrir tudo
    M.css(vid, { left: box[0] + 'px', top: box[1] + 'px', width: box[2] + 'px', height: box[3] + 'px', borderRadius: L2(0, 38) + 'px',
      opacity: 1, visibility: cheia > 0.999 ? 'hidden' : 'visible' });
    M.css(img, { transform: `translate(${L2(x1, x2)}px,${L2(y1, y2)}px) scale(${L2(s1, s2)})` });
    M.css(winRing, { left: box[0] + 'px', top: box[1] + 'px', width: box[2] + 'px', height: box[3] + 'px', opacity: jan * (1 - cheia) });
  }

  /* ---------- legenda palavra por palavra ---------- */
  const escondida = t => P.esconder.some(([a, b]) => t >= a && t < b);
  let legAtual = null;
  function legenda(t) {
    if (ANIMADO) return;
    const g = P.legenda.grupos.find(g => t >= g.ini && t < g.fim);
    const vis = g ? g.palavras.filter(p => !p.oculta) : [];                 // palavra que a peça já escreve sai (montar.py)
    if (!g || !vis.length || escondida(t)) { leg.style.opacity = 0; return; }
    if (legAtual !== g) { leg.innerHTML = vis.map(p => `<span>${p.w}</span>`).join(' '); legAtual = g; }
    const spans = leg.children;
    vis.forEach((p, i) => { spans[i].style.visibility = t >= p.ini - 0.02 ? 'visible' : 'hidden'; });
    const q = E.outBack(M.seg(t, g.ini, g.ini + 0.12));
    M.css(leg, { opacity: 1, top: (g.y ?? P.legenda.y) + 'px', transform: { s: 0.9 + 0.1 * q } });   // altura por trecho (montar.py)
  }

  /* ---------- recursos de motion importados do kit Motion Studio (Augusto Fonte, MIT; ver licencas/) ---------- */
  // 1. Subida de máscara (template.html do kit): cada palavra sobe de dentro da própria máscara e sai para cima.
  function mascara(el, html) {
    el.innerHTML = '';
    const tmp = document.createElement('div'); tmp.innerHTML = html;
    const ws = [];
    const add = (txt, g) => txt.split(/\s+/).filter(Boolean).forEach(w => {
      const o = M.el('span', { style: { display: 'inline-block', overflow: 'hidden', verticalAlign: 'top', padding: '0.06em 0.04em 0.16em', margin: '-0.06em -0.04em -0.16em' } }, el);
      ws.push(M.el('span', { class: g ? 'g' : '', style: { display: 'inline-block' } }, o, w));
      el.appendChild(document.createTextNode(' '));
    });
    [...tmp.childNodes].forEach(n => add(n.textContent, n.nodeType === 1 && n.classList.contains('g')));
    return ws;
  }
  function sobe(t, t0, ws, tsai, each = 0.06) {
    // a saída inteira (todas as palavras) termina 0,02 s antes do fim da cena: a próxima nunca entra com esta saindo
    const passo = Math.min(0.03, 0.07 / Math.max(1, ws.length - 1));
    ws.forEach((w, i) => {
      const a = t0 + i * each;
      const q = E.outExpo(M.seg(t, a, a + 0.55));
      const o = tsai ? E.inCubic(M.seg(t, tsai + i * passo, tsai + 0.16 + i * passo)) : 0;
      w.style.transform = `translateY(${(1 - q) * 112 - o * 110}%) rotate(${(1 - q) * 5}deg)`;   // como o txt() do kit
      // antes da entrada e depois da saída a palavra fica 100% invisível: a máscara tem folga embaixo (acentos e
      // descendentes), então a 112% e girada o topo das letras aparecia (corte 02 v001: 1,8 s antes da entrada)
      w.style.visibility = t < a || o >= 1 ? 'hidden' : 'visible';
    });
  }
  // 2. Traço desenhado (M.draw do kit): sublinhado e círculo feitos à mão.
  function traco(parent, d, cor, larg = 10) {
    const s = M.el('svg', { width: W, height: H, style: { position: 'absolute', left: 0, top: 0, overflow: 'visible', pointerEvents: 'none' } }, parent);
    const pth = M.el('path', { d, fill: 'none', stroke: cor, 'stroke-width': larg, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, s);
    desenha(pth, 0); return pth;
  }
  // traço com ponta redonda vira um ponto quando ainda vale 0: esconde até começar a desenhar
  function desenha(pth, v) { M.draw(pth, v); pth.setAttribute('stroke-opacity', v > 0.002 ? 1 : 0); }   // atributo, para não vencer a camada escondida
  const circuloMao = (x, y, w, h) => { const cx = x + w / 2, cy = y + h / 2, rx = w / 2 + 26, ry = h / 2 + 22;
    return `M ${cx + rx * 0.2} ${cy - ry} C ${cx + rx * 1.1} ${cy - ry}, ${cx + rx * 1.05} ${cy + ry}, ${cx} ${cy + ry} S ${cx - rx * 1.08} ${cy + ry * 0.2}, ${cx - rx * 0.6} ${cy - ry * 0.85} S ${cx + rx * 0.5} ${cy - ry * 1.15}, ${cx + rx * 0.95} ${cy - ry * 0.55}`; };
  // 3. Contador (M.fmt + M.frameT do kit): número inteiro por quadro, algarismos de largura fixa.
  const conta = (t, t0, dur, ate, o = {}) => M.fmt(ate * E.outExpo(M.seg(M.frameT(t), t0, t0 + dur)), o);
  // 4. Digitação com ritmo humano (M.typewriter do kit).
  const digita = (txt, t, t0, cps = 18) => M.typewriter(txt, t, t0, { cps });

  /* ---------- cenas ---------- */
  const pop = (t, t0, d = 0.32) => E.outBack(M.seg(t, t0, t0 + d), 1.9);
  const fade = (t, a, b) => M.seg(t, a, b);
  const saida = (t, c) => 1 - fade(t, c.ate - 0.22, c.ate);
  const TIPOS = {};

  // Fundo trocado: um cenário atrás da pessoa recortada (recorte.py). Fica na camada de fundo (atrás do vídeo), então
  // cada um se liga e desliga sozinho pelo tempo (lista FUNDOS). Cenários prontos em código ou "imagem" do projeto/banco.
  const FUNDOS = [];
  const CENARIOS = {
    'estudio-escuro': `radial-gradient(40% 30% at 18% 12%, rgba(139,92,246,.55), transparent 70%), radial-gradient(35% 28% at 85% 18%, rgba(244,114,182,.45), transparent 70%), radial-gradient(60% 25% at 50% 100%, rgba(80,40,140,.55), transparent 70%), linear-gradient(180deg, #160d26 0%, #0d0817 60%, #1b1030 100%)`,
    'estudio-claro': `radial-gradient(45% 30% at 25% 10%, rgba(255,255,255,.95), transparent 70%), radial-gradient(40% 28% at 80% 15%, rgba(255,240,230,.8), transparent 70%), linear-gradient(180deg, #e9e6ef 0%, #cfcbd8 65%, #b9b4c6 100%)`,
    'degrade': `linear-gradient(160deg, ${(K.degrade || grad).join(',')})`,
  };
  TIPOS.fundo = (c, lay) => {
    const bg = M.el('div', { class: 'lay', style: { visibility: 'hidden', overflow: 'hidden' } }, L.fundo);
    const cena = M.el('div', { class: 'lay', style: { background: c.imagem ? `url("${c.imagem}") center/cover` : (CENARIOS[c.cenario || 'estudio-escuro'] || CENARIOS['estudio-escuro']), filter: c.desfoque ? `blur(${c.desfoque}px)` : '' } }, bg);
    const luzes = (c.luzes ?? !c.imagem) ? [0, 1, 2, 3, 4, 5, 6].map(i => M.el('div', { class: 'abs', style: { width: (60 + i * 17) + 'px', height: (60 + i * 17) + 'px', borderRadius: '50%', left: ((i * 173) % 980) + 'px', top: (180 + (i * 311) % 700) + 'px', background: i % 2 ? 'rgba(244,114,182,.35)' : 'rgba(139,92,246,.35)', filter: 'blur(14px)' } }, bg)) : [];
    // luz da pessoa para casar com o cenário (o quarto real tinge a pele): padrão por cenário, ou "luz" no plano
    const LUZ = { 'estudio-claro': { brilho: 1.18, saturacao: 0.8, contraste: 0.95 }, 'degrade': { brilho: 1.06, saturacao: 0.9 } };
    const luz = c.luz || LUZ[c.cenario] || null;
    const filtro = luz ? `brightness(${luz.brilho ?? 1}) saturate(${luz.saturacao ?? 1}) contrast(${luz.contraste ?? 1})` : '';
    FUNDOS.push(t => {
      const on = t >= c.de && t < c.ate;
      bg.style.visibility = on ? 'visible' : 'hidden';
      if (filtro && on) img.style.filter = filtro;
      else if (filtro && img.style.filter === filtro) img.style.filter = '';
      if (!on) return;
      const p = M.seg(t, c.de, c.ate);
      cena.style.transform = `scale(${1.08 - 0.06 * p})`;                    // deriva lenta: o fundo não fica morto
      luzes.forEach((l, i) => { l.style.transform = `translate(${Math.sin(t * 0.6 + i) * 20}px, ${Math.cos(t * 0.5 + i) * 14}px)`; });
    });
    return () => {};
  };

  TIPOS.destaque = (c, lay) => {
    const el = M.el('div', { class: 'big', style: { top: (c.y || 1180) + 'px', fontSize: (c.tamanho || 92) + 'px' } }, lay);
    const ws = mascara(el, tx(c.texto));
    let sub = null;
    return t => {
      const t0 = (c.t.entra || c.de) - 0.05;
      sobe(t, t0, ws, c.ate - 0.25);
      if (c.sublinha !== false) {
        // mede pela máscara (não se move): a palavra em si pode estar ainda deslocada para baixo, esperando subir,
        // e o traço ia parar 30 px abaixo do texto, em cima do rosto
        if (!sub) { const g = el.querySelector('.g'); if (g) { const m = g.parentElement.getBoundingClientRect(), s = st.getBoundingClientRect(), fs = parseFloat(getComputedStyle(g).fontSize); const b = { left: m.left + 0.04 * fs, right: m.right - 0.04 * fs, bottom: m.bottom - 0.16 * fs }; const y = b.bottom - s.top + 8; sub = traco(lay, `M ${b.left - s.left + 6} ${y} Q ${(b.left + b.right) / 2 - s.left} ${y + 14} ${b.right - s.left - 6} ${y - 2}`, grad[grad.length - 1], 9); } }
        if (sub) { desenha(sub, E.outCubic(M.seg(t, t0 + 0.45, t0 + 0.8))); sub.style.opacity = 1 - M.seg(t, c.ate - 0.25, c.ate - 0.05); }
      }
    };
  };

  TIPOS.gancho = (c, lay) => {
    const bol = M.el('div', { class: 'abs', style: { left: '250px', top: '250px', width: '580px', height: '118px', borderRadius: '60px', background: 'rgba(22,22,22,.92)', boxShadow: '0 0 0 2px rgba(255,255,255,.08),0 18px 40px rgba(0,0,0,.5)' } }, lay);
    const play = M.el('div', { class: 'abs', style: { left: '18px', top: '18px', width: '82px', height: '82px', borderRadius: '50%', background: GRAD4 } }, bol);
    M.el('div', { class: 'abs', style: { left: '32px', top: '24px', width: 0, height: 0, borderLeft: '26px solid #fff', borderTop: '17px solid transparent', borderBottom: '17px solid transparent' } }, play);
    const alt = [22, 40, 58, 34, 66, 48, 28, 54, 70, 38, 24, 46, 62, 36, 52, 30, 44, 60, 26, 40, 56, 34];
    const barras = alt.map((h, i) => M.el('div', { class: 'abs', style: { left: (125 + i * 19) + 'px', top: (59 - h / 2) + 'px', width: '7px', height: h + 'px', borderRadius: '4px', background: '#fff' } }, bol));
    const rot = M.el('div', { class: 'abs mono', style: { left: 0, width: W + 'px', top: '390px', textAlign: 'center', fontSize: '34px', color: '#fff', textShadow: '0 4px 14px rgba(0,0,0,.6)' } }, lay, c.rotulo || '');
    const linha = M.el('div', { class: 'big', style: { top: (c.y || 1180) + 'px', fontSize: '96px' } }, lay);
    const lws = mascara(linha, tx(c.texto));
    return t => {
      const tb = c.t.bolha || c.de, tl = c.t.entra, sai = M.seg(t, tl + 0.25, tl + 0.5);
      const pb = pop(t, tb);
      M.css(bol, { opacity: Math.min(1, M.seg(t, tb, tb + 0.1)) * (1 - sai), transform: { y: (1 - pb) * -30 - sai * 20, s: 0.9 + 0.1 * pb } });
      barras.forEach((b, i) => { b.style.transform = `scaleY(${0.25 + 0.75 * Math.abs(Math.sin((t - tb) * 9 + i * 0.7))})`; });
      { const tr = c.t.rotulo || tb + 0.2, ft = M.frameT(t), pr = M.seg(ft, tr, tr + 0.45);       // rótulo que decodifica (mono() do kit)
        rot.textContent = ft < tr ? '' : pr >= 1 ? (c.rotulo || '') : M.scramble(c.rotulo || '', Math.min(1, pr * 1.25), { tick: Math.floor(ft * 24) });
        M.css(rot, { opacity: 1 - sai }); }
      sobe(t, tl - 0.08, lws, c.ate - 0.25);
    };
  };

  TIPOS.lista = (c, lay) => {
    const top = c.topo || 250, gap = c.passo || 176;
    const itens = c.itens.map((it, k) => {
      const card = M.el('div', { class: 'card', style: { left: '160px', top: (top + k * gap) + 'px', width: '760px', height: '150px' } }, lay);
      M.el('div', { class: 'abs mono', style: { left: '26px', top: '31px', width: '88px', height: '88px', borderRadius: '22px', fontSize: '44px', lineHeight: '88px', textAlign: 'center', color: '#fff', background: GRAD4, fontWeight: 800 } }, card, c.marca === 'check' ? '✓' : String(k + 1));
      M.el('div', { class: 'abs', style: { left: '140px', right: '24px', top: 0, bottom: 0, display: 'flex', alignItems: 'center', fontFamily: K.fonte_titulo, fontWeight: 800, fontSize: '44px', lineHeight: 1.1, color: '#fff' } }, card, `<div>${tx(it.texto)}</div>`);
      return card;
    });
    const fecho = c.fecho ? M.el('div', { class: 'big', style: { top: (top + c.itens.length * gap + 30) + 'px', fontSize: (c.fecho.tamanho || 64) + 'px', whiteSpace: 'nowrap' } }, lay, tx(c.fecho.texto)) : null;
    return t => {
      itens.forEach((el, k) => { const t0 = Math.max(c.de + 0.12 + k * 0.2, c.t['item' + k] - 0.12), p = pop(t, t0); M.css(el, { opacity: Math.min(M.seg(t, t0, t0 + 0.1), saida(t, c)), transform: { y: (1 - p) * 40, s: 0.85 + 0.15 * p } }); });
      if (fecho) { const t0 = c.t.fecho - 0.1, p = pop(t, t0); M.css(fecho, { opacity: Math.min(M.seg(t, t0, t0 + 0.1), saida(t, c)), transform: { y: (1 - p) * 30, s: 0.85 + 0.15 * p } }); }
    };
  };

  TIPOS.tela = (c, lay) => {
    const bg = M.el('div', { class: 'lay', style: { background: K.fundo } }, lay); M.el('div', { class: 'glow' }, bg);
    const [x0, y0, x1, y1] = [Z[0], Z[1], Z[2], Z[3]], jw = x1 - x0, jh = y1 - y0;
    const jan = M.el('div', { class: 'abs', style: { left: x0 + 'px', top: y0 + 'px', width: jw + 'px', height: jh + 'px', borderRadius: '30px', overflow: 'hidden', background: '#0e0e0e', boxShadow: '0 0 0 2px rgba(255,255,255,.09),0 30px 70px rgba(0,0,0,.6)' } }, lay);
    const quadros = c.imagens.map(im => {
      const k = jw / im.recorte[2];
      const cx = M.el('div', { class: 'abs', style: { left: 0, top: 0, width: jw + 'px', height: (im.recorte[3] * k) + 'px', overflow: 'hidden' } }, jan);
      const i = M.el('img', { class: 'abs', src: im.src, style: { left: (-im.recorte[0] * k) + 'px', top: (-im.recorte[1] * k) + 'px', width: (im.largura * k) + 'px' } }, cx);
      const circulos = (im.destaques || []).map(d => d.circulo ? traco(cx, circuloMao((d.caixa[0] - im.recorte[0]) * k, (d.caixa[1] - im.recorte[1]) * k, d.caixa[2] * k, d.caixa[3] * k), grad[grad.length - 1], 8) : null);
      const caixas = (im.destaques || []).map(d => d.circulo ? M.el('div', {}, cx) : M.el('div', { class: 'abs', style: { left: ((d.caixa[0] - im.recorte[0]) * k - 8) + 'px', top: ((d.caixa[1] - im.recorte[1]) * k - 8) + 'px', width: (d.caixa[2] * k + 16) + 'px', height: (d.caixa[3] * k + 16) + 'px', borderRadius: '18px', padding: '4px', background: GRAD4, WebkitMask: 'linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0)', WebkitMaskComposite: 'xor', maskComposite: 'exclude' } }, cx));
      const toque = im.toque ? M.el('div', { class: 'abs', style: { width: '90px', height: '90px', borderRadius: '50%', border: '6px solid #fff', boxShadow: '0 0 30px rgba(255,255,255,.6)', left: ((im.toque.xy[0] - im.recorte[0]) * k - 45) + 'px', top: ((im.toque.xy[1] - im.recorte[1]) * k - 45) + 'px' } }, cx) : null;
      return { im, k, cx, caixas, circulos, toque };
    });
    return t => {
      const e = M.seg(t, c.de, c.de + 0.4), pj = E.outCubic(e);
      M.css(jan, { transform: { y: (1 - pj) * 80, s: 0.94 + 0.06 * pj } });
      quadros.forEach((q, n) => {
        const de = q.im.t.de, ate = q.im.t.ate;
        const vis = M.seg(t, de - 0.15, de + 0.15) * (1 - M.seg(t, ate - 0.15, ate + 0.15));
        q.cx.style.opacity = n === 0 ? (t < ate + 0.15 ? 1 : 1 - M.seg(t, ate - 0.15, ate + 0.15)) : vis;
        let y = 0;                                           // rolagem até o destaque falado
        (q.im.rolagem || []).forEach(r => { y = M.lerp(y, r.y * q.k, E.inOutCubic(M.seg(t, r.t - 0.1, r.t + 0.5))); });
        q.cx.style.transform = `translateY(${-y}px)`;
        q.circulos.forEach((c2, i) => { if (!c2) return; const d = q.im.destaques[i]; desenha(c2, E.outCubic(M.seg(t, d.t - 0.05, d.t + 0.45))); c2.style.opacity = 1 - M.seg(t, (d.t_fim || ate) - 0.15, d.t_fim || ate); });
        q.caixas.forEach((b, i) => { const d = q.im.destaques[i]; if (d.circulo) return; const on = M.seg(t, d.t - 0.08, d.t + 0.18) * (1 - M.seg(t, (d.t_fim || ate) - 0.1, d.t_fim || ate)); b.style.opacity = on; b.style.transform = `scale(${1.04 - 0.04 * on})`; });
        if (q.toque) { const tt = q.im.toque.t, p = M.seg(t, tt - 0.25, tt + 0.35); q.toque.style.opacity = p > 0 && p < 1 ? Math.sin(p * Math.PI) : 0; q.toque.style.transform = `scale(${1.25 - 0.45 * E.outCubic(p)})`; }
      });
    };
  };

  TIPOS.simulacoes = (c, lay) => {
    const bg = M.el('div', { class: 'lay', style: { background: K.fundo } }, lay); M.el('div', { class: 'glow' }, bg);
    const head = M.el('div', { class: 'big', style: { top: '250px', fontSize: '76px' } }, lay, tx(c.titulo));
    const cards = Array.from({ length: 8 }, (_, k) => {
      const d = M.el('div', { class: 'abs', style: { left: (160 + (k % 2) * 390) + 'px', top: (430 + Math.floor(k / 2) * 210) + 'px', width: '370px', height: '186px', borderRadius: '22px', background: '#161616', boxShadow: '0 0 0 2px rgba(255,255,255,.07)' } }, lay);
      M.el('div', { class: 'abs mono', style: { left: '24px', top: '24px', fontSize: '22px', color: 'rgba(255,255,255,.55)' } }, d, 'SIMULAÇÃO');
      M.el('div', { class: 'abs', style: { left: '24px', top: '76px', width: '240px', height: '16px', borderRadius: '8px', background: 'rgba(255,255,255,.14)' } }, d);
      M.el('div', { class: 'abs', style: { left: '24px', top: '108px', width: '170px', height: '16px', borderRadius: '8px', background: 'rgba(255,255,255,.14)' } }, d);
      const ok = M.el('div', { class: 'abs', style: { right: '22px', top: '22px', width: '64px', height: '64px', borderRadius: '50%', fontSize: '38px', fontWeight: 900, lineHeight: '64px', textAlign: 'center', color: '#fff', background: '#1f9d55', fontFamily: K.fonte_titulo } }, d, '✓');
      const x = k === 3 ? M.el('div', { class: 'abs', style: { right: '22px', top: '22px', width: '64px', height: '64px', borderRadius: '50%', fontSize: '38px', fontWeight: 900, lineHeight: '64px', textAlign: 'center', color: '#fff', background: '#e5484d', fontFamily: K.fonte_titulo } }, d, '✕') : null;
      return { d, ok, x };
    });
    const pe = M.el('div', { class: 'big', style: { top: '1300px', fontSize: '64px' } }, lay, tx(c.rodape || ''));
    return t => {
      const s = 1;
      const th = c.t.titulo - 0.1, ph = pop(t, th);
      M.css(head, { opacity: Math.min(M.seg(t, th, th + 0.1), s), transform: { y: (1 - ph) * 30 } });
      cards.forEach((q, k) => {
        const t0 = c.t.cartoes + k * 0.09, p = pop(t, t0, 0.28);
        M.css(q.d, { opacity: Math.min(M.seg(t, t0, t0 + 0.1), s), transform: { y: (1 - p) * 30, s: 0.85 + 0.15 * p } });
        const tok = q.x ? c.t.vira : t0 + 0.35 + (k % 3) * 0.12, po = pop(t, tok, 0.25);
        M.css(q.ok, { opacity: M.seg(t, tok, tok + 0.08), transform: { s: po } });
        if (q.x) { M.css(q.x, { opacity: M.seg(t, c.t.erro, c.t.erro + 0.08) * (1 - M.seg(t, c.t.vira - 0.05, c.t.vira + 0.05)), transform: { s: pop(t, c.t.erro, 0.25) } }); q.d.style.boxShadow = `0 0 0 ${t >= c.t.erro && t < c.t.vira ? 3 : 2}px ${t >= c.t.erro && t < c.t.vira ? '#e5484d' : 'rgba(255,255,255,.07)'}`; }
      });
      const tp = c.t.rodape - 0.1, pp = pop(t, tp);
      M.css(pe, { opacity: Math.min(M.seg(t, tp, tp + 0.1), s), transform: { y: (1 - pp) * 30 } });
    };
  };

  TIPOS.selo = (c, lay) => {
    const el = M.el('div', { class: 'abs', style: { left: '380px', top: (c.y || 520) + 'px', width: '320px', height: '96px', borderRadius: '48px', background: 'rgba(10,30,18,.92)', boxShadow: '0 0 0 3px #22c55e,0 0 40px rgba(34,197,94,.55)', fontFamily: K.fonte_titulo, fontWeight: 900, fontSize: '46px', color: '#fff', lineHeight: '96px', textAlign: 'center' } }, lay, `<span style="color:#22c55e">●</span> ${c.texto || 'NO AR'}`);
    return t => { const p = pop(t, c.t.entra || c.de); M.css(el, { opacity: Math.min(M.seg(t, c.t.entra || c.de, (c.t.entra || c.de) + 0.08), saida(t, c)), transform: { s: 0.6 + 0.4 * p } }); };
  };

  TIPOS.objecao = (c, lay) => {
    const box = M.el('div', { class: 'card', style: { left: '160px', top: '300px', width: '760px', padding: '34px 30px', fontFamily: K.fonte_titulo, fontWeight: 800, fontSize: '50px', lineHeight: 1.12, color: '#fff', textAlign: 'center', textTransform: 'uppercase' } }, lay, tx(c.objecao));
    const risco = M.el('div', { class: 'abs', style: { left: '150px', top: '50%', width: '460px', height: '10px', marginTop: '-5px', borderRadius: '5px', background: '#e5484d', transformOrigin: '0 50%' } }, box);
    const vira = M.el('div', { class: 'big', style: { top: (c.y || 1180) + 'px', fontSize: '92px' } }, lay);
    const vws = mascara(vira, tx(c.virada));
    return t => {
      const t0 = c.t.objecao - 0.1, p = pop(t, t0);
      M.css(box, { opacity: Math.min(M.seg(t, t0, t0 + 0.1), saida(t, c)), transform: { y: (1 - p) * -30, s: 0.85 + 0.15 * p } });
      M.css(risco, { transform: `scaleX(${E.outCubic(M.seg(t, c.t.risca - 0.1, c.t.risca + 0.2))})`, left: '30px', width: '700px' });
      sobe(t, c.t.virada - 0.1, vws, c.ate - 0.25);
    };
  };

  TIPOS.passos = (c, lay) => {          // passos em linha (horizontal), ligados por um fio que acende
    const head = M.el('div', { class: 'big', style: { top: '250px', fontSize: '72px' } }, lay, tx(c.titulo));
    const n = c.itens.length, y = c.y || 560, lado = 120, cx0 = W / 2 - (n - 1) * 130;
    const nos = c.itens.map((it, k) => {
      const cx = cx0 + k * 260;
      const no = M.el('div', { class: 'abs', style: { left: (cx - lado / 2) + 'px', top: y + 'px', width: lado + 'px', height: lado + 'px', borderRadius: '30px', background: '#1a1a1a', boxShadow: '0 0 0 2px rgba(255,255,255,.1)', fontFamily: K.fonte_rotulo, fontWeight: 800, fontSize: '56px', lineHeight: lado + 'px', textAlign: 'center', color: '#fff' } }, lay, String(k + 1));
      const r = M.el('div', { class: 'abs', style: { left: (cx - 120) + 'px', top: (y + lado + 16) + 'px', width: '240px', textAlign: 'center', fontFamily: K.fonte_titulo, fontWeight: 800, fontSize: '34px', lineHeight: 1.1, color: '#fff' } }, lay, tx(it.texto));
      const fio = k < n - 1 ? M.el('div', { class: 'abs', style: { left: (cx + lado / 2 + 10) + 'px', top: (y + lado / 2 - 4) + 'px', width: (260 - lado - 20) + 'px', height: '8px', borderRadius: '4px', background: GRAD4, transformOrigin: '0 50%' } }, lay) : null;
      return { n: no, r, fio };
    });
    return t => {
      const th = Math.max(c.de + 0.1, (c.t.titulo || c.de) - 0.1), ph = pop(t, th);
      M.css(head, { opacity: Math.min(M.seg(t, th, th + 0.1), saida(t, c)), transform: { y: (1 - ph) * 30 } });
      nos.forEach((q, k) => {
        const t0 = c.t['item' + k] - 0.1, p = pop(t, t0), on = M.seg(t, t0, t0 + 0.15), s = saida(t, c);
        M.css(q.n, { opacity: Math.min(Math.max(0.25, on), s) * M.seg(t, c.de + 0.1, c.de + 0.3), background: on > 0 ? GRAD4 : '#1a1a1a', transform: { s: 0.85 + 0.15 * p } });
        M.css(q.r, { opacity: Math.min(on, s) });
        if (q.fio) M.css(q.fio, { opacity: s, transform: `scaleX(${E.outCubic(M.seg(t, c.t['item' + (k + 1)] - 0.3, c.t['item' + (k + 1)] - 0.05))})` });
      });
    };
  };

  TIPOS.numero = (c, lay) => {          // contador: só com número fornecido pelo cliente
    const n = M.el('div', { class: 'big', style: { top: (c.y || 1150) + 'px', fontSize: (c.tamanho || 150) + 'px', fontVariantNumeric: 'tabular-nums' } }, lay);
    const rot = M.el('div', { class: 'big', style: { top: ((c.y || 1150) + (c.tamanho || 150) * 1.05) + 'px', fontSize: '52px' } }, lay);
    const rws = mascara(rot, tx(c.rotulo || ''));
    return t => {
      const t0 = c.t.conta || c.de;
      n.innerHTML = `<span class="g">${c.prefixo || ''}${conta(t, t0, c.dura || 1.2, c.valor, { dec: c.decimais || 0 })}${c.sufixo || ''}</span>`;
      M.css(n, { opacity: M.seg(t, t0 - 0.1, t0), transform: { s: 0.9 + 0.1 * E.outBack(M.seg(t, t0 - 0.1, t0 + 0.3)) } });
      sobe(t, t0 + 0.15, rws, c.ate - 0.25);
    };
  };

  TIPOS.cta = (c, lay) => {
    const b = M.el('div', { class: 'abs', style: { left: '190px', top: (c.y || 1380) + 'px', width: '700px', height: '120px', borderRadius: '60px', background: GRAD4, fontFamily: K.fonte_titulo, fontWeight: 900, fontSize: '46px', color: '#fff', lineHeight: '120px', textAlign: 'center', boxShadow: '0 18px 50px rgba(255,2,150,.35)' } }, lay, c.texto || 'CLICA AQUI EMBAIXO');
    const seta = M.el('div', { class: 'abs', style: { left: '505px', top: ((c.y || 1380) + 150) + 'px', width: '70px', height: '70px' } }, lay, '<svg viewBox="0 0 24 24" width="70" height="70"><path d="M12 3v15M5 12l7 7 7-7" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>');
    return t => {
      const t0 = c.t.entra || c.de, p = pop(t, t0), s = saida(t, c);
      M.css(b, { opacity: Math.min(M.seg(t, t0, t0 + 0.1), s), transform: { s: 0.7 + 0.3 * p } });
      M.css(seta, { opacity: Math.min(M.seg(t, t0 + 0.15, t0 + 0.3), s), transform: { y: Math.abs(Math.sin((t - t0) * 6)) * 22 } });
    };
  };

  TIPOS.logo = (c, lay) => {
    const bg = M.el('div', { class: 'lay', style: { background: K.fundo } }, lay); M.el('div', { class: 'glow' }, bg);
    const im = M.el('img', { class: 'abs', src: c.imagem, style: { left: ((W - 520) / 2) + 'px', top: '640px', width: '520px' } }, lay);
    return t => {
      const s = M.springAt(t, c.de + 0.1, 'bouncy');
      M.css(im, { opacity: M.seg(t, c.de + 0.1, c.de + 0.3), transform: { s: 0.6 + 0.4 * Math.max(0, s) } });
    };
  };

  // Sons do formato falado (T16): UM som por peça, no instante do impacto, com a classe de nível (destaque, medio,
  // pequeno, baixo). Itens em sequência (lista, passos) levam o mesmo som com "seq" e nenhum cai. Nada de som por
  // palavra nem tique enchendo vão de legenda. O som.py escolhe o arquivo no banco, põe o pico no quadro e aplica a
  // densidade (0,65 s entre sons, fica o mais forte). Cena pode forçar o som com "som": {"forcar": true} e trocar o
  // tipo com "som": {"tipo": "impacto"}.
  function sonsFalado(c, k) {
    const t = c.t, o0 = c.som || {};
    const s = (tt, tipo, o = {}) => { if (tt != null && tt >= 0) M.cue(+tt.toFixed(3), o0.tipo && !o.seq ? o0.tipo : tipo, { peca: k, forcar: !!o0.forcar, ...o }); };
    const seq = (tt, tipo) => s(tt, tipo, { nivel: 'pequeno', seq: 'peca' + k });
    switch (c.tipo) {
      case 'gancho': s(t.entra - 0.08, 'whoosh', { nivel: 'destaque', len: 0.2 }); break;
      case 'destaque': s((t.entra ?? c.de) - 0.05, 'whoosh', { nivel: 'destaque', len: 0.2 }); break;
      case 'lista': s(c.de, 'troca', { nivel: 'medio' }); (c.itens || []).forEach((_, i) => seq(Math.max(c.de + 0.12 + i * 0.2, t['item' + i] - 0.12), 'pop')); break;
      case 'passos': s(c.de, 'troca', { nivel: 'medio' }); (c.itens || []).forEach((_, i) => seq(t['item' + i] - 0.1, 'pop')); break;
      case 'tela': s(c.de, 'troca', { nivel: 'medio' }); (c.imagens || []).forEach(im => { if (im.toque) seq(im.toque.t, 'click'); (im.destaques || []).forEach(d => seq(d.t - 0.06, 'pop')); }); break;
      case 'simulacoes': s(t.vira, 'sucesso', { nivel: 'destaque' }); break;
      case 'selo': s(t.entra ?? c.de, 'sucesso', { nivel: 'medio' }); break;
      case 'objecao': s(t.virada - 0.1, 'impacto', { nivel: 'destaque' }); break;
      case 'numero': s(t.conta ?? c.de, 'contagem', { nivel: 'medio' }); break;
      case 'cta': s(t.entra ?? c.de, 'click', { nivel: 'medio' }); break;
      case 'logo': s(c.de, 'transicao', { nivel: 'destaque' }); break;
      case 'fundo': if (!c.sem_som) s(c.de, 'troca', { nivel: 'medio' }); break;
      default:                                   // peças extras: o plano diz os sons ("sons") ou pede silêncio ("sem_som")
        if (c.sem_som) break;
        if (c.sons) { c.sons.forEach(x => s(typeof x.em === 'number' ? x.em : (c.t[x.em] ?? c.de) + (x.desloca || 0), x.tipo || 'pop', { nivel: x.nivel || 'medio', ...(x.som ? { som: x.som } : {}), ...(x.seq ? { seq: 'peca' + k + x.seq } : {}) })); break; }
        if (c.efeito && c.efeito.pasta) {         // efeito do Banco-Premium: o som que veio com ele, no quadro do corte
          const em = typeof c.em === 'number' ? c.em : (t.em ?? t.entra ?? c.de);
          const tipo = c.efeito.som_tipo || (c.efeito.tipo === 'transicao' ? 'transicao' : 'whoosh');   // fogo, papel, brilho, glitch
          s(em, tipo, { nivel: c.efeito.tipo === 'transicao' ? 'destaque' : 'medio', forcar: c.efeito.tipo === 'transicao', ...(c.efeito.som ? { som: c.efeito.som } : {}) });
          break;
        }
        s(c.de, 'pop', { nivel: 'medio' });
    }
  }
  if (!ANIMADO) {
    P.cenas.forEach(sonsFalado);
    P.camera.aproxima.forEach(a => M.cue(+(a.t - 0.05).toFixed(3), 'zoom', { len: 0.18, nivel: 'baixo', camera: true }));   // zoom de lente
  }

  const AJUDA = { tx, pop, mascara, sobe, traco, desenha, circuloMao, conta, digita, GRAD, GRAD4, grad, K, W, H, Z, E, st };
  (window.ESTUDIO_EXTRA || []).forEach(f => f(TIPOS, AJUDA));
  const cenas = P.cenas.map(c => {
    const lay = M.el('div', { class: 'lay' }, L.cenas);
    const fn = (TIPOS[c.tipo] || (() => () => 0))(c, lay);
    return { c, lay, fn };
  });

  // 5. Motion blur só nos trechos rápidos (M.blur do kit): a entrada de cada cena.
  if (P.blur !== false) cenas.forEach(({ c }) => M.blur(Math.max(0, c.de - 0.05), c.de + 0.45, 4));
  // 6. Íris na tela cheia (clip-path em círculo, padrão de transição do demo-reel do kit): nada de crossfade.
  const RAIO = Math.hypot(W / 2, H / 2) + 4;
  // 7. Grão de filme e respiração da câmera (M.grain e M.drift do kit): nenhum quadro fica idêntico ao anterior.
  const grao = ANIMADO ? M.grain(st, { opacity: P.grao ?? 0.025, rate: 12 }) : null;
  function render(t) {
    if (ANIMADO) {
      brilho.style.transform = `translate(${Math.sin(t * 0.7) * 90}px,${Math.cos(t * 0.5) * 120}px) scale(1.25)`;   // fundo vivo
      grao.update(t);
      const cam = M.drift(t, 12, 0.2, 3);
      L.cenas.style.transform = `translate(${cam.x}px,${cam.y}px)`;
    }
    for (const f of FUNDOS) f(t);
    camera(t);
    legenda(t);
    for (const { c, lay, fn } of cenas) {
      const folga = ANIMADO ? 0 : 0.05;                 // corte seco: uma tela por quadro, sem sobra
      const on = t >= c.de - folga && t < c.ate + folga;
      lay.style.visibility = on ? 'visible' : 'hidden';
      if (!on) continue;
      if (!ANIMADO && (c.modo === 'janela' || c.modo === 'cheia')) {   // empurrão de entrada e aproximação lenta (sistema de cenas do kit); títulos de largura cheia ficam de fora (zona segura)
        const lt = t - c.de, d = Math.max(0.1, c.ate - c.de);
        lay.style.transformOrigin = '50% 45%';
        lay.style.transform = `scale(${1.06 - 0.06 * E.outExpo(M.seg(lt, 0, 0.35)) + 0.02 * Math.min(1, lt / d)})`;
      }
      if (c.modo === 'cheia' && !ANIMADO) {
        const p = E.inOutCubic(M.seg(t, c.de - 0.05, c.de + 0.35)) * (1 - E.inOutCubic(M.seg(t, c.ate - 0.3, c.ate + 0.05)));
        lay.style.clipPath = p >= 0.999 ? 'none' : `circle(${(RAIO * p).toFixed(1)}px at 50% 50%)`;
      }
      fn(t);
    }
    return poeQuadro(t);
  }
  M.boot(render, { dur: P.dur });
})();
