// BLACK UNLEASHED · biblioteca de efeitos · código original
// Folha de quadros de um projeto de peças com alfa (sem ffmpeg nem PIL: Chrome + sharp do pacote do hyperframes).
//   node folha.mjs <projeto> <bruto.mp4> <saida.jpg> [título]
// Para cada cena do cenas.json: 5 quadros (entrada, dois meios, tudo montado, saída) com o `npx hyperframes snapshot`,
// cada um sobre o quadro do bruto daquele instante, com a zona segura (fio branco), a faixa da legenda (vermelho claro),
// a caixa de olhos e boca (vermelho) e o id + tempo. Confere as bordas: o primeiro e o último quadro da cena têm de
// ser 100% transparentes. Imprime PASSOU / FALHOU por cena e grava a folha (jpg leve, até ~2 MB).
import { execFileSync } from "node:child_process";
import { mkdirSync, readFileSync, existsSync } from "node:fs";
import { join, resolve } from "node:path";
import { abre, quadrosDoVideo, sharp } from "./navegador.mjs";

const [projArg, brutoArg, saidaArg, titulo] = process.argv.slice(2);
if (!projArg || !brutoArg || !saidaArg) { console.error("uso: node folha.mjs <projeto> <bruto.mp4> <saida.jpg> [título]"); process.exit(2); }
// <projeto> aceita vários, separados por vírgula (ex.: o encaixe automático e o layout dividido). Projeto cujo nome
// termina em "-area" é o layout dividido: o bruto desce 940 px (a pessoa na metade de baixo), como na montagem.
const PROJS = projArg.split(",").map((p) => resolve(p)), BRUTO = resolve(brutoArg), SAIDA = resolve(saidaArg);
const W = 1080, H = 1920, TW = 216, TH = 384, ROT = 190, TOPO = 64, COLS = 5;
const ZONA = [140, 230, 940, 1530], LEG = [1430, 1580];

const pega = (html, nome) => JSON.parse(new RegExp(`const ${nome} = (.*?);\\n`).exec(html)[1]);

// Momentos: entrada, dois meios, tudo montado (logo antes da saída) e saída em movimento.
function momentos(T, dur) {
  const ts = Object.entries(T).filter(([k, v]) => typeof v === "number" && k !== "sai").map(([, v]) => v).sort((a, b) => a - b);
  const tE = ts[0] ?? 0, tS = typeof T.sai === "number" ? T.sai : dur - 0.6;
  const meios = ts.filter((v) => v > tE + 0.3 && v < tS - 0.4);
  const m1 = meios.length ? meios[Math.floor(meios.length / 3)] + 0.35 : (tE + tS) / 3;
  const m2 = meios.length ? meios[Math.floor((2 * meios.length) / 3)] + 0.35 : (2 * (tE + tS)) / 3;
  const out = [
    ["entrada", tE + 0.15], ["meio", Math.min(m1, tS - 0.5)], ["meio", Math.min(m2, tS - 0.3)], ["montado", tS - 0.08], ["saída", tS + 0.14],
  ].map(([n, t]) => [n, Math.round(Math.max(0, Math.min(dur - 2 / 30, t)) * 1000) / 1000]);
  return out;
}

function snapshot(PROJ, tempos, pasta) {
  mkdirSync(pasta, { recursive: true });
  const r = execFileSync("npx", ["hyperframes", "snapshot", "--at", tempos.map((t) => t.toFixed(3)).join(","), "--no-end", "--output", pasta, "--json"],
    { cwd: PROJ, encoding: "utf8", maxBuffer: 1 << 26, stdio: ["ignore", "pipe", "ignore"] });
  const d = JSON.parse(r.slice(r.indexOf("{")));
  // Na ordem pedida (o snapshot devolve por tempo): o quadro de tempo mais perto de cada tempo pedido.
  return tempos.map((t) => d.frames.reduce((m, f) => (Math.abs(f.time - t) < Math.abs(m.time - t) ? f : m)).path);
}

async function alfaMin(png) {
  const { data } = await sharp(png).ensureAlpha().raw().toBuffer({ resolveWithObject: true });
  let mn = 255;
  for (let i = 3; i < data.length; i += 4) if (data[i] < mn) mn = data[i];
  return mn;
}

async function alfaMax(png) {
  const { data } = await sharp(png).ensureAlpha().raw().toBuffer({ resolveWithObject: true });
  let mx = 0;
  for (let i = 3; i < data.length; i += 4) if (data[i] > mx) mx = data[i];
  return mx;
}

const guias = (P, rotulo) => {
  const ob = (P.rosto || {}).olhos_boca;
  return Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}">
    <rect x="0" y="${LEG[0]}" width="${W}" height="${LEG[1] - LEG[0]}" fill="rgb(255,60,60)" fill-opacity=".16" stroke="rgb(255,90,90)" stroke-opacity=".7" stroke-width="4" stroke-dasharray="18 12"/>
    <rect x="${ZONA[0]}" y="${ZONA[1]}" width="${ZONA[2] - ZONA[0]}" height="${ZONA[3] - ZONA[1]}" fill="none" stroke="white" stroke-opacity=".55" stroke-width="5"/>
    ${ob ? `<rect x="${ob[0]}" y="${ob[1]}" width="${ob[2] - ob[0]}" height="${ob[3] - ob[1]}" fill="none" stroke="rgb(255,70,70)" stroke-opacity=".85" stroke-width="6"/>` : ""}
    <rect x="0" y="0" width="${W}" height="96" fill="black" fill-opacity=".78"/>
    <text x="24" y="66" font-family="Menlo, monospace" font-size="50" fill="white">${rotulo}</text></svg>`);
};

const nav = await abre();
const linhas = [];
let falhou = false;
const DESCE = 940;
const desce = async (png) => sharp({ create: { width: W, height: H, channels: 4, background: { r: 30, g: 30, b: 34, alpha: 1 } } })
  .composite([{ input: await sharp(png).resize(W, H).extract({ left: 0, top: 0, width: W, height: H - DESCE }).png().toBuffer(), left: 0, top: DESCE }]).png().toBuffer();
for (const PROJ of PROJS) {
const modo = PROJ.endsWith("-area") ? "area" : "auto";
const cenas = JSON.parse(readFileSync(join(PROJ, "cenas.json"), "utf8"));
for (const c of cenas) {
  const html = readFileSync(join(PROJ, "compositions", c.id, "index.html"), "utf8");
  const T = pega(html, "T"), P = pega(html, "P"), dur = c.duracao;
  const ms = momentos(T, dur);
  const bordas = [0, dur - 1 / 30];
  const caminhos = snapshot(PROJ, [...bordas, ...ms.map(([, t]) => t)].map((t) => c.inicio + t), join(PROJ, ".hyperframes", "folha", c.id));
  const [b0, b1, ...quadros] = caminhos;
  const a0 = await alfaMax(b0), a1 = await alfaMax(b1);
  // Lote 2: a vinheta-final termina no bg cheio da marca (saida.borda_final = "bg"): o último quadro tem de ser opaco.
  const bgFim = ((P.saida || {}).borda_final) === "bg";
  const ok = a0 === 0 && (bgFim ? (await alfaMin(b1)) === 255 : a1 === 0);
  if (!ok) falhou = true;
  console.log(`  ${c.id} (${c.chave}): bordas ${ok ? "PASSOU" : `FALHOU (alfa ${a0} / ${a1})`}`);
  let fundos = await quadrosDoVideo(nav, BRUTO, ms.map(([, t]) => t));
  if (modo === "area") fundos = await Promise.all(fundos.map(desce));
  const tiles = [];
  for (const [i, [nome, t]] of ms.entries()) {
    const q = await sharp(quadros[i]).ensureAlpha().toBuffer();
    const img = await sharp(fundos[i]).resize(W, H).composite([{ input: q }, { input: guias(P, `${c.id} · ${t.toFixed(2)} s · ${nome}`) }]).png().toBuffer();
    tiles.push(await sharp(img).resize(TW, TH).png().toBuffer());
  }
  linhas.push({ id: c.id, chave: c.chave, modo, ok, bgFim, tiles });
}
}
await nav.close();

const larg = ROT + COLS * TW, alt = TOPO + linhas.length * TH;
const textos = Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${larg}" height="${alt}">
  <text x="16" y="42" font-family="Menlo, monospace" font-size="26" fill="white">${(titulo || "folha").replace(/[<&]/g, "")} · lote ${process.env.FX_LOTE || 1} · zona segura (branco) · legenda (vermelho claro) · olhos e boca (vermelho)</text>
  ${linhas.map((l, i) => `<text x="16" y="${TOPO + i * TH + 40}" font-family="Menlo, monospace" font-size="22" fill="white">${l.chave}</text>
  <text x="16" y="${TOPO + i * TH + 100}" font-family="Menlo, monospace" font-size="17" fill="rgb(200,200,210)">${l.modo === "area" ? "area dividida" : "encaixe auto"}</text>
  <text x="16" y="${TOPO + i * TH + 72}" font-family="Menlo, monospace" font-size="17" fill="${l.ok ? "rgb(120,220,140)" : "rgb(255,110,110)"}">bordas ${l.ok ? (l.bgFim ? "limpa + fim no bg" : "limpas") : "FALHOU"}</text>`).join("")}</svg>`);
const comp = [{ input: textos, left: 0, top: 0 }];
linhas.forEach((l, i) => l.tiles.forEach((tb, j) => comp.push({ input: tb, left: ROT + j * TW, top: TOPO + i * TH })));
mkdirSync(resolve(SAIDA, ".."), { recursive: true });
await sharp({ create: { width: larg, height: alt, channels: 3, background: { r: 18, g: 18, b: 20 } } }).composite(comp).jpeg({ quality: 84, mozjpeg: true }).toFile(SAIDA);
console.log(`✓ folha: ${SAIDA}`);
if (falhou) { console.log("✗ BORDAS FALHOU"); process.exit(1); }
console.log("✓ BORDAS PASSOU: primeiro e último quadro de cada cena transparentes");
