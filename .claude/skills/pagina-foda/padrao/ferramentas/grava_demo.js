/*
 * Grava uma demo animada de uma LP (editor que "edita sozinho", campo que se
 * digita, curva que se desenha, faixa de nichos rolando) como sequência de
 * screenshots do elemento em alta densidade, e monta um vídeo com o ffmpeg.
 *
 * Por que não o screencast do puppeteer: ele sai em cerca de 390 px de largura
 * e perde o texto pequeno da demo. Aqui cada quadro é um screenshot do
 * elemento a DPR 3, com o tempo de cada quadro registrado em quadros.json,
 * para medir a duração de cada estado da animação.
 *
 * Uso: node grava_demo.js <url> "<seletor CSS ou texto:Frase visível>" <pasta> <nome>
 *        [--segundos 12] [--fps 10] [--largura 1440] [--celular]
 * Ex.:  node grava_demo.js https://exemplo.com.br/ "texto:Frase que aparece na demo" capturas/demos editor --segundos 15
 *
 * Saída: <pasta>/<nome>/q_0001.png..., quadros.json e <pasta>/<nome>.mp4
 * Requer puppeteer-core, Chrome (CHROME_PATH fora do Mac) e ffmpeg.
 */
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const puppeteer = require('puppeteer-core');

const CHROME = process.env.CHROME_PATH || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'; // fora do Mac: defina CHROME_PATH
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36';
const UA_CEL = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1';

const [url, alvo, pasta, nome] = process.argv.slice(2);
const opt = (k, d) => { const i = process.argv.indexOf(k); return i > -1 ? process.argv[i + 1] : d; };
if (!url || !alvo || !pasta || !nome) {
  console.error('uso: node grava_demo.js <url> "<seletor | texto:Frase>" <pasta> <nome> [--segundos 12] [--fps 10] [--largura 1440] [--celular]');
  process.exit(1);
}
const SEG = parseFloat(opt('--segundos', '12'));
const FPS = parseFloat(opt('--fps', '10'));
const CEL = process.argv.includes('--celular');
const LARG = CEL ? 390 : parseInt(opt('--largura', '1440'), 10);
const dir = path.join(pasta, nome);
fs.mkdirSync(dir, { recursive: true });

(async () => {
  const browser = await puppeteer.launch({ executablePath: CHROME, headless: 'new', args: ['--no-sandbox', '--disable-gpu'] });
  try {
    const page = await browser.newPage();
    await page.setUserAgent(CEL ? UA_CEL : UA);
    await page.setViewport({ width: LARG, height: CEL ? 844 : 900, deviceScaleFactor: 3, isMobile: CEL, hasTouch: CEL });
    await page.goto(url, { waitUntil: 'networkidle2', timeout: 90000 });

    // Acha o elemento: seletor CSS ou o menor bloco que contém o texto.
    let el;
    if (alvo.startsWith('texto:')) {
      const frase = alvo.slice(6);
      const h = await page.evaluateHandle((f) => {
        const todos = [...document.querySelectorAll('section, div, figure, article')]
          .filter((n) => n.innerText && n.innerText.includes(f));
        todos.sort((a, b) => a.innerText.length - b.innerText.length);
        const base = todos[0];
        if (!base) return null;
        let n = base; // sobe até um bloco com altura de demo
        while (n.parentElement && n.getBoundingClientRect().height < 300) n = n.parentElement;
        return n;
      }, frase);
      el = h.asElement();
    } else {
      el = await page.$(alvo);
    }
    if (!el) throw new Error('elemento não encontrado: ' + alvo);

    // Rola até o elemento em passos pequenos, para disparar IntersectionObserver.
    await page.evaluate(async (e) => {
      const alvoY = e.getBoundingClientRect().top + window.scrollY - 80;
      for (let y = window.scrollY; y < alvoY; y += 120) {
        window.scrollTo(0, y); window.dispatchEvent(new Event('scroll'));
        await new Promise((r) => setTimeout(r, 120));
      }
      window.scrollTo(0, alvoY);
    }, el);

    const total = Math.round(SEG * FPS);
    const quadros = [];
    const t0 = Date.now();
    for (let i = 1; i <= total; i++) {
      const arq = path.join(dir, `q_${String(i).padStart(4, '0')}.png`);
      await el.screenshot({ path: arq });
      quadros.push({ quadro: i, ms: Date.now() - t0 });
      const alvoMs = i * (1000 / FPS);
      const falta = alvoMs - (Date.now() - t0);
      if (falta > 0) await new Promise((r) => setTimeout(r, falta));
    }
    const dur = (Date.now() - t0) / 1000;
    const fpsReal = total / dur;
    fs.writeFileSync(path.join(dir, 'quadros.json'), JSON.stringify({ url, alvo, largura: LARG, celular: CEL, segundos: dur, fps_real: fpsReal, quadros }, null, 2));

    // O screenshot é lento em DPR 3: o vídeo usa o fps medido, para o tempo ficar real.
    execFileSync('ffmpeg', ['-y', '-v', 'error', '-framerate', fpsReal.toFixed(3), '-i', path.join(dir, 'q_%04d.png'),
      '-vf', 'scale=trunc(iw/2)*2:trunc(ih/2)*2', '-pix_fmt', 'yuv420p', path.join(pasta, `${nome}.mp4`)]);
    console.log(`ok: ${total} quadros em ${dur.toFixed(1)} s (${fpsReal.toFixed(1)} fps reais) -> ${path.join(pasta, nome + '.mp4')}`);
  } finally {
    await browser.close();
    process.exit(0);
  }
})().catch((e) => { console.error(e.message); process.exit(1); });
