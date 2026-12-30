// O motor baixa sob demanda a peça do banco que o aluno não tem instalada (OPR-316, refeito na 10.4.0).
// Todo aluno tem direito ao banco inteiro; o banco essencial, que a instalação baixa, traz só uma parte. Aqui o motor acha a peça
// no índice que vai com o produto (scripts/pecas_github.json), baixa o anexo do repositório privado do BLACK UNLEASHED com o
// login do GitHub que a instalação já fez (`gh auth token`), grava na pasta do banco do aluno (a mesma da mídia: MIDIA_DIR |
// `midia_dir:` do _Sistema/config.md, resolvida por catalogo_local.pastaMidia = midia_dir.py), confere o sha256 e devolve. Regras:
//   · sem chave própria: quem prova o acesso é a conta do GitHub. Conta sem acesso ao repositório não baixa nada;
//   · nunca rebaixa nem apaga peça já instalada (se o arquivo final existe, não baixa de novo, não toca);
//   · grava em `<arquivo>.parte` e só renomeia para o nome final com o sha256 conferido; o download retoma do ponto onde parou (Range);
//   · tentativa limitada (3 por peça); endereço vencido (403) ou perto de vencer pede um novo só dessa peça;
//   · nunca lança erro: sem rede / sem login / sem acesso / peça fora do índice → texto claro em pt-br por peça, as outras seguem;
//   · o token só vai para api.github.com, nunca para o endereço temporário do arquivo; token e endereço nunca vão para o log.
// Sem dependência externa: Node 22+ (fetch global). `fetchFn`, `dormir`, `tokenFn` e `indice` são injetáveis para teste.
import { existsSync, mkdirSync, statSync, renameSync, createReadStream } from 'node:fs';
import { open } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { dirname, join, resolve, relative, isAbsolute, delimiter } from 'node:path';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { homedir } from 'node:os';
import { pastaMidia, pecaNova } from './catalogo_local.mjs';

export const API = 'https://api.github.com';
export const ARQ_INDICE = join(dirname(fileURLToPath(import.meta.url)), '..', 'pecas_github.json');
const TTL_S = 240;            // o endereço temporário do GitHub vale poucos minutos: pede outro antes disso
export const TENTATIVAS = 3;
const POR_LOTE = 20;          // quantas peças resolve de cada vez (cada uma é um pedido ao GitHub)
const FOLGA_URL_S = 20;       // pede URL nova se faltam menos que isso para vencer
const PRIMEIRO_TEMPO_MS = 1500;

const SHA = /^[0-9a-f]{64}$/;
const CHAVE_OK = /^Banco-[A-Za-z0-9_-]+\/[^\\:*?"<>|%?]+$/;
const dormirPadrao = (ms) => new Promise((r) => setTimeout(r, ms));

// onde está o GitHub CLI (o mesmo que a instalação usou para o login). null se não há.
export function acharGh(env = process.env) {
  const nomes = process.platform === 'win32' ? ['gh.exe'] : ['gh'];   // .cmd não: o Node não o executa sem shell
  const pastas = String(env.PATH || env.Path || '').split(delimiter).filter((p) => p && isAbsolute(p));   // pasta relativa (".") no PATH não vale
  const casa = env.HOME || env.USERPROFILE || homedir();
  pastas.push(join(casa, '.local', 'bin'), '/opt/homebrew/bin', '/usr/local/bin');
  if (process.platform === 'win32') pastas.push(join(env.ProgramFiles || 'C:\\Program Files', 'GitHub CLI'), join(env.LOCALAPPDATA || join(casa, 'AppData', 'Local'), 'Programs', 'GitHub CLI'));
  for (const p of pastas) for (const n of nomes) { const c = join(p, n); try { if (statSync(c).isFile()) return c; } catch { } }
  return null;
}

let INDICE_LIDO;
export function lerIndice(arq = ARQ_INDICE) {
  if (arq === ARQ_INDICE && INDICE_LIDO !== undefined) return INDICE_LIDO;
  let i = null;
  try { const j = JSON.parse(readFileSync(arq, 'utf8')); if (j && typeof j.repositorio === 'string' && j.pecas && typeof j.pecas === 'object') i = j; } catch { }
  if (arq === ARQ_INDICE) INDICE_LIDO = i;
  return i;
}

// o login do GitHub que a instalação fez. '' se não há login (ou não há gh).
export function tokenDoGitHub(env = process.env) {
  const gh = acharGh(env);
  if (!gh) return '';
  try { return String(execFileSync(gh, ['auth', 'token'], { encoding: 'utf8', timeout: 20000, stdio: ['ignore', 'pipe', 'ignore'], env })).trim(); } catch { return ''; }
}

// dá para tentar baixar? (o índice veio com o produto e há GitHub CLI; se o login vale, só a tentativa diz)
export const podeBaixar = (env = process.env) => env.EDIT_UNLEASHED_SEM_DOWNLOAD !== '1' && !!lerIndice() && !!acharGh(env);

// "05-Midia/Banco-Premium/luts/x.cube" -> "Banco-Premium/luts/x.cube" (como no índice da rota). null se não é peça de banco.
export function chaveDaPeca(rel) {
  if (typeof rel !== 'string') return null;
  const r = rel.replace(/\\/g, '/');
  const k = r.startsWith('05-Midia/') ? r.slice(9) : r;
  if (!CHAVE_OK.test(k) || k.split('/').some((p) => p === '..' || p === '.' || p === '')) return null;
  return k;
}

// onde a peça vai: <midia>/<Banco-X>/<arquivo>; se o aluno já tem essa pasta de banco dentro de uma pasta de nível
// (<midia>/Banco-Basica/Banco-Estudio/...), usa a que já existe. Nunca sai da pasta de mídia.
export function destinoDaPeca(raiz, chave) {
  const midia = pastaMidia(raiz);
  const [banco, ...resto] = chave.split('/');
  const novo = join(midia, 'Bancos', banco), antigo = join(midia, banco);   // os bancos moram em <midia>/Bancos/; o lugar antigo ainda vale
  const direto = existsSync(antigo) && !existsSync(novo) ? antigo : novo;
  let base = direto;
  if (!existsSync(direto)) {
    try {
      for (const nivel of ['Banco-Basica', 'Banco-Intermediaria', 'Banco-Completa']) {
        for (const c of [join(midia, 'Bancos', nivel, banco), join(midia, nivel, banco)]) if (existsSync(c)) { base = c; break; }
        if (base !== direto) break;
      }
    } catch { }
  }
  const dest = resolve(base, ...resto);
  const rel = relative(resolve(midia), dest);
  if (!rel || rel.startsWith('..') || isAbsolute(rel)) return null;
  return dest;
}

function sha256Arquivo(f) {
  return new Promise((ok, no) => {
    const h = createHash('sha256');
    createReadStream(f).on('data', (d) => h.update(d)).on('end', () => ok(h.digest('hex'))).on('error', no);
  });
}

class Falha extends Error {
  constructor(motivo, o = {}) { super(motivo); this.motivo = motivo; Object.assign(this, o); }
}

const MSG = {
  sem_token: 'Este computador não está com o login do GitHub que a instalação faz. Diga ao Claude "confere a instalação" para refazer o login; o resto da edição não foi afetado.',
  sem_rede: 'Sem conexão com a internet (ou o GitHub não respondeu). Conecte-se e rode de novo: o que já foi baixado fica guardado e a peça continua de onde parou.',
  401: 'O login do GitHub deste computador venceu ou não foi reconhecido. Diga ao Claude "confere a instalação" para refazer o login e tente outra vez.',
  403: 'A conta do GitHub deste computador não tem acesso ao banco do BLACK UNLEASHED. Se isso for um engano, fale com o suporte.',
  429: 'O GitHub pediu para esperar um pouco antes de baixar mais peças. Rode de novo em alguns minutos.',
  desconhecida: 'Esta peça não está no banco do BLACK UNLEASHED que dá para baixar.',
  indisponivel: 'Esta peça não está disponível para baixar agora. Diga ao Claude "tem atualização?": a versão nova traz a lista de peças em dia.',
};

async function lerJson(res) { try { return await res.json(); } catch { return {}; } }

// acha no índice e pede ao GitHub o endereço temporário de cada peça. Devolve { itens: Map(chave -> {url,bytes,sha256}|{erro}), emitido_em, ttl_s }
// ou lança Falha (definitiva quando vale para todas: sem login, sem acesso).
async function pedirLote(chaves, ctx) {
  const itens = new Map();
  for (const chave of chaves) {
    const reg = ctx.indice.pecas[chave];
    if (!Array.isArray(reg) || !Number.isInteger(reg[0])) { itens.set(chave, { peca: chave, erro: 'peca_desconhecida' }); continue; }
    let ultima = new Falha(MSG.sem_rede), achou = false;
    for (let t = 1; t <= TENTATIVAS && !achou; t++) {
      try {
        const res = await ctx.fetchFn(`${API}/repos/${ctx.indice.repositorio}/releases/assets/${reg[0]}`, {
          method: 'GET', redirect: 'manual',
          headers: { accept: 'application/octet-stream', authorization: `Bearer ${ctx.token}`, 'user-agent': 'black-unleashed-edit-unleashed', 'x-github-api-version': '2022-11-28' },
        });
        const cab = (k) => (res.headers && res.headers.get && res.headers.get(k)) || null;
        const para = cab('location');
        if ([301, 302, 303, 307, 308].includes(res.status) && para) { itens.set(chave, { peca: chave, url: para, bytes: reg[1], sha256: reg[2] }); achou = true; break; }
        if (res.status === 200) {
          // o GitHub pode entregar o arquivo direto, sem endereço temporário ("handle both a 200 or 302 response"):
          // larga esta resposta e marca a peça para ser baixada da própria API, com o login
          try { if (res.body && res.body.cancel) await res.body.cancel(); } catch { }
          itens.set(chave, { peca: chave, url: `${API}/repos/${ctx.indice.repositorio}/releases/assets/${reg[0]}`, direto: true, bytes: reg[1], sha256: reg[2] }); achou = true; break;
        }
        if (res.status === 401) throw new Falha(MSG[401], { definitiva: true });
        if (res.status === 429 || (res.status === 403 && (cab('x-ratelimit-remaining') === '0' || cab('retry-after')))) throw new Falha(MSG[429], { definitiva: true });
        if (res.status === 403 || res.status === 404) {
          // o GitHub responde 404 tanto a quem não enxerga o repositório quanto para um anexo que saiu: pergunta pelo repositório para saber qual é
          if (ctx.acesso === undefined) {
            try { const r2 = await ctx.fetchFn(`${API}/repos/${ctx.indice.repositorio}`, { method: 'GET', headers: { accept: 'application/vnd.github+json', authorization: `Bearer ${ctx.token}`, 'user-agent': 'black-unleashed-edit-unleashed' } }); ctx.acesso = r2.status === 200 ? true : ([401, 403, 404].includes(r2.status) ? false : undefined); try { if (r2.body && r2.body.cancel) await r2.body.cancel(); } catch { } }
            catch { ctx.acesso = undefined; }
          }
          if (ctx.acesso === false) throw new Falha(MSG[403], { definitiva: true });
          if (ctx.acesso === true) { itens.set(chave, { peca: chave, erro: 'indisponivel' }); achou = true; break; }
        }
        ultima = new Falha(`O GitHub respondeu com um erro inesperado (${res.status}).`);
      } catch (e) {
        if (e instanceof Falha && e.definitiva) throw e;
        ultima = e instanceof Falha ? e : new Falha(MSG.sem_rede);
      }
      if (t < TENTATIVAS) await ctx.dormir(PRIMEIRO_TEMPO_MS * 2 ** (t - 1));
    }
    if (!achou) throw ultima;
  }
  return { itens, emitido_em: Date.now(), ttl_s: TTL_S };
}

// baixa `url` em `parte`, retomando do que já existe. Devolve quando o arquivo tem exatamente `bytes`; lança Falha({expirou}) em 401/403.
async function baixarParaParte(url, parte, bytes, ctx, direto = false) {
  let n = 0;
  try { n = statSync(parte).size; } catch { }
  if (n > bytes) { renameSync(parte, parte + '.ruim'); n = 0; }   // ficou maior que o esperado: não serve; guarda como .ruim (nunca apaga)
  if (n === bytes) return;
  mkdirSync(dirname(parte), { recursive: true });
  let res;
  // O endereço é temporário e já vem assinado pelo GitHub: o token NÃO vai junto. Só aceita https.
  let alvo; try { alvo = new URL(url); } catch { throw new Falha('O GitHub devolveu um endereço de download inválido.'); }
  if (alvo.protocol !== 'https:') throw new Falha('O GitHub devolveu um endereço de download inválido.');
  const headers = n > 0 ? { range: `bytes=${n}-` } : {};
  // modo direto: o arquivo sai da própria API do GitHub, então o login vai junto, e só nesse caso e só para esse host
  if (direto) { if (alvo.origin !== API) throw new Falha('O GitHub devolveu um endereço de download inválido.'); headers.authorization = `Bearer ${ctx.token}`; headers.accept = 'application/octet-stream'; headers['user-agent'] = 'black-unleashed-edit-unleashed'; }
  try { res = await ctx.fetchFn(alvo.href, { method: 'GET', headers }); }
  catch { throw new Falha(MSG.sem_rede); }
  if (res.status === 401 || res.status === 403) throw new Falha('O link de download venceu.', { expirou: true });
  if (res.status === 416) { renameSync(parte, parte + '.ruim'); throw new Falha('O servidor não aceitou retomar o download; vou recomeçar a peça.'); }
  if (res.status !== 200 && res.status !== 206) throw new Falha(`O servidor de arquivos respondeu com um erro (${res.status}).`);
  const retoma = res.status === 206 && n > 0;     // 200 com Range = o servidor ignorou: começa do zero
  const fh = await open(parte, retoma ? 'a' : 'w');
  try {
    if (!res.body) throw new Falha(MSG.sem_rede);
    for await (const pedaco of res.body) await fh.write(pedaco);
  } catch (e) {
    throw e instanceof Falha ? e : new Falha(MSG.sem_rede);   // queda no meio: o .parte fica para retomar
  } finally { await fh.close(); }
}

// baixa 1 peça com tentativas; `dado` = {url,bytes,sha256,emitido_em,ttl_s}. `renova` pede uma URL nova só dessa peça.
async function baixarUma(chave, dado, dest, ctx, renova) {
  const parte = dest + '.parte';
  let url = dado.url, direto = !!dado.direto, emitido = dado.emitido_em, ttl = dado.ttl_s, ultima = new Falha(MSG.sem_rede);
  for (let t = 1; t <= TENTATIVAS; t++) {
    try {
      if (Date.now() - emitido > (ttl - FOLGA_URL_S) * 1000) { const n = await renova(chave); url = n.url; direto = !!n.direto; emitido = n.emitido_em; ttl = n.ttl_s; }
      await baixarParaParte(url, parte, dado.bytes, ctx, direto);
      const sz = statSync(parte).size;
      const sha = sz === dado.bytes ? await sha256Arquivo(parte) : '';
      if (sz !== dado.bytes || sha !== dado.sha256) {
        renameSync(parte, parte + '.ruim');
        throw new Falha('O arquivo baixado veio diferente do esperado (conferência sha256 falhou).');
      }
      if (existsSync(dest)) return;                    // alguém instalou enquanto isso: não troca o que já está lá
      renameSync(parte, dest);
      return;
    } catch (e) {
      if (e instanceof Falha && e.definitiva) throw e;
      if (e instanceof Falha && e.expirou) { const n = await renova(chave); url = n.url; direto = !!n.direto; emitido = n.emitido_em; ttl = n.ttl_s; ultima = e; continue; }
      ultima = e instanceof Falha ? e : new Falha(MSG.sem_rede);
      if (t < TENTATIVAS) await ctx.dormir(PRIMEIRO_TEMPO_MS * 2 ** (t - 1));
    }
  }
  throw ultima;
}

// chaves: lista de "Banco-X/arquivo" (ou "05-Midia/Banco-X/arquivo"). Devolve Map(chave -> {ok:true, caminho, ja_tinha} | {ok:false, motivo}).
export async function baixarPecas(chaves, opt = {}) {
  const { raiz, env = process.env, fetchFn = globalThis.fetch, dormir = dormirPadrao, log = () => { }, tokenFn = tokenDoGitHub, indice = lerIndice() } = opt;
  const ctx = { fetchFn, dormir, indice, token: '', acesso: undefined };
  const out = new Map();
  const pendentes = [];
  for (const bruta of [...new Set(chaves)]) {
    let chave = chaveDaPeca(bruta);
    const nova = chave && pecaNova(chave);
    if (nova && !existsSync(destinoDaPeca(raiz, chave) || '')) chave = nova;   // peça que saiu do banco: baixa a que entrou no lugar
    if (!chave) { out.set(bruta, { ok: false, motivo: 'Caminho de peça inválido; nada foi baixado.' }); continue; }
    const dest = destinoDaPeca(raiz, chave);
    if (!dest) { out.set(bruta, { ok: false, motivo: 'Caminho de peça inválido; nada foi baixado.' }); continue; }
    if (existsSync(dest)) { out.set(bruta, { ok: true, caminho: dest, ja_tinha: true }); continue; }   // já instalada: não rebaixa
    pendentes.push({ bruta, chave, dest });
  }
  if (!pendentes.length) return out;
  if (env.EDIT_UNLEASHED_SEM_DOWNLOAD === '1') { for (const p of pendentes) out.set(p.bruta, { ok: false, motivo: 'O download automático de peças está desligado neste computador.' }); return out; }
  if (!indice) { for (const p of pendentes) out.set(p.bruta, { ok: false, motivo: 'Esta versão do BLACK UNLEASHED ainda não traz a lista de peças para baixar. Diga ao Claude "tem atualização?".' }); return out; }
  // peça fora do índice nem precisa de login para ser recusada
  const conhecidas = pendentes.filter((p) => Array.isArray(indice.pecas[p.chave]));
  for (const p of pendentes) if (!conhecidas.includes(p)) out.set(p.bruta, { ok: false, motivo: MSG.desconhecida });
  if (!conhecidas.length) return out;
  pendentes.length = 0; pendentes.push(...conhecidas);
  ctx.token = typeof fetchFn === 'function' ? String((await tokenFn(env)) || '') : '';
  if (!ctx.token) { for (const p of pendentes) out.set(p.bruta, { ok: false, motivo: MSG.sem_token }); return out; }

  let parar = null;     // falha que vale para todos (sem login, sem acesso, limite): não adianta tentar as outras peças
  for (let i = 0; i < pendentes.length; i += POR_LOTE) {
    const lote = pendentes.slice(i, i + POR_LOTE);
    if (parar) { for (const p of lote) out.set(p.bruta, { ok: false, motivo: parar }); continue; }
    let r;
    try { r = await pedirLote(lote.map((p) => p.chave), ctx); }
    catch (e) { parar = e.motivo || MSG.sem_rede; for (const p of lote) out.set(p.bruta, { ok: false, motivo: parar }); continue; }
    const renova = async (chave) => {
      const n = await pedirLote([chave], ctx);
      const d = n.itens.get(chave);
      if (!d || d.erro || !d.url) throw new Falha(MSG.desconhecida, { definitiva: true });
      return { url: d.url, direto: !!d.direto, emitido_em: n.emitido_em, ttl_s: n.ttl_s };
    };
    for (const p of lote) {
      const d = r.itens.get(p.chave);
      if (!d || d.erro || !d.url) { out.set(p.bruta, { ok: false, motivo: d && d.erro === 'peca_desconhecida' ? MSG.desconhecida : d && d.erro === 'indisponivel' ? MSG.indisponivel : 'O GitHub não devolveu esta peça.' }); continue; }
      if (!Number.isFinite(d.bytes) || !SHA.test(String(d.sha256 || ''))) { out.set(p.bruta, { ok: false, motivo: 'A lista de peças não traz tamanho e sha256 desta peça; por segurança não gravei.' }); continue; }
      try {
        log(`  ⬇ baixando ${p.chave} (${(d.bytes / 1048576).toFixed(1)} MB)`);
        await baixarUma(p.chave, { url: d.url, direto: !!d.direto, bytes: d.bytes, sha256: d.sha256, emitido_em: r.emitido_em, ttl_s: r.ttl_s }, p.dest, ctx, renova);
        out.set(p.bruta, { ok: true, caminho: p.dest, ja_tinha: false });
      } catch (e) {
        const motivo = e.motivo || MSG.sem_rede;
        out.set(p.bruta, { ok: false, motivo });
        if (e.definitiva) parar = motivo;
      }
    }
  }
  return out;
}

// atalho para o motor: recebe itens do catálogo (buscarLocal) e baixa tudo que está em `pecas_faltando`.
export async function baixarFaltantes(busca, opt = {}) {
  const rels = [...new Set(busca.flatMap((b) => b.pecas_faltando || []))];
  if (!rels.length) return { baixadas: 0, falhas: [], resultado: new Map() };
  const resultado = await baixarPecas(rels, opt);
  const falhas = [...resultado.entries()].filter(([, v]) => !v.ok).map(([k, v]) => ({ peca: k, motivo: v.motivo }));
  const baixadas = [...resultado.values()].filter((v) => v.ok && !v.ja_tinha).length;
  return { baixadas, falhas, resultado };
}
