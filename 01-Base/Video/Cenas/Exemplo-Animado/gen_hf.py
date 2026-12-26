"""Write the HyperFrames animated-explainer scenes (Talk Unleashed palette) into compositions/scenes/.

Times are absolute cut seconds (measured from the cut transcript); each scene converts them to its own clock.
Usage: python3 gen_hf.py <compositions/scenes> <scenes.json>
"""
import json
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
GRAD = "linear-gradient(100deg,#FFC351,#FF4B29 45%,#FF0296)"
GRAD4 = "linear-gradient(120deg,#FFC351,#FF4B29,#FF0296,#3562DD)"

HEAD = """<!doctype html>
<html lang="pt-BR"><head><meta charset="UTF-8"/><title>{title}</title></head>
<body>
<template id="{id}-template">
<style>
@font-face{{font-family:Montserrat;src:url("assets/fonts/Montserrat.ttf") format("truetype");font-weight:100 900;font-display:block}}
@font-face{{font-family:"JetBrains Mono";src:url("assets/fonts/JetBrainsMono.ttf") format("truetype");font-weight:100 800;font-display:block}}
#{id}-root{{position:absolute;inset:0;overflow:hidden;background:#0c0c0c;font-family:Montserrat;color:#fff}}
#{id}-root .glow{{position:absolute;inset:0;background:radial-gradient(60% 35% at 15% 8%,rgba(255,75,41,.20),rgba(12,12,12,0) 70%),radial-gradient(60% 35% at 90% 95%,rgba(53,98,221,.24),rgba(12,12,12,0) 70%)}}
#{id}-root .scr{{position:absolute;inset:0;visibility:hidden}}
#{id}-root .h{{position:absolute;left:150px;width:780px;text-align:center;font-weight:900;line-height:1.0;letter-spacing:-1px;text-transform:uppercase}}
#{id}-root .g{{background:{grad};-webkit-background-clip:text;background-clip:text;color:transparent}}
#{id}-root .mono{{position:absolute;font-family:"JetBrains Mono";font-weight:700;color:rgba(255,255,255,.55);font-size:30px;white-space:nowrap}}
#{id}-root .card{{position:absolute;border-radius:28px;background:#161616;box-shadow:0 0 0 2px rgba(255,255,255,.08),0 24px 60px rgba(0,0,0,.55)}}
#{id}-root .gb{{background:{grad4}}}
{css}
</style>
<div id="{id}-root" data-composition-id="{id}" data-width="1080" data-height="1920" data-duration="{dur}">
<div class="glow"></div>
{body}
</div>
<script>
(function () {{
  const ID = "{id}";
  const C = Object.assign({{ duration: {dur} }}, (window.__scenes || {{}})[ID] || {{}});
  const DUR = C.duration;
  const tl = gsap.timeline({{ paused: true }});
  const R = (s) => "#" + ID + "-root " + s;
  // A screen is visible from a to b (hard cuts, like the reference).
  const screen = (s, a, b) => {{ tl.set(R(s), {{ visibility: "visible" }}, a); if (b < DUR - 0.01) tl.set(R(s), {{ visibility: "hidden" }}, b); }};
  const pop = (s, t, extra = {{}}) => tl.fromTo(R(s), {{ opacity: 0, scale: 0.6, y: 30 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.3, ease: "back.out(1.9)", ...extra }}, t);
  const slam = (s, t) => tl.fromTo(R(s), {{ opacity: 0, scale: 1.2 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "power3.out" }}, t);
{js}
  const imgs = [...document.querySelectorAll("#{id}-root img")];
  if (imgs.length) ((window.__hf = window.__hf || {{}}).buildReady = window.__hf.buildReady || {{}})[ID] = Promise.all(imgs.map((im) => im.decode().catch(() => console.error(`[${{ID}}] could not open image ${{im.src}}`))));
  window.__timelines["{id}"] = tl;
}})();
</script>
</template>
</body></html>
"""


def scene(sid, title, start, end, css, body, js):
    rel = lambda t: round(t - start, 3)  # noqa: E731
    js = js.replace("§", "").format(**{k: rel(v) for k, v in T.items()}) if "{" in js else js
    (OUT / f"{sid}.html").write_text(HEAD.format(id=sid, title=title, dur=round(end - start, 3), css=css, body=body, js=js, grad=GRAD, grad4=GRAD4), encoding="utf-8")
    SCENES.append(dict(file=f"compositions/scenes/{sid}.html", start=start, end=end, name=title))


# Measured cut times (seconds) of the words each screen hangs on.
T = dict(
    presta=0.00, atencao=0.30, porque=2.08, quem=3.08, fez=3.24,
    empresa=3.72, heygen=5.90, abriu=6.38, codigo=6.84, chama=7.88, hyper=8.10, ja=9.12, mil=10.08, estrelas=10.26,
    voce=11.24, escreve=12.78, como=13.52, site=14.16, depois=14.74, verdade=15.95, motor=16.70, aberto=17.23, cobra=18.00,
    oque=18.89, titulo=19.91, palavra=20.84, por2=21.20, palavra2=21.34, grafico=21.96, cresce=22.45, fala=23.18,
    artigo=23.64, virando=24.36, explicativo=25.12, mais=25.91, vinte=26.18, skills=26.52, cloud=27.68,
    agora=28.27, prometi=29.09, lembra=29.59, eu=30.86, audio=31.84, quemmontou=32.28, foi=33.38, claudeT=33.69, hyper2=34.52,
    nenhum1=35.23, nenhum2=36.18, after=36.52, quer=37.24, fiz=37.74, comenta=38.01, frames=38.33, embaixo=38.87, segue=39.55, direct=40.88,
)
SCENES = []

# 1 · Choque: the eye, then "who made it?"
scene("hf-01-choque", "Choque · presta atenção", 0.0, 3.65, """
#hf-01-choque-root .eye{position:absolute;left:190px;top:640px;width:700px;height:420px}
#hf-01-choque-root .lid{transform-origin:350px 210px}
#hf-01-choque-root .q{position:absolute;left:390px;top:600px;width:300px;height:420px;font-size:420px;line-height:420px;text-align:center;font-weight:900}
#hf-01-choque-root .ruler{position:absolute;left:150px;top:1420px;width:780px;height:56px;border-radius:12px;background:#151515;overflow:hidden;box-shadow:0 0 0 2px rgba(255,255,255,.08)}
#hf-01-choque-root .ruler i{position:absolute;top:0;bottom:0;width:2px;background:rgba(255,255,255,.18)}
#hf-01-choque-root .head{position:absolute;top:0;bottom:0;left:0;width:6px;background:#FF0296;box-shadow:0 0 14px #FF0296}
""", """
<div class="scr s1">
  <div class="mono" style="left:150px;top:300px">// render.mp4</div>
  <svg class="eye" viewBox="0 0 700 420"><defs><radialGradient id="hf01iris"><stop offset="0" stop-color="#FF0296"/><stop offset=".6" stop-color="#FF4B29"/><stop offset="1" stop-color="#FFC351"/></radialGradient></defs>
    <path d="M20 210 Q350 -60 680 210 Q350 480 20 210Z" fill="#f4ece2"/>
    <circle class="iris" cx="350" cy="210" r="130" fill="url(#hf01iris)"/><circle cx="350" cy="210" r="58" fill="#0c0c0c"/><circle cx="385" cy="175" r="18" fill="#fff"/>
    <g class="lid"><path d="M10 210 Q350 -80 690 210 L690 0 L10 0Z" fill="#0c0c0c"/><path d="M10 210 Q350 500 690 210 L690 420 L10 420Z" fill="#0c0c0c"/></g>
  </svg>
  <div class="h t1" style="top:1180px;font-size:118px">PRESTA <span class="g">ATENÇÃO</span></div>
</div>
<div class="scr s2">
  <div class="h" style="top:330px;font-size:128px">QUEM <span class="g f">FEZ?</span></div>
  <div class="q g">?</div>
  <div class="ruler">""" + "".join(f'<i style="left:{x}px"></i>' for x in range(40, 780, 60)) + """<div class="head"></div></div>
</div>""", """
  screen(".s1", 0, {porque});
  tl.fromTo(R(".lid"), {{ scaleY: 1 }}, {{ scaleY: 0, duration: 0.45, ease: "power2.out" }}, 0.05);
  tl.fromTo(R(".iris"), {{ x: -40 }}, {{ x: 40, duration: 1.4, ease: "sine.inOut", yoyo: true, repeat: 1 }}, 0.5);
  pop(".t1", {atencao} - 0.05);
  screen(".s2", {porque}, 99);
  tl.fromTo(R(".q"), {{ rotation: -30, scale: 0.4, opacity: 0 }}, {{ rotation: 0, scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)" }}, {porque} + 0.05);
  tl.to(R(".q"), {{ rotation: 360, duration: 1.2, ease: "power2.inOut" }}, {porque} + 0.5);
  tl.fromTo(R(".head"), {{ x: 0 }}, {{ x: 770, duration: DUR - {porque}, ease: "none" }}, {porque});
  slam(".f", {fez} - 0.05);
""")

# 2 · Virada: HeyGen opens the code; HyperFrames; real GitHub stars.
scene("hf-02-virada", "Virada · abriu o código", 3.65, 11.2, ("""
#hf-02-virada-root .srv{position:absolute;left:390px;top:660px;width:300px;height:420px;border-radius:26px;background:#1a1a1a;box-shadow:0 0 0 3px rgba(255,255,255,.1)}
#hf-02-virada-root .srv i{position:absolute;left:40px;width:220px;height:18px;border-radius:9px;background:rgba(255,255,255,.12)}
#hf-02-virada-root .lock{position:absolute;left:470px;top:560px;width:140px;height:170px}
#hf-02-virada-root .shackle{transform-origin:100px 70px}
#hf-02-virada-root .box{position:absolute;width:120px;height:120px;border-radius:24px;font-family:"JetBrains Mono";font-weight:800;font-size:40px;line-height:120px;text-align:center;color:#fff;opacity:0}
#hf-02-virada-root .shot{position:absolute;left:150px;top:520px;width:780px;height:468px;border-radius:24px;overflow:hidden;box-shadow:0 0 0 2px rgba(255,255,255,.1),0 30px 80px rgba(0,0,0,.6)}
#hf-02-virada-root .shot img{position:absolute;left:0;top:0;width:780px;height:468px}
#hf-02-virada-root .ring{position:absolute;left:{rx}px;top:{ry}px;width:{rw}px;height:{rh}px;border-radius:12px;padding:4px;background:""" + GRAD4 + """;-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;opacity:0}
#hf-02-virada-root .star{position:absolute;left:250px;top:1080px;width:580px;height:150px}
#hf-02-virada-root .cnt{position:absolute;left:150px;width:780px;top:1250px;text-align:center;font-family:"JetBrains Mono";font-weight:800;font-size:96px}
""").replace("{rx}", str(150 + round(865 * 0.78) - 8)).replace("{ry}", str(520 + round(132 * 0.78) - 8)).replace("{rw}", str(round(122 * 0.78) + 16)).replace("{rh}", str(round(34 * 0.78) + 16)), """
<div class="scr s1">
  <div class="mono m1" style="left:150px;top:250px">// open_source.exe</div>
  <div class="h t0" style="top:300px;font-size:76px">EMPRESA DE <span class="g">VÍDEO COM IA</span></div>
  <div class="srv"><i style="top:60px"></i><i style="top:110px"></i><i style="top:160px"></i><i style="top:210px"></i><i style="top:260px"></i><i style="top:310px"></i></div>
  <svg class="lock" viewBox="0 0 200 240"><path class="shackle" d="M55 110 V70 a45 45 0 0 1 90 0 V110" fill="none" stroke="#f4ece2" stroke-width="22"/><rect x="25" y="105" width="150" height="125" rx="22" fill="#f4ece2"/><circle cx="100" cy="160" r="16" fill="#0c0c0c"/></svg>
  <div class="mono hg" style="left:150px;width:780px;text-align:center;top:1080px;font-size:44px;color:#fff">HEYGEN</div>
  <div class="h t1" style="top:1200px;font-size:110px">ABRIU O <span class="g">CÓDIGO</span></div>
  <div class="box gb b0" style="left:200px;top:700px">&lt;/&gt;</div><div class="box gb b1" style="left:760px;top:640px">{ }</div>
  <div class="box gb b2" style="left:230px;top:950px">.js</div><div class="box gb b3" style="left:730px;top:930px">.html</div>
</div>
<div class="scr s2"><div class="h" style="top:820px;font-size:98px"><span class="g">HYPER</span>FRAMES</div><div class="mono" style="left:150px;width:780px;text-align:center;top:960px">heygen-com/hyperframes</div></div>
<div class="scr s3">
  <div class="mono" style="left:150px;top:420px">github.com/heygen-com/hyperframes</div>
  <div class="shot"><img src="assets/tm/github.png" alt="Página do HyperFrames no GitHub"/></div>
  <div class="ring"></div>
  <svg class="star" viewBox="0 0 580 150"><polygon points="75,8 93,55 143,58 104,89 117,138 75,111 33,138 46,89 7,58 57,55" fill="url(#hf02s)"/><defs><linearGradient id="hf02s"><stop offset="0" stop-color="#FFC351"/><stop offset="1" stop-color="#FF0296"/></linearGradient></defs><text x="170" y="100" font-family="Montserrat" font-weight="900" font-size="64" fill="#fff">ESTRELAS</text></svg>
  <div class="cnt"><span class="num">0</span></div>
</div>""", """
  screen(".s1", 0, {chama});
  pop(".m1", 0.05); pop(".t0", 0.15); pop(".srv", 0.35); pop(".lock", 0.5);
  pop(".hg", {heygen} - 0.05);
  tl.to(R(".shackle"), {{ y: -32, duration: 0.25, ease: "back.out(2)" }}, {abriu});
  slam(".t1", {abriu});
  [0, 1, 2, 3].forEach((k) => tl.fromTo(R(`.b${{k}}`), {{ opacity: 0, x: 0, y: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, x: [-60, 60, -40, 40][k], y: [-80, -60, 60, 80][k], rotation: [-12, 10, -8, 14][k], duration: 0.4, ease: "back.out(1.6)" }}, {codigo} + k * 0.12));
  screen(".s2", {chama}, {ja});
  pop(".s2 .h", {hyper} - 0.05);
  screen(".s3", {ja}, 99);
  tl.fromTo(R(".shot"), {{ opacity: 0, y: 80, scale: 0.92 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "power2.out" }}, {ja});
  const n = {{ v: 0 }};
  tl.to(n, {{ v: 68.9, duration: {estrelas} - {ja}, ease: "power2.out", onUpdate: () => {{ document.querySelector(R(".num")).textContent = n.v.toFixed(1).replace(".", ",") + " mil"; }} }}, {ja} + 0.1);
  pop(".star", {mil} - 0.1);
  tl.to(R(".ring"), {{ opacity: 1, duration: 0.2 }}, {estrelas});
""")

# 3 · O detalhe: describe → code like a site → real video → R$ 0.
scene("hf-03-detalhe", "Detalhe · como se fosse um site", 11.2, 18.85, """
#hf-03-detalhe-root .chat{position:absolute;left:150px;top:620px;width:780px;height:150px;border-radius:30px;background:#1a1a1a;box-shadow:0 0 0 2px rgba(255,255,255,.1)}
#hf-03-detalhe-root .chat span{position:absolute;left:40px;top:0;height:150px;line-height:150px;font-size:40px;font-weight:700;white-space:nowrap;overflow:hidden;width:0}
#hf-03-detalhe-root .term{position:absolute;left:150px;top:560px;width:780px;height:480px;border-radius:24px;background:#111;box-shadow:0 0 0 2px rgba(255,255,255,.1)}
#hf-03-detalhe-root .term .dots{position:absolute;left:28px;top:24px}
#hf-03-detalhe-root .term .dots i{display:inline-block;width:18px;height:18px;border-radius:50%;margin-right:10px}
#hf-03-detalhe-root .code{position:absolute;left:40px;top:90px;font-family:"JetBrains Mono";font-weight:700;font-size:38px;line-height:62px;color:#9ad1ff;white-space:pre}
#hf-03-detalhe-root .code b{color:#FF0296;font-weight:700}
#hf-03-detalhe-root .bar{position:absolute;left:150px;top:900px;width:780px;height:46px;border-radius:23px;background:#1c1c1c;overflow:hidden}
#hf-03-detalhe-root .bar i{position:absolute;left:0;top:0;bottom:0;width:100%;transform-origin:0 50%;background:""" + GRAD4 + """}
#hf-03-detalhe-root .file{position:absolute;left:400px;top:560px;width:280px;height:300px;border-radius:24px;background:#f4ece2;color:#0c0c0c;font-weight:900;font-size:70px;line-height:300px;text-align:center}
#hf-03-detalhe-root .coin{position:absolute;left:340px;top:560px;width:400px;height:400px;border-radius:50%;background:#f4ece2;box-shadow:0 0 0 18px rgba(244,236,226,.18);color:#0c0c0c;font-weight:900;font-size:120px;line-height:400px;text-align:center}
#hf-03-detalhe-root .tag{position:absolute;left:390px;top:1010px;width:300px;height:70px;border-radius:35px;font-family:"JetBrains Mono";font-weight:800;font-size:32px;line-height:70px;text-align:center;color:#fff}
""", """
<div class="scr s1">
  <div class="mono" style="left:150px;top:520px">// você descreve</div>
  <div class="chat"><span class="typ">um vídeo animado sobre o meu produto…</span></div>
  <div class="h t1" style="top:900px;font-size:96px">VOCÊ <span class="g">DESCREVE</span></div>
</div>
<div class="scr s2">
  <div class="term"><div class="dots"><i style="background:#FF4B29"></i><i style="background:#FFC351"></i><i style="background:#22c55e"></i></div>
    <div class="code"><span class="l0">&lt;<b>div</b> class="titulo"&gt;</span>
<span class="l1">  VOCÊ DESCREVE</span>
<span class="l2">&lt;/<b>div</b>&gt;</span>
<span class="l3">gsap.from(".titulo", …)</span></div></div>
  <div class="h t1" style="top:1130px;font-size:100px">COMO SE FOSSE <span class="g">UM SITE</span></div>
</div>
<div class="scr s3">
  <div class="mono" style="left:150px;top:820px">render → video.mp4</div>
  <div class="bar"><i></i></div>
  <div class="file">.MP4</div>
  <div class="h t1" style="top:1060px;font-size:104px">VÍDEO DE <span class="g">VERDADE</span></div>
</div>
<div class="scr s4">
  <div class="coin">R$ 0</div>
  <div class="tag gb">APACHE 2.0</div>
  <div class="h t1" style="top:1160px;font-size:96px"><span class="g">R$ 0</span> POR VÍDEO</div>
</div>""", """
  screen(".s1", 0, {escreve});
  pop(".chat", 0.05);
  tl.to(R(".typ"), {{ width: 700, duration: {escreve} - 0.4, ease: "steps(36)" }}, 0.2);
  pop(".s1 .t1", 0.2);
  screen(".s2", {escreve}, {depois});
  pop(".term", {escreve});
  [0, 1, 2, 3].forEach((k) => tl.fromTo(R(`.l${{k}}`), {{ opacity: 0 }}, {{ opacity: 1, duration: 0.05 }}, {escreve} + 0.15 + k * 0.18));
  slam(".s2 .t1", {como} - 0.05);
  screen(".s3", {depois}, {motor});
  tl.fromTo(R(".bar i"), {{ scaleX: 0 }}, {{ scaleX: 1, duration: {verdade} - {depois} - 0.1, ease: "power1.inOut" }}, {depois});
  tl.fromTo(R(".file"), {{ opacity: 0, y: -200 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "bounce.out" }}, {verdade} - 0.2);
  tl.to(R(".bar"), {{ opacity: 0, duration: 0.15 }}, {verdade} - 0.2);
  pop(".s3 .t1", {verdade} - 0.1);
  screen(".s4", {motor}, 99);
  pop(".tag", {aberto} - 0.15);
  tl.fromTo(R(".coin"), {{ opacity: 0, scale: 0.2, rotationY: 180 }}, {{ opacity: 1, scale: 1, rotationY: 0, duration: 0.45, ease: "back.out(1.6)" }}, {motor});
  slam(".s4 .t1", {cobra} - 0.1);
""")

# 4 · Ponte: the question alone.
scene("hf-04-ponte", "Ponte · o que dá pra fazer", 18.85, 19.88, "", """
<div class="scr s1"><div class="h t1" style="top:760px;font-size:118px">O QUE DÁ PRA <span class="g">FAZER?</span></div></div>""", """
  screen(".s1", 0, 99);
  tl.fromTo(R(".t1"), {{ opacity: 0, scaleX: 1.5, scaleY: 0.7 }}, {{ opacity: 1, scaleX: 1, scaleY: 1, duration: 0.35, ease: "power3.out" }}, 0.02);
""")

# 5 · Lista 01/04–04/04.
scene("hf-05-lista", "Lista · o que dá pra fazer", 19.88, 28.2, """
#hf-05-lista-root .n{position:absolute;left:150px;top:300px;font-family:"JetBrains Mono";font-weight:800;font-size:40px;color:#FF0296}
#hf-05-lista-root .w{position:absolute;left:150px;width:780px;text-align:center;font-weight:900;font-size:130px;line-height:1}
#hf-05-lista-root .bars{position:absolute;left:200px;top:640px;width:680px;height:520px}
#hf-05-lista-root .bars i{position:absolute;bottom:0;width:110px;border-radius:14px 14px 0 0;transform-origin:50% 100%;background:""" + GRAD4 + """}
#hf-05-lista-root .art{position:absolute;left:290px;top:600px;width:500px;height:600px;border-radius:20px;background:#f4ece2;transform-origin:50% 50%}
#hf-05-lista-root .art i{position:absolute;left:50px;height:22px;border-radius:11px;background:rgba(12,12,12,.25)}
#hf-05-lista-root .player{position:absolute;left:190px;top:700px;width:700px;height:400px;border-radius:26px;background:#141414;box-shadow:0 0 0 3px rgba(255,255,255,.1);opacity:0}
#hf-05-lista-root .player .pl{position:absolute;left:290px;top:140px;border-left:110px solid #fff;border-top:62px solid transparent;border-bottom:62px solid transparent}
#hf-05-lista-root .player .pb{position:absolute;left:40px;right:40px;bottom:36px;height:12px;border-radius:6px;background:""" + GRAD4 + """}
#hf-05-lista-root .grid{position:absolute;left:150px;top:600px;width:780px;height:600px}
#hf-05-lista-root .grid div{position:absolute;width:240px;height:130px;border-radius:20px;background:#181818;box-shadow:0 0 0 2px rgba(255,255,255,.08);font-family:"JetBrains Mono";font-weight:700;font-size:24px;line-height:130px;text-align:center;color:rgba(255,255,255,.35)}
#hf-05-lista-root .grid div.on{box-shadow:0 0 0 4px #FF0296,0 0 26px rgba(255,2,150,.45);color:#fff}
""", """
<div class="scr s1"><div class="n">01/04</div><div class="h" style="top:380px;font-size:96px">TÍTULO <span class="g">ANIMADO</span></div>
  <div class="w w0" style="top:720px">PALAVRA</div><div class="w w1" style="top:880px">POR</div><div class="w w2 g" style="top:1040px">PALAVRA</div></div>
<div class="scr s2"><div class="n">02/04</div><div class="h" style="top:380px;font-size:96px">GRÁFICO <span class="g">VIVO</span></div>
  <div class="bars">""" + "".join(f'<i class="b{k}" style="left:{k * 140}px;height:{h}px"></i>' for k, h in enumerate([160, 260, 210, 380, 520])) + """</div></div>
<div class="scr s3"><div class="n">03/04</div><div class="h" style="top:380px;font-size:96px">ARTIGO → <span class="g">VÍDEO</span></div>
  <div class="art">""" + "".join(f'<i style="top:{60 + k * 56}px;width:{[400, 360, 400, 300, 380, 400, 340, 260, 380][k]}px"></i>' for k in range(9)) + """</div>
  <div class="player"><div class="pl"></div><div class="pb"></div></div></div>
<div class="scr s4"><div class="n">04/04</div><div class="h" style="top:380px;font-size:110px"><span class="g">+20</span> SKILLS</div>
  <div class="grid">""" + "".join(f'<div class="c{k}" style="left:{(k % 3) * 270}px;top:{(k // 3) * 150}px">/hyperframes</div>' for k in range(12)) + """</div>
  <div class="mono cl" style="left:150px;width:780px;text-align:center;top:1250px;font-size:40px;color:#fff">PRONTAS PRO CLAUDE</div></div>""", """
  screen(".s1", 0, {grafico});
  slam(".s1 .h", 0.02);
  [{palavra}, {por2}, {palavra2}].forEach((t, k) => tl.fromTo(R(`.w${{k}}`), {{ opacity: 0, y: -260 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "bounce.out" }}, t - 0.08));
  screen(".s2", {grafico}, {artigo} - 0.07);
  slam(".s2 .h", {grafico});
  [0, 1, 2, 3, 4].forEach((k) => tl.fromTo(R(`.b${{k}}`), {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.3, ease: "back.out(1.6)" }}, {cresce} + k * 0.16));
  screen(".s3", {artigo} - 0.07, {mais} - 0.1);
  slam(".s3 .h", {artigo} - 0.07);
  pop(".art", {artigo});
  tl.to(R(".art"), {{ scaleY: 0.05, scaleX: 1.3, opacity: 0, duration: 0.3, ease: "power2.in" }}, {virando});
  tl.fromTo(R(".player"), {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.8)" }}, {virando} + 0.25);
  screen(".s4", {mais} - 0.1, 99);
  slam(".s4 .h", {vinte} - 0.1);
  for (let k = 0; k < 12; k++) {{ pop(`.c${{k}}`, {mais} + k * 0.05); tl.set(R(`.c${{k}}`), {{ className: `c${{k}} on` }}, {skills} + k * 0.07); }}
  pop(".cl", {cloud} - 0.15);
""")

# 6 · A parte que eu prometi: remember? → only audio → it was Claude → no editor.
scene("hf-06-revelacao", "Revelação · foi o Claude", 28.2, 37.2, """
#hf-06-revelacao-root .eye{position:absolute;left:290px;top:700px;width:500px;height:300px}
#hf-06-revelacao-root .mos{position:absolute;left:150px;top:560px;width:780px;height:640px}
#hf-06-revelacao-root .mos div{position:absolute;width:250px;height:200px;border-radius:18px;overflow:hidden;font-weight:900;font-size:44px;line-height:200px;text-align:center;opacity:0}
#hf-06-revelacao-root .mic{position:absolute;left:440px;top:600px;width:200px;height:300px}
#hf-06-revelacao-root .wave{position:absolute;left:150px;top:960px;width:780px;height:160px}
#hf-06-revelacao-root .wave i{position:absolute;top:50%;width:14px;border-radius:7px;background:#3ad6c4}
#hf-06-revelacao-root .tlx{position:absolute;left:150px;top:620px;width:780px;height:420px;border-radius:24px;background:#111;box-shadow:0 0 0 2px rgba(255,255,255,.1);overflow:hidden}
#hf-06-revelacao-root .tlx .tr{position:absolute;left:30px;right:30px;height:90px;border-radius:12px;background:#1a1a1a}
#hf-06-revelacao-root .tlx .clip{position:absolute;top:10px;height:70px;border-radius:10px;background:""" + GRAD4 + """}
#hf-06-revelacao-root .no{position:absolute;left:150px;width:780px;text-align:center;font-weight:900;font-size:96px}
#hf-06-revelacao-root .no s{position:absolute;left:40px;right:40px;top:46px;height:14px;border-radius:7px;background:#FF0296;transform-origin:0 50%;transform:scaleX(0)}
""", """
<div class="scr s1">
  <svg class="eye" viewBox="0 0 700 420"><path d="M20 210 Q350 -60 680 210 Q350 480 20 210Z" fill="#f4ece2"/><circle cx="350" cy="210" r="130" fill="#FF0296"/><circle cx="350" cy="210" r="58" fill="#0c0c0c"/></svg>
  <div class="h" style="top:400px;font-size:52px;text-transform:none;font-weight:800">a parte que</div>
  <div class="h t1" style="top:1120px;font-size:120px"><span class="g">EU PROMETI</span></div>
</div>
<div class="scr s2"><div class="h t1" style="top:330px;font-size:130px"><span class="g">LEMBRA?</span></div>
  <div class="mos">""" + "".join(f'<div class="m{k}" style="left:{(k % 3) * 265}px;top:{(k // 3) * 215}px;{bg}">{lab}</div>' for k, (bg, lab) in enumerate([
    ("background:#f4ece2;color:#0c0c0c", "👁"), ("background:#1a1a1a;color:#fff", "&lt;/&gt;"), ("background:#161616;color:#FFC351", "68,9k"),
    ("background:#f4ece2;color:#0c0c0c", "R$ 0"), ("background:#161616;color:#fff", ".MP4"), ("background:#181818;color:#FF0296", "01/04"),
    ("background:#181818;color:#fff", "▮▮▮"), ("background:#141414;color:#fff", "▶"), ("background:#181818;color:#3ad6c4", "+20"),
  ])).replace("👁", "◉") + """</div></div>
<div class="scr s3">
  <svg class="mic" viewBox="0 0 200 300"><rect x="55" y="10" width="90" height="170" rx="45" fill="#f4ece2"/><path d="M25 140 a75 75 0 0 0 150 0" fill="none" stroke="#f4ece2" stroke-width="16"/><rect x="92" y="215" width="16" height="55" fill="#f4ece2"/><rect x="50" y="265" width="100" height="16" rx="8" fill="#f4ece2"/></svg>
  <div class="wave">""" + "".join(f'<i class="v{k}" style="left:{k * 30}px;height:{[30, 60, 110, 70, 140, 90, 40, 120, 80, 150, 60, 100, 130, 50, 90, 140, 70, 110, 40, 120, 80, 60, 100, 50, 30, 70][k]}px;margin-top:-{[30, 60, 110, 70, 140, 90, 40, 120, 80, 150, 60, 100, 130, 50, 90, 140, 70, 110, 40, 120, 80, 60, 100, 50, 30, 70][k] // 2}px"></i>' for k in range(26)) + """</div>
  <div class="h t1" style="top:1200px;font-size:120px">SÓ O <span class="g">ÁUDIO</span></div>
</div>
<div class="scr s4">
  <div class="mono" style="left:150px;top:540px">timeline.hyperframes</div>
  <div class="tlx"><div class="tr" style="top:40px"></div><div class="tr" style="top:160px"></div><div class="tr" style="top:280px"></div>
    """ + "".join(f'<div class="clip k{k}" style="left:{x}px;top:{y}px;width:{w}px"></div>' for k, (x, y, w) in enumerate([(40, 50, 220), (270, 50, 160), (440, 50, 290), (40, 170, 300), (350, 170, 380), (40, 290, 690)])) + """</div>
  <div class="h t1" style="top:1120px;font-size:110px">FOI O <span class="g">CLAUDE</span></div>
  <div class="mono hf" style="left:150px;width:780px;text-align:center;top:1380px;font-size:40px;color:#fff">COM O HYPERFRAMES</div>
</div>
<div class="scr s5"><div class="h" style="top:420px;font-size:60px;text-transform:none;font-weight:800">nenhum</div>
  <div class="no n1" style="top:700px">EDITOR<s></s></div><div class="no n2" style="top:900px">AFTER EFFECTS<s></s></div></div>""", """
  screen(".s1", 0, {lembra});
  pop(".s1 .eye", 0.02); slam(".s1 .t1", {prometi} - 0.15);
  screen(".s2", {lembra}, {eu});
  slam(".s2 .t1", {lembra});
  for (let k = 0; k < 9; k++) tl.fromTo(R(`.m${{k}}`), {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.18, ease: "back.out(2)" }}, {lembra} + 0.15 + k * 0.1);
  screen(".s3", {eu}, {quemmontou});
  pop(".mic", {eu});
  for (let k = 0; k < 26; k++) tl.fromTo(R(`.v${{k}}`), {{ scaleY: 0.2 }}, {{ scaleY: 1, duration: 0.16, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {eu} + 0.1 + (k % 6) * 0.04);
  slam(".s3 .t1", {audio} - 0.2);
  screen(".s4", {quemmontou}, {nenhum1} - 0.05);
  pop(".tlx", {quemmontou});
  for (let k = 0; k < 6; k++) tl.fromTo(R(`.k${{k}}`), {{ opacity: 0, x: 300 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "power3.out" }}, {quemmontou} + 0.2 + k * 0.17);
  slam(".s4 .t1", {claudeT} - 0.25);
  pop(".hf", {hyper2} - 0.15);
  screen(".s5", {nenhum1} - 0.05, 99);
  pop(".n1", {nenhum1}); tl.to(R(".n1 s"), {{ scaleX: 1, duration: 0.2, ease: "power2.out" }}, {nenhum1} + 0.35);
  pop(".n2", {nenhum2}); tl.to(R(".n2 s"), {{ scaleX: 1, duration: 0.2, ease: "power2.out" }}, {after} + 0.25);
""")

# 7 · CTA: notebook → comment FRAMES → follow.
scene("hf-07-cta", "CTA · comenta FRAMES", 37.2, 41.27, """
#hf-07-cta-root .nb{position:absolute;left:240px;top:640px;width:600px;height:420px}
#hf-07-cta-root .box{position:absolute;left:150px;top:820px;width:780px;height:130px;border-radius:65px;background:#1a1a1a;box-shadow:0 0 0 2px rgba(255,255,255,.12)}
#hf-07-cta-root .box .av{position:absolute;left:24px;top:25px;width:80px;height:80px;border-radius:50%}
#hf-07-cta-root .box span{position:absolute;left:130px;top:0;height:130px;line-height:130px;font-family:"JetBrains Mono";font-weight:800;font-size:56px;white-space:nowrap;overflow:hidden;width:0}
#hf-07-cta-root .arrow{position:absolute;left:490px;top:1000px;width:100px;height:130px}
#hf-07-cta-root .follow{position:absolute;left:340px;top:1190px;width:400px;height:110px;border-radius:55px;font-weight:900;font-size:46px;line-height:110px;text-align:center;color:#fff;opacity:0}
#hf-07-cta-root .dm{position:absolute;left:150px;width:780px;text-align:center;top:1350px;font-family:"JetBrains Mono";font-weight:700;font-size:38px;color:rgba(255,255,255,.7);opacity:0}
""", """
<div class="scr s1">
  <svg class="nb" viewBox="0 0 600 420"><rect x="70" y="20" width="460" height="300" rx="24" fill="#1a1a1a" stroke="#f4ece2" stroke-width="10"/><rect x="100" y="60" width="200" height="22" rx="11" fill="#FF0296"/><rect x="100" y="110" width="320" height="18" rx="9" fill="rgba(255,255,255,.25)"/><rect x="100" y="150" width="260" height="18" rx="9" fill="rgba(255,255,255,.25)"/><path d="M20 340 H580 L540 400 H60Z" fill="#f4ece2"/></svg>
  <div class="h t1" style="top:400px;font-size:110px">QUER VER <span class="g">COMO?</span></div>
</div>
<div class="scr s2">
  <div class="h t1" style="top:420px;font-size:116px">COMENTA <span class="g">"FRAMES"</span></div>
  <div class="box"><div class="av gb"></div><span class="typ">FRAMES|</span></div>
  <svg class="arrow" viewBox="0 0 100 130"><path d="M20 10 L50 45 L80 10 M20 60 L50 95 L80 60" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>
  <div class="follow gb">SEGUINDO ✓</div>
  <div class="dm">passo a passo no direct</div>
</div>""", """
  screen(".s1", 0, {comenta} - 0.05);
  slam(".s1 .t1", 0.04); pop(".nb", 0.15);
  screen(".s2", {comenta} - 0.05, 99);
  slam(".s2 .t1", {comenta} - 0.05);
  pop(".box", {comenta} + 0.1);
  tl.to(R(".typ"), {{ width: 260, duration: 0.7, ease: "steps(7)" }}, {frames} - 0.05);
  tl.fromTo(R(".arrow"), {{ y: -10, opacity: 0 }}, {{ y: 10, opacity: 1, duration: 0.25, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {embaixo} - 0.2);
  tl.fromTo(R(".follow"), {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.2)" }}, {segue} - 0.05);
  tl.to(R(".dm"), {{ opacity: 1, duration: 0.3 }}, {direct} - 0.6);
""")

Path(sys.argv[2]).write_text(json.dumps(SCENES, ensure_ascii=False, indent=1))
print(len(SCENES), "scenes")
