import fs from 'node:fs';
import path from 'node:path';
// OPR-272: montagem de comando SEM shell (funciona igual no Mac e no Windows).
// Nada de aspas POSIX: o comando vira {arquivo, args[]} e roda com execFileSync.

// Quebra uma linha de comando em tokens. Aceita "aspas duplas" e 'aspas simples'.
// Barra invertida e literal (caminho do Windows C:\pasta\x), exceto \" dentro de aspas duplas.
export function tokenizar(s) {
  const out = []; let cur = '', tem = false, q = null;
  for (let i = 0; i < s.length; i++) {
    const c = s[i];
    if (q) {
      if (c === q) { q = null; continue; }
      if (q === '"' && c === '\\' && s[i + 1] === '"') { cur += '"'; i++; continue; }
      cur += c; continue;
    }
    if (c === '"' || c === "'") { q = c; tem = true; continue; }
    if (/\s/.test(c)) { if (tem || cur) { out.push(cur); cur = ''; tem = false; } continue; }
    cur += c; tem = true;
  }
  if (q) throw new Error('aspas sem fechar no comando do motor: ' + s);
  if (tem || cur) out.push(cur);
  return out;
}

// modelo: string (tokenizada) ou array de tokens. vars: {edicao, saida, escala, altura, modo}.
// {modo} vira dois argumentos (ex.: '--previa','540p'). Retorna [arquivo, ...args].
export function montarComando(modelo, vars) {
  const toks = Array.isArray(modelo) ? modelo : tokenizar(modelo);
  const out = [];
  for (const t of toks) {
    if (t === '{modo}') { out.push(...String(vars.modo).split(' ')); continue; }
    out.push(t.replace(/\{(edicao|saida|escala|altura)\}/g, (_, k) => String(vars[k])));
  }
  if (!out.length) throw new Error('comando do motor vazio');
  // 'node' = o mesmo Node que esta rodando (nao depende do PATH nem de node.exe/.cmd)
  if (out[0] === 'node') out[0] = process.execPath;
  return out;
}

// npx e npx.cmd no Windows. Node >= 18.20/20.12 recusa spawn de .cmd sem shell (EINVAL, CVE-2024-27980);
// por isso no Windows usamos shell:true SO para npx (args fixos, sem entrada do usuario).
export function opcoesNpx(plataforma = process.platform) {
  const win = plataforma === 'win32';
  return { cmd: win ? 'npx.cmd' : 'npx', shell: win };
}

// Com shell:true o Node junta os args sem aspas; caminho com espaco (ex.: "Meu Cofre") quebraria.
// No Windows (cmd.exe) protegemos com aspas duplas.
export function argsNpx(args, plataforma = process.platform) {
  if (plataforma !== 'win32') return args;
  return args.map((a) => (/[\s&|<>^()"]/.test(a) ? `"${String(a).replaceAll('"', '\\"')}"` : a));
}

// OPR-483 (I): spawn com shell:true + lista de args dispara DEP0190 no Node 24. No Windows o npx roda SEM shell:
// 'node npx-cli.js <args>' (o npx-cli.js mora ao lado do node.exe). Se a instalacao do Node nao tem esse arquivo,
// cai no cmd.exe com UMA linha de comando ja entre aspas (shell:true com string unica nao dispara o aviso).
// Devolve {cmd, args, opt} prontos para spawnSync. Fora do Windows: 'npx' direto, sem shell.
export function comandoNpx(args, plataforma = process.platform, execPath = process.execPath, existe = fs.existsSync) {
  if (plataforma !== 'win32') return { cmd: 'npx', args, opt: { shell: false } };
  const cli = path.win32.join(path.win32.dirname(execPath), 'node_modules', 'npm', 'bin', 'npx-cli.js');
  if (existe(cli)) return { cmd: execPath, args: [cli, ...args], opt: { shell: false } };
  return { cmd: ['npx.cmd', ...argsNpx(args, 'win32')].join(' '), args: [], opt: { shell: true } };
}

// OPR-483 (D): liga o video base ao corte.mp4 SEM exigir symlink (no Windows sem Modo Desenvolvedor: EPERM).
// Ordem: symlink -> hardlink -> copia. Devolve o metodo usado. Nunca deixa o destino meio feito.
export function ligarArquivo(origem, destino, fsx = fs) {
  fsx.statSync(origem);   // origem inexistente: ENOENT agora (um symlink para o nada "funciona" e quebra depois)
  try { fsx.rmSync(destino, { force: true }); } catch { /* destino nao existia */ }
  const tentativas = [['symlink', () => fsx.symlinkSync(origem, destino)], ['hardlink', () => fsx.linkSync(origem, destino)], ['copia', () => fsx.copyFileSync(origem, destino)]];
  let ultimo;
  for (const [nome, f] of tentativas) {
    try { f(); return nome; } catch (e) { ultimo = e; try { fsx.rmSync(destino, { force: true }); } catch { /* ok */ } }
  }
  throw ultimo;
}
