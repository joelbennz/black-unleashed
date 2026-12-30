// Teste do catálogo local e do contrato com o motor (#2083): o motor só pode ler campos que o catálogo devolve.
// Uso: node .claude/skills/edit-unleashed-linha-do-tempo/scripts/lib/catalogo_local.teste.mjs
import assert from 'node:assert';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { buscarUm, ALIASES_PADRAO } from './catalogo_local.mjs';

const AQUI = path.dirname(fileURLToPath(import.meta.url));
const aliases = JSON.parse(fs.readFileSync(ALIASES_PADRAO, 'utf8'));
const codigos = [...new Set(JSON.stringify(aliases).match(/video:transicao:[A-Za-z0-9_-]+/g) || [])];
assert.ok(codigos.length > 50, `esperava as transições no aliases.json, achei ${codigos.length}`);

// 1) toda transição resolve sem lançar erro, e o som casado, quando há, é um caminho absoluto de .wav
let comSom = 0;
for (const c of codigos) {
  const r = buscarUm(c);
  assert.equal(r.codigo, c);
  assert.ok(r.erro === undefined || r.faltando_banco, `${c} não resolveu: ${r.erro}`);   // "banco não instalado" é esperado em máquina sem o banco
  assert.equal(r.o_que_faz, undefined, 'o catálogo local não devolve o_que_faz');
  if (r.som_casado !== undefined) { comSom++; assert.ok(path.isAbsolute(r.som_casado) && /\.wav$/i.test(r.som_casado), `som casado de ${c}: ${r.som_casado}`); }
}
assert.ok(comSom > 0, 'esperava ao menos uma transição com som casado');

// 2) o motor não lê campo que o catálogo local não devolve (foi o defeito do #2083: cat(...).o_que_faz.match)
const CAMPOS = new Set(['codigo', 'nome', 'categoria', 'onde', 'arquivos', 'status', 'mistura', 'ajuste', 'som_casado', 'banco', 'pecas_faltando', 'erro', 'faltando_banco', 'parecidos']);
const motor = fs.readFileSync(path.join(AQUI, '..', 'render_edicao.mjs'), 'utf8');
const lidos = [...motor.matchAll(/\bcat\([^()]*\)\.([A-Za-z_]+)/g)].map((m) => m[1]);
assert.ok(lidos.length > 0, 'esperava usos de cat(...).campo no motor');
for (const campo of lidos) assert.ok(CAMPOS.has(campo) || campo in buscarUm(codigos[0]), `o motor lê cat(...).${campo}, que o catálogo local não devolve`);
console.log(`ok: ${codigos.length} transições (${comSom} com som casado); campos lidos pelo motor: ${[...new Set(lidos)].join(', ')}`);
