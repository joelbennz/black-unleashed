// BLACK UNLEASHED · cardápio · teste das prévias em Chrome headless (OPR-82) · código original
// Abre o Cardapio.html em file:// no Chrome headless 1400x1000, SEM flags de autoplay nem de acesso a arquivo (como
// o Arquiteto abre), passa por cada subaba da aba Vídeo, espera 4 s, grava um print e conta, nos cartões visíveis,
// quantos têm prévia de fato pintada (vídeo com quadro, imagem decodificada, peça HTML com conteúdo).
// Confere também que nenhum vídeo da página toca com som.
// Uso (da raiz do cofre): [NORMAL=1] node .claude/skills/cardapio/teste_previas.mjs [pasta-dos-prints] [arquivo.html]
import { spawn } from "node:child_process";
import { mkdirSync, writeFileSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";

const RAIZ = process.cwd();
const HTML = path.resolve(process.argv[3] || path.join(RAIZ, "01-Base/Cardapio/Cardapio.html"));
const OUT = path.resolve(process.argv[2] || path.join(tmpdir(), "cardapio-previas"));
mkdirSync(OUT, { recursive: true });
const CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const PORTA = 9300 + Math.floor(Math.random() * 400);
const perfil = mkdtempSync(path.join(tmpdir(), "cardapio-teste-"));
// NORMAL=1: Chrome com janela (o "Chrome normal"), mesmo teste
const NORMAL = process.env.NORMAL === "1";
const ch = spawn(CHROME, [...(NORMAL ? [] : ["--headless=new"]), `--remote-debugging-port=${PORTA}`, `--user-data-dir=${perfil}`,
  "--no-first-run", "--no-default-browser-check", "--window-size=1400,1000", "--hide-scrollbars", "about:blank"], { stdio: "ignore" });
const espera = (ms) => new Promise((r) => setTimeout(r, ms));

let ws, n = 0;
const pend = new Map();
function cdp(method, params = {}) {
  const id = ++n;
  ws.send(JSON.stringify({ id, method, params }));
  return new Promise((ok, falha) => pend.set(id, { ok, falha }));
}
async function avalia(expr) {
  const r = await cdp("Runtime.evaluate", { expression: expr, awaitPromise: true, returnByValue: true });
  if (r.exceptionDetails) throw new Error(JSON.stringify(r.exceptionDetails).slice(0, 400));
  return r.result.value;
}
async function print(nome) {
  const r = await cdp("Page.captureScreenshot", { format: "png" });
  const f = path.join(OUT, nome);
  writeFileSync(f, Buffer.from(r.data, "base64"));
  return f;
}
// Conta os cartões na tela e quantos têm prévia pintada
const CONTA = `(() => {
  const vis = [...document.querySelectorAll("#grade .tela")].filter((t) => { const r = t.getBoundingClientRect();
    return r.width && r.top < innerHeight && r.bottom > 0; });
  const ruim = [];
  let ok = 0;
  for (const t of vis) {
    const v = t.querySelector("video"), im = t.querySelector("img"), fr = t.querySelector("iframe"), au = t.querySelector(".play");
    let bom = false;
    if (v) bom = v.readyState >= 2 && v.videoWidth > 0;
    else if (fr) { try { bom = !!fr.contentDocument.getElementById("root") || fr.contentDocument.body.children.length > 0; } catch (e) { bom = false; } }
    else if (im) bom = im.complete && im.naturalWidth > 0;
    else if (au) bom = true;
    if (bom) ok++; else ruim.push(t.dataset.codigo + (v ? " (video rs=" + v.readyState + " err=" + (v.error && v.error.code) + ")" : fr ? " (iframe)" : im ? " (img)" : " (nada)"));
  }
  const comSom = [...document.querySelectorAll("video")].filter((v) => !v.paused && !v.muted).length;
  return { cartoes_na_tela: vis.length, com_previa: ok, vazios: ruim.slice(0, 8), videos_com_som: comSom };
})()`;

try {
  let alvo;
  for (let i = 0; i < 50 && !alvo; i++) {
    await espera(200);
    try { alvo = (await (await fetch(`http://127.0.0.1:${PORTA}/json`)).json()).find((t) => t.type === "page"); } catch {}
  }
  if (!alvo) throw new Error("Chrome não abriu");
  ws = new WebSocket(alvo.webSocketDebuggerUrl);
  await new Promise((r) => ws.addEventListener("open", r));
  ws.addEventListener("message", (e) => {
    const m = JSON.parse(e.data);
    if (m.id && pend.has(m.id)) { (m.error ? pend.get(m.id).falha : pend.get(m.id).ok)(m.error || m.result); pend.delete(m.id); }
  });
  await cdp("Page.enable"); await cdp("Runtime.enable");
  await cdp("Emulation.setDeviceMetricsOverride", { width: 1400, height: 1000, deviceScaleFactor: 1, mobile: false });
  await cdp("Page.navigate", { url: "file://" + HTML.split("/").map(encodeURIComponent).join("/") });
  await espera(4000);
  const rel = { abertura: await avalia(CONTA) };
  await print("0-abertura.png");
  const subs = await avalia(`[...document.querySelectorAll("#subabas .subaba")].map((b) => b.firstChild.textContent.trim())`);
  let i = 1;
  for (const s of subs) {
    await avalia(`(() => { const b = [...document.querySelectorAll("#subabas .subaba")].find((b) => b.firstChild.textContent.trim() === ${JSON.stringify(s)});
      b.click(); window.scrollTo(0, 0); })()`);
    await espera(4000);
    // rola até a grade, como quem olha os cartões
    await avalia(`(() => { const g = document.querySelector("#grade"); window.scrollTo(0, g.getBoundingClientRect().top + scrollY - 20); })()`);
    await espera(2500);
    rel[s] = await avalia(CONTA);
    await print(`${i++}-${s.normalize("NFD").replace(/[^\w]+/g, "-").toLowerCase()}.png`);
  }
  writeFileSync(path.join(OUT, "resultado.json"), JSON.stringify(rel, null, 1));
  console.log(JSON.stringify(rel, null, 1));
} finally {
  try { ws && ws.close(); } catch {}
  ch.kill();
}
