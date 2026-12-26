import {tokenizar, montarComando, opcoesNpx, argsNpx, comandoNpx, ligarArquivo} from './comando.mjs';
import {TIPOS_DO_MOTOR, TIPOS_HF} from './tipos.mjs';
import {fileURLToPath} from 'node:url'; import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import {spawnSync} from 'node:child_process';
import assert from 'node:assert';
assert.deepEqual(tokenizar('node "C:\\Users\\a b\\m.mjs" {edicao} {modo} --out {saida}'),['node','C:\\Users\\a b\\m.mjs','{edicao}','{modo}','--out','{saida}']);
const v={edicao:'C:\\x y\\e.json',saida:'C:\\x y\\o.mp4',escala:0.5,altura:'540',modo:'--previa 540p'};
const c=montarComando('node m.mjs {edicao} {modo} --out {saida}',v);
assert.equal(c[0],process.execPath); assert.deepEqual(c.slice(2),['C:\\x y\\e.json','--previa','540p','--out','C:\\x y\\o.mp4']);
assert.deepEqual(opcoesNpx('win32'),{cmd:'npx.cmd',shell:true}); assert.deepEqual(opcoesNpx('darwin'),{cmd:'npx',shell:false});
assert.deepEqual(argsNpx(['-y','a b'],'win32'),['-y','"a b"']); assert.deepEqual(argsNpx(['a b'],'linux'),['a b']);

// OPR-483 (I): npx no Windows sem shell:true + lista de args (DEP0190)
const w=comandoNpx(['-y','hyperframes','a b'],'win32','C:\\nodejs\\node.exe',()=>true);
assert.equal(w.cmd,'C:\\nodejs\\node.exe'); assert.equal(w.opt.shell,false); assert.equal(w.args[0],'C:\\nodejs\\node_modules\\npm\\bin\\npx-cli.js'); assert.deepEqual(w.args.slice(1),['-y','hyperframes','a b']);
const wf=comandoNpx(['-y','a b'],'win32','C:\\nodejs\\node.exe',()=>false);   // sem npx-cli.js: cmd.exe com UMA linha (sem lista de args)
assert.equal(wf.opt.shell,true); assert.deepEqual(wf.args,[]); assert.equal(wf.cmd,'npx.cmd -y "a b"');
assert.deepEqual(comandoNpx(['-y','x'],'darwin'),{cmd:'npx',args:['-y','x'],opt:{shell:false}});
// OPR-483 (D): corte.mp4 sem symlink (Windows sem Modo Desenvolvedor = EPERM) -> hardlink -> copia
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'em-liga-')); const orig=path.join(tmp,'base.mp4'); fs.writeFileSync(orig,'video'); const dst=path.join(tmp,'corte.mp4');
const eperm=()=>{const e=new Error('EPERM: operation not permitted, symlink'); e.code='EPERM'; throw e;};
assert.equal(ligarArquivo(orig,dst,{...fs,symlinkSync:eperm}),'hardlink'); assert.equal(fs.readFileSync(dst,'utf8'),'video');
assert.equal(ligarArquivo(orig,dst,{...fs,symlinkSync:eperm,linkSync:eperm}),'copia'); assert.equal(fs.readFileSync(dst,'utf8'),'video');
assert.ok(['symlink','hardlink','copia'].includes(ligarArquivo(orig,dst)));   // fs de verdade, em qualquer sistema
assert.equal(fs.readFileSync(dst,'utf8'),'video');
assert.throws(()=>ligarArquivo(path.join(tmp,'nao-existe.mp4'),dst),/ENOENT|no such file/i);
// OPR-483 (F): o validar aceita todo tipo que o motor renderiza (motion incluido) e recusa o desconhecido
assert.ok(TIPOS_DO_MOTOR.includes('motion')&&TIPOS_HF.every((t)=>TIPOS_DO_MOTOR.includes(t)));
const ej=path.join(tmp,'edicao.json'); const item=(tipo,code)=>({tipo,code,inicio:0,duracao:1});
fs.writeFileSync(ej,JSON.stringify({videoSrc:'base.mp4',duracao:5,itens:[item('motion','video:motion:kit-cena-base'),item('carrossel','video:carrossel:capa-x'),item('legenda','video:legenda:discreta')]}));
const val=(f)=>spawnSync(process.execPath,[path.join(path.dirname(fileURLToPath(import.meta.url)),'..','validar_edicao.mjs'),f],{encoding:'utf8'});
let r=val(ej); assert.equal(r.status,0,r.stderr+r.stdout);
fs.writeFileSync(ej,JSON.stringify({videoSrc:'base.mp4',duracao:5,itens:[item('inventado','video:inventado:x')]}));
r=val(ej); assert.equal(r.status,1); assert.match(r.stderr,/desconhecido/);
// OPR-483 (H): a sonda acha o playwright-core do instalador (~/.estudio-video/node_modules) e distingue "sem Playwright" de "sem Chromium"
import {caminhosPlaywright, sondaPlaywright} from './motion_deps.mjs';
const casa=path.join(tmp,'casa'); const nm=path.join(casa,'.estudio-video','node_modules','playwright-core');
const iso={cwd:tmp,env:{HOME:casa,USERPROFILE:casa,CHROME_PATH:'',ESTUDIO_VIDEO_HOME:path.join(casa,'.estudio-video')}};   // sem o Playwright de verdade da máquina de quem roda o teste
const caminhos=caminhosPlaywright({motionDeps:path.join(casa,'.estudio-video','motion-deps'),casa});
assert.ok(caminhos.split(path.delimiter).includes(path.join(casa,'.estudio-video','node_modules')));
fs.mkdirSync(casa,{recursive:true});
const st0=sondaPlaywright(caminhos,iso).status; assert.ok(st0!==0&&st0!==3,'nada instalado: nem pronto nem sem-Chromium');
fs.mkdirSync(nm,{recursive:true}); const exe=path.join(tmp,'chromium-falso'); fs.writeFileSync(path.join(nm,'index.js'),`module.exports={chromium:{executablePath:()=>${JSON.stringify(exe)}}}`);
assert.equal(sondaPlaywright(caminhos,iso).status,3);   // Playwright (playwright-core do instalador) achado, Chromium nao baixado
fs.writeFileSync(exe,'x'); assert.equal(sondaPlaywright(caminhos,iso).status,0);   // pronto
// OPR-506: sem o Chromium proprio, mas com o navegador do computador (CHROME_PATH ou navegador.txt), a sonda diz pronto
fs.rmSync(exe); assert.equal(sondaPlaywright(caminhos,iso).status,3);
const chromeFalso=path.join(tmp,'chrome-do-pc.exe'); fs.writeFileSync(chromeFalso,'x');
assert.equal(sondaPlaywright(caminhos,{...iso,env:{...iso.env,CHROME_PATH:chromeFalso}}).status,0);   // CHROME_PATH existe
assert.equal(sondaPlaywright(caminhos,{...iso,env:{...iso.env,CHROME_PATH:path.join(tmp,'nao-existe.exe')}}).status,3);   // CHROME_PATH quebrado: continua sem Chromium
fs.mkdirSync(path.join(casa,'.estudio-video'),{recursive:true}); fs.writeFileSync(path.join(casa,'.estudio-video','navegador.txt'),chromeFalso+'\n');
assert.equal(sondaPlaywright(caminhos,iso).status,0);   // navegador guardado
fs.rmSync(path.join(casa,'.estudio-video','navegador.txt'));
// OPR-483 (C): trecho com "ate": 6.0 acompanha a escala da peça (modelo de 6 s, peça de 1,7 s)
import {escalaT, escalaTrechos} from './escala.mjs';
const k=1.7/6;
const tr=escalaTrechos([{de:'enfase1',ate:'volta1',z:1.08,modo:'seco'},{de:'enfase2',ate:6.0,z:1.15,modo:'empurrao'}],k);
assert.equal(tr[0].de,'enfase1'); assert.equal(tr[0].ate,'volta1');   // chave de T não muda (o T é que escala)
assert.equal(tr[1].ate,1.7); assert.ok(tr[1].ate<=1.7+1e-9); assert.equal(tr[1].z,1.15);
assert.deepEqual(escalaTrechos([{de:1,ate:3}],0.5),[{de:0.5,ate:1.5}]);
assert.deepEqual(escalaT({enfase2:3.9},k),{enfase2:+(3.9*k).toFixed(3)});
// OPR-483 (B): texto de exemplo nunca vaza
import {aplicaTextoDoPedido} from './texto_ensaio.mjs';
const clone=(o)=>JSON.parse(JSON.stringify(o));
const discreta={titulo:'3 treinos que cabem no seu dia',chave_auto:false};
let P=clone(discreta); r=aplicaTextoDoPedido(P,discreta,{code:'video:legenda:discreta'},'legenda'); assert.equal(P.titulo,'');   // sem título no pedido: sem título
P=clone(discreta); aplicaTextoDoPedido(P,discreta,{code:'x',params:{titulo:'Meu título'}},'legenda'); assert.equal(P.titulo,'Meu título');   // o título da legenda vem de params.titulo
P=clone(discreta); aplicaTextoDoPedido(P,discreta,{code:'x',texto:'Edite este texto no painel'},'legenda'); assert.equal(P.titulo,'');   // o `texto` do item de legenda é da linha do tempo, não vira título
const lista={titulo:'Sem método / com método',itens:[{tipo:'x',texto:'pão que não cresce',palavra:'i1'},{tipo:'check',texto:'fermento no ponto certo',palavra:'i2'}]};
P=clone(lista); r=aplicaTextoDoPedido(P,lista,{code:'video:efeito:lista-x-check'},'efeito');
assert.match(r.erro,/precisa dos itens/); assert.match(r.erro,/pão que não cresce/);   // sem itens: PARA, não desenha o exemplo
P=clone(lista); r=aplicaTextoDoPedido(P,lista,{code:'x',texto:'Antes e depois',itens:['dor minha','alívio meu','sobra']},'efeito');
assert.equal(r.erro,undefined); assert.deepEqual(P.itens.map((i)=>i.texto),['dor minha','alívio meu']); assert.deepEqual(P.itens.map((i)=>i.tipo),['x','check']); assert.deepEqual(P.itens.map((i)=>i.palavra),['i1','i2']);
assert.equal(r.avisos.length,1);   // 1 item a mais ficou de fora, dito
P=clone(lista); aplicaTextoDoPedido(P,lista,{code:'x',itens:['a','b']},'efeito'); assert.equal(P.titulo,'');   // título de exemplo sai se o pedido não deu texto
P=clone(lista); r=aplicaTextoDoPedido(P,lista,{code:'x',params:{itens:[{tipo:'x',texto:'meu',palavra:'i1'}],titulo:'T'}},'efeito'); assert.equal(r.erro,undefined);   // via params também vale
const outro={pequena:'Texto de exemplo',grande:'GRANDE'};
P=clone(outro); r=aplicaTextoDoPedido(P,outro,{code:'x'},'efeito'); assert.match(r.avisos[0],/"pequena", "grande"/);
P=clone(outro); r=aplicaTextoDoPedido(P,outro,{code:'x',texto:'a',textoGrande:'b'},'efeito'); assert.equal(r.avisos.length,0);
fs.rmSync(tmp,{recursive:true,force:true});
console.log('ok unit');
