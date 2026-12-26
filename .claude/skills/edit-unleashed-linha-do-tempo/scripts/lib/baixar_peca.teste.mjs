// node scripts/lib/baixar_peca.teste.mjs   (sem rede: o GitHub é de mentira)
import assert from 'node:assert';
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path';
import { createHash } from 'node:crypto';
import { baixarPecas, baixarFaltantes, chaveDaPeca, API } from './baixar_peca.mjs';

const T = fs.mkdtempSync(path.join(os.tmpdir(), 'am-pecas-'));
process.env.MIDIA_DIR = path.join(T, 'Midia');
const raiz = path.join(T, 'Cofre'); fs.mkdirSync(raiz, { recursive: true });
const sha = (b) => createHash('sha256').update(b).digest('hex');
const A = Buffer.from('trilha de mentira, com algum tamanho para cortar no meio. '.repeat(40));
const B = Buffer.from('efeito de mentira');
const indice = { repositorio: 'joelbennz/black-unleashed', pecas: {
  'Banco-Estudio/trilhas/calma/a.mp3': [101, A.length, sha(A)],
  'Banco-Premium/overlays/b.mp4': [102, B.length, sha(B)],
  'Banco-Premium/overlays/errada.mp4': [103, B.length, sha(Buffer.from('outro conteúdo'))],
} };
const conteudo = { 101: A, 102: B, 103: B };
const dormir = async () => {};
const cabecalhos = (o) => ({ get: (k) => o[k.toLowerCase()] ?? null });

// GitHub de mentira: a API devolve 302 para um endereço assinado; o endereço entrega o arquivo (com Range).
function github({ api = () => null, arquivo = () => null } = {}) {
  const chamadas = [];
  const fn = async (url, opt = {}) => {
    chamadas.push({ url, headers: opt.headers || {}, redirect: opt.redirect });
    if (url.startsWith(API)) {
      const id = Number(url.split('/').pop());
      const forcado = api(id, chamadas);
      if (forcado) return forcado;
      return { status: 302, headers: cabecalhos({ location: `https://objetos.exemplo.invalid/${id}?assinatura=${chamadas.length}` }) };
    }
    const id = Number(new URL(url).pathname.slice(1));
    const forcado = arquivo(id, opt.headers || {}, chamadas);
    if (forcado) return forcado;
    const todo = conteudo[id];
    const r = /bytes=(\d+)-/.exec((opt.headers || {}).range || '');
    const de = r ? Number(r[1]) : 0;
    return { status: r ? 206 : 200, headers: cabecalhos({}), body: (async function* () { yield todo.subarray(de); })() };
  };
  return { fn, chamadas };
}
const opt = (g, extra = {}) => ({ raiz, fetchFn: g.fn, dormir, tokenFn: () => 'token-de-teste', indice, env: {}, ...extra });
const destino = (k) => path.join(process.env.MIDIA_DIR, 'Bancos', ...k.split('/'));

// 1. baixa, confere e grava; o token vai só para a API, nunca para o endereço do arquivo
{
  const g = github();
  const k = '05-Midia/Banco-Estudio/trilhas/calma/a.mp3';
  const r = await baixarPecas([k], opt(g));
  assert.deepEqual(r.get(k), { ok: true, caminho: destino('Banco-Estudio/trilhas/calma/a.mp3'), ja_tinha: false });
  assert.ok(fs.readFileSync(destino('Banco-Estudio/trilhas/calma/a.mp3')).equals(A));
  assert.ok(!fs.existsSync(destino('Banco-Estudio/trilhas/calma/a.mp3') + '.parte'), 'sobrou o arquivo de passagem');
  const naApi = g.chamadas.filter((c) => c.url.startsWith(API)), noArquivo = g.chamadas.filter((c) => !c.url.startsWith(API));
  assert.equal(naApi.length, 1); assert.equal(naApi[0].headers.authorization, 'Bearer token-de-teste'); assert.equal(naApi[0].redirect, 'manual');
  assert.ok(naApi[0].url.endsWith('/repos/joelbennz/black-unleashed/releases/assets/101'));
  assert.equal(noArquivo.length, 1); assert.ok(!('authorization' in noArquivo[0].headers) && !('cookie' in noArquivo[0].headers), 'o token foi junto para o endereço do arquivo');
}
// 2. peça já instalada não é baixada de novo nem tocada
{
  const g = github();
  const r = await baixarPecas(['Banco-Estudio/trilhas/calma/a.mp3'], opt(g));
  assert.equal(r.get('Banco-Estudio/trilhas/calma/a.mp3').ja_tinha, true); assert.equal(g.chamadas.length, 0);
}
// 3. download que caiu no meio continua de onde parou
{
  const d = destino('Banco-Premium/overlays/b.mp4');
  fs.mkdirSync(path.dirname(d), { recursive: true }); fs.writeFileSync(d + '.parte', B.subarray(0, 5));
  const g = github();
  const r = await baixarPecas(['Banco-Premium/overlays/b.mp4'], opt(g));
  assert.equal(r.get('Banco-Premium/overlays/b.mp4').ok, true); assert.ok(fs.readFileSync(d).equals(B));
  assert.equal(g.chamadas.find((c) => !c.url.startsWith(API)).headers.range, 'bytes=5-');
}
// 4. conteúdo que não confere com o sha256 não é instalado (fica guardado como .ruim; nada é apagado)
{
  const g = github();
  const r = await baixarPecas(['Banco-Premium/overlays/errada.mp4'], opt(g));
  assert.equal(r.get('Banco-Premium/overlays/errada.mp4').ok, false); assert.match(r.get('Banco-Premium/overlays/errada.mp4').motivo, /sha256/);
  assert.ok(!fs.existsSync(destino('Banco-Premium/overlays/errada.mp4')));
}
// 5. peça fora do índice: recusa sem pedir login nem ir à rede; caminho torto: recusa
{
  const g = github(); let pediuToken = false;
  const r = await baixarPecas(['Banco-Estudio/trilhas/calma/nao-existe.mp3', '../fora.mp3', 'Banco-X/../../fora.mp3'], opt(g, { tokenFn: () => { pediuToken = true; return 'x'; } }));
  assert.match(r.get('Banco-Estudio/trilhas/calma/nao-existe.mp3').motivo, /não está no banco/);
  assert.match(r.get('../fora.mp3').motivo, /inválido/); assert.match(r.get('Banco-X/../../fora.mp3').motivo, /inválido/);
  assert.equal(g.chamadas.length, 0); assert.equal(pediuToken, false);
  assert.equal(chaveDaPeca('05-Midia/Banco-Estudio/sons/a.wav'), 'Banco-Estudio/sons/a.wav');
}
// 6. sem login do GitHub: diz como refazer, sem falar em chave nem em Terminal
{
  fs.rmSync(destino('Banco-Premium/overlays/b.mp4'));
  const g = github();
  const r = await baixarPecas(['Banco-Premium/overlays/b.mp4'], opt(g, { tokenFn: () => '' }));
  const m = r.get('Banco-Premium/overlays/b.mp4').motivo;
  assert.match(m, /confere a instalação/); assert.ok(!/chave|token|terminal|AM_SUPORTE/i.test(m), m); assert.equal(g.chamadas.length, 0);
}
// 7. conta sem acesso ao repositório (o GitHub responde 404 no anexo e no repositório): para em todas, com a mesma explicação, sem insistir
{
  const g = github({ api: () => ({ status: 404, headers: cabecalhos({}) }) });
  const k1 = 'Banco-Premium/overlays/b.mp4', k2 = 'Banco-Premium/overlays/errada.mp4';
  const r = await baixarPecas([k1, k2], opt(g));
  assert.match(r.get(k1).motivo, /não tem acesso/); assert.equal(r.get(k2).motivo, r.get(k1).motivo);
  assert.equal(g.chamadas.length, 2, 'insistiu depois de saber que a conta não tem acesso');   // o anexo e a pergunta pelo repositório
  assert.ok(!fs.existsSync(destino(k1)));
}
// 7b. um anexo que saiu do repositório (404 só nele, a conta enxerga o repositório): só essa peça falha, e a mensagem não fala em acesso
{
  const g = github({ api: (id) => (id === 103 ? { status: 404, headers: cabecalhos({}) } : Number.isNaN(id) ? { status: 200, headers: cabecalhos({}) } : null) });
  const k1 = 'Banco-Premium/overlays/errada.mp4', k2 = 'Banco-Premium/overlays/b.mp4';
  const r = await baixarPecas([k1, k2], opt(g));
  assert.match(r.get(k1).motivo, /tem atualização/); assert.ok(!/acesso/.test(r.get(k1).motivo), r.get(k1).motivo);
  assert.equal(r.get(k2).ok, true, 'a peça boa não foi baixada por causa da que sumiu');
  fs.rmSync(destino(k2));
}
// 7c. o GitHub entrega o arquivo direto (200, sem endereço temporário): baixa da própria API, com o login só para ela
{
  let vez = 0;
  const g = github({ api: (id, ch) => (id === 102 ? { status: 200, headers: cabecalhos({}), body: (async function* () { yield B; })() } : null) });
  const r = await baixarPecas(['Banco-Premium/overlays/b.mp4'], opt(g));
  assert.equal(r.get('Banco-Premium/overlays/b.mp4').ok, true); assert.ok(fs.readFileSync(destino('Banco-Premium/overlays/b.mp4')).equals(B));
  assert.ok(g.chamadas.every((c) => c.url.startsWith(API) && c.headers.authorization === 'Bearer token-de-teste'), 'no modo direto o login tem de ir, e só para a API');
  fs.rmSync(destino('Banco-Premium/overlays/b.mp4'));
}
// 7d. o GitHub pede para ir mais devagar (403 com retry-after): não é falta de acesso
{
  const g = github({ api: () => ({ status: 403, headers: cabecalhos({ 'retry-after': '60' }) }) });
  const r = await baixarPecas(['Banco-Premium/overlays/b.mp4'], opt(g));
  assert.match(r.get('Banco-Premium/overlays/b.mp4').motivo, /esperar/); assert.ok(!/acesso/.test(r.get('Banco-Premium/overlays/b.mp4').motivo));
}
// 8. login vencido (401) e rede fora: mensagens próprias; rede fora tenta 3 vezes
{
  let g = github({ api: () => ({ status: 401, headers: cabecalhos({}) }) });
  let r = await baixarPecas(['Banco-Premium/overlays/b.mp4'], opt(g));
  assert.match(r.get('Banco-Premium/overlays/b.mp4').motivo, /venceu/);
  g = { chamadas: [], fn: async (u) => { g.chamadas.push(u); throw new Error('sem rede'); } };
  r = await baixarPecas(['Banco-Premium/overlays/b.mp4'], opt(g));
  assert.match(r.get('Banco-Premium/overlays/b.mp4').motivo, /Sem conexão/); assert.equal(g.chamadas.length, 3);
}
// 9. endereço temporário vencido (403 no arquivo): pede outro e termina
{
  let vez = 0;
  const g = github({ arquivo: () => (++vez === 1 ? { status: 403, headers: cabecalhos({}) } : null) });
  const r = await baixarPecas(['Banco-Premium/overlays/b.mp4'], opt(g));
  assert.equal(r.get('Banco-Premium/overlays/b.mp4').ok, true);
  assert.equal(g.chamadas.filter((c) => c.url.startsWith(API)).length, 2, 'não pediu um endereço novo');
}
// 10. endereço que não é https não é seguido; download desligado; versão sem a lista de peças
{
  fs.rmSync(destino('Banco-Premium/overlays/b.mp4'));
  let g = github({ api: () => ({ status: 302, headers: cabecalhos({ location: 'http://objetos.exemplo.invalid/102' }) }) });
  let r = await baixarPecas(['Banco-Premium/overlays/b.mp4'], opt(g));
  assert.equal(r.get('Banco-Premium/overlays/b.mp4').ok, false); assert.ok(g.chamadas.every((c) => c.url.startsWith(API)), 'seguiu endereço sem https');
  g = github();
  r = await baixarPecas(['Banco-Premium/overlays/b.mp4'], opt(g, { env: { EDIT_UNLEASHED_SEM_DOWNLOAD: '1' } }));
  assert.match(r.get('Banco-Premium/overlays/b.mp4').motivo, /desligado/); assert.equal(g.chamadas.length, 0);
  r = await baixarPecas(['Banco-Premium/overlays/b.mp4'], opt(g, { indice: null }));
  assert.match(r.get('Banco-Premium/overlays/b.mp4').motivo, /atualização/);
}
// 11. o atalho do motor soma baixadas e falhas
{
  const g = github();
  const r = await baixarFaltantes([{ pecas_faltando: ['05-Midia/Banco-Premium/overlays/b.mp4'] }, { pecas_faltando: ['05-Midia/Banco-Estudio/trilhas/calma/nao-existe.mp3'] }, {}], opt(g));
  assert.equal(r.baixadas, 1); assert.equal(r.falhas.length, 1); assert.equal(r.falhas[0].peca, '05-Midia/Banco-Estudio/trilhas/calma/nao-existe.mp3');
}
fs.rmSync(T, { recursive: true, force: true });
console.log('baixar_peca: TESTES_OK');
