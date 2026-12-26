// BLACK UNLEASHED · carrossel-unleashed · look K1 rosto-primeiro · código original
Carrossel.registra("rosto-primeiro", {
  desenha(s, a) {
    const desce = Math.max(0, Math.min(45, Number(s.desce || 0)));
    const fundo = s.foto
      ? (desce ? `<div class="k1-parede"></div><div style="--k1-desce:${desce}%">${a.foto(s.foto, s.foco, "foto-cheia k1-foto-baixa")}</div>` : a.foto(s.foto, s.foco)) + `<div class="k1-escuro"></div>`
      : `<div class="k1-parede"></div>`;
    const tit = (min) => `<h1 class="k1-titulo" ${a.fit("titulo", min)}>${a.titulo(s.titulo, s.destaque)}</h1>`;
    const apoio = s.apoio ? `<p class="k1-apoio" ${a.fit("apoio", 32)}>${a.rico(s.apoio)}</p>` : "";
    const rodape = `<div class="k1-rodape"><span class="k1-perfil">${a.avatar("k1-av")}${a.arroba()}</span>
      ${a.primeiro ? a.fig("arrasta", {}) : `<span class="k1-cont">${a.contador()}</span>`}</div>`;
    let corpo = "";
    switch (s.tipo) {
      case "lista":
        corpo = `<div class="k1-z-lista-titulo" data-zona="titulo">${tit(64)}</div>
          <div class="k1-z-itens" data-zona="itens">${s.itens.map((t, i) =>
            `<div class="k1-item"><span class="k1-item-n">${String(i + 1).padStart(2, "0")}</span><span class="item-txt" ${a.fit("itens", 32)}>${a.rico(t)}</span></div>`).join("")}</div>`;
        break;
      case "numero":
        corpo = `<div class="k1-z-numero" data-zona="numero"><div class="k1-numero" ${a.fit("numero", 120)}>${a.esc(s.numero)}</div></div>
          <div class="k1-z-num-titulo" data-zona="titulo">${tit(56)}</div>
          ${apoio ? `<div class="k1-z-apoio" data-zona="apoio">${apoio}</div>` : ""}`;
        break;
      case "frase":
        corpo = `<div class="k1-z-titulo" data-zona="titulo"><div class="k1-aspas">“</div>${tit(64)}</div>
          ${apoio ? `<div class="k1-z-apoio" data-zona="apoio">${apoio}</div>` : ""}`;
        break;
      case "cta":
        corpo = `<div class="k1-z-titulo" data-zona="titulo">${tit(64)}</div>
          <div class="k1-z-apoio" data-zona="apoio">${s.chamada ? `<div class="k1-chamada" ${a.fit("chamada", 36)}>${a.esc(s.chamada)}</div>` : ""}${apoio}</div>`;
        break;
      default: // capa, conteudo
        corpo = `<div class="k1-z-titulo" data-zona="titulo">${tit(s.tipo === "capa" ? 72 : 64)}</div>
          ${s.caixa ? `<div class="k1-z-caixa" data-zona="caixa"><div class="k1-caixa" ${a.fit("caixa", 28)}>${a.rico(s.caixa)}</div></div>` : ""}
          ${apoio ? `<div class="k1-z-apoio" data-zona="apoio">${apoio}</div>` : ""}`;
    }
    return fundo + corpo + rodape + a.figsDoSlide() + `<div class="camada grao" style="--grao:${s.foto ? 0.06 : 0.12}"></div>`;
  },
});
