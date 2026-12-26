// BLACK UNLEASHED · carrossel-unleashed · look K4 sol-nascente · código original
Carrossel.registra("sol-nascente", {
  desenha(s, a) {
    let estrelas = "";
    for (let i = 0; i < 40; i++) {
      const x = a.acaso() * 1080, y = a.acaso() * 640, o = 0.25 + a.acaso() * 0.75, t = 1 + a.acaso() * 2.5;
      estrelas += `<i style="left:${x.toFixed(0)}px;top:${y.toFixed(0)}px;opacity:${o.toFixed(2)};width:${t.toFixed(1)}px;height:${t.toFixed(1)}px"></i>`;
    }
    const fundo = `<div class="k4-estrelas">${estrelas}</div><div class="k4-sol"></div><div class="k4-faixas"></div>
      <div class="k4-topo"><span>${a.arroba()}</span><span>${a.primeiro ? "arrasta →" : a.contador()}</span></div>`;
    const tit = `<h1 class="k4-titulo" ${a.fit("titulo", 64)}>${a.titulo(s.titulo, s.destaque)}</h1>`;
    // a linha em serifa itálica: o apoio (exceto quando o apoio vai para dentro do sol)
    let dentro = "", serifa = s.apoio;
    if (s.caixa) {
      dentro = `<div class="k4-dentro-rot">${a.esc(s.caixa_rotulo || "faça assim")}</div><div class="k4-dentro" ${a.fit("caixa", 26)}>${a.rico(s.caixa)}</div>`;
    } else if (s.tipo === "numero") {
      dentro = `<div class="k4-dentro-grande" ${a.fit("numero", 110)}>${a.esc(s.numero)}</div>`;
    } else if (s.tipo === "cta" && s.chamada) {
      dentro = `<div class="k4-dentro-chamada" ${a.fit("chamada", 48)}>${a.esc(s.chamada)}</div>`;
    } else if (s.tipo === "lista") {
      dentro = s.itens.map((t, i) => `<div class="k4-dentro-item" ${a.fit("itens", 28)}><b>${i + 1}</b>${a.rico(t)}</div>`).join("");
    } else if (s.tipo === "capa" || s.tipo === "frase") {
      dentro = `<div class="k4-dentro-pequeno">${a.arroba()}${s.tipo === "capa" ? " apresenta" : ""}</div>`;
    } else if (s.apoio && s.tipo !== "frase") {
      dentro = `<div class="k4-dentro" ${a.fit("apoio", 28)}>${a.rico(s.apoio)}</div>`;
      serifa = "";
    }
    const zs = serifa ? `<div class="k4-z-serifa" data-zona="serifa"><p class="k4-serifa" ${a.fit("apoio", 30)}>${a.rico(serifa)}</p></div>` : "";
    return fundo + `<div class="k4-z-titulo" data-zona="titulo">${tit}</div>` + zs +
      (dentro ? `<div class="k4-z-sol" data-zona="sol">${dentro}</div>` : "") + a.figsDoSlide() +
      `<div class="camada grao" style="--grao:.14"></div>`;
  },
});
