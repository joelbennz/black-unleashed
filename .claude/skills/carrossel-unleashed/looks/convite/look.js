// BLACK UNLEASHED · carrossel-unleashed · look K7 convite · código original
// Variações por slide ("variacao"): "marfim" (padrão), "escuro", "renda", "fichario". Capa e último slide saem escuros
// se nada for pedido. A linha cursiva vem do campo "rotulo" (ou da capa: "um convite").
Carrossel.registra("convite", {
  desenha(s, a) {
    const b = document.body.classList;
    const v = s.variacao || (a.primeiro || a.ultimo ? "escuro" : "marfim");
    if (v === "escuro") b.add("k7-escuro");
    if (v === "renda") b.add("k7-renda");
    if (v === "fichario") b.add("k7-fichario");
    const comFoto = !!s.foto && ["capa", "conteudo", "frase"].includes(s.tipo) && !s.caixa;
    if (comFoto) b.add("k7-com-foto");
    if (s.caixa) b.add("k7-tem-caixa");
    const orn = '<svg viewBox="0 0 40 40"><path d="M20 2 L24 16 L38 20 L24 24 L20 38 L16 24 L2 20 L16 16Z" fill="currentColor"/><circle cx="20" cy="20" r="3" fill="var(--fundo)"/></svg>';
    const ornMeio = '<svg viewBox="0 0 120 30"><path d="M8 15 H44 M76 15 H112" stroke="currentColor" stroke-width="1.5"/><path d="M60 5 L68 15 L60 25 L52 15Z" fill="currentColor"/><circle cx="46" cy="15" r="2.5" fill="currentColor"/><circle cx="74" cy="15" r="2.5" fill="currentColor"/></svg>';
    const base = `<div class="k7-papel"></div>${v === "renda" ? '<div class="k7-cartao"></div>' : ""}
      ${v === "fichario" ? `<div class="k7-furos">${"<i></i>".repeat(4)}</div>` : `<div class="k7-moldura"></div>
      ${[1, 2, 3, 4].map((i) => `<span class="k7-orn o${i}">${orn}</span>`).join("")}<span class="k7-orn o5">${ornMeio}</span><span class="k7-orn o6">${ornMeio}</span>`}
      <div class="k7-rodape">${a.arroba()} · ${a.primeiro ? "arrasta" : a.contador()}</div>`;
    const cursiva = s.rotulo || (a.primeiro ? "um convite" : "");
    const tit = (min) => `${cursiva ? `<div class="k7-cursiva">${a.esc(cursiva)}</div>` : ""}<h1 class="k7-titulo" ${a.fit("titulo", min)}>${a.titulo(s.titulo, s.destaque)}</h1>`;
    const apoio = s.apoio ? `<p class="k7-apoio" ${a.fit("apoio", 30)}>${a.rico(s.apoio)}</p>` : "";
    let corpo;
    switch (s.tipo) {
      case "lista":
        corpo = `<div class="k7-z-titulo" data-zona="titulo">${tit(54)}</div>
          <div class="k7-z-itens" data-zona="itens">${s.itens.map((t, i) =>
            `<div class="k7-item"><span class="k7-item-n">${["primeiro", "segundo", "terceiro", "quarto", "quinto", "sexto", "sétimo"][i] || i + 1}</span><span class="item-txt" ${a.fit("itens", 30)}>${a.rico(t)}</span></div>`).join("")}</div>`;
        break;
      case "numero":
        corpo = `<div class="k7-z-numero" data-zona="numero"><div class="k7-numero" ${a.fit("numero", 120)}>${a.esc(s.numero)}</div></div>
          <div class="k7-z-titulo" data-zona="titulo">${tit(48)}</div>${apoio ? `<div class="k7-z-apoio" data-zona="apoio">${apoio}</div>` : ""}`;
        break;
      case "cta":
        corpo = `<div class="k7-z-titulo" data-zona="titulo">${tit(54)}</div>
          <div class="k7-z-apoio" data-zona="apoio">${s.chamada ? `<div class="k7-chamada" ${a.fit("chamada", 32)}>${a.esc(s.chamada)}</div>` : ""}${apoio}</div>`;
        break;
      default:
        corpo = (comFoto ? `<div class="k7-foto">${a.foto(s.foto, s.foco, "")}</div>` : "") +
          `<div class="k7-z-titulo" data-zona="titulo">${tit(54)}</div>` +
          (s.caixa ? `<div class="k7-z-caixa" data-zona="caixa"><div class="k7-caixa" ${a.fit("caixa", 28)}>${a.rico(s.caixa)}</div></div>` : "") +
          (apoio ? `<div class="k7-z-apoio" data-zona="apoio">${comFoto || s.caixa ? "" : '<div class="k7-fio"></div>'}${apoio}</div>` : "");
    }
    return base + corpo + a.figsDoSlide() + `<div class="camada grao" style="--grao:.09"></div>`;
  },
});
