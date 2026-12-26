// BLACK UNLEASHED · biblioteca de efeitos · código original
//
// Peças comuns a todo efeito e toda legenda. O montador (_base/montar.py) copia este arquivo para
// <projeto>/assets/vendor/fx-base.js (o index.html carrega uma vez) e cada cena chama FXbase(T, P, M, ID) com as
// linhas que ela preenche no topo do seu <script>:
//   const T = {...};   tempos de cada palavra, em segundos, relativos ao início da cena (a única linha que muda
//                      quando chega o tempo real da gravação)
//   const P = {...};   o parametros.json da cena (textos, pontos, lado, mídia)
//   const M = {...};   o marca.json do projeto (as cores já com reserva; ver montar.py)
//   const ID = "...";  o id da cena; tudo da cena mora em <div id="<ID>-cena"> (ids únicos na página montada)
// Nada aqui escreve cor: tudo sai de M (ou das variáveis CSS que o montador gera a partir de M).

window.FXbase = function (T, P, M, ID) {
  const W = 1080, H = 1920;
  // Zona segura do DNA Editorial (quadro 1080 x 1920).
  const ZONA = { x0: 140, y0: 230, x1: 940, y1: 1530 };

  // ---------- cor ----------
  const rgb = (hex) => {
    const h = String(hex || "#000").replace("#", "");
    const n = h.length === 3 ? h.split("").map((c) => c + c).join("") : h.slice(0, 6);
    return [0, 2, 4].map((i) => parseInt(n.slice(i, i + 2), 16) || 0);
  };
  const rgba = (hex, a) => `rgba(${rgb(hex).join(",")},${a})`;
  const mistura = (a, b, k) => {
    const A = rgb(a), B = rgb(b);
    return "#" + A.map((v, i) => Math.round(v + (B[i] - v) * k).toString(16).padStart(2, "0")).join("");
  };
  const cor = (k) => (M.cores && M.cores[k]) || M.cores.destaque;
  // Cor de um assunto da marca (ou a de destaque quando a marca não tem assuntos).
  const assunto = (k, i) => {
    const a = M.cores.assuntos || {};
    if (k && a[k]) return a[k];
    const lista = Object.values(a);
    return lista.length ? lista[(i || 0) % lista.length] : M.cores.destaque;
  };
  // Tamanho do brilho: o primeiro número em px do texto "brilho" da marca, senão 18.
  const brilhoPx = (() => {
    const m = /(\d+(?:\.\d+)?)\s*px/.exec((M.forma && M.forma.brilho) || "");
    return m ? Math.min(40, parseFloat(m[1])) : 18;
  })();
  const brilho = (hex, forca) => `drop-shadow(0 0 ${Math.round(brilhoPx * (forca || 1))}px ${rgba(hex, 0.75)})`;

  // ---------- tempo ----------
  // Tempo de uma palavra: a chave em T, ou um número já pronto. Chave que falta é erro alto (nada em tempo chutado).
  const t = (k) => {
    if (typeof k === "number") return k;
    if (!(k in T)) throw new Error(`palavra sem tempo na linha const T: "${k}"`);
    return T[k];
  };
  // Até 2 quadros antes da palavra (régua "Tempo" da direção de arte).
  const ANTES = 2 / 30;
  const nP = (k) => Math.max(0, t(k) - ANTES);

  // Entrada presa à palavra. tipo: sobe · escala · pop · fade · cai · desliza-esq · desliza-dir
  const entra = (tl, el, k, tipo, dur) => {
    const t0 = nP(k);
    const d = dur || 0.25;
    const de = {
      sobe: [{ opacity: 0, y: 16 }, { opacity: 1, y: 0, ease: "power3.out" }],
      escala: [{ opacity: 0, scale: 0.86 }, { opacity: 1, scale: 1, ease: "power3.out" }],
      pop: [{ opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, ease: "back.out(2.2)" }],
      fade: [{ opacity: 0 }, { opacity: 1, ease: "power1.out" }],
      cai: [{ opacity: 0, y: -60 }, { opacity: 1, y: 0, ease: "bounce.out" }],
      "desliza-esq": [{ opacity: 0, x: -40 }, { opacity: 1, x: 0, ease: "power3.out" }],
      "desliza-dir": [{ opacity: 0, x: 40 }, { opacity: 1, x: 0, ease: "power3.out" }],
    }[tipo || "escala"];
    tl.fromTo(el, de[0], Object.assign({ duration: d }, de[1]), t0);
    return t0 + d;
  };
  const sai = (tl, el, t0, dur) => tl.to(el, { opacity: 0, duration: dur || 0.2, ease: "power2.in" }, t0);

  // ---------- rosto e corpo ----------
  // P.rosto vem de um trecho do rosto.json (scripts/rosto.py): caixa [x,y,w,h], zona, olhos_boca, queixo, topo_cabeca.
  const R = (() => {
    const r = P.rosto || {};
    const c = r.caixa || [380, 430, 320, 380];
    const [x, y, w, h] = c;
    return {
      caixa: c, x, y, w, h, cx: x + w / 2, cy: y + h / 2,
      zona: r.zona || [x, y - 0.08 * h, x + w, y + h * 1.07],
      olhos_boca: r.olhos_boca || [x + 0.1 * w, y + 0.2 * h, x + 0.9 * w, y + 0.9 * h],
      queixo: r.queixo != null ? r.queixo : y + h * 1.07,
      topo: r.topo_cabeca != null ? r.topo_cabeca : y - 0.35 * h,
    };
  })();
  // Ponto do corpo a partir da caixa do rosto. "esq"/"dir" = lado da TELA, não da pessoa.
  const corpo = (nome) => {
    if (Array.isArray(nome)) return nome;
    const { x, w, h, cx, queixo, topo } = R;
    const ombroY = queixo + 0.55 * h;
    const pts = {
      cabeca: [cx + 0.18 * w, topo + 0.32 * (R.y - topo)],
      topo: [cx, topo + 0.1 * h],
      ombro_esq: [x - 0.45 * w, ombroY],
      ombro_dir: [x + w * 1.45, ombroY],
      peito: [cx, queixo + 1.15 * h],
      barriga: [cx, queixo + 2.0 * h],
      mao_esq: [x - 0.6 * w, queixo + 1.9 * h],
      mao_dir: [x + w * 1.6, queixo + 1.9 * h],
    };
    if (!pts[nome]) throw new Error(`ponto do corpo desconhecido: "${nome}" (use ${Object.keys(pts).join(", ")} ou [x, y])`);
    return pts[nome];
  };
  // Caixa [x0,y0,x1,y1] toca olhos e boca?
  const tocaRosto = (b) => {
    const o = R.olhos_boca;
    return !(b[2] < o[0] || b[0] > o[2] || b[3] < o[1] || b[1] > o[3]);
  };
  const prende = (v, a, b) => Math.min(Math.max(v, a), b);

  // Largura estimada de uma etiqueta (fonte de rótulo, 32 px): o layout ainda não tem a fonte quando o script roda.
  const largEtiqueta = (texto, icone, px) => {
    px = px || 32;
    const mono = /mono/i.test((M.fontes.rotulo || M.fontes.apoio).familia);
    const s = String(texto);
    const caixaAlta = s === s.toUpperCase();
    const k = mono ? 0.62 : caixaAlta ? 0.7 : 0.56;   // folga a mais: etiqueta um pouco à esquerda não faz mal
    return Math.round(60 + s.length * px * k + (icone ? px + 30 : 0));
  };

  // Arruma etiquetas (altura fixa) fora do rosto e dentro da zona segura.
  // itens: [{texto, icone?, ponto, lado?, pos?}]. Devolve [{x, y, w, lado, ex, ey}] com x = borda esquerda,
  // (ex, ey) = onde a linha encosta na etiqueta.
  const arrumaEtiquetas = (itens, alt, gap) => {
    gap = gap || 26;
    const z = R.zona;
    const ocupadas = [];
    const bate = (b) => ocupadas.some((o) => !(b[2] + 8 < o[0] || b[0] > o[2] + 8 || b[3] + 8 < o[1] || b[1] > o[3] + 8));
    return itens.map((it) => {
      const w = Math.min(largEtiqueta(it.texto, it.icone), ZONA.x1 - ZONA.x0);
      const [px, py] = corpo(it.ponto || "cabeca");
      const lado = it.lado || (px < W / 2 ? "esq" : "dir");
      let x, y;
      if (it.pos) [x, y] = it.pos;
      else if (lado === "esq") { x = z[0] - 40 - w; y = Math.max(ZONA.y0, Math.min(py - alt / 2, R.queixo)); }
      else if (lado === "dir") { x = z[2] + 40; y = Math.max(ZONA.y0, Math.min(py - alt / 2, R.queixo)); }
      else if (lado === "cima") { x = px - w / 2; y = z[1] - 40 - alt; }
      else { x = px - w / 2; y = Math.max(R.queixo + 40, py + 60); }
      x = prende(x, ZONA.x0, ZONA.x1 - w);
      y = prende(y, ZONA.y0, ZONA.y1 - alt);
      // Nunca sobre olhos e boca nem sobre outra etiqueta: desce até sair.
      let guarda = 0;
      while ((tocaRosto([x, y, x + w, y + alt]) || bate([x, y, x + w, y + alt])) && guarda++ < 60) {
        y += 24;
        if (y > ZONA.y1 - alt) { y = ZONA.y0; x = prende(lado === "esq" ? ZONA.x0 : ZONA.x1 - w, ZONA.x0, ZONA.x1 - w); }
      }
      ocupadas.push([x, y, x + w, y + alt]);
      const ey = y + alt / 2;
      const ex = px < x ? x : px > x + w ? x + w : x + w / 2;
      const eyy = px >= x && px <= x + w ? (py < y ? y : y + alt) : ey;
      return { x, y, w, lado, ex, ey: eyy };
    });
  };

  // ---------- trilha de um ponto (Pointer Callout) ----------
  // amostras: [[t, x, y], ...] em tempo da cena (de _base/trilha.py) ou um ponto parado [x, y].
  // Média móvel de ~0,2 s para a ponta não tremer.
  const trilha = (amostras) => {
    if (!Array.isArray(amostras[0])) return () => amostras;
    const a = amostras.slice().sort((p, q) => p[0] - q[0]);
    const cru = (s) => {
      if (s <= a[0][0]) return [a[0][1], a[0][2]];
      const u = a[a.length - 1];
      if (s >= u[0]) return [u[1], u[2]];
      let i = 1;
      while (a[i][0] < s) i++;
      const p = a[i - 1], q = a[i], k = (s - p[0]) / (q[0] - p[0] || 1);
      return [p[1] + (q[1] - p[1]) * k, p[2] + (q[2] - p[2]) * k];
    };
    return (s) => {
      let x = 0, y = 0;
      const N = 7;
      for (let j = 0; j < N; j++) { const [px, py] = cru(s - 0.1 + (0.2 * j) / (N - 1)); x += px; y += py; }
      return [x / N, y / N];
    };
  };

  // ---------- acaso com semente (brasas, flutuação) ----------
  const acaso = (semente) => {
    let s = (semente >>> 0) || 1;
    return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
  };

  // Flutuação lenta sem repeat infinito: idas e voltas contadas até o fim da janela.
  const flutua = (tl, el, t0, t1, amp, periodo) => {
    periodo = periodo || 2.4;
    const n = Math.max(1, Math.floor((t1 - t0) / (periodo / 2)));
    tl.fromTo(el, { y: -amp }, { y: amp, duration: periodo / 2, ease: "sine.inOut", yoyo: true, repeat: n - 1 }, t0);
  };

  // Contador que sobe e desacelera no fim.
  const conta = (tl, el, ate, t0, dur, fmt) => {
    const o = { v: 0 };
    fmt = fmt || ((v) => String(Math.round(v)));
    tl.fromTo(o, { v: 0 }, { v: ate, duration: dur, ease: "power3.out", onUpdate: () => { el.textContent = fmt(o.v); } }, t0);
  };

  // ---------- ícones (desenho próprio, traço + preenchimento duotone, cor = currentColor) ----------
  const ICONES = {
    feito: '<circle cx="12" cy="12" r="10" fill="currentColor" opacity=".25"/><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M7.5 12.4l3 3 6-6.6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
    vazio: '<circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.8" opacity=".55"/>',
    brilho: '<path d="M12 2.5l2.3 6.4 6.7 2.6-6.7 2.6L12 21.5l-2.3-7.4-6.7-2.6 6.7-2.6z" fill="currentColor" opacity=".3"/><path d="M12 2.5l2.3 6.4 6.7 2.6-6.7 2.6L12 21.5l-2.3-7.4-6.7-2.6 6.7-2.6z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>',
    play: '<rect x="2.5" y="4.5" width="19" height="15" rx="3.5" fill="currentColor" opacity=".25"/><rect x="2.5" y="4.5" width="19" height="15" rx="3.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M10 9l5 3-5 3z" fill="currentColor"/>',
    enviar: '<path d="M3 11.5L21 3l-6.5 18-3.3-7.2z" fill="currentColor" opacity=".25"/><path d="M3 11.5L21 3l-6.5 18-3.3-7.2zM11.2 13.8L21 3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    relogio: '<circle cx="12" cy="12" r="9.5" fill="currentColor" opacity=".25"/><circle cx="12" cy="12" r="9.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 7v5.2l3.4 2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    pessoa: '<circle cx="12" cy="8" r="4" fill="currentColor" opacity=".25"/><circle cx="12" cy="8" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4 21c.8-4.3 4-6.5 8-6.5s7.2 2.2 8 6.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    grafico: '<rect x="3" y="3" width="18" height="18" rx="4" fill="currentColor" opacity=".25"/><path d="M7 16l3.5-4 3 2.5L18 8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
    raio: '<path d="M13.5 2L4.5 13.5h6L9.5 22l9-11.5h-6z" fill="currentColor" opacity=".25"/><path d="M13.5 2L4.5 13.5h6L9.5 22l9-11.5h-6z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    mensagem: '<path d="M4 5h16a1.5 1.5 0 011.5 1.5v9A1.5 1.5 0 0120 17H9l-5 4v-4a1.5 1.5 0 01-1.5-1.5v-9A1.5 1.5 0 014 5z" fill="currentColor" opacity=".25"/><path d="M4 5h16a1.5 1.5 0 011.5 1.5v9A1.5 1.5 0 0120 17H9l-5 4v-4a1.5 1.5 0 01-1.5-1.5v-9A1.5 1.5 0 014 5z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    cursor: '<path d="M5 3l14 8.2-6.2 1.6L9.6 19z" fill="currentColor" opacity=".35"/><path d="M5 3l14 8.2-6.2 1.6L9.6 19z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>',
    tesoura: '<circle cx="6.5" cy="17.5" r="3" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.5" cy="17.5" r="3" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8.6 15.4L18 3M15.4 15.4L6 3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    // v1 (lote 2, SQB-18)
    x: '<circle cx="12" cy="12" r="10" fill="currentColor" opacity=".25"/><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8.3 8.3l7.4 7.4M15.7 8.3l-7.4 7.4" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>',
    check: '<path d="M4.5 12.8l4.6 4.6L19.5 6.8" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>',
    pasta: '<path d="M2.5 6.5a2 2 0 012-2h5l2 2.5h8a2 2 0 012 2v9.5a2 2 0 01-2 2h-15a2 2 0 01-2-2z" fill="currentColor" opacity=".25"/><path d="M2.5 6.5a2 2 0 012-2h5l2 2.5h8a2 2 0 012 2v9.5a2 2 0 01-2 2h-15a2 2 0 01-2-2zM2.5 10h19" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    busca: '<circle cx="10.5" cy="10.5" r="7" fill="currentColor" opacity=".25"/><circle cx="10.5" cy="10.5" r="7" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M15.6 15.6L21 21" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>',
    escudo: '<path d="M12 2.5l8 3v6c0 5-3.4 8.6-8 10-4.6-1.4-8-5-8-10v-6z" fill="currentColor" opacity=".25"/><path d="M12 2.5l8 3v6c0 5-3.4 8.6-8 10-4.6-1.4-8-5-8-10v-6zM8.4 12l2.6 2.6 4.8-5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>',
    cerebro: '<path d="M9 3.5a3 3 0 00-3 3 3 3 0 00-2.5 4.5A3.2 3.2 0 005 16.5a3 3 0 004 3.5V3.5zM15 3.5a3 3 0 013 3 3 3 0 012.5 4.5 3.2 3.2 0 01-1.5 5.5 3 3 0 01-4 3.5V3.5z" fill="currentColor" opacity=".25"/><path d="M9 3.5a3 3 0 00-3 3 3 3 0 00-2.5 4.5A3.2 3.2 0 005 16.5a3 3 0 004 3.5 3 3 0 003-2.5V5.8A2.4 2.4 0 009 3.5zM15 3.5a3 3 0 013 3 3 3 0 012.5 4.5 3.2 3.2 0 01-1.5 5.5 3 3 0 01-4 3.5 3 3 0 01-3-2.5M9 9.5h1.5M13.5 13H15" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"/>',
    download: '<rect x="3" y="15" width="18" height="6" rx="2" fill="currentColor" opacity=".25"/><path d="M12 3v11.5M7 10l5 5 5-5M3 15v4a2 2 0 002 2h14a2 2 0 002-2v-4" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>',
    video: '<rect x="2.5" y="5.5" width="13" height="13" rx="2.5" fill="currentColor" opacity=".25"/><path d="M2.5 8a2.5 2.5 0 012.5-2.5h8A2.5 2.5 0 0115.5 8v8a2.5 2.5 0 01-2.5 2.5H5A2.5 2.5 0 012.5 16zM15.5 10l6-3.5v11l-6-3.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    megafone: '<path d="M3 9.5h4l10-5v15l-10-5H3z" fill="currentColor" opacity=".25"/><path d="M3 9.5h4l10-5v15l-10-5H3zM7 14.5l1.5 6h3L10 15.2M20 9.5a3 3 0 010 5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>',
    imagem: '<rect x="2.5" y="4" width="19" height="16" rx="2.5" fill="currentColor" opacity=".25"/><rect x="2.5" y="4" width="19" height="16" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="8.5" cy="9.5" r="2" fill="currentColor"/><path d="M3 17.5l5.5-5 4 3.5 3-2.5 5.5 4.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    engrenagem: '<circle cx="12" cy="12" r="3.2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 2.5l1.6 2.6 3-.8.6 3 2.8 1.3-1.3 2.8 1.3 2.8-2.8 1.3-.6 3-3-.8L12 21.5l-1.6-2.6-3 .8-.6-3-2.8-1.3 1.3-2.8-1.3-2.8 2.8-1.3.6-3 3 .8z" fill="currentColor" opacity=".25"/><path d="M12 2.5l1.6 2.6 3-.8.6 3 2.8 1.3-1.3 2.8 1.3 2.8-2.8 1.3-.6 3-3-.8L12 21.5l-1.6-2.6-3 .8-.6-3-2.8-1.3 1.3-2.8-1.3-2.8 2.8-1.3.6-3 3 .8z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>',
    foguete: '<path d="M12 2.5c4 2.5 5.5 7 4.5 12.5h-9C6.5 9.5 8 5 12 2.5z" fill="currentColor" opacity=".25"/><path d="M12 2.5c4 2.5 5.5 7 4.5 12.5h-9C6.5 9.5 8 5 12 2.5zM7.5 15L5 19.5l4-1.5M16.5 15l2.5 4.5-4-1.5M10.5 18.5l1.5 3 1.5-3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><circle cx="12" cy="9.5" r="2" fill="currentColor"/>',
    grupo: '<circle cx="9" cy="8" r="3.5" fill="currentColor" opacity=".25"/><circle cx="9" cy="8" r="3.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M2.5 20c.6-3.8 3.2-5.8 6.5-5.8s5.9 2 6.5 5.8M15.5 4.8a3.4 3.4 0 010 6.4M18 14.5c2 .7 3.2 2.5 3.5 5.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    coracao: '<path d="M12 20.5S3 15 3 8.8A4.6 4.6 0 0112 6.6a4.6 4.6 0 019 2.2c0 6.2-9 11.7-9 11.7z" fill="currentColor" opacity=".25"/><path d="M12 20.5S3 15 3 8.8A4.6 4.6 0 0112 6.6a4.6 4.6 0 019 2.2c0 6.2-9 11.7-9 11.7z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    livro: '<path d="M3 4.5h6a3 3 0 013 3v13a2.5 2.5 0 00-2.5-2.5H3zM21 4.5h-6a3 3 0 00-3 3v13a2.5 2.5 0 012.5-2.5H21z" fill="currentColor" opacity=".25"/><path d="M3 4.5h6a3 3 0 013 3v13a2.5 2.5 0 00-2.5-2.5H3zM21 4.5h-6a3 3 0 00-3 3v13a2.5 2.5 0 012.5-2.5H21z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    lampada: '<path d="M12 2.5a6.5 6.5 0 00-3.8 11.8c.8.6 1.3 1.5 1.3 2.5v.7h5v-.7c0-1 .5-1.9 1.3-2.5A6.5 6.5 0 0012 2.5z" fill="currentColor" opacity=".25"/><path d="M12 2.5a6.5 6.5 0 00-3.8 11.8c.8.6 1.3 1.5 1.3 2.5v.7h5v-.7c0-1 .5-1.9 1.3-2.5A6.5 6.5 0 0012 2.5zM9.5 20.5h5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    calendario: '<rect x="3" y="5" width="18" height="16" rx="2.5" fill="currentColor" opacity=".25"/><rect x="3" y="5" width="18" height="16" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M3 10h18M8 3v4M16 3v4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    cadeado: '<rect x="4.5" y="10.5" width="15" height="11" rx="2.5" fill="currentColor" opacity=".25"/><rect x="4.5" y="10.5" width="15" height="11" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8 10.5V7.5a4 4 0 018 0v3M12 14.5v3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    arquivo: '<path d="M6 2.5h8l4.5 4.5v14.5H6z" fill="currentColor" opacity=".25"/><path d="M6 2.5h8l4.5 4.5v14.5H6zM14 2.5V7h4.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    // v1 (lote 1)
    documento: '<path d="M6 2.5h8l4.5 4.5v14.5H6z" fill="currentColor" opacity=".25"/><path d="M6 2.5h8l4.5 4.5v14.5H6zM14 2.5V7h4.5M9 12h6.5M9 15.5h6.5M9 19h4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>',
    pagina: '<rect x="2.5" y="3.5" width="19" height="17" rx="2.5" fill="currentColor" opacity=".25"/><rect x="2.5" y="3.5" width="19" height="17" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M2.5 8h19M6 12h7M6 15.5h12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    presente: '<rect x="3" y="9" width="18" height="12" rx="2" fill="currentColor" opacity=".25"/><path d="M3 9h18v4H3zM5 13v8h14v-8M12 9v12M12 9c-1.5-3.5-6-4.5-6-1.8C6 9 12 9 12 9zm0 0c1.5-3.5 6-4.5 6-1.8C18 9 12 9 12 9z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    alvo: '<circle cx="12" cy="12" r="9.5" fill="currentColor" opacity=".25"/><circle cx="12" cy="12" r="9.5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="1.6" fill="currentColor"/>',
    cifrao: '<circle cx="12" cy="12" r="9.5" fill="currentColor" opacity=".25"/><circle cx="12" cy="12" r="9.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M15 8.6c-.6-1-1.7-1.5-3-1.5-1.8 0-3 1-3 2.3 0 3.2 6 1.6 6 4.8 0 1.4-1.3 2.4-3 2.4-1.4 0-2.6-.6-3.2-1.7M12 5.5v13" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    estrela: '<path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4-4.7-4.4 6.4-.8z" fill="currentColor" opacity=".25"/><path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4-4.7-4.4 6.4-.8z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
  };
  // Ícone com brilho. nome = chave de ICONES ou caminho de um .svg da marca em assets/ (vira <img>).
  const icone = (nome, hex, px) => {
    px = px || 40;
    const f = `filter:${brilho(hex)};`;
    if (/\.svg$|\.png$/.test(nome || "")) return `<img src="${nome}" alt="" style="width:${px}px;height:${px}px;${f}">`;
    const d = ICONES[nome] || ICONES.brilho;
    return `<svg viewBox="0 0 24 24" width="${px}" height="${px}" style="color:${hex};${f}overflow:visible">${d}</svg>`;
  };

  // ---------- legendas (motor comum às 5 do DNA Editorial) ----------
  // T de legenda: cada frase é uma chave com a lista das palavras [[texto, t], ...] (t relativo à cena).
  // P.chaves = { frase: "palavra" | índice } (no máximo 1 por frase) · P.esconde = [[t0, t1], ...] (onde uma peça já
  // escreve a mesma fala) · P.posicao = abaixo · acima · auto · P.max_car = caracteres por linha.
  // estilo: { classe, maxCar, uma (uma palavra por vez), monta(el, frase), palavra(tl, span, w, k, chave, frase), frase(tl, el, frase) }
  const legenda = (tl, estilo, dur) => {
    const chaves = P.chaves || {};
    const frases = [];
    Object.entries(T).forEach(([id, lista]) => {
      if (!Array.isArray(lista)) return;
      const ws = lista.map(([texto, t0, t1]) => ({ texto: String(texto), t: t0, fim: t1 }));
      let ck = chaves[id];
      if (typeof ck === "string") ck = ws.findIndex((w) => w.texto.toLowerCase().replace(/[^\p{L}\p{N}]/gu, "") === ck.toLowerCase().replace(/[^\p{L}\p{N}]/gu, ""));
      // Quebra em pedaços de até 2 linhas de maxCar (frase longa vira duas legendas seguidas).
      const max = P.max_car || estilo.maxCar || 22;
      let pedaco = [], linhas = [[]], n = 0;
      const fecha = () => { if (pedaco.length) frases.push({ id, palavras: pedaco, linhas }); pedaco = []; linhas = [[]]; n = 0; };
      ws.forEach((w, i) => {
        w.chave = i === ck;
        const l = w.texto.length + (n ? 1 : 0);
        if (!estilo.uma && n + l > max && n > 0) {
          if (linhas.length === 2) fecha(); else { linhas.push([]); n = 0; }
        }
        pedaco.push(w); linhas[linhas.length - 1].push(w); n += w.texto.length + (n ? 1 : 0);
      });
      fecha();
    });
    frases.sort((a, b) => a.palavras[0].t - b.palavras[0].t);
    frases.forEach((f, i) => {
      f.ini = f.palavras[0].t;
      const ult = f.palavras[f.palavras.length - 1];
      const prox = frases[i + 1] ? frases[i + 1].palavras[0].t : dur;
      f.fim = Math.min(prox, Math.max(ult.fim || ult.t + 0.7, ult.t + 0.45), dur - 0.05);
      f.palavras.forEach((w, k) => { w.fim = w.fim || (f.palavras[k + 1] ? f.palavras[k + 1].t : f.fim); });
      f.temChave = f.palavras.some((w) => w.chave);
    });
    // Lugar: abaixo do queixo ou acima da cabeça, dentro da zona segura.
    const caixa = cria("div", "fx-leg " + (estilo.classe || ""));
    const espacoAbaixo = ZONA.y1 - R.queixo, espacoAcima = R.topo - ZONA.y0;
    const lado = P.posicao && P.posicao !== "auto" ? P.posicao : espacoAbaixo >= 300 || espacoAbaixo >= espacoAcima ? "abaixo" : "acima";
    Object.assign(caixa.style, { position: "absolute", left: ZONA.x0 + "px", width: ZONA.x1 - ZONA.x0 + "px", textAlign: "center" });
    if (lado === "abaixo") caixa.style.top = prende(R.queixo + (P.folga || 90), ZONA.y0, ZONA.y1 - 300) + "px";
    else caixa.style.bottom = 1920 - prende(R.topo - (P.folga || 50), ZONA.y0 + 300, ZONA.y1) + "px";
    caixa.dataset.lado = lado;
    frases.forEach((f, i) => {
      const el = cria("div", "fx-frase", null, caixa);
      el.id = `${ID}-fr${i}`;
      Object.assign(el.style, { position: "absolute", left: 0, right: 0, opacity: 0 });
      el.style[lado === "abaixo" ? "top" : "bottom"] = "0px";
      if (estilo.monta) estilo.monta(el, f);
      else f.linhas.forEach((ln) => {
        const d = cria("div", "fx-linha", null, el);
        ln.forEach((w) => { w.span = cria("span", "fx-pal" + (w.chave ? " fx-chave" : ""), esc(w.texto), d); d.appendChild(document.createTextNode(" ")); });
      });
      tl.set(el, { opacity: 1 }, Math.max(0, f.ini - ANTES));
      if (estilo.frase) estilo.frase(tl, el, f);
      f.palavras.forEach((w, k) => { if (estilo.palavra && w.span) estilo.palavra(tl, w.span, w, k, w.chave, f); });
      if (!estilo.saidaPropria) tl.to(el, { opacity: 0, duration: 0.12, ease: "power1.in" }, Math.max(f.ini, f.fim - 0.12));
    });
    (P.esconde || []).forEach(([a, b]) => { tl.set(caixa, { opacity: 0 }, a); tl.set(caixa, { opacity: 1 }, b); });
    return { frases, caixa, lado };
  };

  // ---------- texto ----------
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const CENA = document.getElementById(ID + "-cena");
  const $ = (sel) => CENA.querySelector(sel);
  const cria = (tag, cls, html, pai) => {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    (pai || CENA).appendChild(e);
    return e;
  };

  // ---------- v1 (lote 1): encaixe de painel fora do rosto e da legenda ----------
  // fromTo que nunca pinta antes da hora (regra do pedido: immediateRender false em todo fromTo).
  const ft = (tl, el, de, para, t0) => tl.fromTo(el, de, Object.assign({ immediateRender: false }, para), t0);
  // Faixa da legenda (y 1430 a 1580): nenhuma peça desce além de LEG_Y0 - 20.
  const LEG_Y0 = 1430, BAIXO = LEG_Y0 - 20;
  // Põe uma caixa w x h (desenho de referência) no maior lugar livre: topo (acima da cabeça), abaixo do queixo,
  // à esquerda ou à direita do rosto. Devolve {x, y, s, lugar}: canto de cima à esquerda já escalado e a escala
  // (nunca maior que 1). P.area = [x0, y0, x1, y1] (layout dividido do Editor) ou P.lugar fixam o lugar.
  const encaixa = (w, h, pref) => {
    const z = R.zona, folga = 24;
    const lugares = {
      topo: [ZONA.x0, ZONA.y0, ZONA.x1, Math.min(z[1], R.topo) - folga],
      abaixo: [ZONA.x0, Math.max(R.queixo, z[3]) + folga, ZONA.x1, BAIXO],
      esq: [ZONA.x0, ZONA.y0, z[0] - folga, BAIXO],
      dir: [z[2] + folga, ZONA.y0, ZONA.x1, BAIXO],
    };
    if (P.area) lugares.area = P.area;
    const escolha = P.area ? "area" : (P.lugar && P.lugar !== "auto" ? P.lugar : pref && pref !== "auto" ? pref : null);
    const nota = (k) => { const r = lugares[k]; return Math.min(1, (r[2] - r[0]) / w, (r[3] - r[1]) / h); };
    let lugar = escolha && lugares[escolha] ? escolha : null;
    if (!lugar) lugar = ["abaixo", "topo", "dir", "esq"].reduce((a, k) => (nota(k) > nota(a) + 0.02 ? k : a), "abaixo");
    // Escala mínima (volta 1): abaixo dela o texto não se lê. Sem lugar que chegue nela, a peça vai sobre o tronco
    // (abaixo do queixo, acima da legenda), nunca sobre a cabeça.
    const min = escalaMin();
    if (!P.area && nota(lugar) < min && nota("abaixo") >= nota(lugar) - 0.02) lugar = "abaixo";
    const r = lugares[lugar], s = Math.max(0.1, nota(lugar));
    const x = r[0] + (r[2] - r[0] - w * s) / 2, y = r[1] + (r[3] - r[1] - h * s) / 2;
    if (s < min) console.warn(`${ID}: escala ${s.toFixed(2)} abaixo da mínima ${min} (${lugar}); uso normal = P.area do layout dividido`);
    if (tocaRosto([x, y, x + w * s, y + h * s])) console.warn(`${ID}: a peça toca olhos ou boca`);
    return { x, y, s, lugar };
  };
  const escalaMin = () => (P.escala_min != null ? P.escala_min : 0.72);
  // Maior altura de referência (largura w) que cabe em algum lugar livre sem a peça ficar abaixo da escala mínima.
  // As peças de altura flexível (print, celular, mesa, janela) se desenham nessa altura.
  const altLivre = (w) => {
    const min = escalaMin(), z = R.zona, folga = 24;
    const rs = P.area ? [P.area] : [
      [ZONA.x0, ZONA.y0, ZONA.x1, Math.min(z[1], R.topo) - folga],
      [ZONA.x0, Math.max(R.queixo, z[3]) + folga, ZONA.x1, BAIXO],
      [ZONA.x0, ZONA.y0, z[0] - folga, BAIXO],
      [z[2] + folga, ZONA.y0, ZONA.x1, BAIXO],
    ];
    // Na escala mínima cabe a maior altura (com area, a escala é a que a largura da area permite).
    return Math.max(0, ...rs.filter((r) => (r[2] - r[0]) / w >= min || P.area).map((r) => (r[3] - r[1]) / (P.area ? Math.min(1, (r[2] - r[0]) / w) : min)));
  };
  // Aplica o encaixe num elemento de tamanho de referência w x h (origem no canto de cima à esquerda).
  const poe = (el, w, h, pref) => {
    const e = encaixa(w, h, pref);
    Object.assign(el.style, { left: e.x + "px", top: e.y + "px", width: w + "px", height: h + "px", transformOrigin: "0 0" });
    el.style.setProperty("--s", e.s);
    gsap.set(el, { scale: e.s });
    el.dataset.lugar = e.lugar;
    return e;
  };
  // Dinheiro em pt-BR: 1234.5 -> "1.234,50".
  const reais = (v, casas) => Number(v).toLocaleString("pt-BR", { minimumFractionDigits: casas == null ? 2 : casas, maximumFractionDigits: casas == null ? 2 : casas });
  // Tempo de uma chave opcional: a chave em T, ou o padrão.
  const tOu = (k, padrao) => (k != null && k in T ? T[k] : padrao);

  return { W, H, ZONA, rgb, rgba, mistura, cor, assunto, brilho, brilhoPx, t, nP, entra, sai, R, corpo, tocaRosto, prende,
    largEtiqueta, arrumaEtiquetas, trilha, acaso, flutua, conta, ICONES, icone, esc, CENA, $, cria, legenda,
    ft, LEG_Y0, BAIXO, encaixa, poe, reais, tOu, escalaMin, altLivre };
};
