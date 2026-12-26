// BLACK UNLEASHED · biblioteca de efeitos · código original
// Peças comuns dos scripts em Node (sem ffmpeg nem PIL): o Chrome local (puppeteer-core) e o sharp que já vêm no
// pacote do hyperframes (npx). Usado pelo ensaio.mjs (mídia de ensaio) e pelo folha.mjs (folha de quadros).
import { createRequire } from "node:module";
import { existsSync, readdirSync, writeFileSync } from "node:fs";
import { homedir } from "node:os";
import { basename, dirname, join } from "node:path";

// Acha o node_modules do hyperframes no cache do npx (rode `npx hyperframes --version` uma vez para baixar).
export function modulosHyperframes() {
  // Mac/Linux: ~/.npm/_npx · Windows: %LOCALAPPDATA%\npm-cache\_npx · ou a pasta que o npm em uso disser
  const bases = [
    process.env.npm_config_cache && join(process.env.npm_config_cache, "_npx"),
    process.env.LOCALAPPDATA && join(process.env.LOCALAPPDATA, "npm-cache", "_npx"),
    join(homedir(), ".npm", "_npx"),
  ].filter(Boolean);
  for (const base of bases) {
    for (const d of existsSync(base) ? readdirSync(base) : []) {
      const nm = join(base, d, "node_modules");
      if (existsSync(join(nm, "hyperframes")) && existsSync(join(nm, "puppeteer-core")) && existsSync(join(nm, "sharp"))) return nm;
    }
  }
  throw new Error("hyperframes não achado no cache do npx: rode `npx hyperframes --version` uma vez");
}

const NM = modulosHyperframes();
const req = createRequire(join(NM, "x.js"));
export const sharp = req("sharp");
export const puppeteer = req("puppeteer-core");

// O Chrome da máquina (o mesmo que o hyperframes usa para o snapshot, ou o Google Chrome instalado).
export function chrome() {
  const candidatos = [
    process.env.FX_CHROME,
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
  ].filter(Boolean);
  const achado = candidatos.find((c) => existsSync(c));
  if (!achado) throw new Error("Chrome não achado: ponha o caminho em FX_CHROME");
  return achado;
}

export async function abre() {
  return puppeteer.launch({ executablePath: chrome(), headless: true, args: ["--allow-file-access-from-files", "--autoplay-policy=no-user-gesture-required"] });
}

// Quadros de um vídeo local (mp4/webm) nos tempos pedidos, como PNG 1080 x 1920 (cobre e corta no centro).
export async function quadrosDoVideo(nav, video, tempos) {
  const pg = await nav.newPage();
  await pg.setViewport({ width: 1080, height: 1920 });
  // A página mora ao lado do vídeo (file:// com file://): o Chrome não abre vídeo local a partir de about:blank.
  const html = join(dirname(video), `.quadros-${process.pid}.html`);
  writeFileSync(html, `<html><body style="margin:0;background:#000"><video id="v" muted playsinline preload="auto" src="${basename(video)}"
    style="width:1080px;height:1920px;object-fit:cover;display:block"></video></body></html>`);
  await pg.goto("file://" + html);
  await pg.evaluate(() => new Promise((ok, erro) => {
    const v = document.getElementById("v");
    if (v.readyState >= 2) return ok();
    v.addEventListener("loadeddata", ok, { once: true });
    v.addEventListener("error", () => erro(new Error("vídeo não abriu")), { once: true });
  }));
  const dur = await pg.evaluate(() => document.getElementById("v").duration);
  const saida = [];
  for (const t of tempos) {
    const alvo = Math.max(0, Math.min(dur - 0.05, t % dur));
    await pg.evaluate((s) => new Promise((ok) => {
      const v = document.getElementById("v");
      v.addEventListener("seeked", () => requestAnimationFrame(() => requestAnimationFrame(ok)), { once: true });
      v.currentTime = s;
    }), alvo);
    saida.push(await pg.screenshot({ type: "png" }));
  }
  await pg.close();
  return saida;
}
