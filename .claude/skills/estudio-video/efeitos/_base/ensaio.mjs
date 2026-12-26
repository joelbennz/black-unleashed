// BLACK UNLEASHED · biblioteca de efeitos · código original
// Mídia de ensaio do lote 1 (sem ffmpeg): um print e uma página longa de um produto fictício e neutro, fotografados
// no Chrome, e 6 quadros do bruto de ensaio. Tudo em <saida>/ (fica em _teste/, fora do git). O print e a página são
// capturas de tela de verdade de páginas HTML neutras, para a peça ser provada com imagem real, nunca com desenho.
//   node ensaio.mjs <bruto.mp4> <saida>
import { copyFileSync, mkdirSync, writeFileSync, existsSync } from "node:fs";
import { join, resolve } from "node:path";
import { abre, quadrosDoVideo, sharp } from "./navegador.mjs";

const [bruto, saidaArg] = process.argv.slice(2);
if (!bruto || !saidaArg) { console.error("uso: node ensaio.mjs <bruto.mp4> <saida>"); process.exit(2); }
const SAIDA = resolve(saidaArg);
mkdirSync(SAIDA, { recursive: true });

const ESTILO = `*{margin:0;box-sizing:border-box}body{font-family:-apple-system,Helvetica,Arial,sans-serif;color:#1d2330;background:#f3f5f9}`;
// Print: painel de vendas de uma loja fictícia. As caixas batem com o parametros.json do print-real:
// faturamento [60,300,960,230], vendas [60,600,470,210], contato a cobrir [60,1180,600,60].
const PRINT = `<html><head><style>${ESTILO}
.top{height:120px;background:#fff;border-bottom:1px solid #dde2ea;display:flex;align-items:center;padding:0 60px;gap:20px;font-size:34px;font-weight:700}
.top i{width:56px;height:56px;border-radius:14px;background:#2f6fed;display:block}
h1{position:absolute;left:60px;top:170px;font-size:44px}
.sub{position:absolute;left:60px;top:232px;font-size:26px;color:#6b7385}
.c{position:absolute;background:#fff;border:1px solid #dde2ea;border-radius:18px;padding:30px 34px}
.c small{display:block;font-size:26px;color:#6b7385}.c b{display:block;margin-top:14px;font-size:86px;letter-spacing:-2px}
.c em{font-style:normal;font-size:26px;color:#1f9d55;font-weight:700}
.g{position:absolute;left:60px;top:860px;width:960px;height:280px;background:#fff;border:1px solid #dde2ea;border-radius:18px;display:flex;align-items:flex-end;gap:18px;padding:30px}
.g i{flex:1;background:#2f6fed;border-radius:8px 8px 0 0;opacity:.85}
.ct{position:absolute;left:60px;top:1180px;width:600px;height:60px;font-size:28px;color:#6b7385;display:flex;align-items:center}
</style></head><body style="width:1080px;height:1350px;position:relative">
<div class="top"><i></i>Painel da loja</div>
<h1>Resumo de outubro</h1><div class="sub">atualizado hoje, 18:42</div>
<div class="c" style="left:60px;top:300px;width:960px;height:230px"><small>Faturamento do mês</small><b>R$ 48.320,00</b><em>▲ 32% sobre setembro</em></div>
<div class="c" style="left:60px;top:600px;width:470px;height:210px"><small>Vendas</small><b>162</b><em>▲ 41</em></div>
<div class="c" style="left:550px;top:600px;width:470px;height:210px"><small>Ticket médio</small><b>R$ 298</b></div>
<div class="g">${[38, 52, 44, 61, 58, 70, 66, 82, 77, 90, 96, 100].map((h) => `<i style="height:${h * 2.1}px"></i>`).join("")}</div>
<div class="ct">contato: maria.souza@exemplo.com · (11) 9 9999-0000</div>
</body></html>`;
// Página longa de um curso fictício (4 dobras: promessa, prova, pacote, preço).
const DOBRA = (fundo, html) => `<section style="height:900px;padding:110px 80px;background:${fundo};position:relative">${html}</section>`;
const PAGINA = `<html><head><style>${ESTILO}h2{font-size:92px;line-height:1;letter-spacing:-3px}p{font-size:40px;line-height:1.3;margin-top:30px;color:#4a5265}
.bt{display:inline-block;margin-top:50px;padding:34px 60px;border-radius:999px;background:#e8572a;color:#fff;font-size:40px;font-weight:800}
.q{display:flex;gap:30px;margin-top:50px}.q div{flex:1;background:#fff;border-radius:24px;padding:34px;font-size:34px;line-height:1.3;box-shadow:0 10px 30px rgba(0,0,0,.08)}
.li{margin-top:34px;font-size:44px;font-weight:700}.li span{color:#e8572a;margin-right:20px}</style></head><body style="width:1080px">
${DOBRA("#fff7ef", `<div style="font-size:30px;font-weight:700;color:#e8572a;letter-spacing:4px">CURSO DE EXEMPLO</div><h2 style="margin-top:30px">Aprenda a fazer pão de fermentação natural em 4 fins de semana</h2><p>Do primeiro fermento ao pão de casca crocante, sem máquina e sem curso caro.</p><div class="bt">Quero aprender</div>`)}
${DOBRA("#ffffff", `<h2>Quem já fez</h2><div class="q"><div>“No segundo fim de semana o pão já saiu bonito.”<br><b>Ana, Recife</b></div><div>“Vendo 30 pães por semana no bairro.”<br><b>Rui, Curitiba</b></div></div><p>1.240 alunos · nota 4,9</p>`)}
${DOBRA("#f4f1ea", `<h2>O que vem no pacote</h2><div class="li"><span>✓</span>12 aulas curtas</div><div class="li"><span>✓</span>Planilha de fermentação</div><div class="li"><span>✓</span>Grupo de dúvidas</div><div class="li"><span>✓</span>Certificado</div>`)}
${DOBRA("#1d2330", `<h2 style="color:#fff">Hoje</h2><div style="margin-top:40px;font-size:150px;font-weight:800;color:#ffb347">12x R$ 19,70</div><p style="color:#c9cede">ou R$ 197 à vista</p><div class="bt">Garantir minha vaga</div>`)}
</body></html>`;

const nav = await abre();
const foto = async (html, w, h, arq) => {
  const pg = await nav.newPage();
  await pg.setViewport({ width: w, height: h });
  await pg.setContent(html, { waitUntil: "load" });
  writeFileSync(join(SAIDA, arq), await pg.screenshot({ type: "png", fullPage: true }));
  await pg.close();
  console.log("  ✓", arq);
};
await foto(PRINT, 1080, 1350, "print-ensaio.png");
await foto(PAGINA, 1080, 1200, "pagina-ensaio.png");
if (!existsSync(bruto)) throw new Error("bruto não achado: " + bruto);
// Cópia do bruto ao lado da mídia de ensaio (a página que tira os quadros mora ao lado do vídeo; nada se grava na origem).
const copia = join(SAIDA, "bruto-ensaio.mp4");
if (!existsSync(copia)) copyFileSync(resolve(bruto), copia);
const qs = await quadrosDoVideo(nav, copia, [0.6, 2.2, 3.8, 5.6, 7.4, 9.8]);
for (const [i, b] of qs.entries()) {
  await sharp(b).resize(540, 960).jpeg({ quality: 82 }).toFile(join(SAIDA, `quadro-${i + 1}.jpg`));
  console.log("  ✓", `quadro-${i + 1}.jpg`);
}
await nav.close();
