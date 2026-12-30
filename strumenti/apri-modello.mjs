import fs from 'fs';import zlib from 'zlib';
const R=new URL('../',import.meta.url).pathname;let s=fs.readFileSync(R+'src/js/51-modelli-compatti.js','utf8');
const a=s.indexOf('const mdZ='),b=s.indexOf('/* ---------- forme pronte');const {mdLeggi}=new Function(s.slice(a,b)+';return {mdLeggi};')();
const u=new Uint8Array(zlib.inflateRawSync(fs.readFileSync(process.argv[2]))),hl=u[0]|u[1]<<8|u[2]<<16,j=JSON.parse(new TextDecoder().decode(u.subarray(4,4+hl)));
const h={...j};const p=j.m,r=mdLeggi(u.slice(4+hl+p.o,4+hl+p.o+p.l));
fs.writeFileSync(process.argv[3],JSON.stringify({h,n:r.n,ni:r.ni,no:r.no,q:[...r.q],nr:[...r.nr],slot:[...r.slot],sh:[...r.sh],bi:[...r.bi],bw:[...r.bw],idx:[...r.idx.slice(0,r.ni)]}));
