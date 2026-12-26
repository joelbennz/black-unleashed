#!/usr/bin/env node
// Abre um arquivo no programa padrão (navegador, para o .html). Mac: open · Windows: start · Linux: xdg-open.
// Uso: node abrir.mjs <arquivo>
import {spawn} from 'node:child_process';
import {resolve} from 'node:path';
import {existsSync} from 'node:fs';
const f = process.argv[2] && resolve(process.argv[2]);
if (!f || !existsSync(f)) { console.error('uso: node abrir.mjs <arquivo existente>'); process.exit(1); }
if (process.env.EDIT_UNLEASHED_NAO_ABRIR === '1') { console.log(`(não abri, EDIT_UNLEASHED_NAO_ABRIR=1) ${f}`); process.exit(0); }
const [cmd, args] = process.platform === 'darwin' ? ['open', [f]] : process.platform === 'win32' ? ['cmd', ['/c', 'start', '', f]] : ['xdg-open', [f]];
spawn(cmd, args, {stdio: 'ignore', detached: true}).unref();
console.log(`aberto: ${f}`);
