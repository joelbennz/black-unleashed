/* Edit Unleashed (ex-Cardápio) v2 · motor de interface (OPR-170/OPR-183). Um arquivo só, usado no Cardapio.html do cofre e na aba do aluno.
   const CardapioV2 = { montar(el, cfg) }.
   cfg: { itens, icones, contagens, titulo, subtitulo, modo:'cofre'|'aluno', storageKey, instrucao, urlPrevia(chave, v) }
   Sem rede própria: tudo vem de cfg. Prévia real (vídeo só toca em hover/toque), pedido como roteiro, filtros em dropdown. */
const CardapioV2 = (function () {
  'use strict';
  const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const norm = (s) => String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  const seed = (s) => { let h = 2166136261; for (const c of s) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; };
  const rng = (s) => { let a = seed(s); return () => { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };

  const IC = {
    'Vídeo': '<svg class="i" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m10 9.5 5 2.5-5 2.5z"/></svg>',
    'Som': '<svg class="i" viewBox="0 0 24 24"><path d="M4 10v4M8 6v12M12 3v18M16 7v10M20 10v4"/></svg>',
    'Página': '<svg class="i" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M3 9h18M8 9v11"/></svg>',
    'Elementos': '<svg class="i" viewBox="0 0 24 24"><path d="M12 3 4 7.5v9L12 21l8-4.5v-9z"/><path d="M12 12 4 7.5M12 12l8-4.5M12 12v9"/></svg>',
    'Tudo': '<svg class="i" viewBox="0 0 24 24"><rect x="3" y="3" width="7.5" height="7.5" rx="2"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="2"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="2"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="2"/></svg>',
  };
  const CP = '<svg class="i" viewBox="0 0 24 24"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/></svg>';
  const PL = '<svg class="i" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg>';
  const UP = '<svg class="i" viewBox="0 0 24 24"><path d="m6 15 6-6 6 6"/></svg>';
  const DN = '<svg class="i" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg>';
  const XX = '<svg class="i" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg>';
  const CHEV = '<svg class="i" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg>';
  const MACROS = ['Vídeo', 'Som', 'Página', 'Elementos'];
  const SUBS = {
    'Vídeo': ['Efeitos de edição', 'Motion graphics', 'Textos e legendas', 'Transições', 'Cor e luz', 'Filme e textura', 'Câmera e movimento'],
    'Som': ['Trilhas por clima', 'Efeitos sonoros'],
    'Página': ['Seções', 'Animações'],
    'Elementos': ['Ícones 3D', 'Ícones de traço', 'Objetos 3D', 'Fontes', 'Carrossel'],
  };
  const BANCOS = ['simples', 'intermediário', 'completo'];
  const BLABEL = { simples: 'Simples', 'intermediário': 'Intermediário', completo: 'Completo' };
  const ESTILOS = [['argila', 'Argila', '#d8d4cc'], ['colorido', 'Colorido', '#FF2D3A'], ['degradê', 'Degradê', '#FF4D58'], ['escuro', 'Escuro', '#2a2a30']];
  const CLIMAS = ['calma', 'lo-fi', 'alegre', 'balanço', 'emoção', 'hip-hop', 'corporativa', 'tensão'];
  const BROLL_MIN = 5;            // sem o banco de b-roll (OPR-176) o filtro de tag fica escondido
  const POR_SECAO = { tudo: 24, sub: 72, som: 40 };
  const TOLERANCIA_MS = 250;      // a prévia só sai depois que o mouse deixa o card de verdade

  function montar(host, cfg) {
    const modo = cfg.modo || 'cofre';
    const KEY = cfg.storageKey || 'cardapio-v2-pedido';
    const urlPrevia = cfg.urlPrevia || ((c) => c);
    const porCod = new Map();
    cfg.itens.forEach((it) => porCod.set(it.codigo, it));
    // cards: itens que aparecem + ícones 3D agrupados (cada um com 4 estilos); o resto (sons casados, estilos soltos) fica ligado
    const cards = cfg.itens.filter((i) => i.v2_destino === 'card' && i.macro);
    (cfg.icones || []).forEach((ic) => cards.push(ic));
    const nome = (it) => it.nome_curto || it.nome;
    const COUNTS = Object.assign({}, cfg.contagens || {});
    cards.forEach((it) => { it._h = norm([nome(it), it.nome, it.codigo, it.sub, it.subgrupo, it.clima, (it.estilos || []).join(' '), (it.tags || []).join(' '), it.o_que_faz, it.quando_usar].join(' ')); });
    const brollN = cards.filter((i) => (i.tags || []).includes('b-roll')).length;

    const st = { scope: 'Tudo', sub: null, q: '', clima: new Set(), estilo: null, banco: new Set(), fmt: new Set(), tag: new Set(),
      open: null, req: [], style: {}, shown: {}, video: '', obj: '' };
    try { const s = JSON.parse(localStorage.getItem(KEY) || 'null'); if (s && Array.isArray(s.req)) { st.req = s.req.filter((r) => r && r.base && (porCod.has(r.base) || cards.some((c) => c.codigo === r.base))).map((r) => ({ base: r.base, nome: String(r.nome || ''), code: String(r.code || r.base), when: String(r.when || ''), txt: String(r.txt || '') })); st.video = String(s.video || ''); st.obj = String(s.obj || ''); } } catch (_) { /* sem storage */ }
    const guarda = () => { try { localStorage.setItem(KEY, JSON.stringify({ req: st.req, video: st.video, obj: st.obj })); } catch (_) { /* sem storage */ } };

    host.classList.add('cv2', modo === 'aluno' ? 'cv2-embed' : 'cv2-full');
    host.innerHTML = `
<div class="app">
  <aside class="side">
    <div class="brand"><div class="logo"><svg class="i" viewBox="0 0 24 24"><path d="M4 6h16M4 12h16M4 18h10"/></svg></div><span>${esc(cfg.titulo || 'Edit Unleashed')}<small>${esc(cfg.subtitulo || '')}</small></span></div>
    <nav class="nav" data-r="nav" aria-label="Macros"></nav>
    <div class="side-foot" data-r="foot"></div>
  </aside>
  <section class="main">
    <header class="top">
      <div class="search" role="search">
        <svg class="i" viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
        <input data-r="q" name="busca" type="search" placeholder="Buscar efeito, trilha, seção, ícone ou código…" aria-label="Buscar" autocomplete="off">
        <div class="scope" data-r="scope" role="group" aria-label="Escopo da busca"></div>
      </div>
      <button class="btn acc" data-r="openReq" aria-expanded="false">${'<svg class="i" viewBox="0 0 24 24"><path d="M8 6h12M8 12h12M8 18h12M3.5 6h.01M3.5 12h.01M3.5 18h.01"/></svg>'}<span class="lbl">Pedido</span><span class="cnt" data-r="cnt">0</span></button>
    </header>
    <div class="filters" data-r="filters"></div>
    <div class="chips" data-r="chips"></div>
    <div class="scroll" data-r="scroll"><div data-r="view"></div></div>
  </section>
</div>
<aside class="drawer" data-r="drawer" aria-label="Pedido como roteiro" aria-hidden="true">
  <div class="dh"><h3>Pedido · roteiro<small>Ordene, marque o “quando” e copie</small></h3><button class="ib" data-r="closeReq" aria-label="Fechar pedido">${XX}</button></div>
  <div class="db">
    <label class="fld"><span data-r="lblVideo">Meu vídeo (caminho)</span><input data-r="fVideo" name="video" placeholder="/Users/eu/Videos/aula-01.mp4" autocomplete="off"></label>
    <label class="fld"><span>Objetivo</span><textarea data-r="fObj" name="objetivo" rows="2" placeholder="Ex.: Reels de 30 s para vender a mentoria, ritmo rápido"></textarea></label>
    <div data-r="items"></div>
  </div>
  <div class="df">
    <div class="out" data-r="out" aria-live="polite"></div>
    <button class="btn acc" data-r="copy">${CP}Copiar pedido</button>
  </div>
</aside>
<div class="toast" data-r="toast" role="status"></div>`;
    const R = {}; host.querySelectorAll('[data-r]').forEach((e) => { R[e.dataset.r] = e; });
    R.fVideo.value = st.video; R.fObj.value = st.obj;
    R.foot.innerHTML = esc(cfg.rodape || '');

    function toast(h) { R.toast.innerHTML = h; R.toast.classList.add('show'); clearTimeout(toast.t); toast.t = setTimeout(() => R.toast.classList.remove('show'), 3600); }

    /* ---------- navegação ---------- */
    const cnt = (m, s) => COUNTS[m + '|' + s] ?? 0;
    const cntMacro = (m) => SUBS[m].reduce((a, s) => a + cnt(m, s), 0);
    function renderNav() {
      const total = MACROS.reduce((a, m) => a + cntMacro(m), 0);
      const all = `<button class="mac" data-m="Tudo" aria-current="${st.scope === 'Tudo'}">${IC.Tudo}<span>Tudo</span><em class="n" style="font-style:normal">${total.toLocaleString('pt-BR')}</em></button>`;
      R.nav.innerHTML = all + MACROS.map((m) => {
        const cur = st.scope === m;
        return `<div><button class="mac" data-m="${m}" aria-current="${cur}" aria-expanded="${cur}">${IC[m]}<span>${m}</span><em class="n" style="font-style:normal">${cntMacro(m).toLocaleString('pt-BR')}</em></button>
    <div class="subs ${cur ? 'open' : ''}"><div>${SUBS[m].map((s) => `<button class="sub" data-m="${m}" data-s="${esc(s)}" aria-current="${cur && st.sub === s}">${esc(s)}<span class="n">${cnt(m, s).toLocaleString('pt-BR')}</span></button>`).join('')}</div></div></div>`;
      }).join('');
      R.scope.innerHTML = ['Tudo', ...MACROS].map((m) => `<button aria-pressed="${st.scope === m}" data-m="${m}">${m}</button>`).join('');
      R.chips.innerHTML = st.scope === 'Tudo' ? '' : `<button aria-current="${!st.sub}" data-s="">Todas</button>` + SUBS[st.scope].map((s) => `<button aria-current="${st.sub === s}" data-s="${esc(s)}">${esc(s)}</button>`).join('');
      R.chips.style.display = st.scope === 'Tudo' ? 'none' : '';
    }
    R.nav.addEventListener('click', (e) => {
      const b = e.target.closest('button'); if (!b) return; const m = b.dataset.m;
      if (b.classList.contains('mac')) { if (st.scope === m && m !== 'Tudo') st.sub = null; else { st.scope = m; st.sub = null; } } else { st.scope = m; st.sub = b.dataset.s; }
      go();
    });
    R.scope.addEventListener('click', (e) => { const b = e.target.closest('button'); if (!b) return; st.scope = b.dataset.m; st.sub = null; go(); });
    R.chips.addEventListener('click', (e) => { const b = e.target.closest('button'); if (!b) return; st.sub = b.dataset.s || null; go(); });
    let tq; R.q.addEventListener('input', (e) => { st.q = e.target.value; clearTimeout(tq); tq = setTimeout(() => { st.shown = {}; renderView(); }, 120); });

    /* ---------- filtros em dropdown ---------- */
    const FILT = [
      { k: 'clima', label: 'Clima', hint: 'Vale para trilhas. Ao escolher, só aparece o que tem clima.', opts: () => CLIMAS.map((c) => [c, c[0].toUpperCase() + c.slice(1)]), multi: true },
      { k: 'estilo', label: 'Estilo', hint: 'Vale para ícones 3D: troca o estilo de todos os cards.', opts: () => ESTILOS.map((e) => [e[0], e[1]]), multi: false },
      { k: 'banco', label: 'Banco', hint: 'Simples · Intermediário · Completo = quanto do banco de mídia o item usa.', opts: () => BANCOS.map((b) => [b, BLABEL[b]]), multi: true },
      { k: 'tag', label: 'Tag', hint: 'b-roll: imagens de apoio.', opts: () => [['b-roll', 'b-roll']], multi: true, show: () => brollN >= BROLL_MIN },
      { k: 'fmt', label: 'Formato', hint: 'Copia e cola vai direto no pedido. Pack é uma pasta de arquivos.', opts: () => [['copia-e-cola', 'Copia e cola'], ['pack', 'Pack']], multi: true },
    ];
    const nSel = (k) => (k === 'estilo' ? (st.estilo ? 1 : 0) : st[k].size);
    function menuHtml(f) {
      const o = f.opts().map(([v, l]) => { const ck = f.k === 'estilo' ? st.estilo === v : st[f.k].has(v); return `<label><input type="${f.multi ? 'checkbox' : 'radio'}" name="${f.k}" value="${esc(v)}" ${ck ? 'checked' : ''}>${esc(l)}</label>`; }).join('');
      const clr = f.k === 'estilo' && st.estilo ? '<div class="sep"></div><label><input type="radio" name="estilo" value="">Qualquer estilo</label>' : '';
      return `<div class="menu" role="menu">${o}${clr}<div class="hint">${f.hint}</div></div>`;
    }
    function renderFilters() {
      const FV = FILT.filter((f) => !f.show || f.show()); const any = FV.some((f) => nSel(f.k));
      R.filters.innerHTML = FV.map((f) => { const n = nSel(f.k); return `<div class="dd" data-k="${f.k}"><button aria-haspopup="true" aria-expanded="${st.open === f.k}" class="${n ? 'has' : ''}">${f.label}${n ? ` <span class="cnt">${n}</span>` : ''}${CHEV}</button>${st.open === f.k ? menuHtml(f) : ''}</div>`; }).join('') + (any ? '<button class="clear" data-r2="clr">Limpar filtros</button>' : '');
    }
    R.filters.addEventListener('click', (e) => {
      if (e.target.closest('[data-r2="clr"]')) { st.clima.clear(); st.estilo = null; st.banco.clear(); st.fmt.clear(); st.tag.clear(); st.open = null; st.shown = {}; renderFilters(); renderView(); return; }
      const dd = e.target.closest('.dd'); if (!dd || e.target.closest('.menu')) return;
      st.open = st.open === dd.dataset.k ? null : dd.dataset.k; renderFilters();
    });
    R.filters.addEventListener('change', (e) => {
      const t = e.target;
      if (t.name === 'estilo') st.estilo = t.value || null; else if (t.name) { const s = st[t.name]; t.checked ? s.add(t.value) : s.delete(t.value); }
      st.shown = {}; renderFilters(); renderView();
    });
    const fechaMenus = (e) => { if (st.open && !host.contains(e.target)) { st.open = null; renderFilters(); } else if (st.open && !e.target.closest('.dd')) { st.open = null; renderFilters(); } };
    document.addEventListener('click', fechaMenus);
    const onKey = (e) => { if (e.key === 'Escape') { if (st.open) { st.open = null; renderFilters(); } else if (host.classList.contains('drawer-open')) toggleDrawer(false); } };
    document.addEventListener('keydown', onKey);

    /* ---------- helpers de card ---------- */
    const sty = (it) => st.style[it.codigo] || st.estilo || 'argila';
    const codeOf = (it) => (it.estilos ? (it.codigos_por_estilo[sty(it)] || it.codigos_por_estilo[it.estilos[0]]) : it.codigo);
    const inReq = (it) => st.req.some((r) => r.base === it.codigo);
    const bk = (b) => { const n = BANCOS.indexOf(b) + 1; return `<span class="bk" title="Banco ${BLABEL[b] || ''}"><i>${[1, 2, 3].map((x) => `<b class="${x <= n ? 'f' : ''}"></b>`).join('')}</i>${BLABEL[b] || ''}</span>`; };
    // a prévia do card: o item em si; o ícone agrupado usa o arquivo do estilo escolhido
    const fonte = (it) => porCod.get(codeOf(it)) || it;
    function pvHtml(it) {
      const f = fonte(it);
      const u = (k) => (f[k] ? urlPrevia(f[k], f.v) : null);
      let capa = null; let video = null; let audio = null;
      if (f.tipo_previa === 'video') { video = u('previa'); capa = u('miniatura'); }
      else if (f.tipo_previa === 'imagem') capa = u('previa') || u('miniatura');
      else if (f.tipo_previa === 'audio') audio = u('previa');
      const topo = f.aba === 'pagina' || it.macro === 'Página';
      const dica = video ? `<span class="hoverhint">${matchMedia('(hover:none)').matches ? 'toque para ver' : 'passe o mouse'}</span>` : '';
      const im = capa ? `<img class="cap${topo ? ' topo' : ''}" src="${esc(capa)}" alt="" loading="lazy" decoding="async">` : `<span class="semprevia">${audio ? 'Som' : 'Sem prévia'}</span>`;
      return `<div class="pv${f.alfa ? ' alfa' : ''}" ${video ? `data-video="${esc(video)}"` : ''}>${im}${dica}</div>`;
    }
    function cardHtml(it) {
      const c = codeOf(it); const req = inReq(it);
      const styl = it.estilos ? `<div class="sty" role="group" aria-label="Estilo do ícone">${ESTILOS.filter((e) => it.estilos.includes(e[0])).map((e) => `<button style="--c:${e[2]}" data-sty="${e[0]}" aria-pressed="${sty(it) === e[0]}" aria-label="${e[1]}" title="${e[1]}"></button>`).join('')}</div>` : '';
      const tg = (it.tags || []).filter((t) => t === 'b-roll' && brollN >= BROLL_MIN).map((t) => `<span class="fmt">#${esc(t)}</span>`).join('');
      const sc = it.sons_casados ? `<span class="fmt" title="Sons casados ligados a este efeito">♪ ${it.sons_casados} ${it.sons_casados > 1 ? 'sons' : 'som'}</span>` : '';
      return `<article class="card ${req ? 'inreq' : ''}" data-c="${esc(it.codigo)}" tabindex="0">
  ${pvHtml(it)}${styl}
  <div class="cb"><div class="nm" title="${esc(nome(it))}">${esc(nome(it))}</div>
  <div class="meta">${bk(it.banco)}<span class="fmt">${it.formato === 'pack' ? 'Pack' : 'Copia e cola'}</span>${tg}${sc}</div>
  <div class="code" data-copy="${esc(c)}" title="Clique para copiar o código">${esc(c)}</div>
  <div class="acts"><button class="add" data-a="add">${req ? 'No pedido ✓' : PL + '<span>Pedir</span>'}</button><button data-a="cp" title="Copiar o código">${CP}<span>Copiar</span></button></div></div></article>`;
    }
    function waveHtml(it) {
      const r = rng(it.codigo); const n = 56; const arr = [];
      for (let i = 0; i < n; i++) {
        const env = it.sub === 'Efeitos sonoros' && it.subgrupo !== 'Ambiente e natureza' ? Math.exp(-i / n * (it.subgrupo === 'Impacto' ? 5 : 2.2)) : (0.55 + 0.45 * Math.sin(i / 5));
        arr.push(Math.max(0.1, Math.min(1, (0.25 + r() * 0.75) * (0.35 + env * 0.8))));
      }
      const bars = arr.map((v) => `<i style="--v:${Math.round(v * 100)}%"></i>`).join('');
      return `<div class="wave" aria-hidden="true">${bars}<div class="fill">${bars}</div></div>`;
    }
    function rowHtml(it) {
      const req = inReq(it);
      return `<div class="row ${req ? 'inreq' : ''}" data-c="${esc(it.codigo)}">
  <button class="play" data-a="play" aria-label="Ouvir: ${esc(nome(it))}" aria-pressed="false"><svg viewBox="0 0 24 24"><path d="M7 4.5v15l13-7.5z"/></svg></button>
  <div class="rn"><div class="nm" title="${esc(nome(it))}">${esc(nome(it))}</div><div class="code" data-copy="${esc(it.codigo)}" title="Clique para copiar o código">${esc(it.codigo)}</div></div>
  ${waveHtml(it)}
  <div class="rb meta">${it.clima ? `<span class="fmt">${esc(it.clima)}</span>` : `<span class="fmt">${esc(it.subgrupo || '')}</span>`}${bk(it.banco)}</div>
  <div class="ract"><button class="add" data-a="add">${req ? '<span class="lbl">No pedido </span>✓' : PL + '<span class="lbl">Pedir</span>'}</button><button data-a="cp" title="Copiar o código">${CP}<span class="lbl">Copiar</span></button></div></div>`;
    }

    /* ---------- vista ---------- */
    function matches(it) {
      if (st.scope !== 'Tudo' && it.macro !== st.scope) return false;
      if (st.sub && it.sub !== st.sub) return false;
      if (st.clima.size && !st.clima.has(it.clima)) return false;
      if (st.estilo && !it.estilos) return false;
      if (st.banco.size && !st.banco.has(it.banco)) return false;
      if (st.fmt.size && !st.fmt.has(it.formato)) return false;
      if (st.tag.size && !(it.tags || []).some((t) => st.tag.has(t))) return false;
      const q = norm(st.q).trim();
      if (q && !q.split(/\s+/).every((w) => it._h.includes(w))) return false;
      return true;
    }
    let achados = 0;
    function secaoHtml(m, s, lista) {
      const som = m === 'Som'; const k = m + '|' + s;
      const unica = st.scope !== 'Tudo' && !!st.sub;
      const lim = st.shown[k] || (som ? POR_SECAO.som : unica ? POR_SECAO.sub : POR_SECAO.tudo);
      const vis = lista.slice(0, lim);
      let ultimo = null; let corpo = '';
      const multi = new Set(lista.map((i) => i.subgrupo || '')).size > 1;
      vis.forEach((it) => {
        if (multi && (it.subgrupo || '') !== ultimo) { ultimo = it.subgrupo || ''; corpo += `</${som ? 'div' : 'div'}><h3 class="sg">${esc(ultimo || 'Outros')}</h3><div class="${som ? 'list' : 'grid'}">`; }
        corpo += som ? rowHtml(it) : cardHtml(it);
      });
      const resta = lista.length - vis.length;
      const mais = resta > 0 ? `<div class="more"><button class="btn" data-more="${esc(k)}">Mostrar mais ${Math.min(resta, 96)} <small>(${resta.toLocaleString('pt-BR')} restantes)</small></button></div>` : '';
      return `<section class="sec" data-k="${esc(k)}"><h2>${st.scope === 'Tudo' ? `<span class="mc">${m}</span>` : ''}${esc(s)} <small>${lista.length.toLocaleString('pt-BR')} ${lista.length > 1 ? 'itens' : 'item'}${lista.length !== cnt(m, s) ? ` de ${cnt(m, s).toLocaleString('pt-BR')}` : ''}</small></h2>
  <div class="${som ? 'list' : 'grid'}">${corpo}</div>${mais}</section>`;
    }
    function renderView() {
      stopAudio(); apagaPrevias();
      const items = cards.filter(matches); achados = items.length; const groups = new Map();
      items.forEach((i) => { const k = i.macro + '|' + i.sub; (groups.get(k) || groups.set(k, []).get(k)).push(i); });
      const order = []; MACROS.forEach((m) => SUBS[m].forEach((s) => { if (groups.has(m + '|' + s)) order.push([m, s]); }));
      if (!items.length) R.view.innerHTML = '<div class="empty"><b>Nada com esses filtros</b>Tire um filtro ou mude o escopo da busca.</div>';
      else R.view.innerHTML = order.map(([m, s]) => secaoHtml(m, s, groups.get(m + '|' + s))).join('').replace(/<div class="(grid|list)"><\/div>/g, '');
      observaMais();
    }
    // com uma subcategoria escolhida, rolar até o fim carrega mais sozinho
    let io;
    function observaMais() {
      io?.disconnect();
      if (!st.sub || typeof IntersectionObserver === 'undefined') return;
      io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) e.target.querySelector('[data-more]')?.click(); }), { root: R.scroll, rootMargin: '600px 0px' });
      R.view.querySelectorAll('.more').forEach((m) => io.observe(m));
    }
    function go() { st.open = null; st.shown = {}; renderNav(); renderFilters(); renderView(); R.scroll.scrollTo({ top: 0 }); }

    /* ---------- ações nos cards ---------- */
    async function copyText(t, msg) {
      let ok = false; try { await navigator.clipboard.writeText(t); ok = true; } catch (_) { /* cai no plano B */ }
      if (!ok) { const a = document.createElement('textarea'); a.value = t; a.style.cssText = 'position:fixed;opacity:0'; document.body.appendChild(a); a.select(); try { ok = document.execCommand('copy'); } catch (_) { /* nada */ } a.remove(); }
      host.__ultimaCopia = t;
      toast(ok ? `<b>✓</b> ${msg}` : 'Não deu para copiar automático. Selecione o texto na caixa do pedido.');
    }
    const achaCard = (c) => cards.find((x) => x.codigo === c);
    R.view.addEventListener('click', (e) => {
      const more = e.target.closest('[data-more]');
      if (more) { st.shown[more.dataset.more] = (st.shown[more.dataset.more] || (more.dataset.more.startsWith('Som') ? POR_SECAO.som : st.sub ? POR_SECAO.sub : POR_SECAO.tudo)) + 96; const y = R.scroll.scrollTop; renderView(); R.scroll.scrollTop = y; return; }
      const cp = e.target.closest('[data-copy]'); if (cp) { copyText(cp.dataset.copy, 'Código copiado'); return; }
      const sb = e.target.closest('[data-sty]');
      const el = e.target.closest('[data-c]'); if (!el) return;
      const it = achaCard(el.dataset.c); if (!it) return;
      if (sb) { st.style[it.codigo] = sb.dataset.sty; const n = document.createElement('div'); n.innerHTML = cardHtml(it); const novo = n.firstElementChild; el.replaceWith(novo); novo.classList.add('on'); marcaTocando(novo); return; }
      const a = e.target.closest('[data-a]')?.dataset.a;
      if (a === 'add') toggleReq(it);
      else if (a === 'cp') copyText(codeOf(it), 'Código copiado');
      else if (a === 'play') play(it, el);
      else if (el.classList.contains('card')) { // toque no celular: um toque abre a prévia, outro fecha
        const was = el.classList.contains('on'); host.querySelectorAll('.card.on').forEach((x) => { x.classList.remove('on'); soltaVideo(x); });
        if (!was) { el.classList.add('on'); marcaTocando(el); }
      }
    });

    /* prévia no hover: o <video> nasce quando o mouse entra e só sai 250 ms depois que o mouse deixa o card; toque abre/fecha com .on */
    const T = new WeakMap();
    function marcaTocando(card) { const pv = card.querySelector('.pv[data-video]'); if (!pv || pv.querySelector('video')) return; const v = document.createElement('video'); v.muted = true; v.loop = true; v.playsInline = true; v.setAttribute('playsinline', ''); v.preload = 'auto'; v.src = pv.dataset.video; v.addEventListener('loadeddata', () => v.classList.add('ok'), { once: true }); pv.appendChild(v); v.play().catch(() => {}); }
    function soltaVideo(card) { const v = card.querySelector('.pv video'); if (v) { v.pause(); v.removeAttribute('src'); v.load(); v.remove(); } }
    function apagaPrevias() { host.querySelectorAll('.pv video').forEach((v) => { v.pause(); v.removeAttribute('src'); v.load(); v.remove(); }); }
    R.view.addEventListener('pointerover', (e) => {
      if (e.pointerType !== 'mouse') return; const c = e.target.closest('.card'); if (!c) return;
      clearTimeout(T.get(c)); if (!c.classList.contains('hov')) { c.classList.add('hov'); marcaTocando(c); }
    });
    R.view.addEventListener('pointerout', (e) => {
      if (e.pointerType !== 'mouse') return; const c = e.target.closest('.card'); if (!c || c.contains(e.relatedTarget)) return;
      T.set(c, setTimeout(() => { c.classList.remove('hov'); if (!c.classList.contains('on')) soltaVideo(c); }, TOLERANCIA_MS));
    });
    R.view.addEventListener('keydown', (e) => { if ((e.key === 'Enter' || e.key === ' ') && e.target.classList.contains('card')) { e.preventDefault(); const on = e.target.classList.toggle('on'); on ? marcaTocando(e.target) : soltaVideo(e.target); } });
    R.view.addEventListener('focusin', (e) => { const c = e.target.closest?.('.card'); if (c && e.target === c && !c.classList.contains('on')) { /* foco por teclado não toca sozinho */ } });

    /* ---------- áudio: arquivo real, um por vez ---------- */
    let audio = null; let audioRow = null;
    function stopAudio() {
      if (audio) { audio.pause(); audio.removeAttribute('src'); audio.load(); audio = null; }
      if (audioRow) { audioRow.classList.remove('playing'); audioRow.querySelector('.play')?.setAttribute('aria-pressed', 'false'); const f = audioRow.querySelector('.wave .fill'); if (f) f.style.clipPath = ''; audioRow = null; }
    }
    function play(it, row) {
      const was = audioRow === row; stopAudio(); if (was) return;
      const f = fonte(it); const url = f.previa ? urlPrevia(f.previa, f.v) : null;
      if (!url) { toast('Esta amostra não está disponível.'); return; }
      audio = new Audio(url); audioRow = row;
      row.classList.add('playing'); row.querySelector('.play').setAttribute('aria-pressed', 'true');
      const fill = row.querySelector('.wave .fill');
      audio.addEventListener('timeupdate', () => { if (audio && audio.duration) fill.style.clipPath = `inset(0 ${Math.max(0, 100 - audio.currentTime / audio.duration * 100)}% 0 0)`; });
      audio.addEventListener('ended', stopAudio); audio.addEventListener('error', () => { stopAudio(); toast('Não consegui tocar esta amostra.'); });
      audio.play().catch(() => { stopAudio(); toast('O navegador bloqueou o som. Toque de novo.'); });
    }

    /* ---------- pedido (roteiro) ---------- */
    function toggleReq(it) {
      const i = st.req.findIndex((r) => r.base === it.codigo);
      if (i >= 0) st.req.splice(i, 1); else st.req.push({ base: it.codigo, nome: nome(it), code: codeOf(it), when: '', txt: '' });
      guarda(); sync(it.codigo); renderReq();
      if (i < 0 && !host.classList.contains('drawer-open')) toast(`Adicionado ao pedido (<b>${st.req.length}</b>). Abra “Pedido” para ordenar.`);
    }
    function sync(c) {
      host.querySelectorAll(`[data-c="${CSS.escape(c)}"]`).forEach((el) => {
        const it = achaCard(c); const req = it && inReq(it); el.classList.toggle('inreq', !!req);
        const b = el.querySelector('.add'); if (!b) return; const row = el.classList.contains('row');
        b.innerHTML = req ? (row ? '<span class="lbl">No pedido </span>✓' : 'No pedido ✓') : PL + (row ? '<span class="lbl">Pedir</span>' : '<span>Pedir</span>');
      });
    }
    const soPagina = () => st.req.length > 0 && st.req.every((r) => achaCard(r.base)?.macro === 'Página');
    function pedido() {
      const alvo = R.fVideo.value.trim() || (soPagina() ? '[caminho da página]' : '[caminho]'); const o = R.fObj.value.trim();
      const lines = st.req.map((r) => `${r.when.trim() || '00:00'} → ${r.code}${r.txt.trim() ? ` — "${r.txt.trim()}"` : ''}`);
      const ab = `${soPagina() ? 'Aplique na página' : 'Edite o vídeo'} ${alvo}.${o ? ` Objetivo: ${o}.` : ''} Na ordem:`;
      const cab = cfg.instrucao ? `${cfg.instrucao}\n\n` : '';
      return `${cab}${ab}\n${lines.length ? lines.join('\n') : '(nenhum item ainda)'}`;
    }
    function renderReq() {
      R.cnt.textContent = st.req.length;
      R.lblVideo.textContent = soPagina() ? 'Minha página (caminho)' : 'Meu vídeo (caminho)';
      R.items.innerHTML = st.req.length ? st.req.map((r, i) => `<div class="it" data-i="${i}"><div class="num">${i + 1}</div><div class="tt"><b title="${esc(r.nome)}">${esc(r.nome)}</b><div class="code">${esc(r.code)}</div></div>
  <div class="mv"><button data-m="up" aria-label="Subir" ${i === 0 ? 'disabled' : ''}>${UP}</button><button data-m="dn" aria-label="Descer" ${i === st.req.length - 1 ? 'disabled' : ''}>${DN}</button><button data-m="rm" aria-label="Remover">${XX}</button></div>
  <div class="ins"><input name="quando" data-f="when" value="${esc(r.when)}" placeholder="00:12 ou na frase…" aria-label="Quando"><input name="texto" data-f="txt" value="${esc(r.txt)}" placeholder="Texto (opcional)" aria-label="Texto opcional"></div></div>`).join('')
        : '<div class="empty" style="padding:30px 10px"><b>Pedido vazio</b>Clique em “Pedir” nos itens para montar o roteiro.</div>';
      R.out.textContent = pedido();
    }
    R.items.addEventListener('click', (e) => {
      const b = e.target.closest('[data-m]'); if (!b) return; const i = +b.closest('.it').dataset.i; const m = b.dataset.m;
      if (m === 'rm') { const [r] = st.req.splice(i, 1); sync(r.base); } else { const j = m === 'up' ? i - 1 : i + 1; if (j < 0 || j >= st.req.length) return;[st.req[i], st.req[j]] = [st.req[j], st.req[i]]; }
      guarda(); renderReq();
    });
    R.items.addEventListener('input', (e) => { const f = e.target.dataset.f; if (!f) return; st.req[+e.target.closest('.it').dataset.i][f] = e.target.value; guarda(); R.out.textContent = pedido(); });
    R.fVideo.addEventListener('input', () => { st.video = R.fVideo.value; guarda(); R.out.textContent = pedido(); });
    R.fObj.addEventListener('input', () => { st.obj = R.fObj.value; guarda(); R.out.textContent = pedido(); });
    R.copy.addEventListener('click', () => { if (!st.req.length) { toast('Adicione ao menos um item ao pedido.'); return; } copyText(pedido(), 'Pedido copiado. Cole no Claude.'); });
    function toggleDrawer(on) { host.classList.toggle('drawer-open', on); R.drawer.setAttribute('aria-hidden', String(!on)); R.openReq.setAttribute('aria-expanded', String(on)); if (on) setTimeout(() => R.fVideo.focus(), 320); }
    R.openReq.addEventListener('click', () => toggleDrawer(!host.classList.contains('drawer-open')));
    R.closeReq.addEventListener('click', () => toggleDrawer(false));

    renderNav(); renderFilters(); renderView(); renderReq();
    return {
      destruir() { document.removeEventListener('click', fechaMenus); document.removeEventListener('keydown', onKey); stopAudio(); apagaPrevias(); io?.disconnect(); host.innerHTML = ''; host.classList.remove('cv2', 'cv2-embed', 'cv2-full', 'drawer-open'); },
      estado: st, pedido, total: () => cards.length,
    };
  }
  return { montar };
})();
