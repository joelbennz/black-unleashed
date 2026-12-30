#!/usr/bin/env node
// Edit Unleashed · Ciclo de ajuste v2 (OPR-245, T2 do OPR-243; evolui o OPR-232)
// Entende [Edit Unleashed · ajustes] 1) TROCAR … 2) ADICIONAR … 3) REMOVER … 4) MUDAR …  e  [Edit Unleashed · exportar]. Frase fora do padrao = PENDENTE.
// pedido colado -> edicao.json -> previa 540p -> linha-do-tempo.html (tudo local, sem servidor)
//
// Uso (na pasta do video do aluno, onde estao edicao.json e previa-540p.mp4):
//   node ciclo_ajuste.mjs --pasta <pasta> --pedido '[Edit Unleashed · ajuste] item: peca · two ("GIGANTE") em 00:02–00:06 → deixa mais curto'
//   node ciclo_ajuste.mjs --pasta <pasta> --arquivo-pedido pedido.txt        (varias linhas coladas de uma vez)
//   ... --dry         so mostra o que mudaria, nao grava nada
//   ... --sem-motor   aplica no JSON e regenera o HTML, sem re-renderizar a previa
//
// Motor de render (OPR-231): comando em --motor ou EDIT_UNLEASHED_MOTOR, com {edicao} {saida} {escala} {altura}.
//   ex.: --motor 'node motor.mjs {edicao} --out {saida} --escala {escala}'   (escala 0.5 = 540p, 1 = 1080p)
// Sem motor configurado: o JSON e o HTML sao atualizados e o aviso "previa nao re-renderizada" sai na tela.
//
// Codigos de saida: 0 tudo aplicado · 2 algum pedido ficou PENDENTE (precisa de decisao humana, nada foi chutado) · 1 erro.
import {readFileSync, writeFileSync, existsSync, mkdirSync, copyFileSync, appendFileSync, readdirSync, mkdtempSync, rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {execFileSync, spawnSync} from 'node:child_process';
import {montarComando} from './lib/comando.mjs';
import {join, dirname, resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {buscar as buscarLocal} from './lib/catalogo_local.mjs';
import {podeBaixar} from './lib/baixar_peca.mjs';
import {ehFita} from './lib/tipos.mjs';

const PYTHON = process.platform === 'win32' ? 'python' : 'python3'; // Windows nao tem python3 (OPR-272)
const AQUI = dirname(fileURLToPath(import.meta.url));
const a = process.argv.slice(2);
const opt = (k, d) => { const i = a.indexOf('--' + k); return i >= 0 ? a[i + 1] : d; };
const flag = (k) => a.includes('--' + k);
const PASTA = resolve(opt('pasta', '.'));
const DRY = flag('dry');
// motor padrao = OPR-231 (render_edicao.mjs), ao lado desta pasta; --trabalho-motor aponta o cache/transcricao/base.mp4
const MOTOR_PADRAO = join(AQUI, 'render_edicao.mjs');
const TRAB_MOTOR = opt('trabalho-motor', process.env.EDIT_UNLEASHED_TRABALHO || '');
const MOTOR_TXT = opt('motor', process.env.EDIT_UNLEASHED_MOTOR || '');
// Sem shell (OPR-272): modelo = string do usuario (tokenizada em lib/comando.mjs) ou array padrao.
const MOTOR = flag('sem-motor') ? null : (MOTOR_TXT || (existsSync(MOTOR_PADRAO) ? ['node', MOTOR_PADRAO, '{edicao}', '{modo}', '--out', '{saida}', ...(TRAB_MOTOR ? ['--trabalho', TRAB_MOTOR, '--video', join(TRAB_MOTOR, 'base.mp4')] : [])] : null));
const GERADOR = existsSync(join(AQUI, 'lib', 'gerar_linha_do_tempo.mjs')) ? join(AQUI, 'lib', 'gerar_linha_do_tempo.mjs') : join(AQUI, 'gerar_linha_do_tempo.mjs');

const J = join(PASTA, 'edicao.json');
if (!existsSync(J)) { console.error(`Nao achei ${J}`); process.exit(1); }
let texto = opt('pedido', '');
if (opt('arquivo-pedido')) texto += '\n' + readFileSync(opt('arquivo-pedido'), 'utf8');
if (!texto.trim()) { console.error('Faltou o pedido (--pedido "..." ou --arquivo-pedido arq.txt)'); process.exit(1); }

// ---------- utilidades de texto ----------
const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
const mmss = (s) => { s = Math.max(0, Math.floor(s + 1e-6)); return String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); };
const tempo = (m, s) => (+m) * 60 + (+s);
const r2 = (x) => Math.round(x * 100) / 100;
const num = (s) => parseFloat(String(s).replace(',', '.'));

// ---------- le o pedido colado ----------
// Formas aceitas: (v2) "[Edit Unleashed · ajustes] 1) TROCAR … 2) ADICIONAR … 3) REMOVER … 4) MUDAR …" (varios verbos numa mensagem,
// na mesma linha ou em varias) · (v1) "[Edit Unleashed · ajuste] item: …" · "[… · ajuste geral] …" · "[… · exportar]".
const VERBOS = 'TROCAR|ADICIONAR|REMOVER|MUDAR';
const JANELA = '\\(\\s*(\\d{1,2}):(\\d{2})\\s*[–—-]\\s*(\\d{1,2}):(\\d{2})\\s*\\)';
function lerVerbos(corpo, bruto) {
  // quebra em "1) VERBO …" (o ")" de "(00:16–00:20)" nao conta: exige VERBO logo depois)
  // verbo em qualquer caixa, ou qualquer PALAVRA EM MAIUSCULAS (vira "ilegivel", em vez de colar no item anterior)
  const anyCase = VERBOS.split('|').map((v) => [...v].map((c) => `[${c}${c.toLowerCase()}]`).join('')).join('|');
  const reNum = new RegExp(`(?:^|\\s)\\d{1,2}\\)\\s+(?=(?:${anyCase})\\b|[A-ZÇÃÉÊÍÓÚ]{4,}\\b)`, 'g');
  let partes = corpo.split(reNum).map((s) => s.trim()).filter(Boolean);
  if (partes.length === 1 && !new RegExp(`^(?:${VERBOS})\\b`, 'i').test(partes[0])) partes = [partes[0]];
  const out = [];
  for (const p of partes) {
    let m;
    const v = (p.match(new RegExp(`^(${VERBOS})\\b`, 'i')) || [])[1]?.toUpperCase();
    if (!v) { out.push({tipo: 'ilegivel', bruto: p, motivo: `não começa por TROCAR, ADICIONAR, REMOVER ou MUDAR: "${p}"`}); continue; }
    if (v === 'TROCAR') {
      m = p.match(new RegExp(`^TROCAR\\s+(.+?)\\s*${JANELA}\\s*(?:→|->|=>)\\s*(.+)$`, 'i'));
      if (!m) m = p.match(/^TROCAR\s+(.+?)\s*(?:→|->|=>)\s*(.+)$/i), m && m.splice(2, 0, undefined, undefined, undefined, undefined);
      if (!m) { out.push({tipo: 'ilegivel', bruto: p, motivo: 'TROCAR sem "→ video:<tipo>:<peça>"'}); continue; }
      out.push({tipo: 'v-trocar', bruto: p, ref: m[1].trim(), ini: m[2] != null ? tempo(m[2], m[3]) : null, fim: m[4] != null ? tempo(m[4], m[5]) : null, alvo: m[6].trim()});
    } else if (v === 'ADICIONAR') {
      m = p.match(/^ADICIONAR\s+(video:[a-z_]+:\S+?)\s+em\s+(\d{1,2}):(\d{2})(?:\s*(?:[–—-]|ate|até|a)\s*(\d{1,2}):(\d{2}))?(?:\s+por\s+(\d+(?:[.,]\d+)?)\s*s)?\s*\.?$/i);
      if (!m) { out.push({tipo: 'ilegivel', bruto: p, motivo: 'ADICIONAR sem "video:<tipo>:<peça> em MM:SS"'}); continue; }
      out.push({tipo: 'v-adicionar', bruto: p, codigo: m[1], ini: tempo(m[2], m[3]), fim: m[4] != null ? tempo(m[4], m[5]) : null, dur: m[6] != null ? num(m[6]) : null});
    } else if (v === 'REMOVER') {
      m = p.match(new RegExp(`^REMOVER\\s+(.+?)\\s*(?:${JANELA})?\\s*\\.?$`, 'i'));
      if (!m) { out.push({tipo: 'ilegivel', bruto: p, motivo: 'REMOVER sem o nome do item'}); continue; }
      out.push({tipo: 'v-remover', bruto: p, ref: m[1].trim(), ini: m[2] != null ? tempo(m[2], m[3]) : null, fim: m[4] != null ? tempo(m[4], m[5]) : null});
    } else {
      m = p.match(new RegExp(`^MUDAR\\s+(.+?)\\s*(?:${JANELA})?\\s*:\\s*(.+)$`, 'i'));
      if (!m) { out.push({tipo: 'ilegivel', bruto: p, motivo: 'MUDAR sem "<item>: o que mudar"'}); continue; }
      if (norm(m[1]).trim() === 'geral') out.push({tipo: 'geral', bruto: p, pedido: m[6].trim()});
      else out.push({tipo: 'v-mudar', bruto: p, ref: m[1].trim(), ini: m[2] != null ? tempo(m[2], m[3]) : null, fim: m[4] != null ? tempo(m[4], m[5]) : null, pedido: m[6].trim()});
    }
  }
  return out;
}
function lerPedidos(t) {
  const out = [];
  const linhas = t.split(/\n/);
  for (let i = 0; i < linhas.length; i++) {
    const linha = linhas[i].trim();
    if (!linha.includes('[Edit Unleashed')) continue;
    const tag = (linha.match(/\[Edit Unleashed\s*[·.-]\s*([^\]]+)\]/) || [])[1] || '';
    let resto = linha.replace(/^.*?\]\s*/, '');
    const k = norm(tag).trim();
    if (k.startsWith('exportar')) out.push({tipo: 'exportar', bruto: linha});
    else if (k.startsWith('ajuste geral')) out.push({tipo: 'geral', pedido: resto.trim(), bruto: linha});
    else if (k.startsWith('ajustes')) {
      // o pedido pode continuar nas linhas seguintes (ate a proxima tag)
      while (i + 1 < linhas.length && !linhas[i + 1].includes('[Edit Unleashed')) resto += ' ' + linhas[++i].trim();
      out.push(...lerVerbos(resto.trim(), linha));
    } else if (k.startsWith('ajuste')) {
      const m = resto.match(/^item:\s*(.+?)\s+em\s+(\d{1,2}):(\d{2})\s*[–—-]\s*(\d{1,2}):(\d{2})\s*(?:→|->|=>)\s*(.+)$/);
      if (!m) { out.push({tipo: 'ilegivel', bruto: linha, motivo: 'formato do pedido não reconhecido (esperado: item: <peça> em MM:SS–MM:SS → <pedido>)'}); continue; }
      out.push({tipo: 'item', ref: m[1], ini: tempo(m[2], m[3]), fim: tempo(m[4], m[5]), pedido: m[6].trim(), bruto: linha});
    }
  }
  return out;
}

// ---------- catalogo (busca.json da pasta) e nome que a tela mostra ----------
const BUSCA_J = join(PASTA, 'busca.json');
let CATALOGO = existsSync(BUSCA_J) ? JSON.parse(readFileSync(BUSCA_J, 'utf8')) : [];
const limpa = (s) => s.replace(/\s*\([^)]*\)\s*$/, '').split(' · ')[0].trim(); // igual ao gerador
const idDe = (code) => code.split(':').slice(2).join(':');
function nomeVisivel(it) {
  const c = CATALOGO.find((x) => x.codigo === it.code) || {};
  return it.nome && it.nome !== idDe(it.code) ? it.nome : (c.nome ? limpa(c.nome) : idDe(it.code));
}
// OPR-291: o catalogo vem so do aliases.json da skill + banco instalado (lib/catalogo_local.mjs); sem cardapio.py.
function buscarNoCardapio(codigos) {
  if (!codigos.length) return [];
  try { return buscarLocal(codigos); } catch { return []; }
}

// ---------- o que o motor sabe renderizar ----------
// O motor (render_edicao.mjs) resolve cada codigo por alias (aliases.json da skill) para a pasta original de estudio-video/efeitos/.
// Em vez de uma lista fixa, perguntamos a ele: `render_edicao.mjs <edicao> --verifica` (resolve sem renderizar; exit 1 = sem renderizador).
const MOTOR_ARQ = existsSync(MOTOR_PADRAO) ? MOTOR_PADRAO : '';
const _verif = new Map();
// devolve null se o motor renderiza, ou o motivo da recusa (texto claro para o aluno)
function recusaDoMotor(codigo) {
  if (!/^video:[a-z_]+:\S+$/.test(codigo)) return `"${codigo}" não é um código video:<tipo>:<peça>`;
  const tipo = codigo.split(':')[1];
  const c = (CATALOGO.find((x) => x.codigo === codigo)) || buscarNoCardapio([codigo]).find((x) => x.codigo === codigo);
  if (c && c.faltando_banco && podeBaixar()) { if (!CATALOGO.find((x) => x.codigo === codigo)) CATALOGO.push(c); return null; }   // OPR-316: peça de banco não instalada é baixada pelo motor na hora do render
  if (!c || c.erro) return c && c.faltando_banco ? `"${codigo}": ${c.erro}` : `"${codigo}" não existe no catálogo da skill${c && c.parecidos && c.parecidos.length ? ' (parecidos: ' + c.parecidos.join(', ') + ')' : ''}`;
  if (!CATALOGO.find((x) => x.codigo === codigo)) CATALOGO.push(c);
  if (!MOTOR_ARQ) return null;
  if (_verif.has(codigo)) return _verif.get(codigo);
  const tmp = mkdtempSync(join(tmpdir(), 'em-verifica-'));
  let motivo = null;
  try {
    writeFileSync(join(tmp, 'edicao.json'), JSON.stringify({duracao: 5, itens: [{tipo, code: codigo, nome: c.nome || codigo, inicio: 0, duracao: 1}]}));
    writeFileSync(join(tmp, 'busca.json'), JSON.stringify([c]));
    const r = spawnSync(process.execPath, [MOTOR_ARQ, join(tmp, 'edicao.json'), '--verifica', '--trabalho', tmp], {encoding: 'utf8', env: process.env});
    if (r.status !== 0) {
      const l = (r.stdout + '\n' + r.stderr).split('\n').find((x) => /^[✖✓]/.test(x) && x.startsWith('✖')) || (r.stderr || r.stdout).trim().split('\n').pop() || 'sem detalhe';
      motivo = `o motor de render não tem renderizador para "${c.nome || codigo}" (${codigo}): ${l.replace(/^✖\s*/, '').slice(0, 300)}. Nada foi trocado e a prévia segue a mesma.`;
    }
  } finally { try { rmSync(tmp, {recursive: true, force: true}); } catch { /* temp */ } }
  _verif.set(codigo, motivo);
  return motivo;
}

// ---------- acha o item no edicao.json ----------
// ref = nome que a tela mostra ("Órbita de reels"), id ("orbit"), "tipo · id" ou o formato antigo `tipo · id ("TEXTO")`
function acharItem(ed, ref, ini, fim) {
  const m = ref.match(/^([a-z_]+)\s*·\s*(.+?)(?:\s*\("(.*)"\))?$/i);
  const R = norm(ref).trim();
  let cand = [];
  if (m && ed.itens.some((it) => it.tipo === m[1])) {
    const [, tipo, id, grande] = m;
    cand = ed.itens.filter((it) => it.tipo === tipo && idDe(it.code) === id.trim());
    if (grande) { const f = cand.filter((it) => it.textoGrande === grande); if (f.length) cand = f; }
  }
  if (!cand.length) cand = ed.itens.filter((it) => { const c = CATALOGO.find((x) => x.codigo === it.code) || {}; return [nomeVisivel(it), it.nome, idDe(it.code), it.code, c.nome, c.nome && limpa(c.nome)].some((x) => x && norm(String(x)).trim() === R); });
  if (!cand.length) return {erro: `não achei nenhum item "${ref}" na edição`};
  if (ini != null && fim != null) {
    // a tela mostra o tempo em segundos inteiros: aceita 1 s de folga e fica com o mais perto
    const dist = (it) => Math.abs(it.inicio - ini) + Math.abs(it.inicio + it.duracao - fim);
    cand.sort((x, y) => dist(x) - dist(y));
    if (dist(cand[0]) > 3.01) return {erro: `"${ref}" existe, mas não em ${mmss(ini)}–${mmss(fim)} (está em ${mmss(cand[0].inicio)}–${mmss(cand[0].inicio + cand[0].duracao)})`};
    if (cand.length > 1 && Math.abs(dist(cand[1]) - dist(cand[0])) < 0.01) return {erro: `"${ref}" aparece mais de uma vez em ${mmss(ini)}–${mmss(fim)}; diga qual`};
  } else if (cand.length > 1) return {erro: `"${ref}" aparece ${cand.length} vezes na edição (${cand.map((it) => mmss(it.inicio) + '–' + mmss(it.inicio + it.duracao)).join(', ')}); diga qual (com o tempo)`};
  return {it: cand[0]};
}

// ---------- interpreta a frase do aluno ----------
// devolve lista de operacoes {op, ...} ou {pendente: "motivo"}
function interpretar(p, it, DUR) {
  const t = norm(p);
  const ops = [];
  const dur = it.duracao;
  const sec = (re) => { const m = t.match(re); return m ? num(m[1]) : null; };
  const N = '(\\d+(?:[.,]\\d+)?)';

  if (/\b(remov|remova|tira|tire|apaga|apague|exclu|delet|sem esse|sem essa|nao quero)/.test(t) && !/\btroc/.test(t)) return [{op: 'remover'}];

  // troca
  if (/\btroc|\bsubstitu|\bmuda (o|a) (efeito|peca|musica|trilha|transicao|som)/.test(t)) {
    const cod = p.match(/video:[a-z_]+:[A-Za-z0-9._:-]+/);
    const txt = p.match(/(?:texto|frase|titulo)[^"“]*["“]([^"”]+)["”]/i);
    if (cod) ops.push({op: 'trocar', codigo: cod[0]});
    else if (txt && it.tipo === 'peca') ops.push({op: 'texto', campo: 'textoGrande', valor: txt[1]});
    else {
      // "troca por legenda" / "troca pelo recibo": casa com id ou nome do cardapio, do mesmo tipo
      const cardapio = CATALOGO.map((c) => ({codigo: c.codigo, nome: c.nome}));
      const mesmoTipo = cardapio.filter((c) => c.codigo.split(':')[1] === it.tipo && c.codigo !== it.code);
      const alvo = (t.match(/\b(?:por|pelo|pela|para)\s+(?:o |a |um |uma )?([a-z0-9][a-z0-9 -]{1,40})/) || [])[1]?.trim();
      const hit = alvo && mesmoTipo.find((c) => c.codigo.endsWith(':' + alvo.replace(/ /g, '-')) || norm(c.nome) === alvo);
      if (hit) ops.push({op: 'trocar', codigo: hit.codigo});
      else return {pendente: `troca sem peça definida ("${p}"). Nada foi trocado. Opções do mesmo tipo no cardápio: ${mesmoTipo.slice(0, 6).map((c) => `${c.codigo} (${c.nome})`).join('; ') || '(cardápio não encontrado)'}. Responda com o código escolhido.`};
    }
  }

  // tempo: encurtar / alongar
  let m;
  if (/(mais curto|encurt|reduz|diminu)/.test(t)) {
    const n = sec(new RegExp(`(?:em|por|de)\\s+${N}\\s*s`)) ?? Math.max(0.5, r2(dur * 0.25));
    ops.push({op: 'duracao', delta: -n});
  } else if (/(mais longo|mais comprido|alonga|aument|estende|prolonga)/.test(t)) {
    const n = sec(new RegExp(`(?:em|por|de)\\s+${N}\\s*s`)) ?? Math.max(0.5, r2(dur * 0.25));
    ops.push({op: 'duracao', delta: +n});
  }
  if ((m = t.match(new RegExp(`dura(?:r|cao)?\\s+(?:de\\s+|para\\s+|so\\s+)?${N}\\s*s`)))) ops.push({op: 'duracao', valor: num(m[1])});

  // inicio
  if ((m = t.match(new RegExp(`(?:adianta|adiante|antecipa|puxa|mais cedo)\\D*?${N}\\s*s`)))) ops.push({op: 'inicio', delta: -num(m[1]), mantemFim: false});
  else if ((m = t.match(new RegExp(`(?:atrasa|atrase|adia|empurra|mais tarde)\\D*?${N}\\s*s`)))) ops.push({op: 'inicio', delta: +num(m[1]), mantemFim: false});
  else if ((m = t.match(new RegExp(`comeca\\s+${N}\\s*s\\s+(antes|depois)`)))) ops.push({op: 'inicio', delta: (m[2] === 'antes' ? -1 : 1) * num(m[1]), mantemFim: true});
  else if ((m = t.match(/comeca\s+(?:em|no|aos)\s+(\d{1,2}):(\d{2})/))) ops.push({op: 'inicio', valor: tempo(m[1], m[2]), mantemFim: true});
  if ((m = t.match(new RegExp(`(?:termina|acaba|fim)\\s+${N}\\s*s\\s+(antes|depois)`)))) ops.push({op: 'fim', delta: (m[2] === 'antes' ? -1 : 1) * num(m[1])});
  else if ((m = t.match(/(?:termina|acaba|fim)\s+(?:em|no|aos)\s+(\d{1,2}):(\d{2})/))) ops.push({op: 'fim', valor: tempo(m[1], m[2])});

  // intensidade
  if (/(mais forte|mais intens|mais marcad|mais alt[oa]|aumenta a intens)/.test(t)) ops.push({op: 'intensidade', delta: +0.15});
  else if (/(mais suave|mais fraco|menos intens|mais discret|mais baixo|diminui a intens|mais calmo)/.test(t)) ops.push({op: 'intensidade', delta: -0.15});

  // texto
  if ((m = p.match(/(?:texto|frase|titulo|legenda)[^"“]*["“]([^"”]+)["”]/i)) && !ops.some((o) => o.op === 'texto') && it.tipo === 'peca' && !/troc/.test(t)) ops.push({op: 'texto', campo: 'textoGrande', valor: m[1]});

  if (!ops.length) return {pendente: 'nao reconheci uma mudanca de tempo, troca, intensidade ou texto nessa frase; precisa de leitura humana. Nada foi alterado.'};
  return ops;
}

const fitaDoCodigo = (codigo) => ehFita((CATALOGO.find((x) => x.codigo === codigo) || {}).onde);

// ---------- aplica uma operacao (devolve descricao, ou lança erro) ----------
function aplicar(it, o, DUR) {
  const antes = `${mmss(it.inicio)}–${mmss(it.inicio + it.duracao)}`;
  const MIN = 0.3;
  const fimAtual = () => it.inicio + it.duracao;
  switch (o.op) {
    case 'duracao': {
      const novo = o.valor ?? it.duracao + o.delta;
      it.duracao = r2(Math.min(Math.max(MIN, novo), DUR - it.inicio));
      return `duração ${o.valor != null ? 'fixada em' : o.delta < 0 ? 'encurtada para' : 'alongada para'} ${it.duracao}s`;
    }
    case 'inicio': {
      const fim = fimAtual();
      let ini = o.valor ?? it.inicio + o.delta;
      ini = Math.min(Math.max(0, ini), DUR - MIN);
      it.inicio = r2(ini);
      if (o.mantemFim) it.duracao = r2(Math.max(MIN, fim - it.inicio)); // "comeca antes" = mesmo fim, item mais longo
      else it.inicio = r2(Math.min(it.inicio, DUR - it.duracao)); // "adianta/atrasa" = desliza o bloco inteiro
      return `início em ${it.inicio}s`;
    }
    case 'fim': {
      const fim = Math.min(DUR, Math.max(it.inicio + MIN, o.valor ?? fimAtual() + o.delta));
      it.duracao = r2(fim - it.inicio);
      return `fim em ${r2(fim)}s`;
    }
    case 'trocar': {
      const tipo = o.codigo.split(':')[1];
      const TIPO_OK = {peca: ['peca'], efeito: ['efeito'], overlay: ['overlay'], transicao: ['transicao'], lut: ['lut'], textura: ['textura'], moldura: ['moldura'], trilha: ['trilha'], som: ['som'], legenda: ['legenda']};
      if (tipo !== it.tipo && !(TIPO_OK[it.tipo] || []).includes(tipo)) throw new Error(`troca entre tipos diferentes (${it.tipo} → ${tipo}) não é feita no ajuste de item`);
      const id = o.codigo.split(':').slice(2).join(':');
      const era = fitaDoCodigo(it.code), vai = fitaDoCodigo(o.codigo);
      it.code = o.codigo; it.nome = id;
      if (era === vai) return `peça trocada por ${o.codigo}`;
      // fita é uma peça na tela por alguns segundos; as outras texturas cobrem o vídeo todo
      if (vai) { it.inicio = r2(Math.min(it.inicio, Math.max(0, DUR - MIN))); it.duracao = r2(Math.min(3, DUR - it.inicio)); it.intensidade = 1; }
      else { it.inicio = 0; it.duracao = DUR; it.intensidade = 0.45; }
      return `peça trocada por ${o.codigo}; agora ${vai ? `é uma fita, de ${mmss(it.inicio)} a ${mmss(it.inicio + it.duracao)}` : 'vale para o vídeo todo'}`;
    }
    case 'texto': it[o.campo] = o.valor; return `texto "${o.valor}"`;
    case 'intensidade': it.intensidade = r2(Math.min(1, Math.max(0.05, (it.intensidade ?? 1) + o.delta))); return `intensidade ${it.intensidade}`;
    case 'remover': it.__remover = true; return 'item removido';
  }
  throw new Error('operação desconhecida ' + o.op);
}

// ---------- ajuste geral ----------
const TIPOS_DA_PALAVRA = [
  [/legenda/, ['legenda']], [/trilha|musica/, ['trilha']], [/\bsons?\b|efeitos? sonoros?/, ['som']],
  [/textura|grao/, ['textura']], [/\bcor\b|\blut\b|cores/, ['lut']], [/moldura/, ['moldura']],
  [/transic/, ['transicao']], [/\bluz\b|flare|overlay/, ['overlay']], [/\befeitos?\b/, ['efeito', 'overlay']],
  [/texto animado|pecas?\b|lettering|motion/, ['peca']],
];
function ajusteGeral(ed, pedido, DUR) {
  // "tira a textura e deixa a trilha mais baixa" = duas ordens; cada trecho age so no que cita
  const partes = pedido.split(/\s+e\s+|;|,|\s+mas\s+/i).map((s) => s.trim()).filter(Boolean);
  if (partes.length > 1) {
    const feitos = [], pend = [];
    for (const p of partes) { const r = ajusteGeral(ed, p, DUR); if (r.feitos) feitos.push(...r.feitos); else pend.push(`"${p}": ${r.pendente}`); }
    return pend.length ? (feitos.length ? {feitos, pendente: pend.join(' | ')} : {pendente: pend.join(' | ')}) : {feitos};
  }
  const t = norm(pedido);
  const alvo = new Set();
  for (const [re, ts] of TIPOS_DA_PALAVRA) if (re.test(t)) ts.forEach((x) => alvo.add(x));
  const lista = ed.itens.filter((i) => alvo.has(i.tipo));
  const feitos = [];
  if (!alvo.size) return {pendente: 'não achei de qual parte da edição o pedido fala (legenda, trilha, cor, efeitos…). Nada foi alterado.'};
  if (/\b(sem|tira|tire|remov|remova|apaga|apague|nao quero)\b/.test(t)) {
    for (const i of lista) { i.__remover = true; feitos.push(`${i.tipo} · ${i.code.split(':').slice(2).join(':')}: removido`); }
  } else if (/(mais forte|mais intens|mais marcad|mais alt[oa]|aumenta)/.test(t) || /(mais suave|mais fraco|menos intens|mais discret|mais baix[oa]|diminui|mais calmo)/.test(t)) {
    const sobe = /(mais forte|mais intens|mais marcad|mais alt[oa]|aumenta)/.test(t);
    for (const i of lista) { aplicar(i, {op: 'intensidade', delta: sobe ? 0.15 : -0.15}, DUR); feitos.push(`${i.tipo} · ${i.code.split(':').slice(2).join(':')}: intensidade ${i.intensidade}`); }
  }
  if (!feitos.length) return {pendente: `entendi que fala de ${[...alvo].join('/')}, mas não a mudança (remover, mais forte, mais suave). Registrado em notas_gerais para o Claude resolver com o aluno.`, alvo: [...alvo]};
  return {feitos};
}

// ---------- roda ----------
const ed = JSON.parse(readFileSync(J, 'utf8'));
const DUR = ed.duracao;
const pedidos = lerPedidos(texto);
if (!pedidos.length) { console.error('Nenhuma linha "[Edit Unleashed · …]" encontrada no que foi colado.'); process.exit(1); }

// duracao padrao de um item novo (a mesma que a Linha do Tempo v2 usa ao colar/soltar)
const DUR_PADRAO = {transicao: 1.2, som: 2, efeito: 3, overlay: 3, peca: 3};
const TODO_VIDEO = ['legenda', 'lut', 'textura', 'trilha', 'moldura'];
const INT_PADRAO = {lut: 0.7, textura: 0.45, moldura: 0.9, overlay: 0.8, transicao: 0.9, efeito: 0.7, trilha: 0.25};

const relatorio = [];
let pendentes = 0, exportar = false;
const antesTxt = JSON.stringify(ed);
const pend = (q, motivo) => { pendentes++; relatorio.push({q: q.bruto, status: 'pendente', motivo}); };
const ok = (q, feito, extra = {}) => relatorio.push({q: q.bruto, status: 'ok', feito, ...extra});
const faixa = (it) => `${mmss(it.inicio)}–${mmss(it.inicio + it.duracao)}`;

// passo 1: resolve TODOS os itens citados contra a edicao como a tela a mostra (antes de qualquer mudanca do mesmo pedido)
const alvos = pedidos.map((q) => (['item', 'v-trocar', 'v-remover', 'v-mudar'].includes(q.tipo) ? acharItem(ed, q.ref, q.ini, q.fim) : null));

// passo 2: aplica na ordem em que veio
pedidos.forEach((q, n) => {
  const ach = alvos[n];
  if (q.tipo === 'exportar') { exportar = true; return ok(q, ['exportar 1080p solicitado']); }
  if (q.tipo === 'ilegivel') return pend(q, q.motivo);
  if (q.tipo === 'geral') {
    const r = ajusteGeral(ed, q.pedido, DUR);
    if (r.feitos) ok(q, r.feitos);
    if (r.pendente) { pendentes++; (ed.notas_gerais ||= []).push({pedido: q.pedido, em: new Date().toISOString()}); relatorio.push({q: r.feitos ? q.bruto + ' (parte)' : q.bruto, status: 'pendente', motivo: r.pendente}); }
    return;
  }
  if (q.tipo === 'v-adicionar') {
    const tipo = q.codigo.split(':')[1];
    const motivo = recusaDoMotor(q.codigo);
    if (motivo) return pend(q, 'RECUSADO: ' + motivo);
    if (q.ini > DUR - 0.3) return pend(q, `${mmss(q.ini)} está fora do vídeo (dura ${mmss(DUR)})`);
    const fita = fitaDoCodigo(q.codigo);
    const todo = TODO_VIDEO.includes(tipo) && !fita;
    const inicio = todo ? 0 : q.ini;
    const dur = todo ? DUR : r2(Math.min(q.fim != null ? q.fim - q.ini : (q.dur ?? DUR_PADRAO[tipo] ?? 3), DUR - inicio));
    if (dur < 0.3) return pend(q, 'o tempo pedido deixa o item com menos de 0,3 s');
    ed.itens.push({tipo, code: q.codigo, nome: idDe(q.codigo), inicio, duracao: dur, intensidade: fita ? 1 : INT_PADRAO[tipo] ?? 1, texto: '', textoGrande: '', velocidade: 2.5, arquivo: ''});
    return ok(q, [`adicionado ${q.codigo} em ${faixa({inicio, duracao: dur})}${todo ? ' (vale para o vídeo todo)' : ''}`]);
  }
  if (ach.erro) return pend(q, ach.erro);
  const it = ach.it, antes = faixa(it), nome = nomeVisivel(it);
  if (q.tipo === 'v-remover') { it.__remover = true; return ok(q, [`removido "${nome}"`], {antes, depois: 'removido'}); }
  if (q.tipo === 'v-trocar') {
    if (!/^video:[a-z_]+:\S+$/.test(q.alvo)) { // nome em vez de codigo: so se casar com UMA peca do mesmo tipo no cardapio
      const hits = CATALOGO.filter((c) => c.codigo.split(':')[1] === it.tipo && c.codigo !== it.code && norm(limpa(c.nome)) === norm(q.alvo));
      if (hits.length !== 1) return pend(q, `troca sem peça definida ("${q.alvo}"). Nada foi trocado. Responda com o código video:${it.tipo}:<peça>.`);
      q.alvo = hits[0].codigo;
    }
    const tipoAlvo = q.alvo.split(':')[1];
    if (tipoAlvo !== it.tipo) return pend(q, `RECUSADO: "${nome}" é ${it.tipo} e ${q.alvo} é ${tipoAlvo}; a troca é só dentro da mesma categoria.`);
    const motivo = recusaDoMotor(q.alvo);
    if (motivo) return pend(q, 'RECUSADO: ' + motivo);
    try { const f = aplicar(it, {op: 'trocar', codigo: q.alvo}, DUR); it.arquivo = ''; return ok(q, [`"${nome}": ${f}`], {antes, depois: faixa(it)}); } catch (e) { return pend(q, e.message); }
  }
  // 'item' (formato v1) e 'v-mudar': interpreta a frase
  const ops = interpretar(q.pedido, it, DUR);
  if (ops.pendente) return pend(q, ops.pendente);
  const trocas = ops.filter((o) => o.op === 'trocar');
  for (const o of trocas) { const mt = recusaDoMotor(o.codigo); if (mt) return pend(q, 'RECUSADO: ' + mt); }
  try {
    const feito = ops.map((o) => aplicar(it, o, DUR));
    ok(q, feito, {antes, depois: it.__remover ? 'removido' : `${faixa(it)} (${it.inicio}s → ${r2(it.inicio + it.duracao)}s)`});
  } catch (e) { pend(q, e.message); }
});
ed.itens = ed.itens.filter((i) => !i.__remover);
const mudouJson = JSON.stringify(ed) !== antesTxt;

for (const r of relatorio) {
  console.log(`${r.status === 'ok' ? '✔' : '⚠'} ${r.q}`);
  if (r.status === 'ok') console.log(`    ${r.feito.join('; ')}${r.antes ? `   [${r.antes} → ${r.depois}]` : ''}`);
  else console.log(`    PENDENTE: ${r.motivo}`);
}
if (DRY) { console.log('\n(--dry: nada foi gravado)'); process.exit(pendentes ? 2 : 0); }

// ---------- grava (com historico: nunca apaga) ----------
if (mudouJson) {
  const hist = join(PASTA, 'historico'); mkdirSync(hist, {recursive: true});
  const n = String(readdirSync(hist).filter((f) => f.startsWith('edicao-')).length + 1).padStart(3, '0');
  copyFileSync(J, join(hist, `edicao-${n}-antes.json`));
  writeFileSync(J, JSON.stringify(ed, null, 2) + '\n');
}
appendFileSync(join(PASTA, 'ajustes.log.jsonl'), relatorio.map((r) => JSON.stringify({em: new Date().toISOString(), ...r})).join('\n') + '\n');

// ---------- previa / exportacao ----------
function rodaMotor(escala, saida) {
  if (!MOTOR) return false;
  const [exe, ...args] = montarComando(MOTOR, {edicao: J, saida, escala, altura: escala === 1 ? '1080' : '540', modo: escala === 1 ? '--final 1080p' : '--previa 540p'});
  console.log(`\n▶ motor (${escala === 1 ? '1080p' : '540p'}): ${[exe, ...args].join(' ')}`);
  execFileSync(exe, args, {stdio: 'inherit', cwd: PASTA});
  return true;
}
let previaOk = false, exportou = false;
const PREVIA = join(PASTA, 'previa-540p.mp4');
if (mudouJson) {
  const tmp = join(PASTA, 'previa-540p.novo.mp4');
  try {
    if (rodaMotor(0.5, tmp) && existsSync(tmp)) { if (existsSync(PREVIA)) { const hist = join(PASTA, 'historico'); mkdirSync(hist, {recursive: true}); copyFileSync(PREVIA, join(hist, `previa-${Date.now()}.mp4`)); } copyFileSync(tmp, PREVIA); previaOk = true; }
  } catch (e) { console.error('⚠ o motor falhou; o JSON ficou salvo, a prévia continua a antiga:', e.message); }
}
if (exportar) {
  try { if (!rodaMotor(1, join(PASTA, 'final-1080p.mp4'))) console.log('\n⚠ exportar 1080p pedido, mas não há motor configurado (--motor / EDIT_UNLEASHED_MOTOR). Nada foi renderizado.'); else { exportou = true; console.log('✔ final-1080p.mp4 gerado'); } }
  catch (e) { console.error('⚠ o motor falhou no 1080p:', e.message); }
}

// ---------- catalogo: peca nova entra com ficha e miniatura do banco local ----------
const faltam = [...new Set(ed.itens.map((i) => i.code))].filter((c) => !CATALOGO.find((x) => x.codigo === c));
if (faltam.length) CATALOGO.push(...buscarNoCardapio(faltam));
writeFileSync(BUSCA_J, JSON.stringify(CATALOGO, null, 1));

// ---------- versao.json ----------
const VJ = join(PASTA, 'versao.json');
const vAnt = existsSync(VJ) ? JSON.parse(readFileSync(VJ, 'utf8')) : {versao: 0, historico: []};
const versao = mudouJson ? vAnt.versao + 1 : vAnt.versao;
const resumo = {
  versao, atualizado_em: new Date().toISOString(), duracao: ed.duracao, itens: ed.itens.length,
  previa: {arquivo: 'previa-540p.mp4', renderizada_nesta_versao: previaOk, motivo_se_nao: mudouJson && !previaOk ? 'sem motor ou motor falhou' : (mudouJson ? '' : 'nada mudou'), }, 
  exportada: exportou ? 'final-1080p.mp4' : (vAnt.exportada || null),
  ultimo_pedido: relatorio.map((r) => ({pedido: r.q, status: r.status, ...(r.status === 'ok' ? {feito: r.feito} : {motivo: r.motivo})})),
  pendentes,
  mudancas_da_versao: mudouJson ? relatorio.filter((r) => r.status === 'ok' && !r.feito?.[0]?.startsWith('exportar')).map((r) => r.feito.join('; ')) : (vAnt.mudancas_da_versao || []),
  historico: [...(vAnt.historico || []), ...(mudouJson || exportou ? [{versao, em: new Date().toISOString(), aplicados: relatorio.filter((r) => r.status === 'ok').length, pendentes}] : [])],
};
writeFileSync(VJ, JSON.stringify(resumo, null, 2) + '\n');

// ---------- HTML novo (Linha do Tempo v2) ----------
const titulo = opt('titulo', ed.titulo || 'Sua edição');
const arquivo = opt('arquivo', ed.arquivo || '');
const aplicados = resumo.mudancas_da_versao;
execFileSync(process.execPath, [GERADOR, J, '--catalogo', BUSCA_J, '--previa', 'previa-540p.mp4', '--out', PASTA, '--saida', 'linha-do-tempo.html', '--titulo', titulo, '--versao', String(versao), '--mudancas', JSON.stringify(aplicados), ...(arquivo ? ['--arquivo', arquivo] : [])], {stdio: 'inherit', cwd: PASTA});
if (mudouJson && !previaOk) console.log('⚠ a prévia (mp4) NÃO foi re-renderizada (sem motor ou motor falhou). O HTML já mostra a edição nova; o vídeo ainda é o anterior.');
if (pendentes) console.log(`\n⚠ ${pendentes} pedido(s) PENDENTES/RECUSADOS (nada chutado, nada alterado neles). Veja acima.`);
console.log(`versão ${versao} · versao.json e linha-do-tempo.html gravados em ${PASTA}`);
process.exit(pendentes ? 2 : 0);
