// Edit Unleashed · versao.js / versao.json (OPR-243 T1)
// Gravado pelo ciclo/gerador ao terminar cada render. A Linha do Tempo aberta confere versao.js a cada 2 s.
// versao.json = {versao, edicao_hash, previa_mtime} (para quem lê por fetch/ferramenta)
// versao.js   = window.__EM_VERSAO = {...mesmos campos, dados} (para a tela em file://, onde fetch é bloqueado)
import {readFileSync, writeFileSync, existsSync, statSync, renameSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {join} from 'node:path';

// numero: o ciclo ja decidiu o numero da versao (e gravou o versao.json completo); sem numero, soma 1 ao anterior.
// O versao.json que ja existe (ciclo_ajuste) e mantido: so versao, edicao_hash e previa_mtime sao atualizados.
export function gravarVersao(pasta, {edicaoArquivo, previaArquivo, dados, numero}) {
  const jsonPath = join(pasta, 'versao.json');
  let anterior = 0, resto = {};
  try { resto = JSON.parse(readFileSync(jsonPath, 'utf8')); anterior = resto.versao || 0; } catch {}
  const edicao_hash = createHash('sha1').update(readFileSync(edicaoArquivo)).digest('hex').slice(0, 12);
  const previa_mtime = existsSync(previaArquivo) ? Math.round(statSync(previaArquivo).mtimeMs) : 0;
  const v = {versao: numero != null ? numero : anterior + 1, edicao_hash, previa_mtime};
  const gravaAtomico = (arq, txt) => { const tmp = arq + '.tmp'; writeFileSync(tmp, txt); renameSync(tmp, arq); };
  const completo = {...v, dados: {...dados, versao: v}};
  // .js primeiro: a tela le o .js; o .json espelha
  gravaAtomico(join(pasta, 'versao.js'), 'window.__EM_VERSAO=' + JSON.stringify(completo) + ';\n');
  gravaAtomico(jsonPath, JSON.stringify({...resto, ...v}, null, 2) + '\n');
  return v;
}
