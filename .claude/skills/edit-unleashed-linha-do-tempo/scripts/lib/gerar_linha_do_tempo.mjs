#!/usr/bin/env node
// Edit Unleashed · Linha do Tempo (v2, OPR-238/OPR-243)
// Gera UM HTML (linha-do-tempo.html) a partir do JSON da edicao (formato em exemplo-edicao.json).
// Uso:
//   node gerar_linha_do_tempo.mjs <edicao.json> --catalogo busca.json --previa previa-540p.mp4 --out pasta/ [--titulo "..."] [--arquivo "aula 01.mp4"]
//   (busca.json = saida de: node scripts/lib/catalogo_local.mjs <codigos...>)
// Saida: pasta/linha-do-tempo.html (+ pasta/miniaturas/*.jpg e pasta/demos/*). Abra o HTML no navegador ou no painel de previa.
import {readFileSync, writeFileSync, mkdirSync, copyFileSync, existsSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {join, basename, extname, dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {gravarVersao} from './versao.mjs';

const a = process.argv.slice(2);
const arq = a.find((x, i) => !x.startsWith('--') && !(a[i - 1] || '').startsWith('--'));
const opt = (k, d) => { const i = a.indexOf('--' + k); return i >= 0 ? a[i + 1] : d; };
if (!arq) { console.error('Uso: node gerar_linha_do_tempo.mjs <edicao.json> --catalogo busca.json --previa previa.mp4 --out pasta/'); process.exit(1); }
const OUT = opt('out', '.');
const PREVIA = opt('previa', 'previa-540p.mp4');
const edicao = JSON.parse(readFileSync(arq, 'utf8'));
const catalogo = existsSync(opt('catalogo', '')) ? JSON.parse(readFileSync(opt('catalogo'), 'utf8')) : [];
const cat = Object.fromEntries(catalogo.map((c) => [c.codigo, c]));
mkdirSync(join(OUT, 'miniaturas'), {recursive: true});
mkdirSync(join(OUT, 'demos'), {recursive: true});
// fontes locais (a tela nao pede nada a internet): copia as 3 do estudio-video para OUT/fontes; sem elas cai na fonte do sistema
{
  let d = dirname(fileURLToPath(import.meta.url)), src = process.env.ESTUDIO_SKILL ? join(process.env.ESTUDIO_SKILL, 'fontes') : '';
  for (let i = 0; !src && i < 12; i++) { const c = join(d, '.claude', 'skills', 'estudio-video', 'fontes'); if (existsSync(c)) src = c; d = join(d, '..'); }
  const F = {'BricolageGrotesque.ttf': ['bricolage-grotesque', 'BricolageGrotesque[opsz,wdth,wght].ttf'], 'JetBrainsMono.ttf': ['jetbrains-mono', 'JetBrainsMono[wght].ttf'], 'Manrope.ttf': ['manrope', 'Manrope[wght].ttf']};
  mkdirSync(join(OUT, 'fontes'), {recursive: true});
  for (const [dest, [pasta, arq]] of Object.entries(F)) { const o = join(src, pasta, arq); if (src && existsSync(o)) copyFileSync(o, join(OUT, 'fontes', dest)); }
}

// categoria humana de cada tipo tecnico
const CATS = [
  {id: 'video', nome: 'Vídeo', icone: 'film', h: 215},
  {id: 'legenda', nome: 'Legenda', icone: 'sub', h: 40},
  {id: 'efeitos', nome: 'Efeitos', icone: 'fx', h: 275},
  {id: 'transicoes', nome: 'Transições', icone: 'trans', h: 325},
  {id: 'motion', nome: 'Motion', icone: 'motion', h: 190},
  {id: 'cor', nome: 'Cor e textura', icone: 'cor', h: 150},
  {id: 'trilha', nome: 'Trilha', icone: 'trilha', h: 70},
  {id: 'sons', nome: 'Sons', icone: 'som', h: 10},
];
const TIPO2CAT = {legenda: 'legenda', efeito: 'efeitos', overlay: 'efeitos', transicao: 'transicoes', peca: 'motion', lut: 'cor', textura: 'cor', moldura: 'cor', trilha: 'trilha', som: 'sons'};
const TIPO_NOME = {legenda: 'Legenda', efeito: 'Efeito', overlay: 'Efeito de luz', transicao: 'Transição', peca: 'Texto animado', lut: 'Cor', textura: 'Textura', moldura: 'Moldura', trilha: 'Trilha', som: 'Som'};

const limpa = (s) => s.replace(/\s*\([^)]*\)\s*$/, '').split(' · ')[0].trim();
const frame = (src, t, dest, w = 240) => {
  try { execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', String(t), '-i', src, '-frames:v', '1', '-vf', `scale=${w}:-2`, '-q:v', '4', dest]); return true; } catch { return false; }
};

const itens = edicao.itens.map((it, n) => {
  const c = cat[it.code] || {};
  const id = it.code.split(':').slice(2).join(':');
  const temEstilo = it.nome && it.nome !== id;
  const nome = temEstilo ? it.nome : (c.nome ? limpa(c.nome) : id);
  const catId = TIPO2CAT[it.tipo] || 'efeitos';
  let mini = '', demo = '';
  const m = join(OUT, 'miniaturas', `${n}.jpg`);
  const clip = c.clip_demo && existsSync(c.clip_demo) ? c.clip_demo : '';
  if (clip && /\.(jpe?g|png)$/i.test(clip)) { mini = `miniaturas/${n}${extname(clip)}`; copyFileSync(clip, join(OUT, mini)); }
  else if (clip && frame(clip, 1, m)) mini = `miniaturas/${n}.jpg`;
  else if (it.tipo !== 'trilha' && it.tipo !== 'som' && existsSync(PREVIA.startsWith('/') ? PREVIA : join(OUT, PREVIA))) {
    const p = PREVIA.startsWith('/') ? PREVIA : join(OUT, PREVIA);
    if (frame(p, Math.min(edicao.duracao - 0.2, it.inicio + Math.min(1.2, it.duracao / 2)), m, 180)) mini = `miniaturas/${n}.jpg`;
  }
  if (clip && /\.(webm|mp4)$/i.test(clip)) { demo = `demos/${n}${extname(clip)}`; copyFileSync(clip, join(OUT, demo)); }
  const largeTxt = it.tipo === 'peca' && it.textoGrande ? it.textoGrande : '';
  return {
    n, cat: catId, tipo: it.tipo, codigo: it.code, tipoNome: TIPO_NOME[it.tipo] || 'Item', nome,
    inicio: it.inicio, fim: +(it.inicio + it.duracao).toFixed(2),
    faz: (c.o_que_faz || '').replace(/^Banco-[A-Za-zçã]+;[^;]*;\s*/, '').trim(),
    quando: c.quando_usar || '', aviso: c.aviso || '',
    ref: `${it.tipo} · ${id}` + (largeTxt ? ` ("${largeTxt}")` : ''),
    mini, demo,
  };
});
// faixa "Vídeo": o proprio video base, bloco unico
itens.unshift({n: 'v', cat: 'video', tipo: 'video', codigo: 'video:base', tipoNome: 'Vídeo', nome: opt('arquivo', 'Seu vídeo'), inicio: 0, fim: edicao.duracao,
  faz: 'O vídeo que você gravou, sem alterar. Tudo abaixo é aplicado por cima dele.', quando: '', aviso: '', ref: `vídeo · ${opt('arquivo', 'vídeo base')}`, mini: '', demo: ''});

const dados = {titulo: opt('titulo', 'Sua edição'), arquivo: opt('arquivo', ''), duracao: edicao.duracao, previa: PREVIA, fps: 30, renderizando: a.includes('--renderizando'), versao: +opt('versao', 0) || null, mudancas: (() => { try { return JSON.parse(opt('mudancas', '[]')); } catch { return []; } })(), cats: CATS, tipoNomes: TIPO_NOME, itens, gerado: new Date().toISOString()};
const tpl = readFileSync(new URL('./modelo-linha-do-tempo.html', import.meta.url), 'utf8');
const saidaHtml = opt('saida', 'linha-do-tempo.html');
// versao.js + versao.json (OPR-243 T1): a tela aberta confere o versao.js a cada 2 s e se atualiza sem F5.
// (fetch de versao.json e bloqueado em file://; <script src="versao.js"> nao.)
const versao = gravarVersao(OUT, {edicaoArquivo: arq, previaArquivo: PREVIA.startsWith('/') ? PREVIA : join(OUT, PREVIA), dados, numero: dados.versao});
dados.versao = {versao: versao.versao, edicao_hash: versao.edicao_hash, previa_mtime: versao.previa_mtime};
writeFileSync(join(OUT, saidaHtml), tpl.replace('/*__DADOS__*/null', () => JSON.stringify(dados)));
console.log(`OK: ${itens.length} blocos -> ${join(OUT, saidaHtml)} (versao ${versao.versao})`);
