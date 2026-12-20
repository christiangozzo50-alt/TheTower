// fotografa i modelli .json con three.js: node vista.mjs uscita.png colonne nome1 nome2 ...
import {createRequire} from 'module';import fs from 'fs';const require=createRequire('/opt/npm-tools/node_modules/');const {chromium}=require('playwright');
const [,,out,cols,...N]=process.argv;const cw=+(process.env.W||300),ch=+(process.env.H||380),ry=+(process.env.RY||0.5),D=process.env.D||'/home/claude/cl/m';
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const R=Math.ceil(N.length/cols);
const p=await b.newPage({viewport:{width:cw*cols,height:ch*R}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.setContent('<body style="margin:0;background:#0c0e13"><canvas id=c></canvas>');await p.addScriptTag({path:'/home/claude/banco/three.min.js'});await p.addScriptTag({path:'/home/claude/cl/scena.js'});
for(const n of N){const f=`${D}/${n}.bin`;if(!fs.existsSync(f)){console.log('manca',n);continue;}await p.evaluate(([n,s])=>{window.DATI=window.DATI||{};const t=atob(s),u=new Uint8Array(t.length);for(let i=0;i<t.length;i++)u[i]=t.charCodeAt(i);DATI[n]=u.buffer;},[n,fs.readFileSync(f).toString('base64')]);}
await p.evaluate(([N,cols,cw,ch,ry])=>{const V=SCENA(document.getElementById('c'),cw*cols,ch*Math.ceil(N.length/cols));V.foglio(N.map(n=>window.DATI[n]?apriModello(DATI[n]):null),cols,cw,ch,ry);},[N,+cols,cw,ch,ry]);
await p.screenshot({path:out});await b.close();
