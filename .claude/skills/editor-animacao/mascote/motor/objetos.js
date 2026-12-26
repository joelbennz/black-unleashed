// Biblioteca de objetos chapados do formato "animado com mascote".
// Cada objeto do plano é {tipo, t, x, y, ...}. Área útil: x 80 a 600, y 720 a 1250 (o motor encolhe e encosta no chão).
// t = segundo em que o objeto entra; ate (opcional) = segundo em que ele some. Os outros tempos (check, acende, linhas...) também são segundos do vídeo.
const centro=(x,y,s,inner,op=1)=>s<=0?"":`<g transform="translate(${x} ${y}) scale(${s}) translate(${-x} ${-y})" opacity="${op}">${inner}</g>`;
const txt=(x,y,t,tam,cor,extra="")=>`<text x="${x}" y="${y}" font-family="Manrope" font-weight="800" font-size="${tam}" fill="${cor}" ${extra}>${t}</text>`;
const mono=(x,y,t,tam,cor,extra="")=>`<text x="${x}" y="${y}" font-family="JBMono" font-weight="700" font-size="${tam}" fill="${cor}" ${extra}>${t}</text>`;

// ícones 64x64 desenhados a partir do canto (x,y); c = cor do traço, f = cor de preenchimento claro
const ICONES={
  pagina:(x,y,c)=>`<rect x="${x+8}" y="${y+2}" width="48" height="60" rx="8" fill="none" stroke="${c}" stroke-width="6"/><path d="M${x+19} ${y+20}h26M${x+19} ${y+32}h26M${x+19} ${y+44}h16" stroke="${c}" stroke-width="6" stroke-linecap="round"/>`,
  video:(x,y,c,f)=>`<rect x="${x}" y="${y+8}" width="64" height="48" rx="12" fill="${c}"/><path d="M${x+25} ${y+20}v24l22 -12z" fill="${f}"/>`,
  anuncio:(x,y,c)=>`<path d="M${x+2} ${y+24}h16l30 -20v56l-30 -20h-16z" fill="${c}"/><path d="M${x+56} ${y+22}q10 10 0 20" stroke="${c}" stroke-width="6" fill="none" stroke-linecap="round"/>`,
  roteiro:(x,y,c)=>`<path d="M${x+6} ${y+10}h40M${x+6} ${y+26}h52M${x+6} ${y+42}h34" stroke="${c}" stroke-width="7" stroke-linecap="round"/><path d="M${x+44} ${y+58}l4 -14l12 -12l8 8l-12 12z" fill="${c}"/>`,
  palavra:(x,y,c)=>`<path d="M${x+4} ${y+8}h56a6 6 0 0 1 6 6v28a6 6 0 0 1 -6 6h-30l-16 14v-14h-10a6 6 0 0 1 -6 -6v-28a6 6 0 0 1 6 -6z" fill="${c}" transform="translate(-4 0)"/>`,
  edicao:(x,y,c,f)=>`<rect x="${x}" y="${y+10}" width="64" height="44" rx="8" fill="${c}"/><path d="M${x+22} ${y+10}v44M${x+42} ${y+10}v44" stroke="${f}" stroke-width="5"/><rect x="${x+6}" y="${y+18}" width="8" height="8" fill="${f}"/><rect x="${x+6}" y="${y+38}" width="8" height="8" fill="${f}"/><rect x="${x+50}" y="${y+18}" width="8" height="8" fill="${f}"/><rect x="${x+50}" y="${y+38}" width="8" height="8" fill="${f}"/>`,
  efeitos:(x,y,c)=>`<path d="M${x+26} ${y+2}c4 18 8 22 26 26c-18 4 -22 8 -26 26c-4 -18 -8 -22 -26 -26c18 -4 22 -8 26 -26z" fill="${c}"/><path d="M${x+52} ${y+38}c2 9 4 11 12 13c-8 2 -10 4 -12 13c-2 -9 -4 -11 -12 -13c8 -2 10 -4 12 -13z" fill="${c}"/>`,
  relogio:(x,y,c)=>`<circle cx="${x+32}" cy="${y+32}" r="27" fill="none" stroke="${c}" stroke-width="7"/><path d="M${x+32} ${y+16}v17l11 8" stroke="${c}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`,
  produto:(x,y,c)=>`<path d="M${x+32} ${y+2}l28 14v30l-28 16l-28 -16v-30z" fill="none" stroke="${c}" stroke-width="6" stroke-linejoin="round"/><path d="M${x+4} ${y+16}l28 14l28 -14M${x+32} ${y+30}v32" stroke="${c}" stroke-width="6" fill="none" stroke-linejoin="round"/>`,
  pessoa:(x,y,c)=>`<circle cx="${x+32}" cy="${y+18}" r="15" fill="${c}"/><path d="M${x+6} ${y+62}v-8a26 26 0 0 1 52 0v8z" fill="${c}"/>`,
  dinheiro:(x,y,c)=>`<rect x="${x}" y="${y+12}" width="64" height="40" rx="8" fill="none" stroke="${c}" stroke-width="6"/><circle cx="${x+32}" cy="${y+32}" r="9" fill="${c}"/>`,
};

const OBJ={
  // janela de aplicativo: {titulo, linhas:[t,t,t], acende:t, w, h}
  janela(t,T,o){const w=o.w||420,h=o.h||530,x=o.x,y=o.y,e=pop(t,o.t),ac=o.acende!=null?oc(prog(t,o.acende,.3)):0;
    let l="";(o.linhas||[]).forEach((tl,i)=>{const lw=[.62,.5,.68,.38,.56][i%5]*(w-80)*oc(prog(t,tl,.25));l+=`<rect x="${x+40}" y="${y+h-190+i*38}" width="${lw}" height="16" rx="8" fill="${i===0?FOGO:T.fio}"/>`});
    return centro(x+w/2,y+h/2,e,`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="28" fill="${T.painel}" stroke="${ac>0?FOGO:T.fio}" stroke-width="${4+2*ac}"/>
      <circle cx="${x+40}" cy="${y+44}" r="9" fill="${T.fio}"/><circle cx="${x+70}" cy="${y+44}" r="9" fill="${T.fio}"/><circle cx="${x+100}" cy="${y+44}" r="9" fill="${T.fio}"/>
      ${o.titulo?txt(x+w-40,y+56,o.titulo,30,T.apoio,'text-anchor="end"'):""}<line x1="${x}" y1="${y+86}" x2="${x+w}" y2="${y+86}" stroke="${T.fio}" stroke-width="3"/>`+l)},
  // selo da marca (o "produto"): {cai:y0 (de onde cai), pulso:t, tam}
  selo(t,T,o){const r=(o.tam||150)/2,e=pop(t,o.t,.25),y=o.cai!=null?o.cai+(o.y-o.cai)*oc(prog(t,o.t,.42)):o.y,x=o.x,p=o.pulso!=null?prog(t,o.pulso,.6):0;
    const k=r/75;
    return (p>0&&p<1?`<circle cx="${x}" cy="${o.y}" r="${r+10+130*oc(p)}" fill="none" stroke="${FOGO}" stroke-width="${10*(1-p)}"/>`:"")
      +centro(x,y,e,`<rect x="${x-r}" y="${y-r}" width="${2*r}" height="${2*r}" rx="${r*.45}" fill="${FOGO}" stroke="${T.vivo?TINTA:"none"}" stroke-width="6"/>
      <g transform="translate(${x} ${y}) scale(${k})"><path d="M0 -42C10 -12 18 -8 42 0C18 8 10 12 0 42C-10 12 -18 8 -42 0C-18 -8 -10 -12 0 -42Z" fill="${TINTA}"/></g>`)},
  // notebook: {w}
  notebook(t,T,o){const x=o.x,y=o.y,e=pop(t,o.t);return centro(x+245,y+200,e,`<rect x="${x}" y="${y}" width="490" height="340" rx="26" fill="${TINTA}" stroke="${T.bg===TINTA||T.escuro?T.fio:"none"}" stroke-width="4"/>
    <path d="M${x-40} ${y+360}h570l-26 44h-518z" fill="${TINTA}" stroke="${T.escuro?T.fio:"none"}" stroke-width="4"/><rect x="${x+190}" y="${y+370}" width="110" height="12" rx="6" fill="#3A4150"/>`)},
  // grade de pessoas que nascem uma a uma: {n, cols, passo, destaque (índice em âmbar), contador:true}
  pessoas(t,T,o){const n=o.n||14,cols=o.cols||5,passo=o.passo||.125;let s="";
    for(let i=0;i<n;i++){const e=pop(t,o.t+i*passo,.3);if(e<=0)continue;const col=i%cols,row=Math.floor(i/cols),x=o.x+col*92+(row%2?0:0),y=o.y-row*98;
      const cor=i===(o.destaque??0)?AMBAR:PAPEL;s+=centro(x,y,e,`<circle cx="${x}" cy="${y-34}" r="17" fill="${cor}"/><path d="M${x-27} ${y+22}v-12a27 27 0 0 1 54 0v12z" fill="${cor}"/>`)}
    if(o.contador&&t>o.t){const c=Math.min(n,Math.floor((t-o.t)/passo)+1),cx=o.x+cols*92-52,cy=o.y-Math.floor((n-1)/cols)*98-72;
      s+=`<g transform="translate(${cx} ${cy})"><rect x="-46" y="-34" width="110" height="68" rx="16" fill="${PAPEL}" stroke="${TINTA}" stroke-width="5"/>${mono(9,14,c,42,TINTA,'text-anchor="middle"')}</g>`}
    return s},
  // balão de fala com ondas de som (rabo para a direita, na direção do mascote)
  balao(t,T,o){const e=pop(t,o.t,.28),x=o.x,y=o.y;let on="";for(let i=0;i<4;i++){const h=18+26*Math.abs(Math.sin(t*9+i*1.3));on+=`<rect x="${x+54+i*24}" y="${y+56-h/2}" width="12" height="${h}" rx="6" fill="${T.escuro?TINTA:PAPEL}"/>`}
    const cor=T.escuro?PAPEL:TINTA;
    return centro(x+96,y+60,e,`<path d="M${x+26} ${y}h140a26 26 0 0 1 26 26v60a26 26 0 0 1 -26 26h-18l22 34l-52 -34h-92a26 26 0 0 1 -26 -26v-60a26 26 0 0 1 26 -26z" fill="${cor}"/>`+on)},
  // cartão de linha: {icone, rotulo, check:t, w, espera:true (mostra reloginho no lugar do check)}
  cartao(t,T,o){const w=o.w||350,h=o.h||112,x=o.x,y=o.y,e=pop(t,o.t),claro=!T.escuro;
    const fundo=claro?"#FFFFFF":T.painel,tr=claro?TINTA:PAPEL,k=(h-40)/64;
    const ic=ICONES[o.icone]?`<g transform="translate(${x+24} ${y+20}) scale(${k})">${ICONES[o.icone](0,0,tr,fundo)}</g>`:"";
    let s=centro(x+w/2,y+h/2,e,`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${h*.22}" fill="${fundo}" stroke="${claro?TINTA:T.fio}" stroke-width="5"/>${ic}${txt(x+h+8,y+h/2+14,o.rotulo||"",o.tam||40,tr)}`);
    if(o.check!=null){const ok=pop(t,o.check,.26),cx=x+w-h/2+4,cy=y+h/2,r=h*.22;
      s+=centro(cx,cy,ok,`<circle cx="${cx}" cy="${cy}" r="${r}" fill="${FOGO}"/><path d="M${cx-r*.5} ${cy}l${r*.38} ${r*.38}l${r*.66} -${r*.75}" stroke="${TINTA}" stroke-width="${r*.3}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`)}
    if(o.espera!=null){const ok=pop(t,o.espera,.26),cx=x+w-h/2+4,cy=y+h/2,r=h*.24,a=(t-o.espera)*2.4;
      s+=centro(cx,cy,ok,`<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="${tr}" stroke-width="6"/><path d="M${cx} ${cy}L${cx+Math.sin(a)*r*.7} ${cy-Math.cos(a)*r*.7}M${cx} ${cy}v${-r*.45}" stroke="${tr}" stroke-width="6" stroke-linecap="round"/>`)}
    return s},
  // moedas: {n, simbolo}
  moedas(t,T,o){let s="";for(let i=0;i<(o.n||3);i++){const e=pop(t,o.t+i*.1,.3),x=o.x+i*46,y=o.y-i*10;
    s+=centro(x,y,e,`<circle cx="${x}" cy="${y}" r="34" fill="${AMBAR}" stroke="${TINTA}" stroke-width="5"/>${mono(x,y+14,o.simbolo||"¢",38,TINTA,'text-anchor="middle"')}`)}return s},
  // tela (monitor) com play: {play:t, acende:t}
  tela(t,T,o){const x=o.x,y=o.y,e=pop(t,o.t),ac=o.acende!=null?oc(prog(t,o.acende,.25)):0,pl=o.play!=null?pop(t,o.play):0;
    return centro(x+245,y+160,e,`<rect x="${x}" y="${y}" width="490" height="320" rx="26" fill="${T.painel}" stroke="${ac>0?FOGO:T.fio}" stroke-width="${5+3*ac}"/>
      <rect x="${x+210}" y="${y+320}" width="70" height="46" fill="${T.fio}"/><rect x="${x+140}" y="${y+362}" width="210" height="16" rx="8" fill="${T.fio}"/>`)
      +centro(x+245,y+160,pl,`<circle cx="${x+245}" cy="${y+160}" r="64" fill="${FOGO}"/><path d="M${x+226} ${y+126}v68l56 -34z" fill="${TINTA}"/>`)},
  // barra de progresso: {de:t, ate:t, w, rotulos:["começo","fim"], trotulos:[t,t]}
  barra(t,T,o){const w=o.w||490,x=o.x,y=o.y,eb=oc(prog(t,o.t,.25)),b=cl((t-o.de)/(o.ate-o.de));if(eb<=0)return"";const r=o.rotulos||[],tr=o.trotulos||[o.de,o.ate];
    return `<g opacity="${eb}"><rect x="${x}" y="${y}" width="${w}" height="20" rx="10" fill="${T.fio}"/><rect x="${x}" y="${y}" width="${w*b}" height="20" rx="10" fill="${FOGO}"/><circle cx="${x+w*b}" cy="${y+10}" r="18" fill="${PAPEL}" stroke="${TINTA}" stroke-width="3"/>
      ${r[0]?mono(x,y+66,r[0],30,T.apoio,`opacity="${cl(prog(t,tr[0],.15))}"`):""}${r[1]?mono(x+w,y+66,r[1],30,b>=1?FOGO:T.apoio,`text-anchor="end" opacity="${cl(prog(t,tr[1],.15))}"`):""}</g>`},
  // anel que se completa: {de, ate, r}
  anel(t,T,o){const r=o.r||120,e=pop(t,o.t),b=cl((t-o.de)/(o.ate-o.de)),c=2*Math.PI*r,x=o.x,y=o.y;
    return centro(x,y,e,`<circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="${T.fio}" stroke-width="26" opacity=".35"/>
      <circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="${T.hl}" stroke-width="26" stroke-linecap="round" stroke-dasharray="${c*b} ${c}" transform="rotate(-90 ${x} ${y})"/>
      ${mono(x,y+22,Math.round(b*100)+"%",64,T.tinta,'text-anchor="middle"')}`)},
  // diagrama embolado (o "complicado"): {n, passo}
  diagrama(t,T,o){const P=[[0,0],[250,40],[90,170],[330,210],[20,330],[240,380],[400,90]],L=[[0,1],[0,2],[1,3],[2,3],[2,4],[3,5],[4,5],[1,6],[6,3],[0,5],[4,1]];let s="";const n=o.n||7,passo=o.passo||.16;
    L.forEach(([a,b],i)=>{if(a>=n||b>=n)return;const e=oc(prog(t,o.t+Math.max(a,b)*passo+.1,.3));if(e<=0)return;const A=P[a],B=P[b];
      s+=`<line x1="${o.x+A[0]+55}" y1="${o.y+A[1]+35}" x2="${o.x+A[0]+55+(B[0]-A[0])*e}" y2="${o.y+A[1]+35+(B[1]-A[1])*e}" stroke="${T.apoio}" stroke-width="5" stroke-dasharray="${i%3===0?"12 10":"0"}"/>`});
    for(let i=0;i<n;i++){const e=pop(t,o.t+i*passo,.3),x=o.x+P[i][0],y=o.y+P[i][1],tre=Math.sin(t*14+i)*2;
      s+=centro(x+55,y+35,e,`<rect x="${x+tre}" y="${y}" width="110" height="70" rx="16" fill="${T.painel}" stroke="${i%3===0?FOGO:T.fio}" stroke-width="5"/><rect x="${x+18+tre}" y="${y+20}" width="${50+i%2*20}" height="10" rx="5" fill="${T.fio}"/><rect x="${x+18+tre}" y="${y+40}" width="40" height="10" rx="5" fill="${T.fio}"/>`)}
    return s},
  // etiqueta de preço: {texto, gira}
  etiqueta(t,T,o){const e=pop(t,o.t),x=o.x,y=o.y,w=o.w||190;
    return centro(x+w/2,y+40,e,`<g transform="rotate(${o.gira||-6} ${x+w/2} ${y+40})"><path d="M${x+34} ${y}h${w-34}a14 14 0 0 1 14 14v52a14 14 0 0 1 -14 14h-${w-34}l-34 -40z" fill="${AMBAR}" stroke="${TINTA}" stroke-width="5"/><circle cx="${x+34}" cy="${y+40}" r="8" fill="${TINTA}"/>${mono(x+w/2+22,y+56,o.texto||"R$",44,TINTA,'text-anchor="middle"')}</g>`)},
  // ícone solto grande: {icone, tam}
  icone(t,T,o){const k=(o.tam||160)/64,e=pop(t,o.t);return centro(o.x+32*k,o.y+32*k,e,`<g transform="translate(${o.x} ${o.y}) scale(${k})">${(ICONES[o.icone]||(()=>""))(0,0,T.tinta,T.bg)}</g>`)},
};
function desenha(t,T,lista){return (lista||[]).map(o=>(t<o.t-.01||(o.ate!=null&&t>=o.ate))?"":(OBJ[o.tipo]?OBJ[o.tipo](t,T,o):"")).join("")}

// ---- objetos da v4 (21/11) ----
Object.assign(OBJ,{
  // estouro: risquinhos que explodem de um ponto e somem em 0,4 s. {x,y,r,n,cor:"apoio"}
  estouro(t,T,o){const p=prog(t,o.t,.4);if(p<=0||p>=1)return"";const n=o.n||10,r=o.r||120,c=T.vivo?TINTA:(o.cor==="apoio"?AMBAR:FOGO);let s="";
    for(let i=0;i<n;i++){const a=i/n*2*Math.PI+.3,r1=r*(.45+.55*oc(p)),r2=r1+r*.32*(1-p);
      s+=`<path d="M${o.x+Math.cos(a)*r1} ${o.y+Math.sin(a)*r1}L${o.x+Math.cos(a)*r2} ${o.y+Math.sin(a)*r2}" stroke="${c}" stroke-width="${9*(1-p)+2}" stroke-linecap="round"/>`}return s},
  // porta: fechada até o segundo "abre"; aberta mostra a luz. {abre,w,h}
  porta(t,T,o){const e=pop(t,o.t),x=o.x,y=o.y,w=o.w||170,h=o.h||300,a=o.abre!=null?oc(prog(t,o.abre,.3)):0,c=T.vivo?TINTA:FOGO;
    return centro(x+w/2,y+h/2,e,`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="${a>0?c:T.painel}" stroke="${T.fio}" stroke-width="6"/><rect x="${x}" y="${y}" width="${w*(1-.72*a)}" height="${h}" rx="12" fill="${T.escuro?"#2A303D":"#FFFFFF"}" stroke="${T.fio}" stroke-width="6"/><circle cx="${x+w*(1-.72*a)-22*(1-.6*a)}" cy="${y+h*.54}" r="8" fill="${T.fio}"/>`)},
  // barras: gráfico subindo, a última na cor de destaque. y = linha de base. {n,passo,w,h,vao}
  barras(t,T,o){const n=o.n||6,w=o.w||46,g=o.vao||16,H=o.h||280,c=T.vivo?TINTA:FOGO;let s="";
    for(let i=0;i<n;i++){const p=oc(prog(t,o.t+i*(o.passo||.12),.3));if(p<=0)continue;const h=H*(.22+.78*Math.pow((i+1)/n,1.5))*p;
      s+=`<rect x="${o.x+i*(w+g)}" y="${o.y-h}" width="${w}" height="${h}" rx="8" fill="${i===n-1?c:(T.escuro?"#2A303D":T.fio)}" ${i===n-1||T.escuro?"":'opacity=".22"'}/>`}return s},
  // botão em pílula com cursor que chega e clica. {texto,w,h,tam,clique}
  botao(t,T,o){const e=pop(t,o.t),w=o.w||420,h=o.h||104,x=o.x,y=o.y,k=o.clique!=null?prog(t,o.clique,.25):0,ap=k>0&&k<1?1-.08*Math.sin(k*Math.PI):1,c=T.vivo?TINTA:FOGO,ct=T.vivo?FOGO:TINTA;
    const f=o.clique!=null?1-oc(prog(t,o.clique-.5,.45)):0,cx=x+w*.78+f*160,cy=y+h*.62+f*190;
    return centro(x+w/2,y+h/2,e*ap,`<rect x="${x}" y="${y+9}" width="${w}" height="${h}" rx="${h/2}" fill="#000" opacity=".22"/><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${h/2}" fill="${c}" stroke="${TINTA}" stroke-width="5"/>${txt(x+w/2,y+h*.64,o.texto||"",o.tam||46,ct,'text-anchor="middle"')}`)
      +(o.clique!=null&&t>=o.clique-.5?`<path d="M${cx} ${cy}l0 62l16 -14l12 28l12 -6l-12 -27l21 -2z" fill="#FFFFFF" stroke="${TINTA}" stroke-width="5" stroke-linejoin="round"/>`:"")},
});
