// BLACK UNLEASHED · carrossel-unleashed · look K5 jornal-mural · código original
// Título maciço: as linhas alternam a tinta e a cor de destaque (calculado depois que o texto acha o tamanho).
Carrossel.registra("jornal-mural", {
  desenha(s, a) {
    const nome = a.C.perfil.nome || a.C.perfil.arroba;
    const cab = `<div class="k5-cabeca"><span>${a.arroba()}</span><span class="k5-rotulo">${a.esc(s.rotulo || (a.primeiro ? "opinião" : a.ultimo ? "pra você" : "edição " + a.contador()))}</span></div>`;
    const rod = `<div class="k5-rodape"><span>${a.esc(nome)}</span><span>${a.primeiro ? "arrasta →" : a.contador()}</span></div>`;
    const tit = (min) => `<h1 class="k5-titulo" ${a.fit("titulo", min)}>${a.titulo(s.titulo, s.destaque)}</h1>`;
    const fita = (x, rot) => a.fig("fita", { x, y: -30, w: 170, rot, z: 30, cls: "k5-fita" });
    const cartao = (txt, campo) =>
      a.fig("cartao-print", { nome, sub: a.C.perfil.arroba, texto: "", cls: "k5-cartao", rot: a.n % 2 ? -1.5 : 1.5 })
        .replace('<div class="fig-print-topo">', fita(36, -8) + '<div class="fig-print-topo">')
        .replace('<div class="fig-print-txt"></div>', `<div class="fig-print-txt k5-cartao-txt" ${a.fit(campo, 28)}>${a.rico(txt)}</div>`);
    let corpo = "";
    switch (s.tipo) {
      case "lista":
        corpo = `<div class="k5-z-titulo" data-zona="titulo">${tit(60)}</div>
          <div class="k5-z-itens" data-zona="itens">${s.itens.map((t, i) =>
            `<div class="k5-item"><span class="k5-item-n">${i + 1}</span><span class="item-txt" ${a.fit("itens", 30)}>${a.rico(t)}</span></div>`).join("")}</div>`;
        break;
      case "numero":
        corpo = `<div class="k5-z-numero" data-zona="numero"><div class="k5-numero" ${a.fit("numero", 120)}>${a.esc(s.numero)}</div></div>
          <div class="k5-z-titulo" data-zona="titulo">${tit(54)}</div>
          ${s.apoio ? `<div class="k5-z-cartao" data-zona="apoio">${cartao(s.apoio, "apoio")}</div>` : ""}`;
        break;
      case "frase":
        corpo = `<div class="k5-z-cartao" data-zona="titulo">
          <div class="fig fig-cartao-print" style="position:relative;width:100%;transform:rotate(-1.2deg)">${fita(50, -6)}${fita(660, 7)}
            <div class="fig-print-topo"><i class="fig-print-av">${a.esc((nome || "?").replace("@", "").slice(0, 1).toUpperCase())}</i><div><b>${a.esc(nome)}</b><span>${a.arroba()}</span></div></div>
            <div class="k5-frase" ${a.fit("titulo", 54)}>${a.titulo(s.titulo, s.destaque)}</div>
            ${s.apoio ? `<div class="k5-cartao-txt" style="margin-top:22px;color:#a9a9b2" ${a.fit("apoio", 28)}>${a.rico(s.apoio)}</div>` : ""}
          </div></div>`;
        break;
      case "cta":
        corpo = `<div class="k5-z-titulo" data-zona="titulo">${tit(60)}</div>
          <div class="k5-z-cta" data-zona="apoio">${s.chamada ? `<div><span class="k5-chamada" ${a.fit("chamada", 36)}>${a.esc(s.chamada)}</span></div>` : ""}
          ${s.apoio ? `<p class="k5-apoio" ${a.fit("apoio", 30)}>${a.rico(s.apoio)}</p>` : ""}</div>
          ${a.fig("selo-salva", { x: 820, y: 1010, w: 170, rot: -10, cor: "paper-ink", tinta: "paper" })}`;
        break;
      default: {
        const txt = s.caixa || s.apoio;
        corpo = `<div class="k5-z-titulo" data-zona="titulo">${tit(s.tipo === "capa" ? 70 : 60)}</div>
          ${txt ? `<div class="k5-z-cartao" data-zona="${s.caixa ? "caixa" : "apoio"}">${cartao(txt, s.caixa ? "caixa" : "apoio")}</div>` : ""}`;
        if (s.caixa && s.apoio) corpo += `<div data-zona="apoio" style="left:72px;right:72px;top:1200px;height:70px"><p class="k5-apoio" style="font-size:32px" ${a.fit("apoio", 26)}>${a.rico(s.apoio)}</p></div>`;
      }
    }
    return cab + corpo + rod + a.figsDoSlide();
  },
  // alterna a cor por linha do título (depois do ajuste de tamanho, quando as quebras já são as finais)
  aposAjuste(alvo) {
    for (const h of alvo.querySelectorAll(".k5-titulo")) {
      const palavras = [];
      const anda = (no, dentroDq) => {
        for (const filho of [...no.childNodes]) {
          if (filho.nodeType === 3) {
            const partes = filho.textContent.split(/(\s+)/);
            const frag = document.createDocumentFragment();
            for (const p of partes) {
              if (!p) continue;
              if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(p)); continue; }
              const sp = document.createElement("span");
              sp.textContent = p;
              palavras.push(sp);
              frag.appendChild(sp);
            }
            no.replaceChild(frag, filho);
          } else if (filho.nodeType === 1 && filho.tagName !== "BR") anda(filho, dentroDq || filho.classList.contains("dq"));
        }
      };
      anda(h, false);
      let linha = -1, topo = null;
      for (const sp of palavras) {
        const t = Math.round(sp.getBoundingClientRect().top);
        if (topo === null || Math.abs(t - topo) > 8) { linha++; topo = t; }
        sp.className = linha % 2 ? "k5-l2" : "k5-l1";
      }
    }
  },
});
