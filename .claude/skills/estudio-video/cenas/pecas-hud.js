/* pecas-hud.js · estudio-video
   Peças extras (conjunto "visão computacional"). Carregadas quando o plano pede "extras": ["pecas-hud.js"].
   Cada tipo recebe a cena (c, com c.t = âncoras resolvidas) e a camada; devolve fn(t), função pura do tempo.
     grade         efeito no vídeo inteiro: cor, vinheta, grão de varredura e tremida nos "impactos" (segundos)
     hud_rosto     caixa que segue o rosto do trecho (rosto.py), cantos, rótulos em olhos e boca, linha de varredura,
                   cabeçalho e um crachá com nome que troca ("nome" → "troca" em "troca_em"); efeito sobre o rosto
     palavra_gigante  palavras enormes no alto, uma troca pela outra nas âncoras, com ícone 3D do banco ao lado
     chat_ia       barra de pedido digitando, enviar, e uma página que se monta peça por peça (cena em janela)
     cartoes3d     cartões com ícone 3D do banco entrando um a um (cena em janela)
     carimbo       ícone 3D + palavra carimbada que estilhaça (objeto do banco por cima, quadro a quadro)
     preco         etiqueta de preço com "???" em glitch (sem número: nada de número inventado)
     objeto        um objeto do banco (WebM com transparência) tocando quadro a quadro, onde o plano mandar
     efeito        transição, overlay ou textura do Banco-Premium (catalogo/efeitos.json), com a mistura do catálogo,
                   o quadro de corte na palavra "em" e o som casado; transição de tela cheia já vem "sobre_o_rosto"
   Ícones e objetos vêm do Banco-Estudio pelo montar.py ("icone": nome no catálogo 3d, "objeto": nome em objetos). */
(window.ESTUDIO_EXTRA = window.ESTUDIO_EXTRA || []).push((TIPOS, A) => {
  const { tx, pop, K, W, H, Z, E, st } = A;
  const P = window.PLANO;
  const ROXO = '#FF4D58', ROSA = '#F4F3EE', CIANO = '#22D3EE';
  const css = document.createElement('style');
  css.textContent = `
  .hud{position:absolute;font-family:${K.fonte_rotulo};font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#fff}
  .hud-tag{position:absolute;padding:6px 12px;border-radius:8px;background:rgba(20,10,40,.78);box-shadow:0 0 0 2px ${ROXO},0 0 24px rgba(139,92,246,.55);font-size:24px;white-space:nowrap}
  .hud-cab{position:absolute;font-size:22px;color:rgba(255,255,255,.85)}
  .giga{position:absolute;left:${Z[0]}px;width:${Z[2] - Z[0]}px;text-align:center;font-family:${K.fonte_titulo};font-weight:900;text-transform:uppercase;line-height:.95;color:#fff;text-shadow:0 10px 40px rgba(0,0,0,.6)}
  .vg{background:linear-gradient(100deg,${ROXO},${ROSA});-webkit-background-clip:text;background-clip:text;color:transparent;text-shadow:none}
  .vidro{position:absolute;border-radius:28px;background:rgba(18,10,36,.82);box-shadow:0 0 0 2px rgba(167,139,250,.55),0 0 40px rgba(139,92,246,.45),0 30px 60px rgba(0,0,0,.5);backdrop-filter:blur(6px)}
  `;
  document.head.appendChild(css);

  const img = () => document.querySelector('#stage > .abs > img');
  // caixa [x0,y0,x1,y1] do quadro limpo (1080x1920) levada para a tela com a câmera do instante
  function naTela(c4) {
    const i = img(); if (!i) return null;
    const ri = i.getBoundingClientRect(), sr = st.getBoundingClientRect(), k = ri.width / 1080;
    return [ri.left - sr.left + c4[0] * k, ri.top - sr.top + c4[1] * k, ri.left - sr.left + c4[2] * k, ri.top - sr.top + c4[3] * k];
  }
  const rostoEm = t => (P.rostos || []).find(r => t >= r.de - 1e-3 && t < r.ate && r.caixa);
  const glitch = (txt, t, forca) => txt.split('').map((ch, i) => (ch !== ' ' && Math.sin(t * 53 + i * 7.3) > 1 - forca) ? '#$%?&*!'[(Math.floor(t * 30) + i) % 7] : ch).join('');
  const ent = (t, t0, d = 0.3) => E.outBack(M.seg(t, t0, t0 + d), 1.7);
  const sai = (t, c, d = 0.2) => 1 - M.seg(t, c.ate - d, c.ate);
  // peça de janela sai ANTES de a janela reabrir (o vídeo volta a ocupar a tela em 0,3 s): senão passa sobre o rosto
  const saiJanela = (t, c) => 1 - M.seg(t, c.ate - 0.45, c.ate - 0.25);

  /* ---------- grade: cor, vinheta, varredura, tremida ---------- */
  TIPOS.grade = (c, lay) => {
    const vin = M.el('div', { class: 'lay', style: { background: `radial-gradient(120% 75% at 50% 45%, rgba(0,0,0,0) 55%, rgba(30,8,60,.55) 100%)`, mixBlendMode: 'multiply' } }, lay);
    const tinta = M.el('div', { class: 'lay', style: { background: `linear-gradient(180deg, rgba(139,92,246,.16), rgba(244,114,182,.10))`, mixBlendMode: 'screen' } }, lay);
    const linhas = M.el('div', { class: 'lay', style: { backgroundImage: 'repeating-linear-gradient(0deg, rgba(255,255,255,.035) 0 2px, rgba(0,0,0,0) 2px 5px)' } }, lay);
    const flash = M.el('div', { class: 'lay', style: { background: '#fff', opacity: 0 } }, lay);
    const imp = (c.impactos || []).map(Number);
    return t => {
      const i = img();
      if (i) i.style.filter = `contrast(${c.contraste || 1.12}) saturate(${c.saturacao || 1.25}) brightness(.94)`;
      let dx = 0, dy = 0, fl = 0;
      for (const a of imp) {
        const p = M.seg(t, a, a + 0.32);
        if (p > 0 && p < 1) { const f = (1 - p) * 18; dx += Math.sin(t * 91) * f; dy += Math.cos(t * 77) * f; }
        fl = Math.max(fl, 1 - M.seg(t, a, a + 0.12));
        if (t < a) fl = Math.max(fl, 0) * (t >= a ? 1 : 0);
      }
      const camadas = [...st.querySelectorAll(':scope > .abs, :scope > .lay')];
      camadas.forEach(e => { if (e !== lay.parentElement) e.style.translate = `${dx.toFixed(1)}px ${dy.toFixed(1)}px`; });
      M.css(flash, { opacity: imp.some(a => t >= a && t < a + 0.12) ? 0.35 * fl : 0 });
      linhas.style.backgroundPosition = `0 ${(t * 40) % 5}px`;
      void vin; void tinta;
    };
  };

  /* ---------- hud_rosto: caixa que segue o rosto ---------- */
  TIPOS.hud_rosto = (c, lay) => {
    const cantos = [0, 1, 2, 3].map(() => M.el('div', { class: 'abs', style: { width: '54px', height: '54px', borderColor: CIANO, borderStyle: 'solid', borderWidth: 0, filter: `drop-shadow(0 0 8px ${CIANO})` } }, lay));
    const conf = M.el('div', { class: 'hud hud-tag', style: { fontSize: '22px' } }, lay, 'ROSTO 0,94');
    const olhos = M.el('div', { class: 'hud hud-tag', style: { fontSize: '20px' } }, lay, 'OLHOS');
    const boca = M.el('div', { class: 'hud hud-tag', style: { fontSize: '20px' } }, lay, 'BOCA');
    const cab = M.el('div', { class: 'hud hud-cab', style: { left: (Z[0] + 10) + 'px', top: (Z[1] + 10) + 'px' } }, lay);
    const obj = M.el('div', { class: 'hud hud-cab', style: { right: (W - Z[2] + 10) + 'px', top: (Z[1] + 10) + 'px', textAlign: 'right' } }, lay);
    const varre = M.el('div', { class: 'abs', style: { left: 0, width: W + 'px', height: '4px', background: `linear-gradient(90deg, rgba(0,0,0,0), ${ROXO}, #fff, ${ROXO}, rgba(0,0,0,0))`, boxShadow: `0 0 30px ${ROXO}` } }, lay);
    const nome = c.nome ? M.el('div', { class: 'hud hud-tag', style: { fontSize: '40px', padding: '10px 18px', background: 'rgba(20,10,40,.9)' } }, lay) : null;
    const ico = c.troca_icone ? M.el('img', { class: 'abs', src: c.troca_icone, style: { width: '120px', height: '120px' } }, lay) : null;
    const tv = c.t.varre ?? c.de;
    return t => {
      const r = rostoEm(t);
      const s = sai(t, c), e = M.seg(t, c.de, c.de + 0.25);
      lay.style.opacity = Math.min(s, e);
      if (!r) return;
      const cx = r.caixa, ob = r.olhos_boca;                     // a caixa do rosto (a zona proibida desce até o queixo)
      const f = naTela([cx[0], cx[1] - 0.12 * cx[3], cx[0] + cx[2], cx[1] + cx[3]]), o = naTela(ob);
      if (!f) return;
      const [x0, y0, x1, y1] = f, w = x1 - x0, h = y1 - y0;
      const k = 1 - E.outCubic(M.seg(t, c.de, c.de + 0.4));        // a caixa fecha no rosto ao entrar
      const X0 = x0 - k * 60, Y0 = y0 - k * 60, X1 = x1 + k * 60, Y1 = y1 + k * 60;
      const pos = [[X0, Y0, '6px 0 0 6px'], [X1 - 54, Y0, '6px 6px 0 0'], [X0, Y1 - 54, '0 0 6px 6px'], [X1 - 54, Y1 - 54, '0 6px 6px 0']];
      cantos.forEach((el, i) => M.css(el, { left: pos[i][0] + 'px', top: pos[i][1] + 'px', borderWidth: pos[i][2] }));
      const ce = ent(t, c.de + 0.15);
      M.css(conf, { left: (X1 - 200) + 'px', top: (Y0 - 52) + 'px', transform: { s: ce }, opacity: ce > 0.05 ? 1 : 0 });
      conf.textContent = `ROSTO 0,${90 + Math.floor((t * 7) % 9)}`;
      if (o) {
        const oe = ent(t, c.de + 0.35), be = ent(t, c.de + 0.5);
        M.css(olhos, { left: Math.max(Z[0], o[0] - 150) + 'px', top: (o[1] + 10) + 'px', transform: { s: oe }, opacity: oe > 0.05 ? 1 : 0 });
        M.css(boca, { left: Math.min(Z[2] - 110, o[2] + 16) + 'px', top: (o[3] - 50) + 'px', transform: { s: be }, opacity: be > 0.05 ? 1 : 0 });
      }
      const q = Math.floor(t * P.fps);
      cab.textContent = `● ${c.cabecalho || 'VISÃO COMPUTACIONAL'} · QUADRO ${String(q).padStart(4, '0')}`;
      obj.textContent = `OBJETOS ${String(1 + (Math.floor(t * 3) % 4)).padStart(2, '0')}`;
      const pv = M.seg(t, tv, tv + 0.9);
      M.css(varre, { top: (Y0 + (Y1 - Y0) * pv) + 'px', opacity: pv > 0 && pv < 1 ? 1 : 0 });
      if (nome) {
        const te = c.t.nome ?? c.de, tt = c.t.troca;
        const ne = ent(t, te);
        const trocou = tt != null && t >= tt;
        nome.textContent = trocou ? (c.troca || '') : (t >= (tt ?? 1e9) - 0.25 ? glitch(c.nome, t, 0.8) : c.nome);
        M.css(nome, { left: Math.max(Z[0], Math.min(X0, Z[2] - nome.offsetWidth - 140)) + 'px', top: Math.max(Z[1] + 60, Y0 - 120) + 'px', transform: { s: ne }, opacity: ne > 0.05 ? 1 : 0 });
        if (ico) { const ie = ent(t, tt ?? 1e9, 0.35); M.css(ico, { left: (parseFloat(nome.style.left) + nome.offsetWidth + 14) + 'px', top: (parseFloat(nome.style.top) - 40) + 'px', transform: { s: ie, r: (1 - ie) * -30 }, opacity: ie > 0.05 ? 1 : 0 }); }
      }
    };
  };

  /* ---------- palavra_gigante: palavras enormes que trocam nas âncoras ---------- */
  TIPOS.palavra_gigante = (c, lay) => {
    const y = c.y ?? Z[1] + 40, tam = c.tamanho || 150;          // a fonte enorme sobe acima da caixa: 40 px de folga
    const els = c.palavras.map(p => {
      const box = M.el('div', { class: 'giga', style: { top: y + 'px', fontSize: (p.tamanho || tam) + 'px' } }, lay);
      box.innerHTML = String(p.texto).replace(/\[([^\]]+)\]/g, '<span class="vg">$1</span>');
      return box;
    });
    const icos = c.palavras.map(p => p.icone ? M.el('img', { class: 'abs', src: p.icone, style: { width: (p.icone_px || 220) + 'px', height: (p.icone_px || 220) + 'px', left: (p.icone_x ?? 760) + 'px', top: (p.icone_y ?? (y + tam * 1.6)) + 'px' } }, lay) : null);
    return t => {
      c.palavras.forEach((p, i) => {
        const t0 = c.t['p' + i], t1 = i + 1 < c.palavras.length ? c.t['p' + (i + 1)] : c.ate;
        const on = t >= t0 - 0.02 && t < t1;
        const e = E.outBack(M.seg(t, t0, t0 + 0.22), 2.2);
        M.css(els[i], { opacity: on ? Math.min(1, sai(t, c)) : 0, transform: { s: 0.6 + 0.4 * e, y: (1 - e) * 40 } });
        if (icos[i]) { const ie = ent(t, t0 + 0.08, 0.4); M.css(icos[i], { opacity: on ? Math.min(1, sai(t, c)) : 0, transform: { s: ie, r: (1 - ie) * 25 + Math.sin(t * 3) * 4, y: Math.sin(t * 2.4) * 10 } }); }
      });
    };
  };

  /* ---------- preco: etiqueta "R$ ???" em glitch ---------- */
  TIPOS.preco = (c, lay) => {
    const card = M.el('div', { class: 'vidro', style: { left: (c.x ?? 600) + 'px', top: (c.y ?? 300) + 'px', width: '330px', padding: '22px 26px' } }, lay);
    const rot = M.el('div', { class: 'hud', style: { position: 'static', fontSize: '30px', color: 'rgba(255,255,255,.85)' } }, card, c.rotulo || 'PREÇO');
    const val = M.el('div', { style: { fontFamily: K.fonte_titulo, fontWeight: 900, fontSize: '92px', lineHeight: 1, color: '#fff', marginTop: '8px' } }, card);
    return t => {
      const e = ent(t, c.t.entra ?? c.de);
      M.css(card, { opacity: Math.min(e > 0.02 ? 1 : 0, sai(t, c)), transform: { s: e, r: (1 - e) * -8 } });
      val.innerHTML = `<span class="vg">R$ ${glitch('???', t, 0.55)}</span>`;
      void rot;
    };
  };

  /* ---------- objeto: WebM do banco tocando quadro a quadro ---------- */
  function sequencia(lay, ob, estilo) {
    const el = M.el('img', { class: 'abs', style: { pointerEvents: 'none', ...estilo } }, lay);
    let atual = -1;
    return (t, t0) => {
      const q = Math.floor((t - t0) * ob.fps);
      if (q < 0 || q >= ob.n) { el.style.opacity = 0; return; }
      el.style.opacity = 1;
      if (q !== atual) { el.src = `${ob.pasta}/f${String(q + 1).padStart(4, '0')}.png`; atual = q; }
    };
  }
  /* ---------- efeito: transição, overlay ou textura do Banco-Premium, quadro a quadro ----------
     "efeito": nome no catalogo/efeitos.json (o montar troca pela sequência da janela ativa). O quadro de maior
     cobertura ("corte_s") cai em "em" (âncora ou segundo; sem ela, no início da cena). Tela cheia por padrão;
     "x", "y", "largura" para pôr numa caixa; "opacidade" (0 a 1); "mistura" troca o modo do catálogo; "dura"
     (segundos) acelera ou estica (transição opaca já vem com 0,35 s e fade no último terço). */
  TIPOS.efeito = (c, lay) => {
    const ef = c.efeito;
    if (!ef || !ef.pasta) return () => 0;
    const em = typeof c.em === 'number' ? c.em : (c.t.em ?? c.t.entra ?? c.de);
    const mistura = c.mistura || ef.mistura || 'normal';
    // transição opaca (wipe) acelera para ~0,35 s e sai em fade no último terço: a pessoa some o mínimo
    const natural = ef.n / ef.fps;
    const dura = c.dura ?? (ef.tipo === 'transicao' && mistura === 'normal' ? Math.min(0.35, natural) : natural);
    const k = natural / dura;
    const t0 = em - (ef.corte_s || 0) / k;
    const cheia = c.largura == null;
    const go = sequencia(lay, { ...ef, fps: ef.fps * k }, {
      left: (c.x ?? 0) + 'px', top: (c.y ?? 0) + 'px', width: (c.largura ?? W) + 'px',
      height: cheia ? H + 'px' : 'auto', objectFit: 'cover', mixBlendMode: mistura
    });
    const el = lay.lastElementChild;
    const some = ef.tipo === 'transicao' && mistura === 'normal';
    return t => {
      go(t, t0);
      if (el.style.opacity === '0') return;
      let o = c.opacidade ?? 1;
      if (some) o *= 1 - M.seg(t, t0 + dura * 0.66, t0 + dura);
      el.style.opacity = o;
    };
  };
  TIPOS.objeto = (c, lay) => {
    if (c.objeto && c.objeto.mistura) return TIPOS.efeito({ ...c, efeito: c.objeto }, lay);   // efeito premium pedido como objeto
    const go = sequencia(lay, c.objeto, { left: (c.x ?? 0) + 'px', top: (c.y ?? 0) + 'px', width: (c.largura ?? W) + 'px', mixBlendMode: c.mistura || 'normal' });
    return t => go(t, c.t.entra ?? c.de);
  };

  /* ---------- carimbo: ícone + palavra carimbada que estilhaça ---------- */
  TIPOS.carimbo = (c, lay) => {
    const ico = c.icone ? M.el('img', { class: 'abs', src: c.icone, style: { width: '260px', height: '260px', left: (c.icone_x ?? 160) + 'px', top: (c.icone_y ?? 260) + 'px' } }, lay) : null;
    const zz = M.el('div', { class: 'giga', style: { top: ((c.icone_y ?? 260) + 30) + 'px', left: ((c.icone_x ?? 160) + 230) + 'px', width: '200px', textAlign: 'left', fontSize: '70px' } }, lay, '<span class="vg">Z</span>z<span class="vg">z</span>');
    const selo = M.el('div', { class: 'abs', style: { left: (c.x ?? 330) + 'px', top: (c.y ?? 330) + 'px', padding: '14px 30px', border: `8px solid ${ROSA}`, borderRadius: '18px', color: ROSA, fontFamily: K.fonte_titulo, fontWeight: 900, fontSize: '96px', letterSpacing: '.04em', textShadow: `0 0 30px rgba(244,114,182,.6)`, boxShadow: `0 0 40px rgba(244,114,182,.45)` } }, lay, c.texto);
    const quebra = c.objeto ? sequencia(lay, c.objeto, { left: ((c.x ?? 330) - 200) + 'px', top: ((c.y ?? 330) - 360) + 'px', width: '820px' }) : null;
    return t => {
      const ti = c.t.icone ?? c.de, ts = c.t.selo, tq = c.t.quebra ?? ts + 0.35;
      if (ico) { const e = ent(t, ti, 0.4); M.css(ico, { opacity: Math.min(e > 0.02 ? 1 : 0, 1 - M.seg(t, ts - 0.1, ts + 0.1)), transform: { s: e, y: Math.sin(t * 2) * 8 } }); }
      M.css(zz, { opacity: t >= ti + 0.2 && t < ts - 0.1 ? 0.6 + 0.4 * Math.sin(t * 8) : 0, transform: { y: -((t * 40) % 30) } });
      const se = E.outBack(M.seg(t, ts, ts + 0.14), 2.5);
      const qb = M.seg(t, tq, tq + 0.12);
      M.css(selo, { opacity: t >= ts ? 1 - qb : 0, transform: { s: 1.6 - 0.6 * se, r: -8 } });
      // o clipe do objeto começa com o vidro inteiro: entra já no ponto em que quebra ("objeto_inicio", em segundos do clipe)
      const ini = c.objeto_inicio ?? 0.3;
      if (quebra) { if (t >= tq) quebra(t, tq - ini); else quebra(-1, 0); }
    };
  };

  /* ---------- chat_ia: barra de pedido digitando + página se montando ---------- */
  TIPOS.chat_ia = (c, lay) => {
    const x0 = Z[0], larg = Z[2] - Z[0];
    const pag = M.el('div', { class: 'vidro', style: { left: x0 + 'px', top: (Z[1] + 20) + 'px', width: (larg - 0) + 'px', height: '700px', overflow: 'hidden' } }, lay);
    const blocos = [
      ['abs', { left: '34px', top: '30px', width: '180px', height: '22px', borderRadius: '11px', background: 'rgba(255,255,255,.18)' }],
      ['abs', { left: '34px', top: '84px', width: (larg - 68) + 'px', height: '62px', borderRadius: '14px', background: `linear-gradient(100deg, ${ROXO}, ${ROSA})` }],
      ['abs', { left: '34px', top: '162px', width: (larg - 220) + 'px', height: '24px', borderRadius: '12px', background: 'rgba(255,255,255,.22)' }],
      ['abs', { left: '34px', top: '200px', width: (larg - 300) + 'px', height: '24px', borderRadius: '12px', background: 'rgba(255,255,255,.16)' }],
      ['abs', { left: '34px', top: '256px', width: (larg - 68) + 'px', height: '260px', borderRadius: '20px', background: 'linear-gradient(135deg, rgba(34,211,238,.35), rgba(139,92,246,.45))' }],
      ['abs', { left: ((larg - 360) / 2) + 'px', top: '560px', width: '360px', height: '84px', borderRadius: '42px', background: ROSA, boxShadow: '0 0 40px rgba(244,114,182,.6)' }],
    ].map(([cl, s]) => M.el('div', { class: cl, style: s }, pag));
    const botao = M.el('div', { class: 'abs', style: { left: ((larg - 360) / 2) + 'px', top: '560px', width: '360px', lineHeight: '84px', textAlign: 'center', fontFamily: K.fonte_titulo, fontWeight: 900, fontSize: '34px', color: '#fff' } }, pag, 'QUERO');
    const pronta = M.el('div', { class: 'hud hud-tag', style: { left: (x0 + 24) + 'px', top: (Z[1] + 730) + 'px', fontSize: '24px', boxShadow: `0 0 0 2px ${CIANO},0 0 24px rgba(34,211,238,.5)` } }, lay, '✓ PÁGINA PRONTA');
    const barra = M.el('div', { class: 'vidro', style: { left: x0 + 'px', top: (Z[1] + 20) + 'px', width: larg + 'px', height: '120px' } }, lay);
    const txt = M.el('div', { class: 'abs', style: { left: '30px', top: '0', width: (larg - 140) + 'px', lineHeight: '120px', fontFamily: K.fonte_titulo, fontWeight: 700, fontSize: '34px', color: '#fff', whiteSpace: 'nowrap', overflow: 'hidden' } }, barra);
    const env = M.el('div', { class: 'abs', style: { right: '20px', top: '20px', width: '80px', height: '80px', borderRadius: '40px', background: `linear-gradient(135deg, ${ROXO}, ${ROSA})`, color: '#fff', fontSize: '40px', lineHeight: '80px', textAlign: 'center' } }, barra, '↑');
    return t => {
      const td = c.t.digita ?? c.de, te = c.t.envia, tp = c.t.pagina;
      const be = ent(t, c.de);
      const subiu = E.inOutCubic(M.seg(t, te, te + 0.35));
      M.css(barra, { opacity: (be > 0.02 ? 1 : 0) * (1 - M.seg(t, tp, tp + 0.2)), transform: { s: be, y: subiu * -10 } });
      const tw = M.typewriter(c.pedido, t, td, { cps: c.cps || 22 });
      txt.textContent = (t < td ? '' : tw.text) + (tw.caret && t < te ? '|' : '');
      M.css(env, { transform: { s: t >= te ? 1 + 0.25 * (1 - M.seg(t, te, te + 0.25)) : 1 } });
      const pe = M.seg(t, tp, tp + 0.3);
      M.css(pag, { opacity: Math.min(pe, saiJanela(t, c)), transform: { y: (1 - E.outCubic(pe)) * 60 } });
      blocos.forEach((b, i) => { const bi = ent(t, tp + 0.12 + i * 0.12, 0.25); M.css(b, { opacity: bi > 0.02 ? 1 : 0, transform: { s: bi } }); });
      const pb = ent(t, tp + 0.12 + 5 * 0.12, 0.25); M.css(botao, { opacity: pb > 0.02 ? 1 : 0, transform: { s: pb } });
      const pr = ent(t, c.t.pronta ?? tp + 0.9); M.css(pronta, { opacity: Math.min(pr > 0.02 ? 1 : 0, saiJanela(t, c)), transform: { s: pr } });
    };
  };

  /* ---------- cartoes3d: cartões com ícone 3D entrando um a um ---------- */
  TIPOS.cartoes3d = (c, lay) => {
    const larg = Z[2] - Z[0], hc = 200, gap = 24, top0 = c.topo ?? Z[1] + 20;
    const cards = c.itens.map((it, i) => {
      const card = M.el('div', { class: 'vidro', style: { left: Z[0] + 'px', top: (top0 + i * (hc + gap)) + 'px', width: larg + 'px', height: hc + 'px' } }, lay);
      M.el('img', { class: 'abs', src: it.icone, style: { left: '18px', top: '10px', width: '180px', height: '180px' } }, card);
      M.el('div', { class: 'abs', style: { left: '220px', right: '20px', top: 0, lineHeight: hc + 'px', fontFamily: K.fonte_titulo, fontWeight: 900, fontSize: '64px', color: '#fff', textTransform: 'uppercase' } }, card, `<span class="${i % 2 ? '' : 'vg'}">${it.texto}</span>`);
      M.el('div', { class: 'hud', style: { right: '24px', top: '18px', fontSize: '20px', color: CIANO } }, card, `0${i + 1} · OK`);
      return card;
    });
    return t => {
      cards.forEach((el, i) => {
        const e = ent(t, c.t['item' + i] - 0.08, 0.35);
        M.css(el, { opacity: Math.min(e > 0.02 ? 1 : 0, saiJanela(t, c)), transform: { y: (1 - e) * 80, s: 0.85 + 0.15 * Math.min(1, e) } });
      });
    };
  };
});
