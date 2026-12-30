#!/usr/bin/env node
// render_edicao.mjs · Edit Unleashed · motor de render próprio (OPR-231, pai OPR-228) · adaptador único (OPR-256, pai OPR-255)
// ffmpeg (cor, textura, moldura, overlay, transição, som, trilha, ícones, b-roll) + HyperFrames (legenda, peça, efeito, motion).
// Cada código do pedido é resolvido por ALIAS (aliases.json da skill; OPR-291: sem cardapio.py nem itens.json) para a pasta ORIGINAL em
// estudio-video/efeitos/<chave>/ e renderizado por _base/montar.py + hyperframes render. Nada é reescrito aqui.
// Tudo local: nada do vídeo sobe para servidor (a transcrição usa só o Whisper local).
//
// Uso:  node render_edicao.mjs <edicao.json> --previa 540p | --final 1080p
//         [--out arquivo.mp4] [--trabalho pasta] [--video base.mp4] [--marca marca.json] [--sem-cache] [--so-pecas]
//         [--verifica]   só resolve cada código (alias -> pasta/arquivo) e lista o que não tem renderizador; não renderiza
// Cada item do edicao.json precisa ter motor aqui; tipo ou código desconhecido PARA com erro (nunca desenha etiqueta).
import { spawnSync, execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { comandoNpx, ligarArquivo } from './lib/comando.mjs';
import { TIPOS_HF, TIPOS_ARQUIVO, ehFita } from './lib/tipos.mjs';
import { escalaT, escalaTrechos } from './lib/escala.mjs';
import { aplicaTextoDoPedido } from './lib/texto_ensaio.mjs';
import { caminhosPlaywright, sondaPlaywright } from './lib/motion_deps.mjs';
import { buscar as buscarLocal, raizDoCofre, versaoDeAntes } from './lib/catalogo_local.mjs';
import { baixarFaltantes, podeBaixar } from './lib/baixar_peca.mjs';

const AQUI = path.dirname(fileURLToPath(import.meta.url));
const argv = process.argv.slice(2);
const A = { _: [] };
for (let i = 0; i < argv.length; i++) {
  const a = argv[i];
  if (a.startsWith('--')) { const k = a.slice(2), n = argv[i + 1]; if (n === undefined || n.startsWith('--')) A[k] = true; else { A[k] = n; i++; } }
  else A._.push(a);
}
const die = (m) => { console.error('✖ ' + m); process.exit(1); };
if (!A._[0]) die('uso: node render_edicao.mjs <edicao.json> --previa 540p | --final 1080p');
const EDICAO = path.resolve(A._[0]);
const ed = JSON.parse(fs.readFileSync(EDICAO, 'utf8'));
const modo = A.final ? 'final' : 'previa';
const VERIFICA = !!A.verifica;
if (!A.final && !A.previa && !A.verifica) die('diga --previa 540p ou --final 1080p');
const ALTURA = modo === 'final' ? 1920 : 960, LARGURA = modo === 'final' ? 1080 : 540;
const FPS = 30;

// ---------- cofre, skill e pastas ----------
function acha(rel) {
  let d = AQUI;
  for (let i = 0; i < 12; i++) { const p = path.join(d, rel); if (fs.existsSync(p)) return p; d = path.dirname(d); }
  return null;
}
const SKILL = process.env.ESTUDIO_SKILL || (acha('.claude/skills/estudio-video') ?? die('não achei .claude/skills/estudio-video (suba a pasta ou use ESTUDIO_SKILL)'));
const EFEITOS = path.join(SKILL, 'efeitos');
const PYV = process.platform === 'win32' ? path.join(os.homedir(), '.estudio-video', 'venv', 'Scripts', 'python.exe') : path.join(os.homedir(), '.estudio-video', 'venv', 'bin', 'python');
const PY = fs.existsSync(PYV) ? PYV : (process.platform === 'win32' ? 'python' : 'python3');
const TRAB = path.resolve(A.trabalho || path.join(path.dirname(EDICAO), 'trabalho'));
fs.mkdirSync(TRAB, { recursive: true });
const SAIDA_DIR = path.join(path.dirname(EDICAO), 'saida');
fs.mkdirSync(SAIDA_DIR, { recursive: true });
const OUT = path.resolve(A.out || path.join(SAIDA_DIR, `${path.basename(EDICAO, '.json')}-${modo === 'final' ? 'final-1080p' : 'previa-540p'}.mp4`));

const T0 = Date.now();
const tempos = {};
const marca = (nome, t) => { tempos[nome] = +(((Date.now() - t) / 1000).toFixed(1)); console.log(`  ⏱ ${nome}: ${tempos[nome]} s`); };
const sh = (cmd, args, opt = {}) => {
  const r = spawnSync(cmd, args, { encoding: 'utf8', maxBuffer: 1 << 28, ...opt });
  if (r.status !== 0) die(`${cmd} ${args.slice(0, 3).join(' ')}… falhou:\n${(r.stderr || '').slice(-3000)}${(r.stdout || '').slice(-1500)}`);
  return r;
};
// npx: no Windows 'node npx-cli.js' sem shell (OPR-483: shell:true com lista de args dá DEP0190 no Node 24); no Mac/Linux, 'npx' direto.
const shNpx = (args) => { const n = comandoNpx(args); return sh(n.cmd, n.args, n.opt); };
const hash = (o) => crypto.createHash('sha1').update(JSON.stringify(o)).digest('hex').slice(0, 10);

// ---------- entradas ----------
const VIDEO = path.resolve(A.video || path.join(path.dirname(EDICAO), ed.videoSrc || 'base.mp4'));
let VIDEO_REAL = fs.existsSync(VIDEO) ? VIDEO : path.join(TRAB, ed.videoSrc || 'base.mp4');
if (!VERIFICA && !fs.existsSync(VIDEO_REAL)) die(`vídeo base não achado: ${VIDEO} (use --video)`);
const D = +ed.duracao, V0 = +(ed.videoInicio || 0);
const itens = ed.itens || [];
const MARCA = path.resolve(A.marca || ed.marca || path.join(EFEITOS, 'exemplos', 'marca-black-unleashed.json'));

// ---------- 1. catálogo: código -> arquivo real (OPR-291: só aliases.json + banco instalado; sem cardapio.py nem itens.json) ----------
const BUSCA = path.join(TRAB, 'busca.json');
const codigos = [...new Set(itens.map((i) => i.code))];
const RAIZ = raizDoCofre(SKILL) ?? die('não achei a raiz do cofre (pasta com .claude/skills)');
let busca = [];
const lista1 = (x) => (Array.isArray(x) ? x : [x]);
// o busca.json da pasta é só cache: sempre refaz a partir do aliases.json + disco (barato, e vê banco instalado depois)
busca = buscarLocal(codigos, { raiz: RAIZ });
// OPR-316: peça do banco que o aluno não tem instalada (ex.: LUT/overlay/som da Completa na Básica) é baixada sob demanda da rota do
// BLACK UNLEASHED, gravada na pasta do banco (midia_dir), conferida por sha256. Nunca rebaixa peça instalada. Sem rede/login/acesso:
// a peça fica sem arquivo e o motor PARA no fim com o motivo em português (nada é desenhado no lugar). --verifica não baixa nada.
const SEM_BAIXAR = !!A['sem-baixar'] || process.env.EDIT_UNLEASHED_SEM_DOWNLOAD === '1';
const MOTIVO_BAIXA = new Map();
if (!VERIFICA && !SEM_BAIXAR && busca.some((b) => (b.pecas_faltando || []).length)) {
  console.log('  peças do banco que faltam neste computador: baixando do BLACK UNLEASHED…');
  const r = await baixarFaltantes(busca, { raiz: RAIZ, log: console.log });
  for (const f of r.falhas) MOTIVO_BAIXA.set(f.peca, f.motivo);
  if (r.baixadas) console.log(`  ✓ ${r.baixadas} peça(s) baixada(s) e conferida(s)`);
  busca = buscarLocal(codigos, { raiz: RAIZ });
  for (const b of busca) if (b.faltando_banco) { const m = (b.pecas_faltando || []).map((p) => MOTIVO_BAIXA.get(p)).find(Boolean); if (m) b.erro += ` · não consegui baixar: ${m}`; }
}
fs.writeFileSync(BUSCA, JSON.stringify(busca, null, 1));
const cat = (code) => { const b = busca.find((x) => x.codigo === code); if (!b || b.erro) die(`código fora do catálogo: ${code}${b && b.parecidos ? ' (parecidos: ' + b.parecidos.join(', ') + ')' : ''}`); return b; };
const arquivo = (code) => { const f = cat(code).onde; if (!f || !fs.existsSync(f)) die(`arquivo do catálogo não existe para ${code}: ${f}`); return f; };

// ---------- 2. transcrição (palavra@segundo), só local ----------
function transcricao() {
  const f = path.join(TRAB, 'transcricao.json');
  if (!fs.existsSync(f)) {
    console.log('  transcrevendo com o Whisper local (sem nuvem)…');
    const env = { ...process.env, ESTUDIO_SO_GRATIS: '1' }; delete env.GROQ_API_KEY; delete env.OPENAI_API_KEY;
    const TR = path.join(SKILL, 'scripts', 'transcrever.py');
    const soLocal = fs.readFileSync(TR, 'utf8').includes('--so-local') ? ['--so-local'] : [];   // trava de privacidade (OPR-243); sem ela, as chaves já foram tiradas do ambiente acima
    sh(PY, [TR, VIDEO_REAL, TRAB, '--idioma', 'pt', ...soLocal, ...(ed.dica ? ['--dica', ed.dica] : [])], { env });
  }
  return JSON.parse(fs.readFileSync(f, 'utf8')).palavras;
}
function garanteCorte() {   // recorte_cena.py lê TRAB/corte.mp4 (+ corte.json): o vídeo-base inteiro, sem cortes
  const c = path.join(TRAB, 'corte.mp4');
  if (!fs.existsSync(c)) ligarArquivo(VIDEO_REAL, c);   // OPR-483: symlink -> hardlink -> cópia (Windows sem Modo Desenvolvedor dá EPERM no symlink)
  if (!fs.existsSync(path.join(TRAB, 'corte.json'))) fs.writeFileSync(path.join(TRAB, 'corte.json'), JSON.stringify({ dur_corte: D }));
}
function rosto() {
  const f = path.join(TRAB, 'rosto.json');
  if (!fs.existsSync(f)) {
    const c = path.join(TRAB, 'corte.mp4');
    ligarArquivo(VIDEO_REAL, c);
    fs.writeFileSync(path.join(TRAB, 'corte.json'), JSON.stringify({ dur_corte: D }));
    sh(PY, [path.join(SKILL, 'scripts', 'rosto.py'), TRAB]);
  }
  const j = JSON.parse(fs.readFileSync(f, 'utf8'));
  return (j.trechos && j.trechos[0]) || j;
}

// ---------- 3. adaptador único: código do pedido -> renderizador ORIGINAL da biblioteca ----------
// 3a. aliases: aliases.json da skill (ticket A do OPR-255). Não depende do cardapio (OPR-291).
const SK = path.join(SKILL, '..');   // .claude/skills
function carregaAliases() {
  const m = new Map(); let fonte = [];
  const entra = (cod, nossa, de) => { if (cod && nossa && !m.has(cod)) m.set(cod, { nossa: String(nossa).replace(/^\.\//, ''), de }); };
  const cand = [path.join(AQUI, 'aliases.json'), path.join(EFEITOS, 'aliases.json')];
  for (const f of cand) {
    if (!fs.existsSync(f)) continue;
    let j; try { j = JSON.parse(fs.readFileSync(f, 'utf8')); } catch { continue; }
    fonte.push(path.relative(SK, f));
    const lista = Array.isArray(j) ? j : (j.itens || j.aliases || null);
    if (lista) for (const it of lista) entra(it.codigo || it.code, it.nossa || it.chave || it.alias || it.efeito || (it.renderizador && it.renderizador.pasta), path.basename(f));   // aliases.json da skill: renderizador.pasta
    else for (const [k, v] of Object.entries(j)) if (/^video:/.test(k)) entra(k, typeof v === 'string' ? v : (v.nossa || v.chave || v.alias), path.basename(f));
  }
  return { m, fonte };
}
const ALIASES = carregaAliases();
const temModelo = (dir) => fs.existsSync(path.join(dir, 'efeito.html')) || fs.existsSync(path.join(dir, 'peca.html'));
// chave da biblioteca (ex.: 'two', 'legendas/fliperama') a partir de um caminho "nossa" ou de uma pasta
function chaveDe(p) {
  p = p.replace(/\\/g, '/');
  const i = p.lastIndexOf('efeitos/');
  const c = i >= 0 ? p.slice(i + 8) : p;
  return temModelo(path.join(EFEITOS, c)) ? c : null;
}
const tipoDoCodigo = (code) => code.split(':')[1];
// resolve um item -> { via:'lib', chave } | { via:'arquivo', arq } | { via:'especial', ... } | { erro }
function resolve(it) {
  const tp = tipoDoCodigo(it.code);
  const TIPOS_ARQ = ['lut', 'textura', 'moldura', 'overlay', 'transicao', 'trilha', 'som', 'icone-3d', 'icone-traco', 'objeto-3d', 'broll'];
  if (TIPOS_ARQ.includes(tp)) {
    let b; try { b = busca.find((x) => x.codigo === it.code); } catch { }
    if (VERIFICA && b && b.faltando_banco && podeBaixar()) return { via: 'arquivo', arq: b.onde, a_baixar: true };   // OPR-316: --verifica não baixa; o render baixa na hora
    if (!b || b.erro) return { erro: b && b.erro ? `${it.code}: ${b.erro}` : `código fora do catálogo: ${it.code}` };
    return b.onde && fs.existsSync(b.onde) ? { via: 'arquivo', arq: b.onde } : { erro: `arquivo do banco não existe: ${b.onde}` };
  }
  if (tp === 'fonte') {
    const b = busca.find((x) => x.codigo === it.code);
    if (!b || b.erro) return { erro: b && b.erro ? `${it.code}: ${b.erro}` : `código fora do catálogo: ${it.code}` };
    const ttfs = Object.values(b.arquivos || {}).filter((f) => /\.(ttf|otf|woff2)$/i.test(f) && fs.existsSync(f));
    if (!ttfs.length) return { erro: `fonte sem arquivo ttf/otf/woff2: ${it.code}` };
    const pref = ttfs.find((f) => /bold\.(ttf|otf)$/i.test(f)) || ttfs.find((f) => /regular\.(ttf|otf)$/i.test(f)) || ttfs[0];
    return { via: 'fonte', arq: pref, familia: b.nome };
  }
  // efeito / peca / legenda / motion / carrossel: alias -> pasta original
  const al = ALIASES.m.get(it.code);
  if (al) {
    const ch = chaveDe(al.nossa);
    if (ch) return { via: 'lib', chave: ch, alias: al.nossa };
    if (tp === 'carrossel' || tp === 'motion') return { via: 'especial', alvo: al.nossa };
    return { erro: `alias ${it.code} -> ${al.nossa}: pasta não existe em efeitos/ (sem renderizador)` };
  }
  let b = busca.find((x) => x.codigo === it.code);
  if (b && b.onde) { const ch = chaveDe(b.onde); if (ch) return { via: 'lib', chave: ch, alias: 'catálogo' }; }
  if (tp === 'motion' || tp === 'carrossel') return b && !b.erro ? { via: 'especial', alvo: b.onde } : { erro: `código fora do catálogo: ${it.code}` };
  return { erro: `sem renderizador: ${it.code}${b && b.onde ? ' (catálogo aponta para ' + path.relative(SK, b.onde) + ', fora da biblioteca efeitos/)' : ''}; sem alias em ${ALIASES.fonte.join(' / ') || 'aliases.json'}` };
}

// 3b. parâmetros: parametros.json do efeito é a base; o item só sobrescreve o que o pedido trouxe
const AVISOS = [];
const avisa = (id, m) => { AVISOS.push({ id, aviso: m }); console.log(`  ⚠ ${id}: ${m}`); };
const clone = (o) => JSON.parse(JSON.stringify(o));
const limpa = (o) => { for (const k of Object.keys(o)) if (k.startsWith('_')) delete o[k]; return o; };
function deepMerge(a, b) {
  if (b && typeof b === 'object' && !Array.isArray(b)) { a = a && typeof a === 'object' && !Array.isArray(a) ? a : {}; for (const [k, v] of Object.entries(b)) a[k] = deepMerge(a[k], v); return a; }
  return b;
}
const lerBase = (chave) => limpa(JSON.parse(fs.readFileSync(path.join(EFEITOS, chave, 'parametros.json'), 'utf8')));
const CAMPOS_TEXTO = ['pequena', 'texto', 'frase', 'titulo', 'rotulo', 'kicker', 'chamada', 'nome', 'cabecalho'];
const CAMPOS_GRANDE = ['grande', 'palavra_texto', 'palavra', 'valor', 'numero'];

// legenda: palavras da janela do item, relativas ao início dele; f1..fn = grupos de frase (algumas legendas leem grupos)
function falasDaJanela(it, dur) {
  const pal = transcricao();
  const falas = pal.filter((w) => w.fim > it.inicio + V0 - 1e-6 && w.ini < it.inicio + V0 + dur)
    .map((w) => [w.w, +Math.max(0, w.ini - V0 - it.inicio).toFixed(3), +Math.min(dur, Math.max(w.fim, w.ini + 0.05) - V0 - it.inicio).toFixed(3)]);
  const grupos = []; let g = [];
  for (const f of falas) {
    const ant = g[g.length - 1];
    if (g.length && (f[1] - ant[2] > 0.45 || g.length >= 6 || /[.?!]$/.test(ant[0]))) { grupos.push(g); g = []; }
    g.push(f);
  }
  if (g.length) grupos.push(g);
  return { falas, grupos };
}

function paramsDe(chave, it, dur, id, R, modoLib) {
  const base = lerBase(chave);
  const k = base.duracao ? dur / base.duracao : 1;
  const P = base; P.efeito = chave; P.duracao = dur;
  P.saida = P.saida || { w: 1080, h: 1920, alfa: true };
  const alfa = P.saida.alfa !== false;
  if (modoLib === 'legenda') {
    const { falas, grupos } = falasDaJanela(it, dur);
    if (!falas.length) avisa(id, 'nenhuma fala na janela do item: a legenda sai vazia');
    P.T = { falas };
    if (base.T && Object.keys(base.T).some((x) => /^f\d+$/.test(x))) grupos.forEach((gr, n) => { P.T['f' + (n + 1)] = gr.map((w) => [w[0], w[1]]); });
    if (it.chaves) P.chaves = it.chaves;
    P.chave_auto = base.chave_auto !== undefined ? true : base.chave_auto;
    if (it.esconde) P.esconde = it.esconde;
  } else {
    P.T = escalaT(base.T, k);
    if (Array.isArray(base.trechos)) P.trechos = escalaTrechos(base.trechos, k);   // OPR-483 (C): de/ate em segundos também acompanham a duração da peça
  }
  if ('rosto' in base || modoLib === 'legenda') P.rosto = R;
  // texto do pedido -> primeiro campo de texto que o efeito tem (README/parametros.json de cada efeito)
  // OPR-483 (B): texto de ensaio do modelo não vaza (legenda sem título, lista só com itens do pedido, aviso no resto)
  const te = aplicaTextoDoPedido(P, lerBase(chave), it, modoLib);
  if (te.erro) die(te.erro);
  for (const m of te.avisos) avisa(id, m);
  if (it.texto && modoLib !== 'legenda') { const c = CAMPOS_TEXTO.find((x) => typeof P[x] === 'string'); if (c) P[c] = it.texto; else if (it.texto) avisa(id, 'este efeito não tem campo de texto simples: use "params" no item'); }
  if (it.textoGrande) { const c = CAMPOS_GRANDE.find((x) => typeof P[x] === 'string'); if (c) P[c] = it.textoGrande; }
  if (it.chaves && modoLib !== 'legenda' && 'chaves' in P) P.chaves = it.chaves;
  if (typeof it.intensidade === 'number' && typeof P.escurece === 'number') P.escurece = +(P.escurece * Math.max(0, Math.min(1, it.intensidade))).toFixed(3);
  if (P.rastro === '$RASTRO' || P.trilha_rosto === '$TRILHA') {   // rastreio do rosto na janela do item (_base/rastreio.py, local)
    garanteCorte();
    const r = sh(PY, [path.join(EFEITOS, '_base', 'rastreio.py'), path.join(TRAB, 'corte.mp4'), '--de', String(it.inicio + V0), '--dur', String(dur)]);
    const j = JSON.parse(r.stdout);
    if (P.rastro === '$RASTRO') P.rastro = j;
    if (P.trilha_rosto === '$TRILHA') P.trilha_rosto = j.q.map((a, i) => [+(i / (j.fps || 30)).toFixed(3), a[0], a[1]]);
  }
  if (it.params && typeof it.params === 'object') { const T0 = P.T; deepMerge(P, it.params); if (!it.params.T) P.T = T0; }
  return { P, alfa };
}

// 3c. mídia dos efeitos: $BRUTO / $RECORTE / capaN / material do aluno
const ENSAIO = path.join(TRAB, 'pecas', 'ensaio'); fs.mkdirSync(ENSAIO, { recursive: true });
function quadroDoVideo(t, nome) {
  const f = path.join(ENSAIO, nome + '.jpg');
  if (!fs.existsSync(f)) sh('ffmpeg', ['-y', '-ss', String(t), '-i', VIDEO_REAL, '-frames:v', '1', '-vf', 'crop=ih*9/16:ih,scale=1080:1920', '-q:v', '3', f]);
  return f;
}
function recorte(it, dur, id) {
  const de = it.inicio + V0, nome = `r${hash({ de, dur })}`;
  const rec = path.join(TRAB, 'pecas', 'recorte', nome, 'pessoa.webm');
  if (!fs.existsSync(rec)) {
    garanteCorte();
    console.log(`  ${id}: recorte da pessoa (MediaPipe local)…`);
    sh(PY, [path.join(SKILL, 'scripts', 'recorte_cena.py'), TRAB, '--de', String(de), '--ate', String(de + dur), '--nome', nome]);
  }
  return rec;
}
function resolveMidia(P, it, dur, id, baseDur) {
  const k = baseDur ? dur / baseDur : 1;
  const midia = {};
  const dado = it.midia || (it.params && it.params.midia) || {};
  for (const [nome, d0] of Object.entries(P.midia || {})) {
    const d = typeof d0 === 'string' ? { src: d0 } : { ...d0 };
    const s = String(d.src || '');
    if (dado[nome]) { const x = typeof dado[nome] === 'string' ? { src: dado[nome] } : dado[nome]; midia[nome] = { ...d, ...x, src: path.resolve(path.dirname(EDICAO), x.src) }; continue; }
    if (s.startsWith('$BRUTO') || nome === 'bruto') {
      const o = { ...d, src: VIDEO_REAL };
      if (o.t !== undefined) o.t = +(it.inicio + V0 + o.t * k).toFixed(3); else o.de = +(it.inicio + V0 + (d.de || 0)).toFixed(3);
      midia[nome] = o;
    } else if (s.startsWith('$RECORTE') || /pessoa\.webm$/.test(s) || nome === 'recorte' || nome === 'pessoa') {
      midia[nome] = { ...d, src: recorte(it, dur, id), de: d.t !== undefined ? undefined : 0 }; if (d.t !== undefined) midia[nome].t = +(d.t * k).toFixed(3);
    } else if (/^capa\d+$/.test(nome)) {
      const n = +nome.slice(4);
      const c = (it.capas || [])[n - 1];
      midia[nome] = c ? { src: path.resolve(path.dirname(EDICAO), c), copia: true } : { src: quadroDoVideo(V0 + 8 + (n - 1) * 14, `capa${n}`), copia: true };
      if (!c && n === 1) avisa(id, 'sem "capas" no pedido: usei quadros do próprio vídeo como capas (material de ensaio)');
    } else if (nome === 'codigo' || (nome === 'fundo' && /vertigem/.test(s)) || nome === 'estilhaco') {
      midia[nome] = { ...d, src: preRender(nome, P, it, dur, id, midia, d) };
      delete midia[nome].de;
    } else if (s && !s.startsWith('$') && !s.includes('<id>') && fs.existsSync(path.resolve(EFEITOS, chaveAtual, s))) {
      midia[nome] = { ...d, src: path.resolve(EFEITOS, chaveAtual, s) };
    } else if (s && !s.startsWith('$') && !s.includes('<id>') && fs.existsSync(s)) {
      midia[nome] = d;
    } else if (['janela', 'fundo', 'refeito'].includes(nome) && !d.copia) {   // slots de VÍDEO do aluno: trecho do próprio vídeo como ensaio
      midia[nome] = { src: VIDEO_REAL, de: +(it.inicio + V0 + 20).toFixed(3) };
      avisa(id, `mídia "${nome}" não veio no pedido: usei outro trecho do próprio vídeo como material de ensaio. Passe em "midia": {"${nome}": "arquivo"}`);
    } else {   // material do aluno que o pedido não trouxe (print, logo, página, b-roll…): quadro do vídeo como ensaio, avisado
      midia[nome] = { src: quadroDoVideo(V0 + it.inicio + 1, `ens-${nome}`), copia: true };
      avisa(id, `mídia "${nome}" (${s || 'sem origem'}) não veio no pedido: usei um quadro do vídeo como material de ensaio. Passe em "midia": {"${nome}": "arquivo"}`);
    }
    Object.keys(midia[nome]).forEach((x) => midia[nome][x] === undefined && delete midia[nome][x]);
  }
  P.midia = midia;
}

// pré-renders da biblioteca (Python/OpenCV e three.js locais): código na tela, fundo da vertigem, estilhaço
function preRender(nome, P, it, dur, id, midia, d) {
  const dir = path.join(TRAB, 'pecas', 'pre', id); fs.mkdirSync(dir, { recursive: true });
  const de = it.inicio + V0, B = path.join(EFEITOS, '_base');
  garanteCorte();
  const rec = () => recorte(it, dur, id);
  if (nome === 'codigo') {
    const out = path.join(dir, 'codigo.mp4');
    const mp = path.join(dir, 'marca.json'); fs.copyFileSync(MARCA, mp);
    sh(PY, [path.join(B, 'prerender.py'), 'codigo-na-tela', '--bruto', path.join(TRAB, 'corte.mp4'), '--recorte', rec(), '--de', String(de), '--dur', String(dur), '--marca', mp, '--saida', out]);
    return out;
  }
  if (nome === 'fundo') {
    const out = path.join(dir, 'fundo.png');
    sh(PY, [path.join(B, 'prerender.py'), 'vertigem', '--bruto', path.join(TRAB, 'corte.mp4'), '--recorte', rec(), '--de', String(de), '--dur', String(dur), '--saida', out]);
    return out;
  }
  if (nome === 'estilhaco') {
    const R = rosto();
    const j = sh(PY, [path.join(B, 'rastreio.py'), path.join(TRAB, 'corte.mp4'), '--de', String(de), '--dur', String(dur)]).stdout;
    const rs = JSON.parse(j);
    const pp = { ...P, midia: { bruto: { src: VIDEO_REAL, de } }, rosto: R, trilha_rosto: rs.q.map((a, i) => [+(i / (rs.fps || 30)).toFixed(3), a[0], a[1], a[2]]) };
    const pj = path.join(dir, 'params.json'); fs.writeFileSync(pj, JSON.stringify(pp));
    sh('node', [path.join(B, 'estilhaca_prerender.mjs'), '--params', pj, '--marca', MARCA, '--saida', dir]);
    return path.join(dir, 'estilhaco.webm');
  }
}
function preRenderGiz(P, it, dur, id) {   // contorno-de-giz: incluir_json -> giz.json do recorte
  const dir = path.join(TRAB, 'pecas', 'pre', id); fs.mkdirSync(dir, { recursive: true });
  garanteCorte();
  const out = path.join(dir, 'giz.json');
  sh(PY, [path.join(EFEITOS, '_base', 'giz_prerender.py'), recorte(it, dur, id), '--saida', out, '--de', '0', '--dur', String(dur)]);
  for (const k of Object.keys(P.incluir_json || {})) P.incluir_json[k] = out;
}

// 3d. HyperFrames -> webm (alfa) ou mp4 (cena cheia)
let chaveAtual = '';
function marcaDoItem(it, fontes) {
  const f = fontes.find((x) => it.inicio >= x.inicio - 1e-6 && it.inicio < x.inicio + x.duracao);
  if (!f) return MARCA;
  const m = JSON.parse(fs.readFileSync(MARCA, 'utf8'));
  for (const papel of ['titulo', 'apoio']) m.fontes[papel] = { ...(m.fontes[papel] || {}), familia: f.r.familia, arquivo: f.r.arq, peso: 700, licenca: 'conferir licenca.txt da fonte' };
  const out = path.join(TRAB, 'pecas', `marca-${hash(m)}.json`); fs.writeFileSync(out, JSON.stringify(m, null, 1));
  return out;
}
// legendas (video:legenda:*): o montar.py da biblioteca precisa colar o motor das legendas (sem isso o render falha com
// "LEG is not defined"). lib/legendas/garantir_legendas.py conserta de forma idempotente, com backup, uma vez por render.
let _legendasOk = false;
function garantirLegendas() {
  if (_legendasOk) return;
  const r = spawnSync(process.platform === 'win32' ? 'python' : 'python3', [path.join(AQUI, 'lib', 'legendas', 'garantir_legendas.py'), SKILL], { encoding: 'utf8' });
  const msg = ((r.stdout || '') + (r.stderr || '')).trim();
  if (r.status !== 0) die(`legendas: não consegui preparar o montador das legendas.\n${msg}`);
  if (/montar\.py agora cola/.test(msg)) console.log('  ' + msg);
  _legendasOk = true;
}
function renderHF(id, chave, params, dur, alfa, marcaArq) {
  if (chave.startsWith('legendas/')) garantirLegendas();
  const proj = path.join(TRAB, 'pecas', id);
  const mod = ['efeito.html', 'peca.html'].map((x) => path.join(EFEITOS, chave, x)).find(fs.existsSync);
  const h = hash({ chave, params, dur, alfa, marca: fs.readFileSync(marcaArq, 'utf8'), modelo: fs.statSync(mod).mtimeMs, v: 3 });
  const out = path.join(TRAB, 'pecas', `${id}.${alfa ? 'webm' : 'mp4'}`);
  const selo = out + '.' + h;
  if (!A['sem-cache'] && fs.existsSync(out) && fs.existsSync(selo)) { console.log(`  ${id}: peça em cache`); return out; }
  fs.rmSync(proj, { recursive: true, force: true });
  fs.mkdirSync(proj, { recursive: true });
  const pj = path.join(TRAB, 'pecas', `${id}.params.json`);
  fs.writeFileSync(pj, JSON.stringify(params, null, 1));
  sh(process.platform === 'win32' ? 'python' : 'python3', [path.join(EFEITOS, '_base', 'montar.py'), chave, '--params', pj, '--marca', marcaArq, '--projeto', proj, '--id', id]);
  const t = Date.now();
  shNpx(['-y', 'hyperframes', 'render', proj, '--format', alfa ? 'webm' : 'mp4', '--quality', 'looks', '--output', out, '--quiet']);
  marca(`HyperFrames ${id} (${chave})`, t);
  for (const f of fs.readdirSync(path.dirname(out))) if (f.startsWith(path.basename(out) + '.')) fs.rmSync(path.join(path.dirname(out), f));
  fs.writeFileSync(selo, '');
  return out;
}

// SVG (ícone de traço) -> PNG com alfa, via HyperFrames (o ffmpeg não lê SVG); cor = tinta da marca
function svgParaPng(svg, tinta) {
  const h = hash({ svg, tinta, m: fs.statSync(svg).mtimeMs });
  const png = path.join(TRAB, 'pecas', 'icones', h + '.png');
  if (fs.existsSync(png)) return png;
  const proj = path.join(TRAB, 'pecas', 'icones', 'p' + h); fs.rmSync(proj, { recursive: true, force: true });
  fs.mkdirSync(path.join(proj, 'assets', 'vendor'), { recursive: true });
  let txt = fs.readFileSync(svg, 'utf8').replace(/currentColor/g, tinta);
  if (!/stroke=|fill=/.test(txt.replace(/fill="none"/g, ''))) txt = txt.replace('<svg', `<svg stroke="${tinta}" fill="none"`);
  fs.writeFileSync(path.join(proj, 'assets', 'ic.svg'), txt);
  const gs = path.join(proj, 'assets', 'vendor', 'gsap.min.js');
  // Mac/Linux: ~/.npm/_npx · Windows: %LOCALAPPDATA%\npm-cache\_npx · ou a pasta que o npm em uso disser
  const caches = [process.env.npm_config_cache && path.join(process.env.npm_config_cache, '_npx'), process.env.LOCALAPPDATA && path.join(process.env.LOCALAPPDATA, 'npm-cache', '_npx'), path.join(os.homedir(), '.npm', '_npx')].filter(Boolean);
  let g = null;
  for (const npx of caches) for (const d of fs.existsSync(npx) ? fs.readdirSync(npx) : []) { const base = path.join(npx, d, 'node_modules', 'hyperframes', 'dist', 'vendor', 'npm'); if (!fs.existsSync(base)) continue; for (const v of fs.readdirSync(base).filter((x) => x.startsWith('gsap@'))) { const c = path.join(base, v, 'dist', 'gsap.min.js'); if (fs.existsSync(c)) g = c; } }
  if (!g) die('GSAP local não achado (rode `npx hyperframes --version` uma vez)');
  fs.copyFileSync(g, gs);
  fs.writeFileSync(path.join(proj, 'hyperframes.json'), JSON.stringify({ $schema: 'https://hyperframes.heygen.com/schema/hyperframes.json', paths: { blocks: 'compositions', assets: 'assets' } }));
  fs.writeFileSync(path.join(proj, 'index.html'), `<!doctype html><html><head><meta charset="utf-8"><script src="assets/vendor/gsap.min.js"></script><style>html,body{margin:0;width:1080px;height:1080px;background:transparent;overflow:hidden}#root{width:1080px;height:1080px;position:relative}img{position:absolute;left:60px;top:60px;width:960px;height:960px;object-fit:contain}</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="1" data-width="1080" data-height="1080"><img src="assets/ic.svg"></div><script>window.__timelines=window.__timelines||{};window.__timelines["main"]=gsap.timeline({paused:true});</script></body></html>`);
  const wb = path.join(proj, 'ic.webm');
  shNpx(['-y', 'hyperframes', 'render', proj, '--format', 'webm', '--quality', 'looks', '--output', wb, '--quiet']);
  fs.mkdirSync(path.dirname(png), { recursive: true });
  sh('ffmpeg', ['-y', '-c:v', 'libvpx-vp9', '-i', wb, '-frames:v', '1', png]);
  return png;
}

// ---------- montagem das peças ----------
const tipoDe = (it) => tipoDoCodigo(it.code) || it.tipo;

function montaPecas(res) {
  const out = [];
  const R = rosto();
  const fontes = itens.map((it, k) => ({ it, k })).filter(({ it }) => tipoDe(it) === 'fonte').map(({ it, k }) => ({ inicio: +it.inicio, duracao: +it.duracao, r: res[k] }));
  itens.forEach((it, k) => {
    const r = res[k], tp = tipoDe(it), id = `C${String(k + 1).padStart(2, '0')}`, dur = +it.duracao;
    if (r.via === 'lib') {
      chaveAtual = r.chave;
      const modoLib = (r.chave.startsWith('legendas/') || r.chave === 'legenda') ? 'legenda' : 'efeito';
      const { P, alfa } = paramsDe(r.chave, it, dur, id, R, modoLib);
      const baseDur = lerBase(r.chave).duracao;
      resolveMidia(P, it, dur, id, baseDur);
      if (P.incluir_json && Object.values(P.incluir_json).some((v) => /giz\.json/.test(String(v)))) preRenderGiz(P, it, dur, id);
      if (P.fontes_estilo === undefined && modoLib === 'legenda' && lerBase(r.chave).fontes_estilo) P.fontes_estilo = lerBase(r.chave).fontes_estilo;
      out.push({ it, arq: renderHF(id, r.chave, P, dur, alfa, marcaDoItem(it, fontes)), alfa, tipo: tp });
    } else if (r.via === 'especial') {
      const esp = especial(id, it, r, dur);
      if (esp) out.push({ it, alfa: false, tipo: tp, ...esp });   // null = motion pulado por falta de Chromium (OPR-324)
    } else if (tp === 'icone-traco') {
      const png = svgParaPng(r.arq, JSON.parse(fs.readFileSync(MARCA, 'utf8')).cores?.ink || '#F5EDE4');
      out.push({ it, arq: png, tipo: tp, imagem: true });
    }
  });
  return out;
}

// motion / carrossel sem pasta em efeitos/: renderizadores próprios do estudio-video (kit Motion Studio, carrossel)
function especial(id, it, r, dur) {
  const tp = tipoDoCodigo(it.code);
  if (tp === 'carrossel') return carrossel(id, it, r);
  if (tp === 'motion') return motion(id, it, r, dur);
  die(`${it.code}: renderizador de ${tp} ainda não ligado ao motor (alvo: ${r.alvo}). Item listado; nada foi desenhado no lugar.`);
}

// motion (kit Motion Studio, OPR-265): a cena HTML do catálogo é capturada quadro a quadro no Chromium (Playwright) pelo
// kit/render.mjs da própria skill (nada reescrito) e entra como cena cheia na janela do item. Tudo local.
// Playwright mora em ~/.estudio-video/motion-deps (o instalador/atualizador põem lá: motor_edit_unleashed.py).
const MOTION_DEPS = process.env.MOTION_DEPS || path.join(os.homedir(), '.estudio-video', 'motion-deps');
let MOTION_FALTA = '';
function motionAmbiente() {
  const nodePath = caminhosPlaywright({ motionDeps: MOTION_DEPS, casa: os.homedir(), extra: process.env.NODE_PATH });
  const r = sondaPlaywright(nodePath);
  if (r.status !== 0) {
    // OPR-324: falta o Chromium (ou o Playwright). NÃO derruba o vídeo: esta peça de motion é pulada, o resto da edição segue.
    MOTION_FALTA = (r.status === 3 ? 'o Chromium do Motion Studio não está baixado' : 'o Playwright não está instalado') + ' neste computador';
    return null;
  }
  return { ...process.env, NODE_PATH: nodePath };
}
function motion(id, it, r, dur) {
  const b = busca.find((x) => x.codigo === it.code);
  const cena = (b && b.arquivos && b.arquivos.cena) || (r.alvo && path.isAbsolute(r.alvo) ? r.alvo : null);
  if (!cena || !fs.existsSync(cena)) die(`${it.code}: cena do Motion Studio não achada (${cena || r.alvo})`);
  const kit = path.join(path.dirname(path.dirname(cena)), 'kit', 'render.mjs');
  if (!fs.existsSync(kit)) die(`${it.code}: kit do Motion Studio não achado (${kit})`);
  const [t0, t1] = Array.isArray(b && b.trecho_s) ? b.trecho_s : [0, null];
  const dir = path.join(TRAB, 'pecas', id + '-motion'); fs.mkdirSync(dir, { recursive: true });
  const h = hash({ cena, mt: fs.statSync(cena).mtimeMs, t0, t1, LARGURA, ALTURA, modo, dur });
  const out = path.join(dir, `motion-${h}.mp4`);
  if (fs.existsSync(out)) return { arq: out, alfa: false };
  const env = motionAmbiente();
  if (!env) {
    avisa(id, `${it.code}: ${MOTION_FALTA}. Esta animação foi PULADA; o resto do vídeo segue normal. Para resolver (uma vez só): se você já tem o Google Chrome ou o Edge, defina CHROME_PATH com o caminho dele (ou rode a atualização do BLACK UNLEASHED / o instalador de novo, com internet) e renderize de novo.`);
    return null;
  }
  const bruto = path.join(dir, `bruto-${h}.mp4`);
  const args = [kit, cena, '--sizes', `${LARGURA}x${ALTURA}`, '--fps', String(FPS), '--from', String(t0 ?? 0), ...(t1 != null ? ['--to', String(t1)] : []),
    '--sub', modo === 'final' ? '4' : '1', '--out', bruto, '--outdir', dir];
  const rr = spawnSync(process.execPath, args, { env, encoding: 'utf8', maxBuffer: 1 << 28 });
  if (rr.status !== 0 || !fs.existsSync(bruto)) die(`${it.code}: o kit Motion Studio não renderizou:\n${((rr.stderr || '') + (rr.stdout || '')).slice(-1500)}`);
  // duração do item: corta se for maior que a cena; se for mais longa, segura o último quadro
  sh('ffmpeg', ['-y', '-v', 'error', '-i', bruto, '-vf', `tpad=stop_mode=clone:stop_duration=${Math.max(0, dur).toFixed(3)},fps=${FPS},format=yuv420p`, '-t', String(dur), '-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'fast', out]);
  return { arq: out, alfa: false };
}

// carrossel: 1 slide (1080x1350) desenhado pelo carrossel-unleashed no look do alias, com o texto do pedido; entra como imagem na janela do item
function carrossel(id, it, r) {
  const look = path.basename(r.alvo);
  const dir = path.join(TRAB, 'pecas', id + '-carrossel');
  const texto = (it.textoGrande || it.texto || it.nome || 'Seu título aqui').toString();
  const png = path.join(dir, 'png', 'slide-01.png');
  const h = hash({ look, texto, sub: it.texto, marca: fs.readFileSync(MARCA, 'utf8') });
  if (fs.existsSync(png) && fs.existsSync(path.join(dir, '.' + h))) return { arq: png, imagem: true, alfa: false };
  fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
  const m = JSON.parse(fs.readFileSync(MARCA, 'utf8'));
  fs.copyFileSync(MARCA, path.join(dir, 'marca.json'));
  fs.writeFileSync(path.join(dir, 'perfil.json'), JSON.stringify({ nome: m.nome || 'Marca', arroba: '@' + (m.nome || 'marca').toLowerCase().replace(/[^a-z0-9]+/g, ''), marca: 'marca.json', look, rede: 'instagram' }));
  const palavras = texto.split(/\s+/);
  fs.writeFileSync(path.join(dir, 'slides.json'), JSON.stringify({ titulo_do_post: texto.slice(0, 60), rede: 'instagram', legenda: texto,
    slides: [{ tipo: 'capa', titulo: texto, destaque: palavras[palavras.length - 1].replace(/[.,!?]$/, ''), ...(it.textoGrande && it.texto ? { apoio: it.texto } : {}) }] }));
  const CM = path.join(SK, 'carrossel-unleashed', 'motor', 'carrossel.py');
  if (!fs.existsSync(CM)) die(`${it.code}: carrossel-unleashed não instalada (${CM})`);
  sh(PY, [CM, 'aprovar', dir, '--ok', `texto escrito pelo aluno no pedido do Edit Unleashed: ${texto.slice(0, 80)}`]);
  sh(PY, [CM, 'desenhar', dir, '--sem-previa']);
  if (!fs.existsSync(png)) die(`${it.code}: o carrossel-unleashed não gerou ${png}`);
  fs.writeFileSync(path.join(dir, '.' + h), '');
  return { arq: png, imagem: true, alfa: false };
}

// ---------- 4. composição ffmpeg ----------
function corDaBase(f) {
  const r = spawnSync('ffprobe', ['-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=color_space,color_range,pix_fmt', '-of', 'json', f], { encoding: 'utf8' });
  let s = {}; try { s = JSON.parse(r.stdout).streams[0] || {}; } catch { }
  const M = { smpte170m: 'smpte170m', bt470bg: 'bt470', fcc: 'fcc', smpte240m: 'smpte240m', bt2020nc: 'bt2020', bt2020c: 'bt2020' }[s.color_space] || 'bt709';
  return { M, R: s.color_range === 'pc' || /^yuvj/.test(s.pix_fmt || '') ? 'pc' : 'tv', MB: M === 'bt2020' ? 'bt2020' : 'bt709' };
}
function duracaoDoSom(f) {
  return +spawnSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], { encoding: 'utf8' }).stdout || 0;
}
function compoe(pecas, res) {
  const inputs = []; // [argsAntesDoI..., arquivo]
  const addIn = (pre, f) => { inputs.push([...pre, '-i', f]); return inputs.length - 1; };
  addIn(['-ss', String(V0), '-t', String(D)], VIDEO_REAL); // 0
  const fc = [];
  let cur = '[v0]';
  // A base entra como o arquivo diz que ela é (matriz e faixa; sem marca = bt709, faixa de vídeo). SDR fora de bt709/faixa de vídeo é convertido
  // uma vez aqui, passando por 10 bits (direto em 8, os cinzas clareiam uns 4 pontos); daí em diante tudo está no mesmo padrão das peças. HDR (bt2020) não muda de matriz.
  const { M, R, MB } = corDaBase(VIDEO_REAL), padrao = M === MB && R === 'tv';
  fc.push(`[0:v]fps=${FPS},scale=${LARGURA}:${ALTURA}:flags=lanczos${padrao ? '' : `+accurate_rnd+full_chroma_int+full_chroma_inp:in_color_matrix=${M}:in_range=${R}:out_color_matrix=${MB}:out_range=tv,format=yuv444p10le`},format=yuv420p,setsar=1${padrao ? '' : `,setparams=range=tv${MB === 'bt709' ? ':colorspace=bt709' : ''}`}[v0]`);
  let n = 0;
  const nx = () => `[v${++n}]`;
  const rgbDe = (m) => `scale=in_color_matrix=${m}:in_range=tv:flags=accurate_rnd,format=gbrp`, YUV = `scale=out_color_matrix=${MB}:out_range=tv:flags=accurate_rnd,format=yuv420p`;
  const win = (it) => `between(t\\,${it.inicio}\\,${(+it.inicio + +it.duracao).toFixed(3)})`;
  const clipe = (idx, it, neutro, antes = '', cor = '') => { // vídeo auxiliar, começando em it.inicio, preenchido com cor neutra fora dele
    const l = `[c${idx}]`;
    fc.push(`[${idx}:v]${antes}fps=${FPS},scale=${LARGURA}:${ALTURA}${cor},format=yuv420p,trim=duration=${it.duracao},setpts=PTS-STARTPTS,tpad=start_duration=${it.inicio}:start_mode=add:stop_duration=${D}:stop_mode=add:color=${neutro}${l}`);
    return l;
  };
  // a fita fica atrás do texto; com "frente": true, por cima de foto, slide, ícone e objeto
  const camada = (it) => (tipoDe(it) !== 'textura' || !ehFita(arquivo(it.code)) ? tipoDe(it) : it.frente ? 'fita-frente' : 'fita');
  const ordem = ['broll', 'efeito', 'lut', 'textura', 'fita', 'legenda', 'peca', 'motion', 'carrossel', 'icone-3d', 'icone-traco', 'objeto-3d', 'fita-frente', 'overlay', 'moldura', 'transicao'];
  const ord = [...itens].map((it, k) => ({ it, k })).filter(({ it }) => ordem.includes(tipoDe(it)))
    .sort((a, b) => ordem.indexOf(camada(a.it)) - ordem.indexOf(camada(b.it)) || a.k - b.k);
  const audio = []; // { idx, it, kind }
  // Transição toca uma vez só, do começo ao fim, no tempo que o projeto deu a ela: sem isto, a mais curta repetia e a mais longa sumia
  // com a tela coberta (projeto feito com outra peça, de outra duração). Acima de 2,5x mais lenta, ela acaba antes do tempo do item.
  const ritmo = (f, dur) => {
    const m = /Duration: (\d+):(\d+):([\d.]+)/.exec(spawnSync('ffmpeg', ['-hide_banner', '-i', f], { encoding: 'utf8' }).stderr || '');
    const d = m ? +m[1] * 3600 + +m[2] * 60 + +m[3] : 0, k = d ? dur / d : 1;
    return !d || Math.abs(dur - d) < 1.5 / FPS ? 1 : Math.min(k, 2.5);
  };
  // A mistura de cor é feita em RGB (em YUV a cor de tudo muda: a "tela" deixa o vídeo magenta). Peças seguidas ficam no mesmo RGB:
  // ir e voltar a cada peça borra a cor do vídeo inteiro, e a perda soma.
  const mistura = (t, it) => cat(it.code).mistura || (t === 'textura' ? 'overlay' : 'screen');
  let rgb = false;
  const em = (quer) => { if (quer !== rgb) { const o = nx(); fc.push(`${cur}${quer ? rgbDe(MB) : YUV}${o}`); cur = o; rgb = quer; } };
  for (const { it, k } of ord) {
    const t = camada(it).replace('-frente', ''), rr = res[k], inten = Math.max(0, Math.min(1, it.intensidade ?? 1));
    em(t === 'lut' || (['textura', 'overlay', 'transicao'].includes(t) && mistura(t, it) !== 'normal'));
    if (t === 'lut') {
      const f = arquivo(it.code);
      const a = nx(), b = nx(), c = nx(), o = nx();
      // no blend normal, a opacidade é a da PRIMEIRA entrada (o original); fora da janela do item também passa a primeira
      fc.push(`${cur}split${a}${b}`, `${b}lut3d=file='${f.replace(/\\/g, '/').replace(/:/g, '\\:').replace(/'/g, "\\'")}':interp=tetrahedral${c}`,
        `${a}${c}blend=all_mode=normal:all_opacity=${(1 - inten).toFixed(3)}:enable='${win(it)}'${o}`);
      cur = o;
    } else if (t === 'textura' || t === 'overlay' || t === 'transicao') {
      const f = arquivo(it.code), m = mistura(t, it);
      const img = /\.(png|jpe?g|webp)$/i.test(f), webm = /\.webm$/i.test(f), kr = t === 'transicao' ? ritmo(f, +it.duracao) : 1, lento = kr === 1 ? '' : `setpts=${kr.toFixed(5)}*(PTS-STARTPTS),`;
      const idx = addIn(img ? ['-loop', '1', '-t', String(D)] : [...(t === 'transicao' ? [] : ['-stream_loop', '-1']), ...(webm ? ['-c:v', 'libvpx-vp9'] : [])], f);
      const o = nx();
      if (m === 'normal') { // peça com transparência (webm) ou de tela cheia (mp4): vai por cima, sem mistura
        fc.push(`[${idx}:v]${lento}fps=${FPS},scale=${LARGURA}:${ALTURA},format=yuva420p${inten < 1 ? `,colorchannelmixer=aa=${inten}` : ''},trim=duration=${it.duracao},setpts=PTS-STARTPTS+${it.inicio}/TB[p${idx}]`,
          `${cur}[p${idx}]overlay=0:0:eof_action=pass:format=auto:enable='${win(it)}'${o}`);
      } else {
        const mode = m === 'overlay' ? 'overlay' : 'screen', l = clipe(idx, it, mode === 'overlay' ? 'gray' : 'black', lento, img ? ':out_color_matrix=bt709:out_range=tv' : ''), b = nx();
        fc.push(`${l}${rgbDe('bt709')}${b}`, `${cur}${b}blend=all_mode=${mode}:all_opacity=${inten}:enable='${win(it)}':shortest=1${o}`);
      }
      cur = o;
      if (t === 'transicao') { // som casado do catálogo, se existir
        const wa = cat(it.code).som_casado;   // caminho já resolvido pelo catálogo local (o campo o_que_faz não existe nele: #2083)
        if (wa && fs.existsSync(wa)) audio.push({ file: wa, it, vol: inten, tag: 'casado', ritmo: kr });
      }
    } else if (t === 'moldura') {
      const f = arquivo(it.code);
      const idx = addIn(['-loop', '1', '-t', String(D)], f);
      const o = nx();
      fc.push(`[${idx}:v]scale=${LARGURA}:${ALTURA},format=rgba,colorchannelmixer=aa=${inten}[m${idx}]`,
        `${cur}[m${idx}]overlay=0:0:format=auto:enable='${win(it)}'${o}`);
      cur = o;
    } else if (t === 'broll') {
      const f = arquivo(it.code), idx = addIn(['-stream_loop', '-1'], f), o = nx();
      fc.push(`[${idx}:v]fps=${FPS},scale=${LARGURA}:${ALTURA}:force_original_aspect_ratio=increase,crop=${LARGURA}:${ALTURA},format=yuv420p,trim=duration=${it.duracao},setpts=PTS-STARTPTS+${it.inicio}/TB[p${idx}]`,
        `${cur}[p${idx}]overlay=0:0:eof_action=pass:format=auto:enable='${win(it)}'${o}`);
      cur = o;
    } else if (t === 'icone-3d' || t === 'icone-traco' || t === 'objeto-3d' || t === 'carrossel' || t === 'fita') {
      // ícone/objeto do banco, no tempo do pedido; posição e tamanho: it.x, it.y (0 a 1, centro) e it.escala (fração da largura)
      const pp = (it.params || {});
      const esc = +(it.escala ?? pp.escala ?? (t === 'carrossel' || t === 'fita' ? 0.86 : t === 'objeto-3d' ? 0.5 : 0.38)), px = +(it.x ?? pp.x ?? 0.5), py = +(it.y ?? pp.y ?? (t === 'carrossel' ? 0.5 : t === 'fita' ? 0.72 : 0.42));
      const alfaV = Math.max(0, Math.min(1, it.intensidade ?? 1));
      const arqv = (t === 'icone-traco' || t === 'carrossel') ? pecas.find((x) => x.it === it).arq : arquivo(it.code);
      const img = /\.(png|jpe?g|webp)$/i.test(arqv), webm = /\.webm$/i.test(arqv);
      const idx = addIn(img ? ['-loop', '1', '-t', String(D)] : ['-stream_loop', '-1', ...(webm ? ['-c:v', 'libvpx-vp9'] : [])], arqv), o = nx();
      const f0 = +it.inicio, f1 = +(+it.inicio + +it.duracao).toFixed(3), fd = Math.min(0.25, it.duracao / 4);
      const w = Math.round(LARGURA * esc / 2) * 2;
      if (img) fc.push(`[${idx}:v]format=rgba,scale=${w}:-2:flags=lanczos${alfaV < 1 ? `,colorchannelmixer=aa=${alfaV}` : ''},fade=t=in:st=${f0}:d=${fd}:alpha=1,fade=t=out:st=${(f1 - fd).toFixed(3)}:d=${fd}:alpha=1[ic${idx}]`);
      else fc.push(`[${idx}:v]fps=${FPS},scale=${w}:-2:flags=lanczos,format=yuva420p${alfaV < 1 ? ',colorchannelmixer=aa=' + alfaV : ''},trim=duration=${it.duracao},setpts=PTS-STARTPTS+${f0}/TB,fade=t=in:st=${f0}:d=${fd}:alpha=1,fade=t=out:st=${(f1 - fd).toFixed(3)}:d=${fd}:alpha=1[ic${idx}]`);
      fc.push(`${cur}[ic${idx}]overlay=x=${LARGURA}*${px}-w/2:y=${ALTURA}*${py}-h/2:eof_action=pass:format=auto:enable='${win(it)}'${o}`);
      cur = o;
    } else if (t === 'legenda' || t === 'peca' || t === 'efeito' || t === 'motion' || t === 'carrossel') {
      const p = pecas.find((x) => x.it === it) ?? die(`item sem peça renderizada: ${it.code}`);
      const idx = addIn(p.alfa ? ['-c:v', 'libvpx-vp9'] : [], p.arq);
      const o = nx();
      const aa = p.alfa && inten < 1 ? `,colorchannelmixer=aa=${inten}` : '';   // intensidade = opacidade da sobreposição; cena cheia não mistura (duplicaria a pessoa)
      fc.push(`[${idx}:v]fps=${FPS},scale=${LARGURA}:${ALTURA}:flags=lanczos,format=${p.alfa ? 'yuva420p' : 'yuv420p'}${aa},setpts=PTS-STARTPTS+${it.inicio}/TB[p${idx}]`,
        `${cur}[p${idx}]overlay=0:0:eof_action=pass:format=auto:enable='${win(it)}'${o}`);
      cur = o;
    }
  }
  em(false);
  // áudio
  const aud = [];
  fc.push(`[0:a]aresample=48000,asetpts=PTS-STARTPTS[a0]`); aud.push('[a0]');
  for (const it of itens.filter((i) => i.tipo === 'trilha' || i.tipo === 'som')) {
    const f = arquivo(it.code), lugar = it.tipo === 'som' && /[\\/]sons[\\/]ambiente[\\/]/.test(f);   // ambiente de lugar é feito para emendar: repete até o fim do item
    const aj = cat(it.code).ajuste, volta = lugar && versaoDeAntes(f) ? Math.max(0, duracaoDoSom(f) - 1) : 0;   // a versão anterior deste som some no último segundo: cada volta entra por baixo da saída da anterior
    const idx = addIn(lugar && !volta ? ['-stream_loop', '-1'] : [], f);
    let som = `[${idx}:a]`;
    for (let k = 1; volta > 0 && k * volta < it.duracao; k++) { const o = `[v${idx}x${k}]`; fc.push(`${som}[${addIn([], f)}:a]acrossfade=d=1:c1=nofade:c2=qsin${o}`); som = o; }
    const ms = Math.round(it.inicio * 1000), v = +((it.intensidade ?? 1) * (aj ? 10 ** (aj.ganho_db / 20) : 1)).toFixed(4);
    const de = aj ? +Math.min(aj.inicio_s, Math.max(0, aj.dura_s - it.duracao)).toFixed(3) : 0, pt = +Math.min(0.5, it.duracao / 4).toFixed(3);
    const fade = it.tipo === 'trilha' ? `,afade=t=in:d=1.5,afade=t=out:st=${Math.max(it.duracao - 2, 0)}:d=2` : lugar ? `,afade=t=in:d=${pt},afade=t=out:st=${+(it.duracao - pt).toFixed(3)}:d=${pt}` : `,afade=t=out:st=${Math.max(it.duracao - 0.1, 0)}:d=0.1`;
    fc.push(`${som}aresample=48000,aformat=channel_layouts=stereo,atrim=${de}:${+(de + +it.duracao).toFixed(3)},asetpts=PTS-STARTPTS${fade},volume=${v},adelay=${ms}|${ms}[s${idx}]`);
    aud.push(`[s${idx}]`);
  }
  for (const x of audio) {
    const idx = addIn([], x.file), ms = Math.round(x.it.inicio * 1000);
    const at = x.ritmo && x.ritmo !== 1 ? (1 / x.ritmo < 0.5 ? [Math.sqrt(1 / x.ritmo), Math.sqrt(1 / x.ritmo)] : [1 / x.ritmo]).map((v) => `atempo=${v.toFixed(5)},`).join('') : '';   // o som acompanha a transição
    fc.push(`[${idx}:a]${at}aresample=48000,aformat=channel_layouts=stereo,volume=${x.vol},adelay=${ms}|${ms}[s${idx}]`);
    aud.push(`[s${idx}]`);
  }
  fc.push(`${aud.join('')}amix=inputs=${aud.length}:normalize=0:duration=first,alimiter=limit=0.97[aout]`);
  const enc = modo === 'final' ? ['-preset', 'medium', '-crf', '18'] : ['-preset', 'veryfast', '-crf', '25'];
  const args = ['-y', '-hide_banner', '-loglevel', 'error', ...inputs.flat(),
    '-filter_complex', fc.filter(Boolean).join(';'), '-map', cur, '-map', '[aout]', '-t', String(D),
    '-c:v', 'libx264', ...enc, '-pix_fmt', 'yuv420p', '-r', String(FPS), '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT];
  fs.writeFileSync(path.join(TRAB, `ffmpeg-${modo}.txt`), 'ffmpeg ' + args.map((a) => (/[\s;\[\]']/.test(a) ? JSON.stringify(a) : a)).join(' '));
  const t = Date.now();
  sh('ffmpeg', args);
  marca('ffmpeg (composição)', t);
}

// ---------- execução ----------
const TIPOS_OK = [...TIPOS_HF, ...TIPOS_ARQUIVO];
const res = itens.map((it) => { const tp = tipoDe(it); return TIPOS_OK.includes(tp) ? { ...resolve(it), tp } : { erro: `tipo sem motor: ${tp} (${it.code})` }; });
const faltam = itens.map((it, k) => ({ it, r: res[k] })).filter(({ r }) => r.erro);
if (VERIFICA) {
  itens.forEach((it, k) => console.log(`${res[k].erro ? '✖' : '✓'} ${it.code} -> ${res[k].erro || (res[k].via === 'lib' ? 'efeitos/' + res[k].chave : res[k].via + (res[k].arq ? ' ' + path.relative(SK, res[k].arq) : '') + (res[k].a_baixar ? ' (peça não instalada: será baixada na hora do render)' : ''))}`));
  process.exit(faltam.length ? 1 : 0);
}
if (faltam.length) die('itens sem renderizador (nada foi desenhado no lugar; troque por outro ou me avise):\n' + faltam.map(({ it, r }) => `  · ${it.nome || it.code} (${it.code}): ${r.erro}`).join('\n'));
console.log(`Edit Unleashed · motor · ${modo} ${LARGURA}x${ALTURA} · ${itens.length} itens · ${D}s · aliases: ${ALIASES.fonte.join(', ') || '(nenhum)'}`);
let t = Date.now();
const pecas = montaPecas(res);
marca('peças (transcrição, rosto, recorte, HyperFrames)', t);
if (AVISOS.length) fs.writeFileSync(path.join(SAIDA_DIR, `avisos-${modo}.json`), JSON.stringify(AVISOS, null, 1));
if (!A['so-pecas']) {
  compoe(pecas, res);
  tempos.total = +(((Date.now() - T0) / 1000).toFixed(1));
  fs.writeFileSync(path.join(SAIDA_DIR, `tempos-${modo}.json`), JSON.stringify({ modo, resolucao: `${LARGURA}x${ALTURA}`, duracao_video: D, tempos_s: tempos, saida: OUT, avisos: AVISOS }, null, 1));
  console.log(`✓ ${OUT}\n  total ${tempos.total} s`);
}
