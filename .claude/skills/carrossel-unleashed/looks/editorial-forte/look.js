// BLACK UNLEASHED · carrossel-unleashed · look K2 editorial-forte · código original
// Destaque: serifa itálica na cor de destaque ("destaque_modo": "serifa") ou circulado à mão ("circulo").
// Sem foto, os slides alternam blocos de cor chapada: escuro, destaque, claro.
Carrossel.registra("editorial-forte", {
  desenha(s, a) {
    const b = document.body.classList;
    const comFoto = !!s.foto && s.tipo !== "lista" && s.tipo !== "numero";
    if (comFoto) b.add("k2-com-foto");
    else b.add(["", "k2-bloco-destaque", "k2-bloco-claro"][(a.n - 1) % 3] || "x");
    if (s.caixa) b.add("k2-tem-caixa");
    const modo = s.destaque_modo || (a.n % 2 ? "serifa" : "circulo");
    const fundo = comFoto ? a.foto(s.foto, s.foco, "foto-cheia k2-foto") + `<div class="k2-veu"></div>` : "";
    const tit = (min) => `<h1 class="k2-titulo" ${a.fit("titulo", min)}>${a.titulo(s.titulo, s.destaque, modo === "circulo" ? "k2-roda" : "k2-serifa")}</h1>`;
    const apoio = s.apoio ? `<p class="k2-apoio" ${a.fit("apoio", 30)}>${a.rico(s.apoio)}</p>` : "";
    const topo = `<div class="k2-topo"><span>${a.arroba()}</span><span>${a.primeiro ? "arrasta →" : a.contador()}</span></div>`;
    let corpo;
    switch (s.tipo) {
      case "lista":
        corpo = `<div class="k2-z-titulo" data-zona="titulo">${tit(64)}</div>
          <div class="k2-z-itens" data-zona="itens">${s.itens.map((t, i) =>
            `<div class="k2-item"><span class="k2-item-n">${i + 1}.</span><span class="item-txt" ${a.fit("itens", 32)}>${a.rico(t)}</span></div>`).join("")}</div>`;
        break;
      case "numero":
        corpo = `<div class="k2-z-numero" data-zona="numero"><div class="k2-numero" ${a.fit("numero", 130)}>${a.esc(s.numero)}</div></div>
          <div class="k2-z-titulo" data-zona="titulo">${tit(54)}</div>
          ${apoio ? `<div class="k2-z-apoio" data-zona="apoio">${apoio}</div>` : ""}`;
        break;
      case "cta":
        corpo = `<div class="k2-z-titulo" data-zona="titulo">${tit(64)}</div>
          <div class="k2-z-apoio" data-zona="apoio">${s.chamada ? `<div class="k2-chamada" ${a.fit("chamada", 36)}>${a.esc(s.chamada)}</div>` : ""}${apoio}</div>`;
        break;
      default:
        corpo = `<div class="k2-z-titulo" data-zona="titulo">${tit(s.tipo === "capa" ? 72 : 60)}</div>
          ${s.caixa ? `<div class="k2-z-caixa" data-zona="caixa"><div class="k2-caixa" ${a.fit("caixa", 26)}>${a.rico(s.caixa)}</div></div>` : ""}
          ${apoio ? `<div class="k2-z-apoio" data-zona="apoio">${apoio}</div>` : ""}`;
    }
    return fundo + topo + corpo + a.figsDoSlide() + `<div class="camada grao" style="--grao:.13"></div>`;
  },
  // o círculo à mão vai em volta da palavra depois que o texto achou o tamanho
  aposAjuste(alvo, a) {
    const dq = alvo.querySelector(".dq.k2-roda");
    if (!dq) return;
    const sl = alvo.getBoundingClientRect();
    const rects = [...dq.getClientRects()];
    const r = rects.reduce((m, q) => (q.width > m.width ? q : m), rects[0]);
    if (!r) return;
    const folgaX = r.height * 0.32, folgaY = r.height * 0.22;
    const html = window.FIG.peca("circulo", { x: r.left - sl.left - folgaX, y: r.top - sl.top - folgaY,
      w: r.width + folgaX * 2, h: r.height + folgaY * 2, rot: -3, cor: "acento", espessura: 8, semente: a.n });
    alvo.insertAdjacentHTML("beforeend", html.replace('class="fig fig-circulo', 'class="fig fig-circulo k2-circulo'));
  },
});
