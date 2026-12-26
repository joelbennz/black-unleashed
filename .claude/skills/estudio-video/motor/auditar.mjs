#!/usr/bin/env node
/* auditar.mjs · estudio-video
   Abre a composição, percorre o tempo e mede cada texto visível: fora da zona segura e legenda sobre o rosto.
   Mede também peça ou legenda sobre OLHOS ou BOCA: os olhos e a boca de cada trecho (rosto.json, no quadro limpo) são
   levados para a tela com a câmera do instante (posição real da imagem); conta letra, cartão, traço ou imagem visível
   que encoste neles. Cena com "sobre_o_rosto": true no plano (efeito declarado sobre o rosto) fica de fora.
   Uso: node auditar.mjs <render/video.html> <saida.json> [--passo 0.2]
   Roda com o Playwright instalado em ~/.estudio-video (rode a partir dessa pasta). */
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';
import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os';

const [html, out] = process.argv.slice(2);
const passo = +(process.argv.includes('--passo') ? process.argv[process.argv.indexOf('--passo') + 1] : 0.2);
const req = createRequire(path.join(process.cwd(), 'x.js'));
const pw = req('playwright-core');

// navegador do render: CHROME_PATH do ambiente; senão o guardado em ~/.estudio-video/navegador.txt (gravado só com o ok da
// pessoa, ver scripts/navegador_render.sh); senão o navegador próprio do Playwright.
function navegadorRender() {
  if (process.env.CHROME_PATH) return process.env.CHROME_PATH;
  try { const f = path.join(process.env.ESTUDIO_VIDEO_HOME || path.join(os.homedir(), '.estudio-video'), 'navegador.txt');
    const c = fs.readFileSync(f, 'utf8').split(/\r?\n/)[0].trim(); if (c && fs.existsSync(c)) return c; } catch { }
  return '';
}
const lanc = { headless: true, args: ['--allow-file-access-from-files'] }; const nav = navegadorRender(); if (nav) lanc.executablePath = nav; // navegador já instalado (Windows)
const browser = await pw.chromium.launch(lanc);
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
await page.goto(pathToFileURL(path.resolve(html)).href + '?w=1080&h=1920&fps=30');
await page.waitForFunction(() => typeof window.render === 'function' && window.READY !== undefined);
await page.evaluate(() => window.READY);
const { dur, zona, rosto } = await page.evaluate(() => ({ dur: window.DUR, zona: window.PLANO.zona, rosto: window.PLANO.rosto }));

const fora = [], legRosto = [], piores = {}, trilhas = {}, olhosBoca = [];
const PARCIAL_MAX = 0.4;   // na entrada (sobe da máscara) e na saída a palavra fica menos de 0,2 s abaixo de 85%; mais que 0,4 s é defeito
for (let t = 0; t < dur; t += passo) {
  await page.evaluate(t => { window.__t = t; return window.render(t); }, t);
  const r = await page.evaluate(([zona, rosto]) => {
    const vis = el => { let o = 1; for (let e = el; e && e !== document.body; e = e.parentElement) { const s = getComputedStyle(e); if (s.visibility === 'hidden' || s.display === 'none') return 0; o *= +s.opacity; } return o; };
    const achados = [], parciais = [];
    let idx = -1;
    for (const el of document.querySelectorAll('#stage *')) {
      idx++;
      const temTexto = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
      if (!temTexto) continue;
      const o = vis(el); if (o < 0.3) continue;
      // mede as letras, não a caixa do elemento (texto centrado numa caixa larga não está fora)
      let b = null;
      for (const n of el.childNodes) if (n.nodeType === 3 && n.textContent.trim()) { const r = document.createRange(); r.selectNodeContents(n); const q = r.getBoundingClientRect(); b = b ? { left: Math.min(b.left, q.left), top: Math.min(b.top, q.top), right: Math.max(b.right, q.right), bottom: Math.max(b.bottom, q.bottom) } : { left: q.left, top: q.top, right: q.right, bottom: q.bottom }; }
      if (!b || b.right - b.left < 2) continue;
      // recorte das máscaras (overflow escondido): só conta o que de fato aparece
      const inteiro = (b.right - b.left) * (b.bottom - b.top);
      let mascarado = false;
      for (let e = el.parentElement; e && e.id !== 'stage'; e = e.parentElement) {
        if (getComputedStyle(e).overflow === 'visible') continue;
        mascarado = true;
        const m = e.getBoundingClientRect();
        b = { left: Math.max(b.left, m.left), top: Math.max(b.top, m.top), right: Math.min(b.right, m.right), bottom: Math.min(b.bottom, m.bottom) };
      }
      if (b.right - b.left < 2 || b.bottom - b.top < 2) continue;
      // quanto do texto aparece através da máscara (comparado depois com o estado inteiro da mesma palavra)
      const frac = Math.max(0, b.right - b.left) * Math.max(0, b.bottom - b.top) / inteiro;
      if (mascarado) parciais.push({ i: idx, texto: el.textContent.trim().slice(0, 30), frac: +frac.toFixed(3) });
      const tol = 6;
      if (b.left < zona[0] - tol || b.right > zona[2] + tol || b.top < zona[1] - tol || b.bottom > zona[3] + tol)
        achados.push({ texto: el.textContent.trim().slice(0, 40), caixa: [Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom)] });
    }
    // contraste de cada texto contra o fundo mais próximo (degradê: pior cor do degradê) (rubrica de direção)
    const rgb = s => { const m = s.match(/[\d.]+/g); return m ? m.slice(0, 4).map(Number) : [0, 0, 0, 0]; };
    const lum = ([r, g, b]) => { const f = c => { c /= 255; return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
    const razao = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
    const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
    const fundoDe = el => { for (let e = el; e; e = e.parentElement) { const c = rgb(getComputedStyle(e).backgroundColor); if (c.length > 3 ? c[3] > 0.5 : (c[0] + c[1] + c[2]) > 0 || getComputedStyle(e).backgroundColor === 'rgb(0, 0, 0)') { if (!(c.length > 3 && c[3] === 0)) return c; } } return hex(window.PLANO.marca.fundo); };
    const contrastes = [];
    for (const el of document.querySelectorAll('#stage *')) {
      const temTexto = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
      if (!temTexto || vis(el) < 0.6) continue;
      const cs = getComputedStyle(el), fs = parseFloat(cs.fontSize), grande = fs >= 24 && +cs.fontWeight >= 700 || fs >= 32;
      const g = el.closest('.g');
      const cores = g ? window.PLANO.marca.degrade.map(hex) : [rgb(cs.color)];
      const fundo = fundoDe(el);
      const r = Math.min(...cores.map(c => razao(c, fundo)));
      contrastes.push({ texto: el.textContent.trim().slice(0, 30), razao: +r.toFixed(2), minimo: grande ? 3 : 4.5 });
    }
    // peça ou legenda sobre olhos ou boca
    const P = window.PLANO, cobre = [];
    const rr = (P.rostos || []).find(r => window.__t >= r.de - 1e-3 && window.__t < r.ate);
    const img = document.querySelector('#stage > .abs > img');
    if (rr && rr.olhos_boca && img && getComputedStyle(img.parentElement).visibility !== 'hidden') {
      const ri = img.getBoundingClientRect(), rv = img.parentElement.getBoundingClientRect(), k = ri.width / 1080, ob = rr.olhos_boca;
      const f = [Math.max(ri.left + ob[0] * k, rv.left), Math.max(ri.top + ob[1] * k, rv.top), Math.min(ri.left + ob[2] * k, rv.right), Math.min(ri.top + ob[3] * k, rv.bottom)];
      if (f[2] - f[0] > 5 && f[3] - f[1] > 5) {
        const camadas = [...document.querySelectorAll('#stage > .lay')][1];
        const alvos = [];
        [...camadas.children].forEach((lay, n) => { const c = P.cenas[n]; if (c && !c.sobre_o_rosto) lay.querySelectorAll('*').forEach(el => alvos.push([el, `cena ${n + 1} (${c.tipo})`])); });
        const lg = document.getElementById('leg'); if (lg) lg.querySelectorAll('span').forEach(el => alvos.push([el, 'legenda']));
        for (const [el, quem] of alvos) {
          if (vis(el) < 0.3) continue;
          const cs = getComputedStyle(el), caixas = [];
          for (const n of el.childNodes) if (n.nodeType === 3 && n.textContent.trim()) { const rg = document.createRange(); rg.selectNodeContents(n); caixas.push(rg.getBoundingClientRect()); }
          const fundo = cs.backgroundColor !== 'rgba(0, 0, 0, 0)' || cs.backgroundImage !== 'none' || (cs.borderTopWidth !== '0px' && cs.borderTopStyle !== 'none');
          const traco = el.tagName === 'path' && el.getAttribute('stroke-opacity') !== '0';
          if (fundo || traco || el.tagName === 'IMG') caixas.push(el.getBoundingClientRect());
          for (let b of caixas) {
            if (b.width >= 1070 && b.height >= 1900) continue;        // fundo de tela cheia (a pessoa não aparece)
            for (let e = el.parentElement; e && e.id !== 'stage'; e = e.parentElement) {
              if (getComputedStyle(e).overflow === 'visible') continue;
              const m = e.getBoundingClientRect();
              b = { left: Math.max(b.left, m.left), top: Math.max(b.top, m.top), right: Math.min(b.right, m.right), bottom: Math.min(b.bottom, m.bottom) };
            }
            const w = Math.min(b.right, f[2]) - Math.max(b.left, f[0]), h = Math.min(b.bottom, f[3]) - Math.max(b.top, f[1]);
            if (w > 8 && h > 8) cobre.push(`${quem}: ${(el.textContent || el.tagName).trim().slice(0, 24)}`);
          }
        }
      }
    }
    const leg = document.getElementById('leg'); let sobre = 0;
    if (leg && vis(leg) > 0.3) { const b = leg.getBoundingClientRect(); const yi = Math.max(b.top, rosto[1] + rosto[3] * 0.15), yf = Math.min(b.bottom, rosto[1] + rosto[3] * 0.85); sobre = Math.max(0, yf - yi) / b.height; }
    return { achados, sobre, contrastes, parciais, cobre: [...new Set(cobre)] };
  }, [zona, rosto]);
  for (const p of r.parciais) (trilhas[p.i] ||= []).push({ t: +t.toFixed(2), texto: p.texto, frac: p.frac });
  if (r.achados.length) fora.push({ t: +t.toFixed(2), itens: r.achados });
  if (r.sobre > 0.3) legRosto.push(+t.toFixed(2));
  if (r.cobre.length) olhosBoca.push({ t: +t.toFixed(2), pecas: r.cobre });
  for (const c of r.contrastes) if (!piores[c.texto] || c.razao < piores[c.texto].razao) piores[c.texto] = { ...c, t: +t.toFixed(2) };
}
await browser.close();
// texto parcial fora da animação: o mesmo texto aparecendo só em parte (menos de 85% do seu estado inteiro, que é o
// máximo que ele mostrou no vídeo) em instantes seguidos por mais de PARCIAL_MAX
const parcial = [];
for (const todos of Object.values(trilhas)) {
  const cheio = Math.max(...todos.map(x => x.frac));
  const tr = todos.filter(x => x.frac < 0.85 * cheio);
  let ini = 0;
  for (let k = 1; k <= tr.length; k++) {
    if (k < tr.length && tr[k].t - tr[k - 1].t <= passo * 1.5) continue;
    const de = tr[ini].t, ate = tr[k - 1].t;
    if (ate - de >= PARCIAL_MAX) parcial.push({ texto: tr[ini].texto, de, ate, frac: tr[ini].frac });
    ini = k;
  }
}
fs.writeFileSync(out, JSON.stringify({ dur, passo, fora_da_zona: fora, legenda_sobre_o_rosto: legRosto, olhos_boca_cobertos: olhosBoca, contraste: Object.values(piores), texto_parcial: parcial }, null, 1));
console.log(`  auditoria: ${fora.length} instante(s) com texto fora da zona segura, ${legRosto.length} com legenda sobre o rosto, ${olhosBoca.length} com olhos ou boca cobertos, ${parcial.length} texto(s) parcial(is) fora da animação`);
