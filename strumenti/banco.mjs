// banco di prova: serve il gioco in locale, senza rete (niente Firebase vero) e con three.js locale
import {createRequire} from 'module';import http from 'http';import fs from 'fs';import path from 'path';
const require=createRequire('/opt/npm-tools/node_modules/');const {chromium}=require('playwright');
export const REPO=process.env.SITO||'/home/claude/repo/TheTower';
const T={'.html':'text/html','.js':'text/javascript','.bin':'application/octet-stream','.mp3':'audio/mpeg','.png':'image/png','.webmanifest':'application/json','.txt':'text/plain'};
export async function apri(o={}){
  const srv=http.createServer((q,r)=>{const f=path.join(REPO,decodeURIComponent(q.url.split('?')[0]).replace(/\/$/,'/index.html'));if(!f.startsWith(REPO)||!fs.existsSync(f)){r.writeHead(404);return r.end();}
    let b=fs.readFileSync(f);
    if(f.endsWith('index.html')){let s=b.toString();// gancio: le prove vedono le variabili interne
      const k=s.lastIndexOf('if(/coop-debug/');s=s.replace('const T2={','const T2=window.__T2={');const m=s.lastIndexOf('const t2Aperta=');const e=s.indexOf('\n',m);s=s.slice(0,e+1)+'window.__X=c=>eval(c);\n'+s.slice(e+1);b=Buffer.from(s);}
    r.writeHead(200,{'content-type':T[path.extname(f)]||'application/octet-stream'});r.end(b);});
  await new Promise(r=>srv.listen(0,r));const port=srv.address().port;
  const br=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']});
  const ctx=await br.newContext({viewport:{width:o.w||1280,height:o.h||720},hasTouch:!!o.tel,isMobile:!!o.tel,deviceScaleFactor:1,serviceWorkers:'block'});
  await ctx.route('**/*',rt=>{const u=rt.request().url();if(u.startsWith('http://localhost:'+port)||u.startsWith('data:')||u.startsWith('blob:'))return rt.continue();if(/three\.min\.js/.test(u))return rt.fulfill({path:'/home/claude/banco/three.min.js',contentType:'text/javascript'});return rt.abort();});
  const p=await ctx.newPage(),err=[];p.on('pageerror',e=>err.push('ERR '+e.message+' '+(e.stack||'').split('\n')[1]));p.on('console',m=>{if(m.type()==='error'||m.type()==='warning'){const t=m.text();if(!/ERR_FAILED|GPU stall|GL Driver|fetch/.test(t))err.push(m.type()+' '+t.slice(0,300));}});
  await p.addInitScript(()=>{try{for(const [k,v] of [['torre-mpname','provino'],['torre-nameok','1'],['torre-intro-seen','1'],['torre-tut-done','1']])localStorage.setItem(k,v);}catch(e){}});
  await p.goto(`http://localhost:${port}/${o.q||''}#coop-debug${process.env.FERRO?'&torre-ferro':''}`);await p.waitForFunction(()=>window.__X,{timeout:90000});
  return {p,err,X:c=>p.evaluate(c=>{const r=window.__X(c);return r&&r.then?r.then(()=>1):(typeof r==='object'&&r?JSON.parse(JSON.stringify(r)):r);},c),chiudi:async()=>{await br.close();srv.close();}};
}
