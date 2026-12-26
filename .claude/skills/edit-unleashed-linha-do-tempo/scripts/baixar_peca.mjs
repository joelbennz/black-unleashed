#!/usr/bin/env node
// baixar_peca.mjs · baixa peças do banco que não estão neste computador, uma a uma, pelo mesmo caminho que o motor usa
// (lib/baixar_peca.mjs: login do GitHub da instalação, pasta de mídia do cofre, conferência por sha256).
// Serve a quem resolveu um código pelo `cardapio.py busca` e recebeu "falta_baixar": o motor da Linha do Tempo baixa
// sozinho; fora dela (editor-reels, pedido direto), é este comando.
//
// Uso:  node baixar_peca.mjs <caminho> [<caminho> ...]
//       <caminho> = o `baixar` que o busca devolveu (ex.: 05-Midia/Banco-Estudio/sons/whoosh/x.wav)
// Sai com 0 se todas ficaram no computador; 1 se alguma não veio (o motivo vai no JSON, em português).
// Nunca rebaixa peça instalada, nunca grava fora da pasta de mídia, nunca aceita caminho fora da lista do produto.
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { raizDoCofre } from './lib/catalogo_local.mjs';
import { baixarPecas } from './lib/baixar_peca.mjs';

const AQUI = path.dirname(fileURLToPath(import.meta.url));
const pedidos = process.argv.slice(2).filter((a) => !a.startsWith('--'));
if (!pedidos.length || pedidos.length > 40) {
  console.error('uso: node baixar_peca.mjs <caminho da peça> [...]  (até 40 por vez; o caminho é o campo `baixar` do cardapio.py busca)');
  process.exit(2);
}
const raiz = raizDoCofre(AQUI);
if (!raiz) { console.error('não achei a raiz do cofre (pasta com .claude/skills)'); process.exit(2); }
const r = await baixarPecas(pedidos, { raiz, log: (m) => console.error(m) });
const saida = pedidos.map((p) => {
  const v = r.get(p) || { ok: false, motivo: 'sem resposta' };
  return v.ok ? { peca: p, ok: true, onde: v.caminho, ja_estava: !!v.ja_tinha } : { peca: p, ok: false, motivo: v.motivo };
});
console.log(JSON.stringify(saida.length > 1 ? saida : saida[0], null, 2));
process.exit(saida.every((s) => s.ok) ? 0 : 1);
