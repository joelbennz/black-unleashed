#!/usr/bin/env node
// Confere um edicao.json antes de renderizar. Uso: node validar_edicao.mjs <edicao.json> [--busca busca.json]
// Sai 0 se ok, 1 se achou erro (lista todos). Não altera nada.
import {readFileSync, existsSync} from 'node:fs';
import {dirname, join} from 'node:path';
import {TIPOS_DO_MOTOR} from './lib/tipos.mjs';
const a = process.argv.slice(2);
const arq = a.find((x, i) => !x.startsWith('--') && a[i - 1] !== '--busca');
const bi = a.indexOf('--busca');
if (!arq) { console.error('uso: node validar_edicao.mjs <edicao.json> [--busca busca.json]'); process.exit(1); }
const TIPOS = TIPOS_DO_MOTOR;   // OPR-483: a mesma lista do motor (motion, carrossel, icones, objeto-3d, broll, fonte)
const erros = [];
let e; try { e = JSON.parse(readFileSync(arq, 'utf8')); } catch (x) { console.error('✖ JSON inválido: ' + x.message); process.exit(1); }
if (!e.videoSrc) erros.push('falta videoSrc');
if (!(e.duracao > 0)) erros.push('duracao precisa ser > 0');
const busca = bi >= 0 && existsSync(a[bi + 1]) ? JSON.parse(readFileSync(a[bi + 1], 'utf8')) : null;
(e.itens || []).forEach((it, i) => {
  const r = `item ${i + 1} (${it.code || it.nome || '?'})`;
  if (!TIPOS.includes(it.tipo)) erros.push(`${r}: tipo "${it.tipo}" desconhecido (${TIPOS.join(', ')})`);
  if (!it.code || !/^video:[a-z0-9-]+:[^\s]+$/.test(it.code)) erros.push(`${r}: code fora do padrão video:<tipo>:<id>`);
  if (!(it.inicio >= 0) || !(it.duracao > 0)) erros.push(`${r}: inicio/duracao inválidos`);
  else if (it.inicio + it.duracao > e.duracao + 0.05) erros.push(`${r}: passa do fim do vídeo (${(it.inicio + it.duracao).toFixed(1)} s > ${e.duracao} s)`);
  if (busca && !busca.find((b) => b.codigo === it.code && !b.erro)) erros.push(`${r}: código não está no catálogo local (catalogo_local.mjs)`);
});
if (erros.length) { erros.forEach((x) => console.error('✖ ' + x)); process.exit(1); }
console.log(`OK: ${(e.itens || []).length} itens, ${e.duracao} s`);
