/* Origem: projeto "HyperFrames · animado" (21/10/2027), feito com o kit Motion Studio de Augusto Fonte (MIT).
   Separado em sistema / telas / fechamento para virar o pipeline do formato animado da estudio-video. */
/* FECHAMENTO: marca a última cena, init (ajusta títulos à largura segura), render (push-in, brilhos, grão) e boot.
   Carregado depois do telas.js. Usa DUR, definido no telas.js. */
SC[SC.length - 1].last = true;
M.cue(0.05, 'swell', { len: 0.3 });

/* 5) INIT: ajusta títulos à largura segura */
const grain = M.grain(root, { opacity: 0.025 });
async function init() {
  for (const f of FIT) {
    if (f.text != null) f.box.textContent = f.text;
    let w = 0;
    if (f.raw) w = f.box.scrollWidth;
    else if (f.text != null) { const r = document.createRange(); r.selectNodeContents(f.box); w = r.getBoundingClientRect().width / (M.W / 1080); }
    else f.box.querySelectorAll('.ln').forEach(ln => { const s = ln.querySelectorAll('.wm'); if (!s.length) return; const a = s[0].getBoundingClientRect(), b = s[s.length - 1].getBoundingClientRect(); w = Math.max(w, (b.right - a.left) / (M.W / 1080)); });
    if (w > f.maxW) f.box.style.fontSize = (f.size * f.maxW / w) + 'px';
    if (f.text != null && !f.keep) f.box.textContent = '';
  }
}

/* 6) RENDER: função pura de t */
const glowPos = i => [[M.hash(i, 1, 5) * 500 - 100, M.hash(i, 2, 5) * 500], [700 + M.hash(i, 3, 5) * 450, 1300 + M.hash(i, 4, 5) * 500]];
function render(t) {
  grain.update(t);
  let cur = 0;
  SC.forEach((s, i) => {
    const on = t >= s.a && (s.last ? t <= s.b : t < s.b);
    M.show(s.L, on);
    if (!on) return;
    cur = i;
    const lt = t - s.a, d = s.b - s.a;
    const push = 1.06 - 0.06 * E.outExpo(M.seg(lt, 0, 0.35)) + 0.035 * (lt / d);
    s.L.style.transform = `scale(${push})`;
    s.U.forEach(f => f(t));
  });
  const k = E.inOutCubic(M.seg(t - SC[cur].a, 0, 0.6)), A = glowPos(Math.max(0, cur - 1)), B = glowPos(cur);
  const dr = M.drift(t, 40, 0.2);
  glowA.style.transform = `translate(${M.lerp(A[0][0], B[0][0], k) + dr.x}px,${M.lerp(A[0][1], B[0][1], k) + dr.y}px)`;
  glowB.style.transform = `translate(${M.lerp(A[1][0], B[1][0], k) - dr.x}px,${M.lerp(A[1][1], B[1][1], k) - dr.y}px)`;
}
M.boot(render, { dur: DUR, init });
