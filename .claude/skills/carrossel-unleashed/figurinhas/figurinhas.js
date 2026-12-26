// BLACK UNLEASHED · carrossel-unleashed · figurinhas · código original
// Peças de cima, desenhadas aqui em SVG/CSS. Nenhum logo de rede social real.
// Uso no look: api.fig("postit", {x:620, y:180, w:300, rot:-4, texto:"salva isso"})
// Uso no slides.json: "figurinhas": [{"peca":"seta","x":700,"y":900,"w":220,"rot":20}]
(function () {
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  let sem = 7;
  const rnd = () => ((sem = (sem * 1664525 + 1013904223) >>> 0) / 4294967296);
  const cor = (c, padrao) => (c ? (/^(#|rgb|hsl|var\(|color-mix)/.test(c) ? c : `var(--${c})`) : padrao);

  function caixa(nome, o, dentro, extra) {
    const st = [
      o.x != null ? `left:${o.x}px` : "", o.y != null ? `top:${o.y}px` : "",
      o.w != null ? `width:${o.w}px` : "", o.h != null ? `height:${o.h}px` : "",
      `transform:rotate(${o.rot || 0}deg)`, o.z != null ? `z-index:${o.z}` : "", extra || "",
    ].filter(Boolean).join(";");
    return `<div class="fig fig-${nome} ${o.cls || ""}" style="${st}">${dentro}</div>`;
  }

  // traço "feito à mão": pontos com tremor pequeno e curva suave
  function traco(pts) {
    let d = `M${pts[0][0].toFixed(1)} ${pts[0][1].toFixed(1)}`;
    for (let i = 1; i < pts.length - 1; i++) {
      const mx = (pts[i][0] + pts[i + 1][0]) / 2, my = (pts[i][1] + pts[i + 1][1]) / 2;
      d += ` Q${pts[i][0].toFixed(1)} ${pts[i][1].toFixed(1)} ${mx.toFixed(1)} ${my.toFixed(1)}`;
    }
    const u = pts[pts.length - 1];
    return d + ` L${u[0].toFixed(1)} ${u[1].toFixed(1)}`;
  }

  const P = {
    // 1 balão de mensagem (lado "eu" à direita, "outro" à esquerda)
    balao(o) {
      const eu = o.lado !== "outro";
      return caixa("balao", o, `<div class="fig-balao-corpo ${eu ? "eu" : "outro"}">${esc(o.texto || "mensagem")}</div>`);
    },
    // 2 notificação de celular (app genérico: quadradinho com a inicial)
    notificacao(o) {
      const ini = esc((o.app || "M").slice(0, 1).toUpperCase());
      return caixa("notificacao", o, `<div class="fig-notif-icone">${ini}</div><div class="fig-notif-txt">
        <div class="fig-notif-topo"><b>${esc(o.titulo || "Nova mensagem")}</b><span>${esc(o.quando || "agora")}</span></div>
        <div class="fig-notif-msg">${esc(o.texto || "")}</div></div>`);
    },
    // 3 barra de busca
    busca(o) {
      return caixa("busca", o, `<svg viewBox="0 0 24 24" class="fig-lupa"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/></svg>
        <span class="fig-busca-txt">${esc(o.texto || "pesquisar")}</span><span class="fig-caret"></span>`);
    },
    // 4 seleção de texto (marca-texto com as duas alças)
    selecao(o) {
      return caixa("selecao", o, `<span class="fig-sel"><i class="alca a1"></i>${esc(o.texto || "texto selecionado")}<i class="alca a2"></i></span>`);
    },
    // 5 post-it
    postit(o) {
      return caixa("postit", o, `<div class="fig-postit-papel" style="background:${cor(o.cor, "var(--fig-postit,#FFE873)")}">${esc(o.texto || "")}</div>`);
    },
    // 6 fita adesiva
    fita(o) {
      return caixa("fita", o, "", `background:${cor(o.cor, "rgba(255,255,255,.42)")}`);
    },
    // 7 papel rasgado (borda de baixo, ocupa a largura dada)
    rasgado(o) {
      const w = o.w || 1080, h = o.h || 70, n = Math.round(w / 18);
      let pts = `0,${h} `;
      for (let i = 0; i <= n; i++) pts += `${((i / n) * w).toFixed(1)},${(h * 0.25 + rnd() * h * 0.45).toFixed(1)} `;
      pts += `${w},${h}`;
      return caixa("rasgado", o, `<svg viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" preserveAspectRatio="none"><polygon points="${pts}" fill="${cor(o.cor, "var(--paper)")}"/></svg>`);
    },
    // 8 círculo à mão (volta e meia, aberto)
    circulo(o) {
      const w = 400, h = 200, pts = [];
      for (let i = 0; i <= 44; i++) {
        const t = -0.5 + (i / 44) * (Math.PI * 2 + 0.75);
        const r = 1 + (rnd() - 0.5) * 0.05 + i * 0.002;
        pts.push([w / 2 + Math.cos(t) * (w / 2 - 12) * r, h / 2 + Math.sin(t) * (h / 2 - 12) * r]);
      }
      return caixa("circulo", o, `<svg viewBox="0 0 ${w} ${h}" preserveAspectRatio="none"><path d="${traco(pts)}" fill="none" stroke="${cor(o.cor, "var(--destaque)")}" stroke-width="${o.espessura || 7}" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>`);
    },
    // 9 seta à mão (curva, com ponta)
    seta(o) {
      const pts = [];
      for (let i = 0; i <= 16; i++) {
        const t = i / 16;
        pts.push([20 + t * 250 + (rnd() - 0.5) * 3, 120 - Math.sin(t * Math.PI * 0.9) * 80 + t * 30 + (rnd() - 0.5) * 3]);
      }
      const u = pts[pts.length - 1];
      const ponta = `M${u[0] - 42} ${u[1] - 26} L${u[0]} ${u[1]} L${u[0] - 30} ${u[1] + 36}`;
      const c = cor(o.cor, "var(--destaque)");
      return caixa("seta", o, `<svg viewBox="0 0 300 180"><path d="${traco(pts)}" fill="none" stroke="${c}" stroke-width="7" stroke-linecap="round"/><path d="${ponta}" fill="none" stroke="${c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>`);
    },
    // 10 brilho de quatro pontas
    brilho(o) {
      return caixa("brilho", o, `<svg viewBox="0 0 100 100"><path d="M50 0 C53 35 65 47 100 50 C65 53 53 65 50 100 C47 65 35 53 0 50 C35 47 47 35 50 0Z" fill="${cor(o.cor, "var(--destaque)")}"/></svg>`);
    },
    // 11 selo "salva este" (texto em volta, marcador no meio)
    "selo-salva"(o) {
      const txt = esc(o.texto || "salva este post • salva este post •");
      const id = "fig-roda-" + Math.floor(rnd() * 1e9);
      return caixa("selo-salva", o, `<svg viewBox="0 0 200 200"><defs><path id="${id}" d="M100 100 m-74 0 a74 74 0 1 1 148 0 a74 74 0 1 1 -148 0"/></defs>
        <circle cx="100" cy="100" r="98" fill="${cor(o.cor, "var(--destaque)")}"/>
        <text font-size="20" textLength="462" lengthAdjust="spacingAndGlyphs" fill="${cor(o.tinta, "var(--bg)")}" style="font-family:var(--fig-fonte,'JetBrains Mono');font-weight:700;text-transform:uppercase"><textPath href="#${id}" textLength="462" lengthAdjust="spacingAndGlyphs">${txt}</textPath></text>
        <path d="M84 70 h32 v62 l-16 -12 l-16 12z" fill="${cor(o.tinta, "var(--bg)")}"/></svg>`);
    },
    // 12 sublinhado à mão
    sublinhado(o) {
      const pts = [];
      for (let i = 0; i <= 18; i++) pts.push([8 + (i / 18) * 384, 20 + Math.sin(i * 0.7) * 7 + (rnd() - 0.5) * 3 + i * 0.3]);
      const volta = [[392, 26], [250, 34], [60, 40]].map(([x, y]) => [x + (rnd() - 0.5) * 4, y]);
      return caixa("sublinhado", o, `<svg viewBox="0 0 400 50" preserveAspectRatio="none"><path d="${traco(pts.concat(volta))}" fill="none" stroke="${cor(o.cor, "var(--destaque)")}" stroke-width="6" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>`);
    },
    // 13 pílula "arrasta"
    arrasta(o) {
      return caixa("arrasta", o, `<span>${esc(o.texto || "arrasta")}</span><svg viewBox="0 0 40 20"><path d="M2 10h32M26 3l8 7-8 7" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>`);
    },
    // 14 cursor de mouse
    cursor(o) {
      return caixa("cursor", o, `<svg viewBox="0 0 40 52"><path d="M3 3 L3 42 L13 33 L20 49 L28 45 L21 30 L35 30 Z" fill="${cor(o.cor, "#fff")}" stroke="${cor(o.contorno, "#111")}" stroke-width="3" stroke-linejoin="round"/></svg>`);
    },
    // 15 "digitando..." (três pontos num balão)
    digitando(o) {
      return caixa("digitando", o, `<i></i><i></i><i></i>`);
    },
    // 16 coração rabiscado
    coracao(o) {
      return caixa("coracao", o, `<svg viewBox="0 0 120 110"><path d="M60 100 C20 70 4 48 10 28 C16 8 44 4 60 30 C74 4 104 6 110 28 C116 50 98 72 60 100Z" fill="none" stroke="${cor(o.cor, "var(--destaque)")}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><path d="M64 96 C30 72 14 50 18 32" fill="none" stroke="${cor(o.cor, "var(--destaque)")}" stroke-width="3" stroke-linecap="round" opacity=".6"/></svg>`);
    },
    // 17 cartão que parece print (nome, linha cinza, texto)
    "cartao-print"(o) {
      return caixa("cartao-print", o, `<div class="fig-print-topo"><i class="fig-print-av">${esc((o.nome || "?").slice(0, 1).toUpperCase())}</i>
        <div><b>${esc(o.nome || "")}</b><span>${esc(o.sub || "")}</span></div></div>
        <div class="fig-print-txt">${esc(o.texto || "")}</div>`);
    },
  };

  window.FIG = {
    pecas: Object.keys(P),
    peca(nome, o) {
      if (!P[nome]) return `<!-- figurinha "${esc(nome)}" não existe -->`;
      sem = (o.semente || 7) + nome.length * 31;
      return P[nome](o || {});
    },
  };
})();
