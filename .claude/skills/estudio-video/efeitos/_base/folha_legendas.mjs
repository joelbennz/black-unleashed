// BLACK UNLEASHED · biblioteca de efeitos · código original
// Folha das legendas L1 a L16: 3 quadros por legenda (frase curta, frase longa, palavra-chave) sobre o bruto.
//   node folha_legendas.mjs <projeto> <saida.jpg> [título]
// Cada cena traz em P._folha { bruto, quadros: [[nome, t], ...] } (o _base/teste_legendas.py põe). Para cada cena:
//   1. `npx hyperframes snapshot` nos 3 tempos e nas bordas (primeiro e último quadro);
//   2. cada quadro sobre o quadro do bruto daquele instante (ffmpeg), com a zona segura (fio branco) e a caixa de
//      olhos e boca (vermelho);
//   3. confere: bordas 100% transparentes; nada da legenda sobre olhos e boca (na caixa olhos_boca o quadro montado
//      é igual ao bruto: diferença média < 3 em 255; com o recorte do L4 a pessoa é o próprio bruto, então vale igual).
// Imprime PASSOU / FALHOU por cena e grava a folha (jpg).
import { execFileSync } from "node:child_process";
import { mkdirSync, readFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { sharp } from "./navegador.mjs";

const [projArg, saidaArg, titulo] = process.argv.slice(2);
if (!projArg || !saidaArg) { console.error("uso: node folha_legendas.mjs <projeto> <saida.jpg> [título]"); process.exit(2); }
const PROJ = resolve(projArg), SAIDA = resolve(saidaArg);
const W = 1080, H = 1920, TW = 270, TH = 480, ROT = 250, TOPO = 70;
const ZONA = [140, 230, 940, 1530];
const pega = (html, nome) => JSON.parse(new RegExp(`const ${nome} = (.*?);\\n`).exec(html)[1]);

function snapshot(tempos, pasta) {
  mkdirSync(pasta, { recursive: true });
  const r = execFileSync("npx", ["hyperframes", "snapshot", "--at", tempos.map((t) => t.toFixed(3)).join(","), "--no-end", "--output", pasta, "--json"],
    { cwd: PROJ, encoding: "utf8", maxBuffer: 1 << 26, stdio: ["ignore", "pipe", "ignore"] });
  const d = JSON.parse(r.slice(r.indexOf("{")));
  return tempos.map((t) => d.frames.reduce((m, f) => (Math.abs(f.time - t) < Math.abs(m.time - t) ? f : m)).path);
}
const quadroBruto = (src, t) => execFileSync("ffmpeg", ["-hide_banner", "-loglevel", "error", "-ss", t.toFixed(3), "-i", src, "-frames:v", "1",
  "-vf", `scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H}`, "-f", "image2pipe", "-vcodec", "png", "-"], { maxBuffer: 1 << 26 });
async function alfaMax(png) {
  const { data } = await sharp(png).ensureAlpha().raw().toBuffer({ resolveWithObject: true });
  let mx = 0;
  for (let i = 3; i < data.length; i += 4) if (data[i] > mx) mx = data[i];
  return mx;
}
// diferença média (0 a 255) entre dois PNGs 1080 x 1920 dentro da caixa [x0, y0, x1, y1]
async function difCaixa(a, b, cx) {
  const [x0, y0, x1, y1] = cx.map((v, i) => Math.round(Math.max(0, Math.min(i % 2 ? H : W, v))));
  const ex = { left: x0, top: y0, width: x1 - x0, height: y1 - y0 };
  const A = await sharp(a).extract(ex).removeAlpha().raw().toBuffer(), B = await sharp(b).extract(ex).removeAlpha().raw().toBuffer();
  let s = 0;
  for (let i = 0; i < A.length; i++) s += Math.abs(A[i] - B[i]);
  return s / A.length;
}
const guias = (ob, rotulo) => Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}">
  <rect x="${ZONA[0]}" y="${ZONA[1]}" width="${ZONA[2] - ZONA[0]}" height="${ZONA[3] - ZONA[1]}" fill="none" stroke="white" stroke-opacity=".5" stroke-width="5"/>
  ${ob ? `<rect x="${ob[0]}" y="${ob[1]}" width="${ob[2] - ob[0]}" height="${ob[3] - ob[1]}" fill="none" stroke="rgb(255,70,70)" stroke-opacity=".85" stroke-width="6"/>` : ""}
  <rect x="0" y="0" width="${W}" height="100" fill="black" fill-opacity=".8"/>
  <text x="26" y="68" font-family="Menlo, monospace" font-size="52" fill="white">${rotulo}</text></svg>`);

const cenas = JSON.parse(readFileSync(join(PROJ, "cenas.json"), "utf8"));
const linhas = [];
let falhou = false;
for (const c of cenas) {
  const html = readFileSync(join(PROJ, "compositions", c.id, "index.html"), "utf8");
  const P = pega(html, "P"), dur = c.duracao;
  const { bruto, quadros } = P._folha;
  const ob = (P.rosto || {}).olhos_boca;
  const tempos = [0, dur - 1 / 30, ...quadros.map(([, t]) => t)];
  const [b0, b1, ...qs] = snapshot(tempos.map((t) => c.inicio + t), join(PROJ, ".hyperframes", "folha", c.id));
  const a0 = await alfaMax(b0), a1 = await alfaMax(b1);
  const bordas = a0 === 0 && a1 === 0;
  const tiles = [], difs = [];
  for (const [i, [nome, t]] of quadros.entries()) {
    const fundo = quadroBruto(bruto, t);
    const montado = await sharp(fundo).composite([{ input: await sharp(qs[i]).resize(W, H).ensureAlpha().toBuffer() }]).png().toBuffer();
    if (ob) difs.push(await difCaixa(montado, fundo, ob));
    const img = await sharp(montado).composite([{ input: guias(ob, `${nome} · ${t.toFixed(2)} s`) }]).png().toBuffer();
    tiles.push(await sharp(img).resize(TW, TH).png().toBuffer());
  }
  // com recorte (L4) a cabeça na sobreposição é o recorte do próprio bruto: a diferença é só a compressão do VP9
  const comRecorte = !!(P.midia && P.midia.recorte);
  const boca = difs.every((d) => d < (comRecorte ? 8 : 3));
  if (!bordas || !boca) falhou = true;
  console.log(`  ${c.id} (${c.chave}): bordas ${bordas ? "PASSOU" : `FALHOU (alfa ${a0} / ${a1})`} · olhos e boca ${boca ? "livres" : "FALHOU"} (dif ${difs.map((d) => d.toFixed(1)).join(" / ")})`);
  linhas.push({ id: c.id, chave: c.chave.replace("legendas/", ""), bordas, boca, tiles, queda: !(P.midia && P.midia.recorte) && c.chave.endsWith("peito-e-parede") });
}

const larg = ROT + 3 * TW, alt = TOPO + linhas.length * TH;
const txt = (s) => String(s).replace(/[<&]/g, "");
const textos = Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${larg}" height="${alt}">
  <text x="14" y="30" font-family="Menlo, monospace" font-size="20" fill="white">${txt(titulo || "folha das legendas")}</text>
  <text x="14" y="56" font-family="Menlo, monospace" font-size="15" fill="rgb(190,190,200)">frase curta · frase longa · palavra-chave · zona segura (branco) · olhos e boca (vermelho)</text>
  ${linhas.map((l, i) => `<text x="14" y="${TOPO + i * TH + 34}" font-family="Menlo, monospace" font-size="21" fill="white">${txt(l.id.split("_")[0])}</text>
  <text x="14" y="${TOPO + i * TH + 62}" font-family="Menlo, monospace" font-size="17" fill="white">${txt(l.chave)}</text>
  ${l.queda ? `<text x="14" y="${TOPO + i * TH + 88}" font-family="Menlo, monospace" font-size="15" fill="rgb(255,200,120)">sem recorte: cai p/ L3</text>` : ""}
  <text x="14" y="${TOPO + i * TH + 118}" font-family="Menlo, monospace" font-size="15" fill="${l.bordas ? "rgb(120,220,140)" : "rgb(255,110,110)"}">bordas ${l.bordas ? "limpas" : "FALHOU"}</text>
  <text x="14" y="${TOPO + i * TH + 142}" font-family="Menlo, monospace" font-size="15" fill="${l.boca ? "rgb(120,220,140)" : "rgb(255,110,110)"}">boca ${l.boca ? "livre" : "COBERTA"}</text>`).join("")}</svg>`);
const comp = [{ input: textos, left: 0, top: 0 }];
linhas.forEach((l, i) => l.tiles.forEach((tb, j) => comp.push({ input: tb, left: ROT + j * TW, top: TOPO + i * TH })));
mkdirSync(resolve(SAIDA, ".."), { recursive: true });
await sharp({ create: { width: larg, height: alt, channels: 3, background: { r: 18, g: 18, b: 20 } } }).composite(comp).jpeg({ quality: 86, mozjpeg: true }).toFile(SAIDA);
console.log(`✓ folha: ${SAIDA}`);
if (falhou) { console.log("✗ FOLHA FALHOU (bordas ou boca)"); process.exit(1); }
console.log("✓ PASSOU: bordas limpas e olhos e boca livres em todas");
