// BLACK UNLEASHED · carrossel-unleashed · look K3 folha-limpa · código original
Carrossel.registra("folha-limpa", {
  desenha(s, a) {
    const comFoto = !!s.foto && ["capa", "conteudo"].includes(s.tipo) && !s.caixa;
    if (comFoto) document.body.classList.add("k3-com-foto");
    const tit = (min) => `<h1 class="k3-titulo" ${a.fit("titulo", min)}>${a.titulo(s.titulo, s.destaque)}</h1>`;
    const apoio = s.apoio ? `<p class="k3-apoio" ${a.fit("apoio", 32)}>${a.rico(s.apoio)}</p>` : "";
    const base = `<div class="k3-papel"></div><div class="k3-moldura"></div>
      <i class="k3-canto c1"></i><i class="k3-canto c2"></i><i class="k3-canto c3"></i><i class="k3-canto c4"></i>
      <div class="k3-topo"><span>${a.arroba()}</span><span>${String(a.n).padStart(2, "0")} / ${String(a.total).padStart(2, "0")}</span></div>
      <div class="k3-rodape"><span>${a.esc(s.rotulo || (a.ultimo ? "" : "salva para depois"))}</span>${a.primeiro ? a.fig("arrasta", {}) : ""}</div>`;
    let corpo = "";
    switch (s.tipo) {
      case "lista":
        corpo = `<div class="k3-z-lista-titulo" data-zona="titulo">${tit(60)}</div>
          <div class="k3-z-itens" data-zona="itens">${s.itens.map((t, i) =>
            `<div class="k3-item"><span class="k3-item-n">${i + 1}</span><span class="item-txt" ${a.fit("itens", 32)}>${a.rico(t)}</span></div>`).join("")}</div>`;
        break;
      case "numero":
        corpo = `<div class="k3-z-numero" data-zona="numero"><div class="k3-numero" ${a.fit("numero", 130)}>${a.esc(s.numero)}</div></div>
          <div class="k3-z-num-titulo" data-zona="titulo">${tit(54)}</div>
          ${apoio ? `<div class="k3-z-apoio" data-zona="apoio">${apoio}</div>` : ""}`;
        break;
      case "frase":
        corpo = `<div class="k3-z-titulo" data-zona="titulo"><div class="k3-aspas">“</div>${tit(64)}</div>
          ${apoio ? `<div class="k3-z-apoio" style="top:960px;height:200px" data-zona="apoio">${apoio}</div>` : ""}`;
        break;
      case "cta":
        corpo = `<div class="k3-z-titulo" data-zona="titulo">${tit(60)}</div>
          <div class="k3-z-apoio" data-zona="apoio"><div class="k3-traco"></div>${s.chamada ? `<div class="k3-chamada" ${a.fit("chamada", 34)}>${a.esc(s.chamada)}</div>` : ""}${apoio}</div>
          ${a.fig("selo-salva", { x: 800, y: 1010, w: 170, rot: 12, cor: "destaque-claro", tinta: "paper" })}`;
        break;
      default:
        corpo = (comFoto ? `<div class="k3-quadro">${a.foto(s.foto, s.foco, "")}</div>` : "") +
          `<div class="k3-z-titulo" data-zona="titulo">${tit(s.tipo === "capa" ? 64 : 56)}</div>` +
          (s.caixa ? `<div class="k3-z-caixa" data-zona="caixa"><div class="k3-caixa"><div class="k3-caixa-rot">${a.esc(s.caixa_rotulo || "copie")}</div><div class="k3-caixa-txt" ${a.fit("caixa", 26)}>${a.rico(s.caixa)}</div></div></div>` : "") +
          (apoio ? `<div class="k3-z-apoio" data-zona="apoio">${comFoto ? "" : '<div class="k3-traco"></div>'}${apoio}</div>` : "");
    }
    return base + corpo + a.figsDoSlide();
  },
});
