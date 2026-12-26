/**
 * Captura uma página (LP, página de VSL, captura, checkout) para estudo ou
 * para conferir a sua própria página: print de página inteira no celular e no
 * desktop, copy em Markdown na ordem da página (marcando o que está escondido
 * até o botão da VSL), texto bruto e um inventário de links, botões, player,
 * pixels e sinais de SEO (robots, canonical, og:image).
 *
 * Por que rolar antes do print: seção com lazy-load ou animação por
 * IntersectionObserver só aparece quando entra na tela. Sem rolar, o print
 * sai com buraco branco.
 *
 * Por que ler também o que está oculto: em páginas de VSL o bloco de oferta
 * fica display:none até o segundo programado do vídeo. innerText não vê esse
 * bloco; aqui ele entra marcado como [OCULTO ATE O CTA]. Nada é clicado,
 * preenchido ou enviado.
 *
 * Uso:
 *   node captura_pagina.js <url> <pasta_saida> <nome> [--so-mobile] [--so-copy] [--sem-js]
 *
 *   --so-mobile  só o celular (390 px)
 *   --so-copy    reextrai copy e meta sem tirar print
 *   --sem-js     carrega a página com o JavaScript dela desligado. Mostra o que
 *                um robô que não executa JavaScript lê (útil para SEO: se a
 *                copy some aqui, o robô de busca e o de IA podem não ver).
 *
 * Saída em <pasta_saida>: <nome>_mobile.png, <nome>_mobile_dobra.png,
 * <nome>_desktop.png, <nome>_copy.md, <nome>_texto.txt, <nome>_meta.json
 * (e versões "_revelada" quando há muito conteúdo oculto).
 *
 * Requer: Node 18+, puppeteer-core (npm i puppeteer-core) e Google Chrome.
 * Fora do Mac, defina CHROME_PATH com o caminho do Chrome.
 *
 * Respeite o site: se a página tiver proteção contra automação ou contra
 * cópia, o script não tenta contornar. Estude pelo navegador normal.
 */
const fs = require('fs');
const path = require('path');
const puppeteer = require('puppeteer-core');

const CHROME = process.env.CHROME_PATH || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const UA_MOB = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1';
const UA_DESK = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36';
const [url, saida, nome] = process.argv.slice(2).filter(a => !a.startsWith('--'));
const SO_MOBILE = process.argv.includes('--so-mobile');
const SO_COPY = process.argv.includes('--so-copy');
const SEM_JS = process.argv.includes('--sem-js');
const sleep = ms => new Promise(r => setTimeout(r, ms));

if (!url || !saida || !nome) {
  console.error('uso: node captura_pagina.js <url> <pasta_saida> <nome> [--so-mobile] [--so-copy] [--sem-js]');
  process.exit(1);
}

async function rolaTudo(page) {
  if (SEM_JS) return; // sem JavaScript o evaluate com timer não roda
  await page.evaluate(async () => {
    const espera = ms => new Promise(r => setTimeout(r, ms));
    let y = 0;
    while (y < document.body.scrollHeight && y < 80000) {
      window.scrollBy(0, 500);
      window.dispatchEvent(new Event('scroll'));
      y += 500;
      await espera(110);
    }
    window.scrollTo(0, 0);
    await espera(800);
  });
  await sleep(2000);
}

// Mostra, só na sua cópia local, o que o player esconderia até o pitch
// (.esconder e afins). Popup, modal e aviso de cookie ficam como estão.
async function revela(page) {
  const n = await page.evaluate(() => {
    let k = 0;
    const mostra = el => {
      if (/popup|modal|cookie|lightbox|overlay/i.test(el.className + ' ' + (el.id || ''))) return;
      el.style.setProperty('display', /(^|\s)(e-con|e-flex)(\s|$)/.test(el.className) ? 'flex' : 'block', 'important');
      el.style.setProperty('visibility', 'visible', 'important');
      el.style.setProperty('opacity', '1', 'important');
      k++;
    };
    document.querySelectorAll('.esconder, .hide, .hidden, [class*="esconder"], [class*="delay"], [class*="oculto"], [class*="hide-until"]').forEach(mostra);
    document.querySelectorAll('section, .elementor-section, .elementor-element, .e-con, main > div, body > div').forEach(el => {
      if (getComputedStyle(el).display === 'none' && (el.textContent || '').trim().length > 30) mostra(el);
    });
    return k;
  });
  await rolaTudo(page);
  return n;
}

async function abre(browser, mobile) {
  const page = await browser.newPage();
  await page.setUserAgent(mobile ? UA_MOB : UA_DESK);
  await page.setExtraHTTPHeaders({ 'Accept-Language': 'pt-BR,pt;q=0.9' });
  await page.setViewport(mobile
    ? { width: 390, height: 844, deviceScaleFactor: 2, isMobile: true, hasTouch: true }
    : { width: 1440, height: 900, deviceScaleFactor: 1 });
  if (SEM_JS) await page.setJavaScriptEnabled(false);
  await page.goto(url, { waitUntil: 'networkidle2', timeout: 90000 }).catch(() => {});
  await sleep(3500);
  await rolaTudo(page);
  return page;
}

setTimeout(() => { console.log(`${nome}: TEMPO ESGOTADO (420 s)`); process.exit(2); }, 420000);

(async () => {
  fs.mkdirSync(saida, { recursive: true });
  const browser = await puppeteer.launch({ executablePath: CHROME, headless: 'new', args: ['--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--lang=pt-BR'] });

  const mob = await abre(browser, true);
  const urlFinal = mob.url();

  const dados = await mob.evaluate(() => {
    const visivel = el => {
      for (let n = el; n && n !== document.body; n = n.parentElement) {
        const cs = getComputedStyle(n);
        if (cs.display === 'none' || cs.visibility === 'hidden' || cs.opacity === '0') return false;
      }
      return true;
    };
    const limpa = s => (s || '').replace(/\s+/g, ' ').trim();
    // Bloco de texto é lido inteiro, com os filhos inline (em, b, mark, span):
    // é o destaque dentro do título que costuma carregar a promessa. Container
    // que tem outro bloco dentro (card com h3 e p) cede a vez aos filhos. Div e
    // span soltos entram só com o texto próprio (alguns construtores põem texto direto em div).
    const BLOCOS = 'h1,h2,h3,h4,h5,h6,p,li,blockquote,button,a,figcaption,td,th,label';
    const linhas = [];
    const capturados = new Set();
    const vistos = new Set();
    document.querySelectorAll(BLOCOS + ',div,span').forEach(el => {
      if (el.closest('script,style,noscript,svg,select')) return;
      for (let n = el.parentElement; n; n = n.parentElement) if (capturados.has(n)) return;
      const ehBloco = el.matches(BLOCOS);
      let texto = '';
      if (ehBloco && !el.querySelector(BLOCOS)) {
        if (el.getClientRects().length) texto = el.innerText;
        else {
          // bloco não renderizado: innerText vira textContent e perde o <br>
          const c = el.cloneNode(true);
          c.querySelectorAll('br').forEach(b => b.replaceWith(' '));
          c.querySelectorAll('div,p,li,h1,h2,h3,h4,h5,h6,span').forEach(e => e.append(' '));
          texto = c.textContent;
        }
      } else {
        el.childNodes.forEach(c => { if (c.nodeType === 3) texto += c.textContent; });
      }
      texto = limpa(texto);
      if (!texto || texto.length < 2) return;
      if (ehBloco && !el.querySelector(BLOCOS)) capturados.add(el);
      const tag = el.tagName.toLowerCase();
      const chave = tag + '|' + texto;
      if (vistos.has(chave)) return;
      vistos.add(chave);
      let tipo = /^h[1-6]$/.test(tag) ? tag : (tag === 'li' ? 'li' : (['a', 'button'].includes(tag) ? 'botao' : 'p'));
      if (tipo === 'botao' && tag === 'a' && texto.length > 60 && !/elementor-button|btn|button|cta/i.test(el.className + ' ' + (el.parentElement?.className || ''))) tipo = 'p';
      const href = tag === 'a' ? el.href : '';
      linhas.push({ tipo, texto, visivel: visivel(el), href });
    });
    const links = [...new Set([...document.querySelectorAll('a[href]')].map(a => a.href).filter(h => /^https?:/.test(h)))];
    const html = document.documentElement.outerHTML;
    const achados = re => [...new Set((html.match(re) || []))];
    const meta = sel => [...document.querySelectorAll(sel)].map(m => m.getAttribute('content') || m.getAttribute('href'));
    return {
      titulo: document.title,
      lang: document.documentElement.getAttribute('lang'),
      altura: document.body.scrollHeight,
      linhas,
      links,
      seo: {
        robots: meta('meta[name="robots"], meta[name="googlebot"]'),
        canonical: meta('link[rel="canonical"]'),
        description: meta('meta[name="description"]'),
        og_image: meta('meta[property="og:image"]'),
        h1: [...document.querySelectorAll('h1')].map(h => limpa(h.innerText || h.textContent)),
        dados_estruturados: document.querySelectorAll('script[type="application/ld+json"]').length,
      },
      checkout: links.filter(h => /hotmart|kiwify|hubla|payt|assiny|eduzz|monetizze|ticto|braip|perfectpay|lastlink|doppus|stripe|pagamento|checkout|pay\./i.test(h)),
      whatsapp: links.filter(h => /wa\.me|api\.whatsapp|whatsapp\.com/i.test(h)),
      vturb: achados(/converteai\.net\/[a-f0-9-]{36}\/(?:players|ab-test)\/[a-f0-9]{24}/g),
      pixels_meta: achados(/fbq\(\s*['"]init['"]\s*,\s*['"]\d+['"]/g).map(s => s.match(/\d{6,}/)[0]),
      gtm: achados(/GTM-[A-Z0-9]{5,}/g),
      ferramentas: ['utmify', 'clarity.ms', 'hotjar', 'tiktok', 'taboola', 'inlead', 'vturb', 'pandavideo', 'elementor', 'greatpages', 'wordpress', 'wp-content', 'webflow', 'framer', 'lovable', 'next/static', 'hotmart', 'kiwify', 'hubla', 'payt', 'assiny', 'cartpanda', 'yampi', 'stape', 'redtrack', 'voluum', 'klaviyo', 'activecampaign', 'rdstation', 'manychat', 'chatwoot', 'whatsapp', 'supabase', 'stripe', 'posthog', 'googletagmanager', 'gtag(']
        .filter(k => html.toLowerCase().includes(k)),
      texto: document.body.innerText,
      // segundo em que o player libera o bloco oculto (VTurb novo e antigo)
      delays_pitch_seg: [...new Set([
        ...(html.match(/delay:\s*\d{2,5}/g) || []).map(s => parseInt(s.match(/\d+/)[0], 10)),
        ...(html.match(/SECONDS_TO_DISPLAY\s*=\s*\d+/g) || []).map(s => parseInt(s.match(/\d+/)[0], 10)),
        ...(html.match(/displayHiddenElements\(\s*\d+/g) || []).map(s => parseInt(s.match(/\d+/)[0], 10)),
      ])],
      seletor_oculto: achados(/displayHiddenElements\([^)]{0,80}\)|CLASS_TO_DISPLAY\s*=\s*["'][^"']+["']/g),
    };
  });

  const ocultos = dados.linhas.filter(l => !l.visivel).length;
  if (!SO_COPY) {
    await mob.screenshot({ path: path.join(saida, `${nome}_mobile.png`), fullPage: true, captureBeyondViewport: true }).catch(e => console.log('print mobile falhou', e.message));
    fs.writeFileSync(path.join(saida, `${nome}_mobile_dobra.png`), await mob.screenshot({ fullPage: false }));
    if (ocultos > 10) {
      dados.elementos_revelados = await revela(mob);
      dados.altura_revelada = await mob.evaluate(() => document.body.scrollHeight);
      await mob.screenshot({ path: path.join(saida, `${nome}_mobile_revelada.png`), fullPage: true, captureBeyondViewport: true }).catch(e => console.log('print revelado falhou', e.message));
    }
    await mob.close();

    if (!SO_MOBILE) {
      const desk = await abre(browser, false);
      await desk.screenshot({ path: path.join(saida, `${nome}_desktop.png`), fullPage: true, captureBeyondViewport: true }).catch(e => console.log('print desktop falhou', e.message));
      if (ocultos > 10) {
        await revela(desk);
        await desk.screenshot({ path: path.join(saida, `${nome}_desktop_revelada.png`), fullPage: true, captureBeyondViewport: true }).catch(e => console.log('print desktop revelado falhou', e.message));
      }
      await desk.close();
    }
  } else {
    await mob.close();
  }
  await browser.close();

  // Markdown na ordem da página
  const md = [`# Copy da página: ${dados.titulo}`, '', `- URL pedida: ${url}`, `- URL final: ${urlFinal}`,
    `- Capturada em: ${new Date().toISOString().slice(0, 16).replace('T', ' ')} UTC (celular, 390 px)${SEM_JS ? ' com o JavaScript da página desligado' : ''}`,
    `- Altura da página no celular: ${dados.altura}px${dados.altura_revelada ? ` (${dados.altura_revelada}px com o bloco oculto revelado)` : ''}`,
    `- Blocos de texto: ${dados.linhas.length} (${ocultos} ocultos no carregamento)`,
    ...(dados.delays_pitch_seg.length ? [`- Bloco oculto liberado pelo player aos: ${dados.delays_pitch_seg.map(s => `${s}s (${Math.floor(s / 60)}min${String(s % 60).padStart(2, '0')})`).join(', ')}`] : []),
    '', '> Marcação: [OCULTO ATE O CTA] = elemento presente no HTML mas escondido no carregamento, em geral liberado pelo player no segundo programado da VSL.', '', '---', ''];
  for (const l of dados.linhas) {
    const oc = l.visivel ? '' : ' [OCULTO ATE O CTA]';
    if (/^h[1-6]$/.test(l.tipo)) md.push(`${'#'.repeat(Math.min(parseInt(l.tipo[1], 10) + 1, 6))} ${l.texto}${oc}`, '');
    else if (l.tipo === 'li') md.push(`- ${l.texto}${oc}`);
    else if (l.tipo === 'botao') md.push(`**[BOTAO] ${l.texto}**${l.href ? ` -> ${l.href}` : ''}${oc}`, '');
    else md.push(`${l.texto}${oc}`, '');
  }
  fs.writeFileSync(path.join(saida, `${nome}_copy.md`), md.join('\n').replace(/\n{3,}/g, '\n\n'));
  fs.writeFileSync(path.join(saida, `${nome}_texto.txt`), dados.texto);
  const { linhas, texto, ...meta } = dados;
  meta.url = url; meta.url_final = urlFinal; meta.capturada_em = new Date().toISOString(); meta.sem_js = SEM_JS;
  const metaPath = path.join(saida, `${nome}_meta.json`);
  if (SO_COPY && fs.existsSync(metaPath)) {
    const ant = JSON.parse(fs.readFileSync(metaPath, 'utf8'));
    for (const k of ['altura_revelada', 'elementos_revelados']) if (ant[k] !== undefined && meta[k] === undefined) meta[k] = ant[k];
    meta.copy_reextraida_em = meta.capturada_em; meta.capturada_em = ant.capturada_em;
  }
  fs.writeFileSync(metaPath, JSON.stringify(meta, null, 1));
  console.log(`${nome}: ${dados.altura}px, ${linhas.length} blocos (${ocultos} ocultos), ${dados.checkout.length} links de checkout, ${dados.whatsapp.length} de WhatsApp, robots ${JSON.stringify(dados.seo.robots)}, ferramentas: ${dados.ferramentas.join(',')}`);
  // o Chrome às vezes segura o processo depois do close e trava o lote inteiro
  process.exit(0);
})().catch(e => { console.log(`${nome}: ERRO ${String(e).slice(0, 200)}`); process.exit(1); });
