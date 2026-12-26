#!/usr/bin/env node
// Preferência do aluno: "visual" (sempre abre a Linha do Tempo), "direto" (sempre edita e entrega) ou "perguntar" (padrão).
// Uso: node preferencia.mjs get | set visual|direto|perguntar
// Arquivo: $EDIT_UNLEASHED_PREFS, senão ~/.edit-unleashed/preferencias.json (fora das skills: a atualização nunca toca).
import {readFileSync, writeFileSync, mkdirSync, existsSync} from 'node:fs';
import {homedir} from 'node:os';
import {join, dirname} from 'node:path';
const ARQ = process.env.EDIT_UNLEASHED_PREFS || join(homedir(), '.edit-unleashed', 'preferencias.json');
const [cmd, val] = process.argv.slice(2);
const le = () => { try { return existsSync(ARQ) ? JSON.parse(readFileSync(ARQ, 'utf8')) : {}; } catch { return {}; } };
if (cmd === 'get') { console.log(le().modo || 'perguntar'); }
else if (cmd === 'set' && ['visual', 'direto', 'perguntar'].includes(val)) {
  mkdirSync(dirname(ARQ), {recursive: true});
  writeFileSync(ARQ, JSON.stringify({...le(), modo: val, atualizado: new Date().toISOString()}, null, 2));
  console.log(`ok: ${val} (${ARQ})`);
} else { console.error('uso: node preferencia.mjs get | set visual|direto|perguntar'); process.exit(1); }
