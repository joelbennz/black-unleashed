// Captura quadro a quadro com o Chromium e junta com a narração. Uso: node render.mjs <pasta-da-cena> <saida.mp4> [fps]
import { createRequire } from "module"; import { execFileSync } from "child_process"; import fs from "fs"; import os from "os"; import path from "path"; import url from "url";
const [,, pasta, saida, fpsArg] = process.argv; const fps = +(fpsArg || 30);
let chromium = null;
const AMB = process.env.ESTUDIO_VIDEO_HOME || path.join(os.homedir(), ".estudio-video");      // o ambiente do editor de vídeo já traz o playwright-core
for (const base of [process.env.PW_DIR, path.join(AMB, "node_modules"), process.cwd() + "/node_modules", pasta + "/node_modules"].filter(Boolean)) {
  for (const nome of ["playwright", "playwright-core"]) { try { chromium = createRequire(base + "/")(nome).chromium; break; } catch {} }
  if (chromium) break;
}
if (!chromium) { console.error("Falta o Playwright. Prepare o editor de vídeo (estudio-video/scripts/preparar_ambiente.sh), que instala o playwright-core em ~/.estudio-video, ou aponte PW_DIR para um node_modules que já tenha."); process.exit(2); }
// navegador: PW_EXE ou CHROME_PATH; senão o guardado pelo editor em ~/.estudio-video/navegador.txt; senão o do próprio Playwright
function navegador() {
  if (process.env.PW_EXE) return process.env.PW_EXE;
  if (process.env.CHROME_PATH) return process.env.CHROME_PATH;
  try { const c = fs.readFileSync(path.join(AMB, "navegador.txt"), "utf8").split(/\r?\n/)[0].trim(); if (c && fs.existsSync(c)) return c; } catch {}
  return "";
}
async function abre() {
  const nav = navegador(), o = nav ? { executablePath: nav } : {};
  try { return await chromium.launch(o); } catch (e) { try { return await chromium.launch({ ...o, channel: "chrome" }); } catch { throw e; } }
}
const b = await abre();
const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
await p.goto(url.pathToFileURL(path.join(pasta, "cena.html")).href);
await p.evaluate(() => window.pronto);
const dur = await p.evaluate(() => window.DUR), n = Math.round(dur * fps), q = path.join(pasta, "quadros");
fs.rmSync(q, { recursive: true, force: true }); fs.mkdirSync(q);
const so = process.env.SO_QUADROS ? process.env.SO_QUADROS.split(",").map(Number) : null;
for (let i = 0; i < n; i++) { const t = i / fps; if (so && !so.some(x => Math.abs(x - t) < 1 / fps / 2)) continue;
  await p.evaluate(t => window.render(t), t);
  await p.screenshot({ path: path.join(q, "f" + String(i).padStart(5, "0") + ".jpg"), type: "jpeg", quality: 93 }); }
await b.close();
if (so) { console.log("quadros soltos em", q); process.exit(0); }
execFileSync("ffmpeg", ["-v", "error", "-y", "-framerate", String(fps), "-i", path.join(q, "f%05d.jpg"), "-i", path.join(pasta, "narracao.wav"),
  "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", saida]);
console.log("ok", saida, n, "quadros");
