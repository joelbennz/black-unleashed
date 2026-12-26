// BLACK UNLEASHED · carrossel-unleashed · look K8 rolo-da-camera · código original
// Foto de celular de ponta a ponta + título pastel + bilhete à mão + peças de tela (balão, notificação, seleção).
Carrossel.registra("rolo-da-camera", {
  desenha(s, a) {
    const b = document.body.classList;
    const comFoto = !!s.foto;
    b.add(comFoto ? "k8-com-foto" : "k8-sem-foto");
    const fundo = comFoto ? a.foto(s.foto, s.foco, "foto-cheia k8-foto") + `<div class="k8-veu"></div>` : `<div class="k8-azulejo"></div>`;
    const topo = `<div class="k8-topo"><span>${a.arroba()}</span><span>${a.primeiro ? "arrasta →" : a.contador()}</span></div>`;
    const tit = (min) => `<h1 class="k8-titulo" ${a.fit("titulo", min)}>${a.titulo(s.titulo, s.destaque)}</h1>`;
    const bilhete = (txt, campo) => `<div class="k8-z-bilhete" data-zona="${campo}"><div class="k8-bilhete" ${a.fit(campo, 34)}>${a.rico(txt)}</div></div>`;
    const nome = a.C.perfil.nome || a.C.perfil.arroba;
    let corpo;
    switch (s.tipo) {
      case "capa":
        corpo = `<div class="k8-z-titulo" data-zona="titulo">${tit(70)}</div>
          <div class="k8-z-tela" data-zona="apoio" style="top:900px;height:300px">
            <div class="fig fig-notificacao" style="position:relative"><div class="fig-notif-icone">${a.esc((nome || "?").replace("@", "").slice(0, 1).toUpperCase())}</div>
            <div class="fig-notif-txt"><div class="fig-notif-topo"><b>${a.esc(nome)}</b><span>agora</span></div>
            <div class="fig-notif-msg" ${a.fit("apoio", 24)}>${a.rico(s.apoio || "post novo no perfil")}</div></div></div></div>`;
        break;
      case "lista":
        corpo = `<div class="k8-z-titulo" data-zona="titulo">${tit(60)}</div>
          <div class="k8-z-tela" data-zona="itens">${s.itens.map((t, i) =>
            `<div class="fig fig-balao" style="position:relative"><div class="fig-balao-corpo ${i % 2 ? "outro" : "eu"}" ${a.fit("itens", 28)}>${a.rico(t)}</div></div>`).join("")}</div>`;
        break;
      case "numero":
        corpo = `<div class="k8-z-numero" data-zona="numero"><div class="k8-numero" ${a.fit("numero", 120)}>${a.esc(s.numero)}</div></div>
          <div class="k8-z-titulo" data-zona="titulo">${tit(50)}</div>${s.apoio ? bilhete(s.apoio, "apoio") : ""}`;
        break;
      case "frase":
        corpo = `<div class="k8-z-frase" data-zona="titulo"><div class="k8-selecionada" ${a.fit("titulo", 54)}>${
          a.titulo(s.titulo, s.destaque).replace(/<em class="dq ">(.*?)<\/em>/, '<span class="fig-sel"><i class="alca a1"></i>$1<i class="alca a2"></i></span>')}</div></div>
          ${s.apoio ? bilhete(s.apoio, "apoio") : ""}`;
        break;
      case "cta":
        corpo = `<div class="k8-z-titulo" data-zona="titulo">${tit(60)}</div>
          <div class="k8-z-tela" data-zona="chamada">${s.chamada ? `<div class="fig fig-balao" style="position:relative"><div class="fig-balao-corpo eu" ${a.fit("chamada", 30)}>${a.esc(s.chamada)}</div></div>` : ""}
          <div class="fig fig-digitando" style="position:relative"><i></i><i></i><i></i></div>
          ${s.apoio ? `<div class="fig fig-balao" style="position:relative"><div class="fig-balao-corpo outro" ${a.fit("apoio", 28)}>${a.rico(s.apoio)}</div></div>` : ""}</div>`;
        break;
      default:
        corpo = `<div class="k8-z-titulo" data-zona="titulo">${tit(60)}</div>` +
          (s.caixa ? `<div class="k8-z-tela" data-zona="caixa" style="top:640px;height:330px"><div class="fig fig-balao" style="position:relative"><div class="fig-balao-corpo outro" ${a.fit("caixa", 28)}>${a.rico(s.caixa)}</div></div></div>` : "") +
          (s.apoio ? (s.caixa ? `<div class="k8-z-bilhete" data-zona="apoio" style="top:990px;height:220px"><div class="k8-bilhete" ${a.fit("apoio", 34)}>${a.rico(s.apoio)}</div></div>` : bilhete(s.apoio, "apoio")) : "");
    }
    return fundo + corpo + topo + a.figsDoSlide();
  },
});
