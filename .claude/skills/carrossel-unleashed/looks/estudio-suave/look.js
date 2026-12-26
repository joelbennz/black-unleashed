// BLACK UNLEASHED · carrossel-unleashed · look K6 estudio-suave · código original
// Foto inteira em luz suave (nunca escurece); texto embaixo, ou no alto com "texto_no_alto": true.
Carrossel.registra("estudio-suave", {
  desenha(s, a) {
    const b = document.body.classList;
    const comFoto = !!s.foto && !["lista", "numero"].includes(s.tipo) && !s.caixa;
    b.add(comFoto ? (s.texto_no_alto ? "k6-texto-alto" : "k6-texto-baixo") : "k6-sem-foto");
    if (s.caixa) b.add("k6-tem-caixa");
    const fundo = comFoto ? a.foto(s.foto, s.foco, "foto-cheia k6-foto") + `<div class="${s.texto_no_alto ? "k6-veu-alto" : "k6-veu-baixo"}"></div>` : "";
    const brilhos = a.fig("brilho", { x: 900, y: comFoto && !s.texto_no_alto ? 150 : 130, w: 70, cor: comFoto ? "paper" : "destaque-claro" }) +
      a.fig("brilho", { x: 965, y: comFoto && !s.texto_no_alto ? 225 : 205, w: 34, cor: comFoto ? "paper" : "destaque-claro" }) +
      a.fig("brilho", { x: 990, y: 1262, w: 40, cor: "destaque-claro" });
    const topo = `<div class="k6-topo"><span class="k6-pilula">${a.arroba()}</span>${a.primeiro ? `<span class="k6-pilula">arrasta <span>→</span></span>` : `<span class="k6-pilula">${a.contador()}</span>`}</div>`;
    const tit = (min) => `<h1 class="k6-titulo" ${a.fit("titulo", min)}>${a.titulo(s.titulo, s.destaque)}</h1>`;
    const apoio = s.apoio ? `<p class="k6-apoio" ${a.fit("apoio", 30)}>${a.rico(s.apoio)}</p>` : "";
    let corpo;
    switch (s.tipo) {
      case "lista":
        corpo = `<div class="k6-z-titulo" data-zona="titulo">${tit(60)}</div>
          <div class="k6-z-itens" data-zona="itens">${s.itens.map((t, i) =>
            `<div class="k6-item"><span class="k6-item-n">${i + 1}</span><span class="item-txt" ${a.fit("itens", 30)}>${a.rico(t)}</span></div>`).join("")}</div>`;
        break;
      case "numero":
        corpo = `<div class="k6-z-numero" data-zona="numero"><div class="k6-numero" ${a.fit("numero", 130)}>${a.esc(s.numero)}</div></div>
          <div class="k6-z-titulo" data-zona="titulo">${tit(54)}</div>${apoio ? `<div class="k6-z-apoio" data-zona="apoio">${apoio}</div>` : ""}`;
        break;
      case "cta":
        corpo = `<div class="k6-z-titulo" data-zona="titulo">${tit(60)}</div>
          <div class="k6-z-apoio" data-zona="apoio">${s.chamada ? `<span class="k6-pilula k6-chamada" ${a.fit("chamada", 32)}>${a.esc(s.chamada)}</span>` : ""}${apoio}</div>`;
        break;
      default:
        corpo = `<div class="k6-z-titulo" data-zona="titulo">${tit(64)}</div>
          ${s.caixa ? `<div class="k6-z-caixa" data-zona="caixa"><div class="k6-caixa" ${a.fit("caixa", 28)}>${a.rico(s.caixa)}</div></div>` : ""}
          ${apoio ? `<div class="k6-z-apoio" data-zona="apoio">${apoio}</div>` : ""}`;
    }
    return fundo + brilhos + topo + corpo + a.figsDoSlide();
  },
});
