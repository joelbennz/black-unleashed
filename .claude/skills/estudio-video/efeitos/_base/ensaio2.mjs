// BLACK UNLEASHED · biblioteca de efeitos · código original
// Mídia de ensaio do lote 2 (sem ffmpeg): b-roll parado desenhado em HTML e fotografado no Chrome (árvore num campo,
// rua de fim de tarde, mesa de café quente), duas miniaturas neutras para o navegador e um logo de ensaio em SVG.
// Nada de banco de imagem nem API: tudo desenhado aqui. Grava em <saida>/ (fica em _teste/, fora do git).
//   node ensaio2.mjs <saida>
import { mkdirSync, writeFileSync, existsSync } from "node:fs";
import { join, resolve } from "node:path";
import { abre } from "./navegador.mjs";

const [saidaArg] = process.argv.slice(2);
if (!saidaArg) { console.error("uso: node ensaio2.mjs <saida>"); process.exit(2); }
const SAIDA = resolve(saidaArg);
mkdirSync(SAIDA, { recursive: true });
const CORPO = (css, html) => `<html><head><style>*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative}${css}</style></head><body>${html}</body></html>`;

// Árvore num campo (para o frutos-icone): copa larga no terço de cima, tronco no meio.
const copa = Array.from({ length: 34 }, (_, i) => {
  const a = (i / 34) * Math.PI * 2, r = 250 + ((i * 37) % 90);
  const x = 540 + Math.cos(a) * r * 1.15, y = 640 + Math.sin(a) * r * 0.82, s = 230 + ((i * 53) % 120);
  return `<i style="left:${x - s / 2}px;top:${y - s / 2}px;width:${s}px;height:${s}px;background:hsl(${105 + (i % 5) * 6},${38 + (i % 3) * 6}%,${24 + (i % 4) * 4}%)"></i>`;
}).join("");
const ARVORE = CORPO(`body{background:linear-gradient(#bcd7e6 0%,#e9e2c9 52%,#9fae6a 53%,#6f7f45 100%)}
i{position:absolute;border-radius:50%;filter:blur(1px)}
.tr{position:absolute;left:500px;top:820px;width:90px;height:560px;background:linear-gradient(90deg,#4b3423,#6e4d33,#4b3423);border-radius:30px}
.so{position:absolute;left:180px;top:1340px;width:740px;height:90px;border-radius:50%;background:rgba(40,50,20,.35);filter:blur(14px)}
.sol{position:absolute;left:780px;top:170px;width:160px;height:160px;border-radius:50%;background:#fff6d8;box-shadow:0 0 120px 60px rgba(255,240,200,.7)}`,
`<div class="sol"></div><div class="so"></div><div class="tr"></div>${copa}<i style="left:250px;top:400px;width:580px;height:560px;background:hsl(112,36%,27%);filter:blur(3px)"></i>`);

// Rua de fim de tarde (frase-sobre-broll): prédios em silhueta, céu em degradê, luzes.
const predios = Array.from({ length: 11 }, (_, i) => {
  const w = 90 + ((i * 47) % 80), h = 500 + ((i * 131) % 600), x = i * 100 - 20;
  const jan = Array.from({ length: 12 }, (_, k) => `<b style="left:${14 + (k % 3) * 28}px;top:${30 + Math.floor(k / 3) * 60}px;opacity:${(i + k) % 3 ? 0.8 : 0.15}"></b>`).join("");
  return `<i style="left:${x}px;bottom:520px;width:${w}px;height:${h}px">${jan}</i>`;
}).join("");
const RUA = CORPO(`body{background:linear-gradient(#24314f 0%,#8a5a6e 45%,#f2a46b 70%,#2a2530 71%,#1b1a20 100%)}
i{position:absolute;background:#1c1d29}b{position:absolute;width:14px;height:22px;background:#ffd79a}
.rua{position:absolute;left:0;right:0;bottom:0;height:520px;background:linear-gradient(#2e2b33,#141318)}
.f{position:absolute;bottom:${260}px;width:180px;height:8px;background:#e9e3d0;opacity:.6}`,
`${predios}<div class="rua"></div>${[0, 1, 2, 3].map((k) => `<div class="f" style="left:${60 + k * 260}px"></div>`).join("")}`);

// Mesa de café quente (emo): luz âmbar, xícara, janela desfocada.
const QUENTE = CORPO(`body{background:radial-gradient(circle at 70% 25%,#ffd9a0 0%,#c9824a 35%,#5a3220 75%,#2a170f 100%)}
.mesa{position:absolute;left:0;right:0;top:1180px;bottom:0;background:linear-gradient(#7a4a2c,#3b2214)}
.x{position:absolute;left:360px;top:930px;width:300px;height:270px;border-radius:0 0 120px 120px;background:#efe6da;box-shadow:0 30px 60px rgba(0,0,0,.45)}
.a{position:absolute;left:640px;top:990px;width:110px;height:130px;border:26px solid #efe6da;border-left:none;border-radius:0 70px 70px 0}
.v{position:absolute;left:400px;top:800px;width:40px;height:150px;border-radius:20px;background:rgba(255,255,255,.25);filter:blur(16px)}
.j{position:absolute;left:120px;top:160px;width:520px;height:640px;border-radius:12px;background:rgba(255,236,200,.35);filter:blur(30px)}`,
`<div class="j"></div><div class="mesa"></div><div class="v"></div><div class="v" style="left:520px;top:760px"></div><div class="x"></div><div class="a"></div>`);

// Duas miniaturas neutras (resultado de busca do navegador-espiao): anúncio e vídeo de um produto fictício.
const MINI = (fundo, txt, cor) => `<html><head><style>*{margin:0}body{width:640px;height:400px;background:${fundo};font:800 64px/1 Helvetica,Arial,sans-serif;color:${cor};display:flex;align-items:center;justify-content:center;text-align:center;padding:40px}</style></head><body>${txt}</body></html>`;

const nav = await abre();
const foto = async (html, w, h, arq) => {
  const pg = await nav.newPage();
  await pg.setViewport({ width: w, height: h });
  await pg.setContent(html, { waitUntil: "load" });
  writeFileSync(join(SAIDA, arq), await pg.screenshot({ type: "jpeg", quality: 86 }));
  await pg.close();
  console.log("  ✓", arq);
};
if (!existsSync(join(SAIDA, "broll-arvore.jpg"))) await foto(ARVORE, 1080, 1920, "broll-arvore.jpg");
if (!existsSync(join(SAIDA, "broll-rua.jpg"))) await foto(RUA, 1080, 1920, "broll-rua.jpg");
if (!existsSync(join(SAIDA, "broll-quente.jpg"))) await foto(QUENTE, 1080, 1920, "broll-quente.jpg");
if (!existsSync(join(SAIDA, "mini-anuncio.jpg"))) await foto(MINI("linear-gradient(135deg,#ffe3c2,#ffb27a)", "Pão em casa<br>em 4 semanas", "#4a2410"), 640, 400, "mini-anuncio.jpg");
if (!existsSync(join(SAIDA, "mini-video.jpg"))) await foto(MINI("linear-gradient(135deg,#1f3550,#3f6b8f)", "▶ Aula grátis", "#ffffff"), 640, 400, "mini-video.jpg");
await nav.close();
// Logo de ensaio: um monograma neutro (círculo + letra), sem nome de marca real. currentColor = a peça pinta.
writeFileSync(join(SAIDA, "logo-ensaio.svg"), `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 120" width="420" height="120">
<circle cx="60" cy="60" r="50" fill="none" stroke="#ffffff" stroke-width="10"/><path d="M40 85V35h26a16 16 0 010 32H40" fill="none" stroke="#ffffff" stroke-width="10" stroke-linejoin="round"/>
<text x="135" y="80" font-family="Helvetica, Arial, sans-serif" font-weight="800" font-size="58" fill="#ffffff" letter-spacing="2">MARCA</text></svg>`);
console.log("  ✓ logo-ensaio.svg");
