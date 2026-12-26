// BLACK UNLEASHED · carrossel-unleashed · código original
// Base comum: lê window.CARROSSEL, chama o look, ajusta o texto para caber e devolve o resultado no <body>.
(function () {
  const C = window.CARROSSEL;
  const LOOKS = {};

  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  // **negrito** e quebra de linha "\n" nos textos de apoio
  function rico(s, clsNegrito) {
    return esc(s).replace(/\*\*(.+?)\*\*/g, `<strong class="${clsNegrito || "forte"}">$1</strong>`).replace(/\n/g, "<br>");
  }

  // título com a palavra de destaque embrulhada (a primeira vez que aparece, sem ligar para maiúscula)
  function titulo(t, destaque, cls) {
    const txt = String(t || "");
    let out;
    if (destaque) {
      const i = txt.toLowerCase().indexOf(String(destaque).toLowerCase());
      if (i >= 0) {
        const d = txt.slice(i, i + destaque.length);
        out = esc(txt.slice(0, i)) + `<em class="dq ${cls || ""}">${esc(d)}</em>` + esc(txt.slice(i + destaque.length));
      }
    }
    if (out == null) out = esc(txt);
    return out.replace(/\n/g, "<br>");
  }

  // acaso com semente (o mesmo slide sai sempre igual)
  function acaso(semente) {
    let s = (semente >>> 0) || 1;
    return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
  }

  function foto(url, foco, cls) {
    if (!url) return "";
    return `<img class="${cls || "foto-cheia"}" src="${url}" style="object-position:${foco || "50% 30%"}" alt="">`;
  }

  function avatar(cls) {
    const p = C.perfil;
    if (p.foto) return `<img class="${cls || "avatar"}" src="${p.foto}" alt="">`;
    const ini = (p.nome || p.arroba || "?").replace("@", "").trim().slice(0, 1).toUpperCase();
    return `<span class="${cls || "avatar"} avatar-letra">${esc(ini)}</span>`;
  }

  const api = {
    C, esc, rico, titulo, foto, avatar,
    acaso: acaso(C.semente),
    n: C.n, total: C.total,
    contador: () => `${C.n}/${C.total}`,
    ultimo: C.n === C.total, primeiro: C.n === 1,
    arroba: () => esc(C.perfil.arroba || ""),
    fig: (nome, o) => (window.FIG ? window.FIG.peca(nome, o || {}) : ""),
    // figurinhas pedidas no slides.json (lista de {peca, x, y, w, rot, texto, cor})
    figsDoSlide: () => (C.slide.figurinhas || []).map((f) => (typeof f === "string" ? api.fig(f, {}) : api.fig(f.peca, f))).join(""),
    // texto que mede: max e min em px; campo = nome no slides.json (vai no aviso)
    fit: (campo, min) => `data-fit data-campo="${campo}" data-min="${min}"`,
  };

  async function esperaImagens() {
    const imgs = [...document.images];
    await Promise.all(imgs.map((i) => (i.complete ? (i.decode ? i.decode().catch(() => {}) : 0) : new Promise((r) => { i.onload = i.onerror = r; }))));
    const ruins = imgs.filter((i) => !i.naturalWidth).map((i) => i.getAttribute("src"));
    return ruins;
  }

  // enfeite solto (figurinha com posição absoluta, sem texto que mede) não conta na medida
  const enfeite = (c) => /^(absolute|fixed)$/.test(getComputedStyle(c).position) && !c.querySelector("[data-fit]");

  // caixa de layout do filho dentro da zona (sem giro nem escala: o giro de enfeite não conta como corte)
  function caixaDe(c, z) {
    let x = 0, y = 0, e = c;
    while (e && e !== z) { x += e.offsetLeft; y += e.offsetTop; e = e.offsetParent; }
    return { top: y, left: x, bottom: y + c.offsetHeight, right: x + c.offsetWidth };
  }

  // transborda = algum bloco de dentro passa da caixa (pela caixa das linhas, não pela sobra da letra),
  // ou uma palavra não cabe na largura
  function transborda(z, els) {
    for (const c of z.children) {
      if (enfeite(c) || !(c.offsetWidth || c.offsetHeight)) continue;
      const r = caixaDe(c, z);
      if (r.top < -1 || r.bottom > z.clientHeight + 1 || r.left < -1 || r.right > z.clientWidth + 1) return true;
    }
    return els.some((e) => e.scrollWidth > e.clientWidth + 2);
  }

  function sobraDa(z, els) {
    let alto = 0, baixo = 0;
    for (const c of z.children) {
      if (enfeite(c)) continue;
      const r = caixaDe(c, z);
      alto = Math.min(alto, r.top);
      baixo = Math.max(baixo, r.bottom);
    }
    const v = (baixo - alto) / z.clientHeight;
    return Math.max(v, ...els.map((e) => e.scrollWidth / e.clientWidth));
  }

  function ajusta() {
    const problemas = [];
    let menor = 1;
    for (const z of document.querySelectorAll("[data-zona]")) {
      const els = [...z.querySelectorAll("[data-fit]")];
      if (!els.length) continue;
      const base = els.map((e) => parseFloat(getComputedStyle(e).fontSize));
      const min = els.map((e, i) => Math.min(base[i], parseFloat(e.dataset.min || 28)));
      let k = 1;
      for (let passo = 0; passo < 80 && transborda(z, els); passo++) {
        k *= 0.97;
        let todosNoMin = true;
        els.forEach((e, i) => {
          const v = Math.max(min[i], base[i] * k);
          if (v > min[i] + 0.01) todosNoMin = false;
          e.style.fontSize = v.toFixed(2) + "px";
        });
        if (todosNoMin) break;
      }
      if (transborda(z, els)) {
        const sobra = sobraDa(z, els);
        const campos = [...new Set(els.map((e) => e.dataset.campo))].join("+");
        problemas.push({ zona: z.dataset.zona, campo: campos, min: Math.min(...min), sobra_pct: Math.ceil((1 - 1 / sobra) * 100) });
      }
      z.dataset.escala = k.toFixed(2);
      menor = Math.min(menor, k);
    }
    return { problemas, menor };
  }

  async function monta() {
    const alvo = document.getElementById("slide");
    const def = LOOKS[C.look];
    if (!def) {
      document.body.dataset.status = "look-nao-registrado";
      return;
    }
    try {
      alvo.innerHTML = def.desenha(C.slide, api);
      if (def.depois) def.depois(alvo, api);
    } catch (e) {
      document.body.dataset.status = "erro-no-look";
      document.body.dataset.problemas = JSON.stringify([{ campo: "look", erro: String(e) }]);
      return;
    }
    document.body.dataset.etapa = "desenhou";
    await document.fonts.ready;
    document.body.dataset.etapa = "fontes";
    const ruins = await esperaImagens();
    document.body.dataset.etapa = "imagens";
    if (def.depoisDasFontes) def.depoisDasFontes(alvo, api);
    const { problemas, menor } = ajusta();
    if (def.aposAjuste) def.aposAjuste(alvo, api);
    ruins.forEach((r) => problemas.push({ campo: "foto", erro: "não carregou: " + r }));
    document.body.dataset.escala = menor.toFixed(2);
    document.body.dataset.problemas = JSON.stringify(problemas);
    document.body.dataset.status = problemas.length ? "corta" : "ok";
  }

  window.Carrossel = { registra: (nome, def) => (LOOKS[nome] = def), monta, api };
})();
