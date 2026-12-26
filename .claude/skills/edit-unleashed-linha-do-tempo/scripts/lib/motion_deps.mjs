// OPR-483 (H): onde o motor procura o Playwright do Motion Studio. O instalador (motor_edit_unleashed.py) poe o playwright-core em
// ~/.estudio-video/node_modules; a sonda antiga so enxergava "playwright" em motion-deps e dizia "nao instalado". Agora olha os dois
// nomes (playwright e playwright-core) e os tres lugares. Status da sonda: 0 pronto, 3 sem Chromium, outro = sem Playwright.
import { spawnSync } from 'node:child_process';
import path from 'node:path';

export function caminhosPlaywright({ motionDeps, casa, extra }) {
  return [path.join(motionDeps, 'node_modules'), path.join(casa, '.estudio-video', 'node_modules'),
    path.join(casa, '.local', 'share', 'motion-studio-deps', 'node_modules'), extra].filter(Boolean).join(path.delimiter);
}

// OPR-506: o navegador do render pode ser o do computador (CHROME_PATH, ou o guardado em ~/.estudio-video/navegador.txt), o mesmo que
// o kit/render.mjs usa. Se ele existe, a sonda diz "pronto" mesmo sem o Chromium proprio do Playwright (que no Windows trava ao extrair).
const CODIGO = "const fs=require('fs'),path=require('path'),os=require('os');" +
  "let c=process.env.CHROME_PATH||'';" +
  "if(!c){try{const f=path.join(process.env.ESTUDIO_VIDEO_HOME||path.join(os.homedir(),'.estudio-video'),'navegador.txt');c=fs.readFileSync(f,'utf8').split(/\\r?\\n/)[0].trim()}catch(_){}}" +
  "const rq0=require('module').createRequire(process.cwd()+'/x.js');let p;try{p=rq0('playwright')}catch(_){p=rq0('playwright-core')};" +
  "if(c&&fs.existsSync(c))process.exit(0);" +
  "const e=p.chromium.executablePath();process.exit(fs.existsSync(e)?0:3)";

export function sondaPlaywright(nodePath, { execPath = process.execPath, cwd, env = {} } = {}) {
  return spawnSync(execPath, ['-e', CODIGO], { cwd, env: { ...process.env, ...env, NODE_PATH: nodePath }, encoding: 'utf8' });
}
