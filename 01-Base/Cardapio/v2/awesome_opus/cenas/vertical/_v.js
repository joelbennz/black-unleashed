/* _v.js — apoio comum das cenas verticais 1080x1920. Carregar depois de ../_kit/motion.js */
const {W,H,S}=M,E=M.ease;
const cv=M.el("canvas",{width:W,height:H},document.body),g=cv.getContext("2d");
const F="'Helvetica Neue',Arial,sans-serif",SG="Georgia,serif",MO="ui-monospace,Menlo,monospace",IM="Impact,'Haettenschweiler','Arial Narrow Bold',sans-serif";
const SAFE=M.safe,L=SAFE.left,R=W-SAFE.right,CW=R-L,TOP=SAFE.top,BOT=H-SAFE.bottom,CX=(L+R)/2,CY=(TOP+BOT)/2,CH=BOT-TOP;
const DUR=8;
window.TX=[];
(function(){const ft=g.fillText.bind(g),st=g.strokeText.bind(g);
 function rec(s,x,y){if(g.globalAlpha<0.08)return;const m=g.measureText(s),px=parseFloat(/([\d.]+)px/.exec(g.font)[1]),tr=g.getTransform();let x0=x,x1=x+m.width;
  if(g.textAlign=='center'){x0=x-m.width/2;x1=x+m.width/2}else if(g.textAlign=='right'){x0=x-m.width;x1=x}
  const P=[[x0,y-px*.4],[x1,y-px*.4],[x0,y+px*.4],[x1,y+px*.4]].map(p=>[tr.a*p[0]+tr.c*p[1]+tr.e,tr.b*p[0]+tr.d*p[1]+tr.f]);
  TX.push({s,x0:Math.min(...P.map(p=>p[0])),x1:Math.max(...P.map(p=>p[0])),y0:Math.min(...P.map(p=>p[1])),y1:Math.max(...P.map(p=>p[1])),px:px*Math.hypot(tr.a,tr.b),a:g.globalAlpha})}
 g.fillText=(s,x,y)=>{rec(s,x,y);ft(s,x,y)};g.strokeText=(s,x,y)=>{rec(s,x,y);st(s,x,y)};})();
const K=(t,k,e=E.inOutCubic)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<=k[i][0])return k[i-1][1]+(k[i][1]-k[i-1][1])*e((t-k[i-1][0])/(k[i][0]-k[i-1][0]));return k[k.length-1][1]};
const txt=(s,x,y,px,col,w=700,fam=F,al="center")=>{g.font=w+" "+px+"px "+fam;g.fillStyle=col;g.textAlign=al;g.textBaseline="middle";g.fillText(s,x,y)};
// texto que encolhe para caber em maxw (padrão: largura segura)
const fit=(s,x,y,px,col,w=700,fam=F,al="center",maxw=CW)=>{g.font=w+" "+px+"px "+fam;const m=g.measureText(s).width,k=Math.min(1,maxw/m);txt(s,x,y,px*k,col,w,fam,al);return px*k};
const fitPx=(s,px,w,fam,maxw=CW)=>{g.font=w+" "+px+"px "+fam;return px*Math.min(1,maxw/g.measureText(s).width)};
const rr=(x,y,w,h,r,fill,stroke,lw)=>{g.beginPath();g.roundRect(x,y,w,h,r);if(fill){g.fillStyle=fill;g.fill()}if(stroke){g.strokeStyle=stroke;g.lineWidth=lw||4;g.stroke()}};
const circ=(x,y,r,fill,stroke,lw)=>{g.beginPath();g.arc(x,y,Math.max(0,r),0,6.2832);if(fill){g.fillStyle=fill;g.fill()}if(stroke){g.strokeStyle=stroke;g.lineWidth=lw||4;g.stroke()}};
const fade=(t,a,b,c,d)=>M.seg(t,a,b)*(1-M.seg(t,c,d));
