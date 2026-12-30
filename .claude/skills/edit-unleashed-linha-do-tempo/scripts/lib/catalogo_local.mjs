// OPR-291 (decisão do Arquiteto/OPR-288, opção b): resolve código `video:<tipo>:<id>` SÓ pelo aliases.json da skill
// + os arquivos que o aluno tem instalados. Não usa cardapio.py nem itens.json (o front não leva nenhum dos dois).
// Devolve objetos no mesmo formato que o motor/ciclo/gerador já liam de `cardapio.py busca`:
//   { codigo, nome, categoria, onde, arquivos, trecho_s, status, [erro, parecidos] }
// Nada daqui lê pasta de terceiros: `previa_arquivo` do aliases.json nunca vira clip_demo (aponta para módulo Studio/21st).
// Item cujo arquivo é de um banco que o aluno não instalou (ex.: peça nova num banco de versão anterior) volta com `erro` explicando.
import { readFileSync, existsSync, readdirSync, statSync, realpathSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join, dirname, resolve, isAbsolute } from 'node:path';
import { homedir } from 'node:os';
import { fileURLToPath } from 'node:url';

const AQUI = dirname(fileURLToPath(import.meta.url));
export const ALIASES_PADRAO = join(AQUI, '..', 'aliases.json');

// raiz do cofre = pasta que contém `.claude/skills/<skill>/` (a skill mora em <raiz>/.claude/skills/edit-unleashed-linha-do-tempo)
export function raizDoCofre(inicio = AQUI) {
  let d = resolve(inicio);
  for (let i = 0; i < 12; i++) {
    if (existsSync(join(d, '.claude', 'skills'))) return d;
    const p = dirname(d); if (p === d) break; d = p;
  }
  return null;
}

const TIPOS_BANCO = new Set(['lut', 'textura', 'moldura', 'overlay', 'transicao', 'trilha', 'som', 'icone-3d', 'icone-traco']);
const EXT_FONTE = /\.(ttf|otf|woff2)$/i;

// Peças que saíram do banco -> a que entrou no lugar (a mesma tabela que o estudio-video/scripts/pecas_trocadas.py lê).
// Projeto que cita a peça antiga pelo caminho recebe a nova; enquanto a antiga existir no disco, o caminho dela vale. Pelo código, já vale a nova.
export const TROCAS_PADRAO = join(AQUI, '..', '..', '..', 'estudio-video', 'base', 'pecas-trocadas.json');
let _trocas = null;
function trocas(arq) {
  if (!_trocas || _trocas.arq !== arq) {
    let t = {}, fichas = {}; try { ({ trocas: t = {}, novas: fichas = {} } = JSON.parse(readFileSync(arq, 'utf8'))); } catch { }
    _trocas = { arq, t, fichas, novas: new Set(Object.values(t).map((x) => x.novo)) };
  }
  return _trocas;
}
export function pecaNova(chave, arq = TROCAS_PADRAO) {
  const { t } = trocas(arq);
  return Object.hasOwn(t, chave) ? t[chave].novo : null;
}
// o arquivo instalado é uma versão anterior, nossa, de uma peça refeita com o mesmo nome? (a pessoa ainda não fez a troca do banco)
export function versaoDeAntes(caminho, arq = TROCAS_PADRAO) {
  const m = /[\\/](Banco-(?:Estudio|Premium))[\\/](.+)$/.exec(caminho), antes = m && trocas(arq).fichas[`${m[1]}/${m[2].replace(/\\/g, '/')}`]?.antes;
  if (!antes) return false;
  try { const s = createHash('sha256').update(readFileSync(caminho)).digest('hex'); return antes.some((v) => v.sha256 === s); } catch { return false; }
}
const semExt = (rel) => rel.split('/').pop().replace(/\.[^.]+$/, '');
// código de peça que saiu: na tela vale o nome da que entrou
const ajusteDaTroca = (id, rel) => { const n = rel.replace(/^05-Midia\//, ''); return (Object.entries(trocas(TROCAS_PADRAO).t).find(([a, x]) => x.ajuste && x.novo === n && semExt(a) === id) || [])[1]?.ajuste; };
const nomeDaTroca = (id, rel) => { const n = semExt(rel); return !id.endsWith(n) && trocas(TROCAS_PADRAO).novas.has(rel.replace(/^05-Midia\//, '')) ? nomeDoId(n) : null; };

let _cache = null;
function carrega(arq) {
  if (_cache && _cache.arq === arq) return _cache;
  const j = JSON.parse(readFileSync(arq, 'utf8'));
  const itens = new Map((j.itens || []).map((i) => [i.codigo, i]));
  const banco = new Map((j.bancos_itens || []).map((b) => [b[0], b]));
  _cache = { arq, itens, banco };
  return _cache;
}

// ---- onde moram os arquivos no computador do aluno (mesmas regras do estudio-video/scripts/caminhos.py) ----
// "05-Midia/<resto>" = pasta de mídia (MIDIA_DIR | ESTUDIO_MIDIA_DIR | `midia_dir:`/`pasta_midia:` em _Sistema/config.md | <cofre>/05-Midia);
// o banco instalado fica em <midia>/<Banco-X>/... ou dentro de uma pasta de nível: <midia>/Banco-Basica/Banco-Estudio/...
// ".claude/skills/<resto>" = no cofre, ou na gêmea (`gemea_dir:`) em <gêmea>/midia/<resto>.
const chaveConfig = (raiz, nomes) => {
  try {
    const txt = readFileSync(join(raiz, '_Sistema', 'config.md'), 'utf8');
    for (const n of nomes) { const m = txt.match(new RegExp(`^\\s*-?\\s*${n}\\s*:\\s*\`?([^\`\\n]+?)\`?\\s*$`, 'm')); if (m) return m[1].trim(); }
  } catch { }
  return null;
};
const comHome = (v) => (v.startsWith('~') ? join(homedir(), v.slice(1)) : v);
const dirDe = (raiz, v) => (isAbsolute(comHome(v)) ? comHome(v) : join(raiz, comHome(v)));
export function pastaMidia(raiz) {
  const v = process.env.MIDIA_DIR || process.env.ESTUDIO_MIDIA_DIR || chaveConfig(raiz, ['midia_dir', 'pasta_midia']) || '05-Midia';
  return dirDe(raiz, v);
}
export function pastaGemea(raiz) {
  const v = process.env.GEMEA_DIR || chaveConfig(raiz, ['gemea_dir']);
  return v && existsSync(dirDe(raiz, v)) ? dirDe(raiz, v) : null;
}
export function fisico(raiz, rel) {
  if (!rel) return '';
  if (isAbsolute(rel)) {   // caminho completo guardado num projeto: se a peça saiu do banco, a que entrou no lugar, na mesma pasta de bancos
    const m = existsSync(rel) ? null : rel.match(/^(.*[\\/])(Banco-[A-Za-z]+[\\/].+)$/);
    const novo = m && pecaNova(m[2].replace(/\\/g, '/'));
    if (!novo) return rel;
    const aqui = join(m[1], novo), acima = join(m[1], '..', novo);   // pasta de nível só com o Banco-Premium: a nova fica no banco principal, acima
    return /[\\/]Banco-[A-Za-z]+[\\/]$/.test(m[1]) && !existsSync(aqui) && existsSync(acima) ? acima : aqui;
  }
  const r = rel.replace(/\\/g, '/');
  if (r === '05-Midia' || r.startsWith('05-Midia/')) {
    const midia = pastaMidia(raiz), resto = r.slice(9);
    const banco = /^Banco-/.test(resto);   // só peça de banco mora em <midia>/Bancos/; o lugar antigo (raiz da mídia) ainda vale
    const cands = banco ? [join(midia, 'Bancos', resto), join(midia, resto)] : [join(midia, resto)];
    try { for (const e of readdirSync(join(midia, 'Bancos'), { withFileTypes: true })) if (e.isDirectory() && /^Banco-/.test(e.name)) cands.push(join(midia, 'Bancos', e.name, resto)); } catch { }
    try { for (const e of readdirSync(midia, { withFileTypes: true })) if (e.isDirectory() && /^Banco-/.test(e.name)) cands.push(join(midia, e.name, resto)); } catch { }
    const achado = cands.find((c) => existsSync(c));
    if (achado) return achado;
    const novo = banco ? pecaNova(resto) : null;
    return novo ? fisico(raiz, `05-Midia/${novo}`) : cands[0];
  }
  const noCofre = join(raiz, r);
  if (existsSync(noCofre)) return noCofre;
  const g = pastaGemea(raiz);
  if (g && r.startsWith('.claude/skills/')) { const c = join(g, 'midia', r.slice(15)); if (existsSync(c)) return c; }
  return noCofre;
}
const abs = (raiz, rel) => fisico(raiz, rel);
const idDe = (c) => c.split(':').slice(2).join(':');
const nomeDoId = (id) => id.replace(/[-_]+/g, ' ').replace(/^./, (m) => m.toUpperCase());

function parecidos(todos, codigo) {
  const [, tipo, id] = codigo.split(':');
  const alvo = (id || '').toLowerCase();
  return todos.filter((c) => c.split(':')[1] === tipo && (c.toLowerCase().includes(alvo.slice(0, 4)) || alvo.includes(idDe(c).toLowerCase().slice(0, 4)))).slice(0, 5);
}

export function buscarUm(codigo, { raiz = raizDoCofre() || process.cwd(), aliases = ALIASES_PADRAO } = {}) {
  const { itens, banco } = carrega(aliases);
  const todos = () => [...itens.keys(), ...banco.keys()];
  const sec = banco.get(codigo);
  const it = itens.get(codigo);
  if (!/^video:[a-z0-9_-]+:\S+$/.test(codigo) || (!sec && !it)) {
    return { codigo, erro: 'não existe no catálogo local (aliases.json)', parecidos: /^video:[a-z0-9_-]+:\S+$/.test(codigo) ? parecidos(todos(), codigo) : [] };
  }
  const tipo = codigo.split(':')[1];
  const r = { codigo, nome: (it && it.nome) || nomeDoId(idDe(codigo)), categoria: tipo, onde: '', arquivos: {}, status: (it && it.status) || 'pronto' };
  // 1) banco de mídia (lut, textura, moldura, overlay, transição, trilha, som, ícones): arquivo no banco instalado do aluno
  if (sec && (TIPOS_BANCO.has(tipo) || !it)) {
    r.onde = abs(raiz, sec[1]);
    r.nome = nomeDaTroca(idDe(codigo), sec[1]) || r.nome;
    const aj = tipo === 'trilha' ? ajusteDaTroca(idDe(codigo), sec[1]) : null;   // trilha que entrou no lugar de outra: começa onde engrena, no volume da antiga
    if (aj) r.ajuste = aj;
    if (sec[3]) r.mistura = sec[3];
    if (sec[4]) r.som_casado = abs(raiz, sec[4]);
    r.banco = sec[1].split('/').slice(0, 2).join('/');
    // OPR-316: caminhos (como no aliases.json) das peças deste item que não estão no disco; o motor baixa sob demanda (lib/baixar_peca.mjs)
    r.pecas_faltando = [sec[1], sec[4]].filter((rel) => rel && !existsSync(abs(raiz, rel)));
    if (!existsSync(r.onde)) { r.erro = `arquivo do banco não está instalado neste computador (${sec[1]})`; r.faltando_banco = true; }
    return r;
  }
  const rd = it.renderizador || {};
  // 2) peça com arquivo no banco (objeto-3d, broll)
  if (rd.arquivo && /05-Midia\//.test(rd.arquivo)) {
    r.onde = abs(raiz, rd.arquivo);
    r.banco = rd.arquivo.split('/').slice(0, 2).join('/');
    r.pecas_faltando = existsSync(r.onde) ? [] : [rd.arquivo];
    if (!existsSync(r.onde)) { r.erro = `arquivo do banco não está instalado neste computador (${rd.arquivo})`; r.faltando_banco = true; }
    return r;
  }
  // 3) fonte: pasta com ttf/otf/woff2
  if (tipo === 'fonte') {
    r.onde = abs(raiz, rd.pasta);
    if (existsSync(r.onde) && statSync(r.onde).isDirectory()) {
      const walk = (d, n = 0) => readdirSync(d, { withFileTypes: true }).flatMap((e) => e.isDirectory() && n < 2 ? walk(join(d, e.name), n + 1) : (e.isFile() && EXT_FONTE.test(e.name) ? [join(d, e.name)] : []));
      for (const f of walk(r.onde)) r.arquivos[f.slice(r.onde.length + 1)] = f;
    }
    if (!Object.keys(r.arquivos).length) r.erro = `fonte não está instalada neste computador (${rd.pasta})`;
    return r;
  }
  // 4) motion: cena (.html) + trecho
  if (tipo === 'motion') {
    r.onde = abs(raiz, rd.arquivo);
    r.arquivos.cena = r.onde;
    if (Array.isArray(rd.trecho_s)) r.trecho_s = rd.trecho_s;
    return r;
  }
  // 5) efeito / peça / legenda / carrossel / movimento: pasta ou arquivo do renderizador da biblioteca instalada
  r.onde = abs(raiz, rd.pasta || rd.arquivo || '');
  return r;
}

export function buscar(codigos, opt = {}) {
  return [...new Set(codigos)].map((c) => buscarUm(c, opt));
}

// CLI: node catalogo_local.mjs <codigo...>  → lista JSON no formato do antigo `cardapio.py busca` (sempre lista, mesmo com 1 código)
const direto = (() => { try { return process.argv[1] && realpathSync(process.argv[1]) === realpathSync(fileURLToPath(import.meta.url)); } catch { return false; } })();
if (direto) {
  const cods = process.argv.slice(2).filter((a) => !a.startsWith('--'));
  if (!cods.length) { console.error('uso: node catalogo_local.mjs <video:tipo:id> [mais códigos…] > busca.json'); process.exit(2); }
  const r = buscar(cods);
  process.stdout.write(JSON.stringify(r, null, 1) + '\n');
  process.exit(r.some((x) => x.erro && !x.faltando_banco) ? 1 : 0);
}
