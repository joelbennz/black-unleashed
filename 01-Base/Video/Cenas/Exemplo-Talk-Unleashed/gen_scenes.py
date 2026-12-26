"""Write the v2 motion scenes (Talk Unleashed brand) into the project's compositions/scenes/."""
import sys
from pathlib import Path

OUT = Path(sys.argv[1])

HEAD = """<!doctype html>
<html lang="pt-BR"><head><meta charset="UTF-8"/><title>{title}</title></head>
<body>
<template id="{id}-template">
<style>
@font-face{{font-family:Montserrat;src:url("assets/fonts/Montserrat.ttf") format("truetype");font-weight:100 900;font-display:block}}
@font-face{{font-family:"JetBrains Mono";src:url("assets/fonts/JetBrainsMono.ttf") format("truetype");font-weight:100 800;font-display:block}}
#{id}-root{{position:absolute;inset:0;overflow:hidden;font-family:Montserrat;color:#fff}}
#{id}-root .grad{{background:linear-gradient(100deg,#FFC351,#FF4B29 45%,#FF0296);-webkit-background-clip:text;background-clip:text;color:transparent;text-shadow:none}}
#{id}-root .bgdark{{position:absolute;inset:0;background:#0c0c0c;opacity:0}}
#{id}-root .bgdark i{{position:absolute;inset:0;background:radial-gradient(60% 35% at 15% 8%,rgba(255,75,41,.22),rgba(12,12,12,0) 70%),radial-gradient(60% 35% at 90% 95%,rgba(53,98,221,.25),rgba(12,12,12,0) 70%)}}
#{id}-root .big{{position:absolute;left:140px;width:800px;text-align:center;font-weight:900;line-height:1.02;letter-spacing:-1px;
  text-shadow:0 8px 30px rgba(0,0,0,.55);opacity:0}}
#{id}-root .chip{{position:absolute;font-family:"JetBrains Mono";font-weight:700;opacity:0}}
{css}
</style>
<div id="{id}-root" data-composition-id="{id}" data-width="1080" data-height="1920" data-duration="{dur}">
{body}
</div>
<script>
(function () {{
  const ID = "{id}";
  const C = Object.assign({{ words: [], duration: {dur} }}, (window.__scenes || {{}})[ID] || {{}});
  const DUR = C.duration;
  const norm = (s) => String(s).normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]/g, "");
  // Scene time of a spoken word (first match at or after `after`), falling back to the measured cut time.
  const at = (txt, standard, after = 0) => {{ const a = norm(txt), w = (C.words || []).find((x) => x.t >= after - 1e-3 && norm(x.text).startsWith(a)); return w ? w.t : standard; }};
  const $ = (s) => document.querySelector(s);
  const tl = gsap.timeline({{ paused: true }});
  const CL = C.frame ? Math.max(0, C.frame.closedAt || 0) : 0;
  const BG = document.querySelector("#{id}-root .bgdark");
  if (BG) {{
    if (C.frame && C.frame.box) {{
      const [fx, fy, fw, fh] = C.frame.box, r = 40;
      const svg = `<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920'><rect width='1080' height='1920' fill='white'/><rect x='${{fx + 2}}' y='${{fy + 2}}' width='${{fw - 4}}' height='${{fh - 4}}' rx='${{r}}' fill='black'/></svg>`;
      const url = `url("data:image/svg+xml;utf8,${{encodeURIComponent(svg)}}")`;
      Object.assign(BG.style, {{ webkitMaskImage: url, maskImage: url, maskMode: "luminance", webkitMaskSize: "1080px 1920px", maskSize: "1080px 1920px" }});
    }}
    tl.to(BG, {{ opacity: 1, duration: Math.max(0.2, CL * 0.8), ease: "power1.inOut" }}, 0);
  }}
{js}
  const imgs = [...document.querySelectorAll("#{id}-root img")];
  if (imgs.length) ((window.__hf = window.__hf || {{}}).buildReady = window.__hf.buildReady || {{}})[ID] = Promise.all(imgs.map((im) => im.decode().catch(() => console.error(`[${{ID}}] could not open image ${{im.src}}`))));
  window.__timelines["{id}"] = tl;
}})();
</script>
</template>
</body></html>
"""

POP = 'tl.fromTo({sel}, {{ opacity: 0, y: 40, scale: 0.85 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(1.7)" }}, {t});'
OUT_ALL = 'tl.to("#{id}-root", {{ opacity: 0, duration: 0.2, ease: "power1.in" }}, DUR - 0.2);'

SCENES = {}

# 0:00 hook: voice-note bubble on top, big line below the face.
SCENES["tm-hook"] = dict(title="Gancho · áudio vira agente", dur=2.9, css="""
#tm-hook-bubble{position:absolute;left:250px;top:250px;width:580px;height:118px;border-radius:60px;background:rgba(22,22,22,.92);
  box-shadow:0 0 0 2px rgba(255,255,255,.08),0 18px 40px rgba(0,0,0,.5);opacity:0}
#tm-hook-play{position:absolute;left:18px;top:18px;width:82px;height:82px;border-radius:50%;background:linear-gradient(135deg,#FFC351,#FF4B29,#FF0296,#3562DD)}
#tm-hook-play:after{content:"";position:absolute;left:32px;top:24px;border-left:26px solid #fff;border-top:17px solid transparent;border-bottom:17px solid transparent}
.tm-hook-bar{position:absolute;top:59px;width:7px;border-radius:4px;background:#fff;transform-origin:50% 50%}
#tm-hook-len{left:0;right:0;top:390px;text-align:center;font-size:34px;color:#fff;text-shadow:0 4px 14px rgba(0,0,0,.6)}
#tm-hook-line{top:1150px;font-size:96px}
""", body="""  <div id="tm-hook-bubble"><div id="tm-hook-play"></div></div>
  <div id="tm-hook-len" class="chip">ÁUDIO · MENOS DE 2 MIN</div>
  <div id="tm-hook-line" class="big">UM AGENTE DE VENDAS <span class="grad">INTEIRO</span></div>""", js="""
  const bubble = $("#tm-hook-bubble");
  const H = [22, 40, 58, 34, 66, 48, 28, 54, 70, 38, 24, 46, 62, 36, 52, 30, 44, 60, 26, 40, 56, 34];
  const bars = H.map((h, i) => { const b = document.createElement("div"); b.className = "tm-hook-bar"; Object.assign(b.style, { left: `${125 + i * 19}px`, height: `${h}px`, marginTop: `${-h / 2}px` }); bubble.appendChild(b); return b; });
  tl.fromTo(bubble, { opacity: 0, y: -30, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(1.6)" }, 0);
  bars.forEach((b, i) => tl.fromTo(b, { scaleY: 0.25 }, { scaleY: 1, duration: 0.18, ease: "sine.inOut", repeat: 9, yoyo: true }, 0.2 + (i % 5) * 0.06));
  tl.fromTo("#tm-hook-len", { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.3 }, Math.max(0.05, at("minutos", 0.25) - 0.1));
  const tAgente = at("agente", 1.82);
  tl.fromTo("#tm-hook-line", { opacity: 0, y: 50, scale: 0.8 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, tAgente - 0.08);
  tl.to(["#tm-hook-bubble", "#tm-hook-len"], { opacity: 0, y: -20, duration: 0.25 }, tAgente + 0.2);
""" + OUT_ALL.format(id="tm-hook"))

# 0:07 three things he explained (framed video below).
LIST_CSS = """
.{id}-item{{position:absolute;left:160px;width:760px;height:150px;border-radius:26px;background:rgba(24,24,24,.94);
  box-shadow:0 0 0 2px rgba(255,255,255,.07),0 16px 40px rgba(0,0,0,.45);opacity:0}}
.{id}-n{{position:absolute;left:26px;top:31px;width:88px;height:88px;border-radius:22px;font-family:"JetBrains Mono";font-weight:800;font-size:44px;
  line-height:88px;text-align:center;color:#fff;background:linear-gradient(135deg,#FFC351,#FF4B29,#FF0296,#3562DD)}}
.{id}-t{{position:absolute;left:140px;right:24px;top:0;bottom:0;display:flex;align-items:center;font-weight:800;font-size:44px;line-height:1.1}}
"""


def list_scene(sid, title, items, extra_css="", extra_body="", extra_js="", top=250, gap=176, mark="n"):
    body = '  <div class="bgdark"><i></i></div>\n' + "\n".join(
        f'  <div id="{sid}-i{k}" class="{sid}-item" style="top:{top + k * gap}px"><div class="{sid}-n">{(k + 1) if mark == "n" else "✓"}</div>'
        f'<div class="{sid}-t"><div>{text}</div></div></div>' for k, (text, _, _) in enumerate(items))
    js = "\n".join(f'  {POP.format(sel=chr(34) + "#" + sid + "-i" + str(k) + chr(34), t=f"Math.max(CL + 0.05 + {k} * 0.25, at({word!r}, {std}) - 0.12)")}'
                   for k, (_, word, std) in enumerate(items))
    return dict(title=title, dur=4.5, css=LIST_CSS.format(id=sid) + extra_css, body=body + extra_body, js=js + extra_js + "\n  " + OUT_ALL.format(id=sid))


SCENES["tm-lista1"] = list_scene("tm-lista1", "Lista · o que eu expliquei", [
    ("Quem vai chegar", "quem", 0.1),
    ("O que eu quero saber de <span class='grad'>cada pessoa</span>", "o", 0.95),
    ("Onde eu quero <span class='grad'>levar</span> essa pessoa", "onde", 2.55),
])

# 0:14 the question he was asked.
SCENES["tm-pergunta"] = dict(title="Destaque · quem só veio testar", dur=1.9, css="""
#tm-pergunta-line{top:1160px;font-size:92px}
""", body="""  <div id="tm-pergunta-line" class="big">E QUEM SÓ VEIO <span class="grad">TESTAR?</span></div>""", js="""
  tl.fromTo("#tm-pergunta-line", { opacity: 0, y: 40, scale: 0.8 }, { opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(1.8)" }, 0.05);
  tl.to("#tm-pergunta-line", { rotation: -2, duration: 0.12, yoyo: true, repeat: 3, ease: "sine.inOut" }, 0.9);
""" + OUT_ALL.format(id="tm-pergunta"))

# 0:28 simulations cutaway.
sim_cards = "\n".join(
    f'    <div id="tm-sim-c{k}" class="tm-sim-card" style="left:{160 + (k % 2) * 390}px;top:{430 + (k // 2) * 210}px">'
    f'<div class="tm-sim-l">SIMULAÇÃO</div><div class="tm-sim-bar"></div><div class="tm-sim-bar s"></div>'
    f'<div id="tm-sim-ok{k}" class="tm-sim-ok">✓</div>{"<div id=tm-sim-x class=tm-sim-x>✕</div>" if k == 3 else ""}</div>'
    for k in range(8))
SCENES["tm-sim"] = dict(title="Simulações antes de ir pro ar", dur=5.9, css="""
#tm-sim-bg{position:absolute;inset:0;background:#0c0c0c;opacity:0}
#tm-sim-glow{position:absolute;inset:0;background:radial-gradient(60% 35% at 15% 8%,rgba(255,75,41,.22),rgba(12,12,12,0) 70%),radial-gradient(60% 35% at 90% 95%,rgba(53,98,221,.25),rgba(12,12,12,0) 70%)}
#tm-sim-head{top:250px;font-size:76px}
.tm-sim-card{position:absolute;width:370px;height:186px;border-radius:22px;background:#161616;box-shadow:0 0 0 2px rgba(255,255,255,.07);opacity:0}
.tm-sim-l{position:absolute;left:24px;top:24px;font-family:"JetBrains Mono";font-weight:700;font-size:22px;color:rgba(255,255,255,.55)}
.tm-sim-bar{position:absolute;left:24px;top:76px;width:240px;height:16px;border-radius:8px;background:rgba(255,255,255,.14)}
.tm-sim-bar.s{top:108px;width:170px}
.tm-sim-ok,.tm-sim-x{position:absolute;right:22px;top:22px;width:64px;height:64px;border-radius:50%;font-size:38px;font-weight:900;line-height:64px;text-align:center;opacity:0}
.tm-sim-ok{background:#1f9d55;color:#fff}
.tm-sim-x{background:#e5484d;color:#fff}
#tm-sim-foot{top:1170px;font-size:64px}
""", body=f"""  <div id="tm-sim-bg"><div id="tm-sim-glow"></div></div>
  <div id="tm-sim-head" class="big"><span class="grad">DEZENAS</span> DE SIMULAÇÕES</div>
{sim_cards}
  <div id="tm-sim-foot" class="big">ERRO MORTO <span class="grad">ANTES DE IR PRO AR</span></div>""", js="""
  tl.to("#tm-sim-bg", { opacity: 1, duration: 0.25 }, 0);
  tl.fromTo("#tm-sim-head", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.6)" }, Math.max(0.05, at("dezenas", 0.39) - 0.1));
  const tSim = at("simulacoes", 1.16);
  for (let k = 0; k < 8; k++) {
    tl.fromTo(`#tm-sim-c${k}`, { opacity: 0, y: 30, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.25, ease: "power2.out" }, tSim - 0.2 + k * 0.12);
    if (k !== 3) tl.fromTo(`#tm-sim-ok${k}`, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2)" }, tSim + 0.5 + k * 0.18);
  }
  const tErro = at("erro", 2.79), tMatou = at("matou", 4.9);
  tl.fromTo("#tm-sim-x", { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2)" }, tErro);
  tl.to("#tm-sim-c3", { boxShadow: "0 0 0 4px #e5484d", duration: 0.2 }, tErro);
  tl.to("#tm-sim-x", { opacity: 0, scale: 0.3, duration: 0.15 }, tMatou);
  tl.fromTo("#tm-sim-ok3", { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)" }, tMatou + 0.05);
  tl.to("#tm-sim-c3", { boxShadow: "0 0 0 4px #1f9d55", duration: 0.2 }, tMatou + 0.05);
  tl.fromTo("#tm-sim-foot", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(1.6)" }, Math.min(DUR - 0.8, at("antes", 5.23, tMatou) - 0.1));
""" + OUT_ALL.format(id="tm-sim"))

# 0:34 "e eu liguei": NO AR badge, like the product.
SCENES["tm-noar"] = dict(title="Selo · no ar", dur=1.25, css="""
#tm-noar-pill{position:absolute;left:340px;top:260px;width:400px;height:120px;border-radius:60px;background:rgba(18,40,26,.95);
  box-shadow:0 0 0 3px #22c55e,0 0 40px rgba(34,197,94,.45);opacity:0}
#tm-noar-dot{position:absolute;left:42px;top:40px;width:40px;height:40px;border-radius:50%;background:#22c55e}
#tm-noar-t{position:absolute;left:104px;top:0;height:120px;line-height:120px;font-weight:900;font-size:58px;color:#d8ffe6;letter-spacing:2px}
""", body="""  <div id="tm-noar-pill"><div id="tm-noar-dot"></div><div id="tm-noar-t">NO AR</div></div>""", js="""
  tl.fromTo("#tm-noar-pill", { opacity: 0, scale: 0.4, rotation: -8 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.35, ease: "back.out(2.2)" }, 0.12);
  tl.to("#tm-noar-dot", { opacity: 0.25, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }, 0.5);
""" + OUT_ALL.format(id="tm-noar"))

# 0:35 the objection on top, then the turn.
SCENES["tm-objecao"] = dict(title="Objeção · nem entendo de tecnologia", dur=2.45, css="""
#tm-objecao-q{position:absolute;left:150px;width:780px;top:250px;text-align:center;font-weight:800;font-size:50px;line-height:1.15;
  color:#fff;text-shadow:0 6px 22px rgba(0,0,0,.7);opacity:0}
#tm-objecao-strike{position:absolute;left:170px;top:308px;width:740px;height:10px;border-radius:5px;background:#FF0296;transform-origin:0 50%;transform:scaleX(0)}
""", body="""  <div id="tm-objecao-q">“MAS EU NEM ENTENDO NADA DE TECNOLOGIA”</div>
  <div id="tm-objecao-strike"></div>""", js="""
  tl.fromTo("#tm-objecao-q", { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: 0.3 }, 0.05);
  tl.to("#tm-objecao-strike", { scaleX: 1, duration: 0.3, ease: "power2.out" }, Math.min(DUR - 0.5, at("justamente", 2.0) - 0.1));
""" + OUT_ALL.format(id="tm-objecao"))

SCENES["tm-contrario"] = dict(title="Destaque · justamente o contrário", dur=1.15, css="""
#tm-contrario-line{top:1150px;font-size:92px}
""", body="""  <div id="tm-contrario-line" class="big">É JUSTAMENTE <span class="grad">O CONTRÁRIO</span></div>""", js="""
  tl.fromTo("#tm-contrario-line", { opacity: 0, scale: 1.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power3.out" }, 0.02);
""" + OUT_ALL.format(id="tm-contrario"))

# 0:38 what you already have.
SCENES["tm-lista2"] = list_scene("tm-lista2", "Lista · você já tem tudo", [
    ("Como você vende", "explicar", 0.45),
    ("A sua estratégia", "estrategia", 2.1),
    ("Como você gostaria", "gostaria", 3.06),
], mark="check", extra_css="""
#tm-lista2-all{top:790px;font-size:70px}
""", extra_body="""
  <div id="tm-lista2-all" class="big">VOCÊ JÁ TEM <span class="grad">TUDO</span></div>""", extra_js="""
  tl.fromTo("#tm-lista2-all", { opacity: 0, y: 30, scale: 0.85 }, { opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(1.8)" }, Math.min(DUR - 0.7, at("ja", 3.71, 3.3) - 0.1));
""")
SCENES["tm-lista2"]["dur"] = 5.2

# 0:45 real conversations on the kanban.
SCENES["tm-kanban"] = dict(title="Tela · conversas de verdade", dur=2.6, css="""
#tm-kanban-bg{position:absolute;inset:0;background:#0c0c0c;opacity:0}
#tm-kanban-glow{position:absolute;inset:0;background:radial-gradient(60% 35% at 15% 8%,rgba(255,75,41,.22),rgba(12,12,12,0) 70%),radial-gradient(60% 35% at 90% 95%,rgba(53,98,221,.25),rgba(12,12,12,0) 70%)}
#tm-kanban-card{position:absolute;left:170px;top:270px;width:740px;height:960px;border-radius:28px;overflow:hidden;background:#111;
  box-shadow:0 0 0 2px rgba(255,255,255,.08),0 30px 80px rgba(0,0,0,.6)}
#tm-kanban-img{position:absolute;left:0;top:0;width:750px;height:980px;transform-origin:0 0}
""", body="""  <div id="tm-kanban-bg"><div id="tm-kanban-glow"></div></div>
  <div id="tm-kanban-card"><img id="tm-kanban-img" src="assets/tm/kanban.png" alt="Kanban do agente com conversas"/></div>""", js="""
  tl.to("#tm-kanban-bg", { opacity: 1, duration: 0.2 }, 0);
  tl.fromTo("#tm-kanban-card", { opacity: 0, y: 80, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "power2.out" }, 0);
  tl.fromTo("#tm-kanban-img", { x: 0, y: 0, scale: 1 }, { x: -40, y: -140, scale: 1.12, duration: DUR, ease: "none" }, 0);
""" + OUT_ALL.format(id="tm-kanban"))

# 0:48 step by step: audio -> agent -> first conversations.
SCENES["tm-passos"] = dict(title="Passo a passo · do áudio às conversas", dur=3.1, css="""
#tm-passos-head{top:250px;font-size:64px}
.tm-passos-node{position:absolute;top:520px;width:220px;text-align:center;opacity:0}
.tm-passos-ic{width:150px;height:150px;margin:0 auto;border-radius:40px;background:#181818;box-shadow:0 0 0 3px rgba(255,255,255,.12);font-family:'JetBrains Mono';font-weight:800;font-size:70px;line-height:150px}
.tm-passos-node.on .tm-passos-ic{box-shadow:0 0 0 4px #FF0296,0 0 30px rgba(255,2,150,.45)}
.tm-passos-t{margin-top:18px;font-weight:800;font-size:34px;line-height:1.1}
#tm-passos-line{position:absolute;left:250px;top:593px;width:580px;height:6px;border-radius:3px;background:linear-gradient(90deg,#FFC351,#FF4B29,#FF0296,#3562DD);transform-origin:0 50%;transform:scaleX(0)}
""", body="""  <div class="bgdark"><i></i></div>
  <div id="tm-passos-head" class="big">O <span class="grad">PASSO A PASSO</span> INTEIRO</div>
  <div id="tm-passos-line"></div>
  <div id="tm-passos-n0" class="tm-passos-node" style="left:140px"><div class="tm-passos-ic">1</div><div class="tm-passos-t">Áudio</div></div>
  <div id="tm-passos-n1" class="tm-passos-node" style="left:430px"><div class="tm-passos-ic">2</div><div class="tm-passos-t">Agente</div></div>
  <div id="tm-passos-n2" class="tm-passos-node" style="left:720px"><div class="tm-passos-ic">3</div><div class="tm-passos-t">Primeiras conversas</div></div>""", js="""
  tl.fromTo("#tm-passos-head", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.6)" }, Math.max(CL + 0.05, at("passo", 0.43) - 0.1));
  const t0 = at("audio", 1.44), t2 = at("primeiras", 2.44, t0);
  const t1 = (t0 + t2) / 2;
  [t0, t1, t2].forEach((t, k) => {
    tl.fromTo(`#tm-passos-n${k}`, { opacity: 0, y: 30, scale: 0.8 }, { opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(1.8)" }, t - 0.1);
  });
  tl.to("#tm-passos-line", { scaleX: 1, duration: t2 - t0, ease: "none" }, t0);
  tl.set("#tm-passos-n2", { className: "tm-passos-node on" }, t2 + 0.15);
""" + OUT_ALL.format(id="tm-passos"))

# 0:52 call to action arrow.
SCENES["tm-cta"] = dict(title="Chamada · clica aqui embaixo", dur=1.4, css="""
#tm-cta-pill{position:absolute;left:240px;top:1240px;width:600px;height:120px;border-radius:60px;background:linear-gradient(100deg,#FFC351,#FF4B29 35%,#FF0296 65%,#3562DD);
  font-weight:900;font-size:50px;line-height:120px;text-align:center;color:#fff;opacity:0;box-shadow:0 18px 40px rgba(0,0,0,.45)}
#tm-cta-arrow{position:absolute;left:490px;top:1390px;width:100px;height:110px;opacity:0}
#tm-cta-arrow:before{content:"";position:absolute;left:38px;top:0;width:24px;height:64px;border-radius:6px;background:#fff}
#tm-cta-arrow:after{content:"";position:absolute;left:10px;top:56px;border-top:50px solid #fff;border-left:40px solid transparent;border-right:40px solid transparent}
""", body="""  <div id="tm-cta-pill">CLICA AQUI EMBAIXO</div>
  <div id="tm-cta-arrow"></div>""", js="""
  tl.fromTo("#tm-cta-pill", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, 0.05);
  tl.fromTo("#tm-cta-arrow", { opacity: 0, y: -10 }, { opacity: 1, y: 0, duration: 0.2 }, 0.2);
  tl.to("#tm-cta-arrow", { y: 18, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }, 0.4);
""" + OUT_ALL.format(id="tm-cta"))

for sid, s in SCENES.items():
    (OUT / f"{sid}.html").write_text(HEAD.format(id=sid, **s), encoding="utf-8")
    print("wrote", sid)
