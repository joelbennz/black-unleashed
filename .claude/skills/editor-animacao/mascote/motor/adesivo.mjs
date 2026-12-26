// Transforma cada pose em "adesivo": contorno branco grosso, sombra suave, um pouco mais de brilho e cor.
// Uso: node adesivo.mjs <pasta-das-poses> <pasta-de-saida> [contorno=5] [brilho=1.07] [saturacao=1.2]
// Fica gravado no PNG (mesmo tamanho do original) porque aplicar o filtro a cada quadro deixa o render 50x mais lento.
import { createRequire } from "module"; import fs from "fs"; import os from "os"; import path from "path";
const [,, ent, sai, rA, bA, sA] = process.argv; const r = +(rA || 5), br = +(bA || 1.07), sat = +(sA || 1.2);
let chromium = null;
const AMB = process.env.ESTUDIO_VIDEO_HOME || path.join(os.homedir(), ".estudio-video");      // o ambiente do editor de vídeo já traz o playwright-core
for (const base of [process.env.PW_DIR, path.join(AMB, "node_modules"), process.cwd() + "/node_modules"].filter(Boolean)) {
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
fs.mkdirSync(sai, { recursive: true });
const b = await abre();
const v = `drop-shadow(${r}px 0 0 #fff) drop-shadow(-${r}px 0 0 #fff) drop-shadow(0 ${r}px 0 #fff) drop-shadow(0 -${r}px 0 #fff) `;
const filtro = `brightness(${br}) saturate(${sat}) ` + v + v + "drop-shadow(0 16px 10px rgba(0,0,0,.26))";
for (const f of fs.readdirSync(ent).filter(x => x.endsWith(".png")).sort()) {
  const dados = fs.readFileSync(path.join(ent, f)), W = dados.readUInt32BE(16), H = dados.readUInt32BE(20), m = 2 * r + 26, k = (H - 2 * m) / H;
  const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  await p.setContent(`<html><body style="margin:0;background:transparent"><img id="i" src="data:image/png;base64,${dados.toString("base64")}" style="position:absolute;left:${(W - W * k) / 2}px;top:${m * .6}px;width:${W * k}px;height:${H * k}px;filter:${filtro}"></body></html>`);
  await p.evaluate(() => document.getElementById("i").decode());
  await p.screenshot({ path: path.join(sai, f), omitBackground: true, type: "png" });
  await p.close(); console.log("ok", f);
}
await b.close();
