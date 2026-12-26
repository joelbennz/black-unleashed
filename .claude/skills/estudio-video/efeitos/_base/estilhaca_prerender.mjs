// BLACK UNLEASHED · biblioteca de efeitos · código original
// Pré-render do quadro-estilhaca (ESPEC §35): three.js (MIT, terceiros/three/, servido de uma porta local, sem rede)
// com o vídeo como textura num plano partido em peças. Cada quadro é função só do tempo e da semente: duas rodadas
// dão os mesmos quadros. Sai um .webm VP9 com alfa, do tamanho da cena inteira (transparente fora da janela
// racha -> última peça sai do quadro), que o efeito.html põe por cima do bruto.
//
//   node estilhaca_prerender.mjs --params <cena>.json --marca <marca.json> --saida <pasta> [--semente 35]
//
// Lê da cena: duracao, T.racha, T.soco, rosto.caixa [x,y,w,h], trilha_rosto [[t,cx,cy,w],...] (tempo DA CENA),
// midia.bruto {src, de}, e opcionais pecas (padrão 22), impacto [x,y], ritmo. Da marca: cores.destaque.
// Grava <saida>/estilhaco.webm e <saida>/estilhaco.json (fim do estilhaço, nº de peças).
import { spawnSync } from "node:child_process";
import http from "node:http";
import { copyFileSync, createReadStream, existsSync, mkdirSync, readFileSync, readdirSync, rmSync, statSync, writeFileSync } from "node:fs";
import { dirname, join, resolve, extname } from "node:path";
import { fileURLToPath } from "node:url";
import { abre } from "./navegador.mjs";

const AQUI = dirname(fileURLToPath(import.meta.url));
const THREE_DIR = resolve(AQUI, "..", "..", "terceiros", "three");
const arg = (k, d) => { const i = process.argv.indexOf("--" + k); return i > 0 ? process.argv[i + 1] : d; };
const PARAMS = JSON.parse(readFileSync(resolve(arg("params")), "utf8"));
const MARCA = JSON.parse(readFileSync(resolve(arg("marca")), "utf8"));
const SAIDA = resolve(arg("saida"));
const SEMENTE = parseInt(arg("semente", String(PARAMS.semente ?? 35)), 10);
const FPS = 30, W = 1080, H = 1920;
const ANTES = 2 / FPS;                                  // mesma folga do FX.nP: até 2 quadros antes da palavra

const dur = PARAMS.duracao, T = PARAMS.T || {};
if (T.racha == null || T.soco == null) throw new Error("quadro-estilhaca: faltam T.racha e T.soco");
const tR = Math.max(0, T.racha - ANTES), tS = Math.max(0, T.soco - ANTES);
if (tS - tR < 0.5) console.warn(`⚠ quadro-estilhaca: só ${(tS - tR).toFixed(2)} s entre a rachadura e o soco (a rachadura precisa ser vista: não entra)`);
const caixa = PARAMS.rosto?.caixa;
if (!caixa) throw new Error("quadro-estilhaca: sem rosto.caixa");
const bruto = PARAMS.midia?.bruto;
const brutoSrc = typeof bruto === "string" ? bruto : bruto.src, de = (bruto && bruto.de) || 0;

const trab = join(SAIDA, "_estilhaca_trabalho");
rmSync(trab, { recursive: true, force: true });
mkdirSync(join(trab, "fonte"), { recursive: true });
mkdirSync(join(trab, "quadros"), { recursive: true });

// ---------- quadros do bruto na janela (mesmo enquadramento que o montador usa: cobre e corta, 30 q/s) ----------
const N = Math.round(dur * FPS);
const n0 = Math.round(tR * FPS);
const nMax = Math.min(N - 1, Math.round((tS + 1.7) * FPS));
const ff = (a) => { const r = spawnSync("ffmpeg", ["-hide_banner", "-loglevel", "error", "-y", ...a], { encoding: "utf8" }); if (r.status) throw new Error("ffmpeg: " + r.stderr.slice(-400)); };
ff(["-ss", String(de + n0 / FPS), "-i", resolve(brutoSrc), "-frames:v", String(nMax - n0 + 1), "-an",
  "-vf", `scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},fps=${FPS}`, join(trab, "fonte", "f%04d.png")]);
const nFonte = readdirSync(join(trab, "fonte")).length;

// ---------- servidor local (página + three + quadros): nada de rede ----------
const PAGINA = readFileSync(join(AQUI, "estilhaca_pagina.html"), "utf8");
const TIPOS = { ".js": "text/javascript", ".png": "image/png", ".html": "text/html" };
const srv = http.createServer((req, res) => {
  const u = decodeURIComponent(req.url.split("?")[0]);
  if (u === "/") { res.writeHead(200, { "content-type": "text/html" }); return res.end(PAGINA); }
  const base = u.startsWith("/three/") ? [THREE_DIR, u.slice(7)] : u.startsWith("/fonte/") ? [join(trab, "fonte"), u.slice(7)] : null;
  const p = base && join(base[0], base[1]);
  if (!p || !p.startsWith(base[0]) || !existsSync(p)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "content-type": TIPOS[extname(p)] || "application/octet-stream" });
  createReadStream(p).pipe(res);
});
await new Promise((ok) => srv.listen(0, "127.0.0.1", ok));
const porta = srv.address().port;

const nav = await abre();
const pg = await nav.newPage();
await pg.setViewport({ width: W, height: H, deviceScaleFactor: 1 });
pg.on("pageerror", (e) => console.error("página:", e.message));
pg.on("console", (m) => { if (m.type() === "error" || m.type() === "warning") console.error("página:", m.text()); });
await pg.goto(`http://127.0.0.1:${porta}/`);

const [bx, by, bw, bh] = caixa;
const cfg = {
  semente: SEMENTE, destaque: MARCA.cores.destaque, pecas: PARAMS.pecas || 22,
  face: { cx: bx + bw / 2, cy: by + bh / 2, r: 0.72 * Math.max(bw, bh) },
  impacto: PARAMS.impacto || null, tR, tS, trilha: PARAMS.trilha_rosto || [], ritmo: PARAMS.ritmo || {},
};
const info = await pg.evaluate((c) => window.prepara(c), cfg);
// janela do estilhaço: da rachadura até a última peça sair do quadro (calculado pela mesma simulação)
const nFim = Math.min(nMax, Math.ceil((info.fim + 2 / FPS) * FPS));
if (info.fim + 2 / FPS > dur) console.warn(`⚠ quadro-estilhaca: as peças só saem do quadro em ${info.fim.toFixed(2)} s e a cena acaba em ${dur} s`);

const quadros = join(trab, "quadros");
const nome = (n) => join(quadros, `q${String(n).padStart(5, "0")}.png`);
const b64 = (d) => Buffer.from(d.slice(d.indexOf(",") + 1), "base64");
const vazio = b64(await pg.evaluate(() => window.vazio()));
for (let n = 0; n < N; n++) {
  if (n < n0 || n > nFim) { writeFileSync(nome(n), vazio); continue; }
  const idx = Math.min(nFonte, n - n0 + 1);
  const png = await pg.evaluate((t, url) => window.quadro(t, url), n / FPS, `/fonte/f${String(idx).padStart(4, "0")}.png`);
  writeFileSync(nome(n), b64(png));
}
await nav.close();
srv.close();

mkdirSync(SAIDA, { recursive: true });
ff(["-framerate", String(FPS), "-i", join(quadros, "q%05d.png"), "-an", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p",
  "-b:v", "0", "-crf", "10", "-auto-alt-ref", "0", "-g", "30", "-r", String(FPS), join(SAIDA, "estilhaco.webm")]);
writeFileSync(join(SAIDA, "estilhaco.json"), JSON.stringify({ racha: tR, soco: tS, fim: +info.fim.toFixed(3), pecas: info.pecas, semente: SEMENTE }, null, 2));
if (!process.env.FX_GUARDA_QUADROS) rmSync(trab, { recursive: true, force: true });
console.log(`✓ ${join(SAIDA, "estilhaco.webm")} · ${info.pecas} peças · estilhaço de ${tR.toFixed(2)} a ${info.fim.toFixed(2)} s`);
