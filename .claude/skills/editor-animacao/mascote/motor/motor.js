// Motor do formato "animado com mascote": render(t) determinístico, sem relógio.
// v3 (21/11): temas escuro/claro/vivo, cortina entre cenas, contorno grosso de adesivo, entradas em 0,16 s, mascote dos dois lados.
const C=PLANO.cores||{}, FOGO=C.principal||"#34F07E", AMBAR=C.apoio||"#FF4D1F", PAPEL=C.claro||"#FFFFFF", TINTA=C.escuro||"#0B0D12";
const tom=(hex,k)=>"#"+[1,3,5].map(i=>Math.round(Math.min(255,parseInt(hex.slice(i,i+2),16)*k)).toString(16).padStart(2,"0")).join("");
const TEMAS = PLANO.temas || {
  escuro: {escuro:true, bg:"#0B0D12", chao:"#161922", tinta:"#FFFFFF", apoio:"#AEB4C0", linha:"#FFFFFF", hl:FOGO, hlTinta:TINTA, painel:"#1A1E28", fio:"#3A4150"},
  claro:  {bg:"#F2F4F6", chao:"#DDE1E7", tinta:TINTA, apoio:"#4A5160", linha:TINTA, hl:FOGO, hlTinta:TINTA, painel:"#FFFFFF", fio:TINTA},
  vivo:   {vivo:true, bg:FOGO, chao:tom(FOGO,.9), tinta:TINTA, apoio:tom(FOGO,.25), linha:TINTA, hl:TINTA, hlTinta:FOGO, painel:TINTA, fio:TINTA},
};
TEMAS.papel=TEMAS.papel||TEMAS.claro; TEMAS.fogo=TEMAS.fogo||TEMAS.vivo;   // nomes antigos continuam valendo
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const prog=(t,t0,d)=>cl((t-t0)/d);
const oc=x=>1-Math.pow(1-x,3);
const ob=x=>{const c1=2.2,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const pop=(t,t0,d=.2)=>t<t0?0:ob(prog(t,t0,d));
const CHAO=1290, $=id=>document.getElementById(id);
const poses={}; for(const p of new Set(PLANO.cenas.flatMap(c=>c.poses.map(x=>x.pose)))){const i=new Image();i.src="mascote/"+p+".png";poses[p]=i}
if(PLANO.fontes){const st=document.createElement("style");st.textContent=`.ln{font-family:"${PLANO.fontes.titulo||"Bricolage"}"} #palco,.ln.peq{font-family:"${PLANO.fontes.corpo||"Manrope"}"}`;document.head.appendChild(st)}
// contorno de adesivo (o normal é vir gravado no PNG por adesivo.mjs; ao vivo só com PLANO.contorno_ao_vivo, e fica lento): duas voltas de sombra branca dura + sombra suave no chão; brilho e cor um pouco acima do original
{const r=PLANO.contorno??6, v=`drop-shadow(${r}px 0 0 #fff) drop-shadow(-${r}px 0 0 #fff) drop-shadow(0 ${r}px 0 #fff) drop-shadow(0 -${r}px 0 #fff) `;
 if(PLANO.contorno_ao_vivo) $("masc").style.filter=`brightness(${PLANO.brilho??1.07}) saturate(${PLANO.saturacao??1.2}) `+(r?v+v:"")+"drop-shadow(0 18px 12px rgba(0,0,0,.26))"}
const fundo=T=>`linear-gradient(to bottom, ${T.bg} 0, ${T.bg} ${CHAO-2}px, ${T.linha} ${CHAO-2}px, ${T.linha} ${CHAO+1}px, ${T.chao} ${CHAO+1}px, ${T.chao} 1920px)`;
// legenda: grupos de até 3 palavras, quebrando em pontuação e em pausa
const grupos=[];{let g=[];const W=PLANO.palavras;
  W.forEach((w,i)=>{g.push(w);const prox=W[i+1];const letras=g.reduce((s,x)=>s+x.w.length,0);
    const corta=!prox||/[.,!?]$/.test(w.w)||prox.ini-w.fim>.3||g.length>=3||letras+prox.w.length>15||PLANO.cenas.some(c=>Math.abs(c.ini-prox.ini)<.01);
    if(corta){grupos.push(g);g=[]}});}
function render(t){
  const ci=Math.max(0,PLANO.cenas.findIndex(c=>t>=c.ini&&t<c.fim)), cena=t>=PLANO.dur?PLANO.cenas[PLANO.cenas.length-1]:PLANO.cenas[ci];
  const T=TEMAS[cena.tema], tl=t-cena.ini, ant=ci>0?TEMAS[PLANO.cenas[ci-1].tema]:T;
  // fundo: a cena nova sobe de baixo como uma cortina, em 0,16 s
  const sobe=ci>0?oc(prog(tl,0,.16)):1, topo=1920*(1-sobe), K=$("cortina");
  $("palco").style.background=fundo(ant);
  K.style.top=topo+"px"; K.style.height=(1920-topo)+"px"; K.style.background=fundo(T)+` 0 ${-topo}px / 1080px 1920px no-repeat`;
  // título: cada linha cresce a partir da esquerda e a faixa de destaque varre atrás
  let h="";
  for(const l of cena.titulo){ if(t<l.t) continue;
    const a=cl(prog(t,l.t,.1)), s=.55+.45*ob(prog(t,l.t,.16)), w=oc(prog(t,l.t+.05,.16));
    const cor=l.destaque?(l.cor==="apoio"?"#FFFFFF":T.hlTinta):(l.peq?T.apoio:T.tinta);
    h+=`<div class="ln ${l.peq?"peq":""}" style="font-size:${l.tam}px;color:${cor};opacity:${a};transform:scale(${s})">`+
       (l.destaque?`<i class="hl" style="background:${l.cor==="apoio"?AMBAR:(l.cor||T.hl)};transform:scaleX(${w})"></i>`:"")+`<span>${l.texto}</span></div>`;
  }
  $("titulo").innerHTML=h;
  // objetos (dx desloca a camada quando o mascote está à esquerda)
  $("obj").innerHTML=`<g transform="translate(${30+(cena.dx||0)} 103) scale(.92)">`+desenha(t,T,cena.objetos)+"</g>";
  // mascote
  const pz=[...cena.poses].reverse().find(p=>t>=p.t)||cena.poses[0];
  const m=$("masc"), H=1000*(cena.escala||.9), Wd=H*(PLANO.proporcao||.7467), x=cena.x||800, vira=cena.vira?-1:1;
  const e=pop(t,pz.t,.18), resp=Math.sin(t*2.2)*.006;
  if(m.dataset.p!==pz.pose){m.src=poses[pz.pose].src;m.dataset.p=pz.pose}
  m.style.height=H+"px"; m.style.left=(x-Wd/2)+"px"; m.style.top=(CHAO+46-.893*H)+"px";
  m.style.transform=`scale(${vira*(.8+.2*e)},${(.8+.2*e)*(1+resp)})`; m.style.opacity=cl(prog(t,pz.t,.05));
  // legenda
  const gi=grupos.findIndex((g,i)=>t>=g[0].ini-.02&&t<(grupos[i+1]?grupos[i+1][0].ini-.02:g[g.length-1].fim+.5));
  const L=$("leg");
  if(gi<0||cena.ini>grupos[gi][0].ini+.01||t>grupos[gi][grupos[gi].length-1].fim+.35){L.style.opacity=0}else{const g=grupos[gi];
    L.style.opacity=1; L.style.left=cl(x,300,780)+"px"; L.style.top=(CHAO+46-.893*H+.635*H)+"px";
    L.style.background=T.escuro?"#1A1E28":TINTA; L.style.border="2px solid "+(T.escuro?"#3A4150":"rgba(255,255,255,.12)");
    const e2=ob(prog(t,g[0].ini-.02,.12)); L.style.transform=`translate(-50%,-50%) scale(${.85+.15*e2})`;
    L.innerHTML=g.map(w=>{let tx=w.w.replace(/[.,!?]$/,""); if(!(PLANO.maiusculas||[]).includes(tx)) tx=tx.toLowerCase();
      if(t>=w.ini&&t<w.fim+.06) return `<b style="background:${FOGO};color:${TINTA}">${tx}</b>`;
      return `<b style="color:${t<w.ini?"rgba(255,255,255,.45)":"#FFFFFF"}">${tx}</b>`}).join("");
  }
}
window.render=render; window.DUR=PLANO.dur;
window.pronto=Promise.all([document.fonts.ready,...Object.values(poses).map(i=>i.decode())]).then(()=>{render(0);return true});
