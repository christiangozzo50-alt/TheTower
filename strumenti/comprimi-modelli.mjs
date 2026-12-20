// Dai modelli esportati con Blender (modelli-sorgente/<nome>-3.json) ai file che usa il gioco (eroi/<nome>-4.bin):
//   - stessi identici vertici, colori e triangoli, ma scritti in modo compatto (circa 5 volte più leggeri)
//   - in più, due elenchi di triangoli ridotti: uno per quando la figura è piccola a schermo, uno per la sua ombra
// Uso: npm i meshoptimizer@1.3.0 ; node strumenti/comprimi-modelli.mjs <cartella sorgente> <cartella eroi> [filtro]
import fs from 'fs';import zlib from 'zlib';import path from 'path';
import {MeshoptSimplifier as S,MeshoptEncoder as E} from 'meshoptimizer';
await S.ready;await E.ready;
const [,,DA,A,FIL]=process.argv,ERR={piccolo:.0075,ombra:.03};
function leggi(m,pelle){const b=Buffer.from(m,'base64'),u=new Uint8Array(b),B=u.buffer,h=new Uint32Array(B,0,4),n=h[0],ni=h[1];let o=16;const q=new Int16Array(B,o,n*3);o+=n*6;const nr=new Int8Array(B,o,n*3);o+=n*3;
  const slot=u.subarray(o,o+n);o+=n;const sh=u.subarray(o,o+n);o+=n;let bi=null,bw=null;if(pelle){bi=u.subarray(o,o+n*3);o+=n*3;bw=u.subarray(o,o+n*3);o+=n*3;}o+=(4-o%4)%4;
  return {n,ni,no:h[2],q,nr,slot,sh,bi,bw,idx:Uint32Array.from(h[3]?new Uint32Array(B,o,ni):new Uint16Array(B,o,ni))};}
// riordina triangoli (il contorno resta un pezzo iniziale dell'elenco) e vertici (nell'ordine in cui servono)
function riordina(d){const a=d.idx.slice(0,d.no),b=d.idx.slice(d.no),cache=x=>x.length?E.reorderMesh(x.slice(),true,true):null;
  const uno=x=>{if(!x.length)return x;const y=x.slice(),[rm]=E.reorderMesh(y,true,true),inv=new Uint32Array(d.n).fill(0xffffffff);rm.forEach((v,i)=>{if(v!==0xffffffff)inv[v]=i;});return y.map(v=>inv[v]);};
  const I=new Uint32Array(d.ni);I.set(uno(a),0);I.set(uno(b),d.no);const map=new Uint32Array(d.n).fill(0xffffffff);let k=0;const J=I.map(v=>map[v]===0xffffffff?map[v]=k++:map[v]);
  const sp=(s,c)=>{if(!s)return null;const r=new s.constructor(k*c);for(let v=0;v<d.n;v++){const w=map[v];if(w!==0xffffffff)for(let j=0;j<c;j++)r[w*c+j]=s[v*c+j];}return r;};
  return {n:k,ni:d.ni,no:d.no,q:sp(d.q,3),nr:sp(d.nr,3),slot:sp(d.slot,1),sh:sp(d.sh,1),bi:sp(d.bi,3),bw:sp(d.bw,3),idx:J};}
function riduci(d,idx,err,pes,scala){if(!idx.length)return idx;const P=Float32Array.from(d.q,x=>x/12000*scala);if(d.col)return riduciDis(d,idx,err,P);const T=new Float32Array(d.n*4);for(let i=0;i<d.n;i++){for(let k=0;k<3;k++)T[i*4+k]=d.nr[i*3+k]/127;T[i*4+3]=d.sh[i]/200;}
  const r=pes?S.simplifyWithAttributes(idx,P,3,T,4,[pes,pes,pes,pes],null,0,err,['ErrorAbsolute','Permissive','Prune'])[0]:S.simplify(idx,P,3,0,err,['ErrorAbsolute','Permissive','Prune'])[0];
  if(r.length<3)return idx.slice(0,0);const y=Uint32Array.from(r);const [rm]=E.reorderMesh(y,true,true),inv=new Uint32Array(d.n);rm.forEach((v,i)=>{if(v!==0xffffffff)inv[v]=i;});return y.map(v=>inv[v]);}
// figure con un disegno sopra la stoffa ("disegno":1 nel json): nella riduzione contano anche i colori, così macchie e bordi non si sciolgono
function riduciDis(d,idx,err,P){const T=new Float32Array(d.n*6);for(let i=0;i<d.n;i++){for(let k=0;k<3;k++){T[i*6+k]=d.nr[i*3+k]/127;T[i*6+3+k]=(d.col[d.slot[i]]>>(16-8*k)&255)/255;}}
  const p=.008,c=.06,r=S.simplifyWithAttributes(idx,P,3,T,6,[p,p,p,c,c,c],null,0,err,['ErrorAbsolute','Prune'])[0];const y=Uint32Array.from(r);const [rm]=E.reorderMesh(y,true,true),inv=new Uint32Array(d.n);rm.forEach((v,i)=>{if(v!==0xffffffff)inv[v]=i;});return y.map(v=>inv[v]);}
const zz=x=>(x<<1)^(x>>31);
/* Triangoli: quasi sempre uno nuovo tocca un lato di uno appena visto, quindi basta dire quale lato e quale terzo vertice.
   1 byte per triangolo: lato (0-14 dei 16 più recenti, 15 = nessuno) e vertice (0 nuovo, 1-13 recente, 15 scritto a parte). */
function triangoli(I,nuovi){const C=[],X=[],LA=[],VR=[],rif=[];let top=0,ul=0;
  const vert=v=>{if(nuovi&&v===top){top++;return 0;}const k=VR.indexOf(v);if(k>=0&&k<13)return k+1;X.push(nuovi?top-v:zz(v-ul));ul=v;return 15;},usa=(v,k)=>{if(k===0||k===15){VR.unshift(v);if(VR.length>13)VR.pop();}};
  const lato=(a,b,o)=>{LA.unshift([a,b,o]);if(LA.length>15)LA.pop();};
  for(let i=0;i<I.length;i+=3){let e=-1,r=0;for(let k=0;k<LA.length&&e<0;k++)for(let q=0;q<3;q++)if(LA[k][0]===I[i+q]&&LA[k][1]===I[i+(q+1)%3]){e=k;r=q;break;}
    const x=I[i+r],y=I[i+(r+1)%3],z=I[i+(r+2)%3];
    if(e>=0){const o=LA[e][2],t0=top,k=vert(z);if(k===0)rif[t0]=[x,y,o];usa(z,k);C.push(e<<4|k);lato(z,y,x);lato(x,z,y);}
    else{const a=vert(x);usa(x,a);const b=vert(y);usa(y,b);const c=vert(z);usa(z,c);C.push(15<<4|a,b<<4|c);lato(y,x,z);lato(z,y,x);lato(x,z,y);}}
  return {C,X,rif};}
// normale prevista dai triangoli attorno (solo somme, prodotti e radici: dà lo stesso numero su ogni telefono)
function prevedi(q,I,n){const N=new Float64Array(n*3);for(let i=0;i<I.length;i+=3)for(let k=0;k<3;k++){const a=I[i+k]*3,b=I[i+(k+1)%3]*3,c=I[i+(k+2)%3]*3,x=q[b]-q[a],y=q[b+1]-q[a+1],z=q[b+2]-q[a+2],u=q[c]-q[a],v=q[c+1]-q[a+1],w=q[c+2]-q[a+2],l=(x*x+y*y+z*z)*(u*u+v*v+w*w);if(!l)continue;
    N[a]+=(y*w-z*v)/l;N[a+1]+=(z*u-x*w)/l;N[a+2]+=(x*v-y*u)/l;}
  const R=new Int8Array(n*3);for(let i=0;i<n*3;i+=3){const l=Math.sqrt(N[i]*N[i]+N[i+1]*N[i+1]+N[i+2]*N[i+2]);if(l)for(let k=0;k<3;k++)R[i+k]=Math.round(N[i+k]/l*127);}return R;}
function scrivi(d0,scala,K){const d=riordina(d0);d.col=d0.col;const co=new Uint8Array(d.n);for(let i=0;i<d.no;i++)co[d.idx[i]]=1;
  // ridotto: prima i triangoli che hanno il contorno, così il contorno resta un pezzo iniziale dell'elenco anche qui
  const no=new Uint32Array(0),R=K?riduci(d,d.idx,ERR.piccolo*K,.008,scala):no,A=[],B=[];for(let i=0;i<R.length;i+=3)(co[R[i]]&&co[R[i+1]]&&co[R[i+2]]?A:B).push(R[i],R[i+1],R[i+2]);
  const L=[d.idx,Uint32Array.from(A.concat(B)),K?riduci(d,d.idx,ERR.ombra*K,0,scala):no],n=d.n,out=[],T=L.map((x,i)=>triangoli(x,i===0)),rif=T[0].rif;
  const H=Buffer.alloc(40);[n,d.ni,d.no,L[1].length,A.length,L[2].length,d.bi?1:0].forEach((v,i)=>H.writeUInt32LE(v,i*4));T.forEach((t,i)=>{H.writeUInt32LE(t.C.length,28+i*4);});
  const due=(a)=>{const lo=Buffer.alloc(a.length),hi=Buffer.alloc(a.length);a.forEach((z,i)=>{if(z>65535||z<0)throw new Error('valore '+z);lo[i]=z;hi[i]=z>>8;});out.push(lo,hi);};
  const H2=Buffer.alloc(12);T.forEach((t,i)=>H2.writeUInt32LE(t.X.length,i*4));out.push(H,H2);for(const t of T){out.push(Buffer.from(t.C));due(t.X);}
  // gemelli: vertici nello stesso punto (spigoli vivi), cambia solo la normale o il materiale
  const G=new Map(),tw=new Array(n).fill(0);for(let i=0;i<n;i++){const k=[d.q[i*3],d.q[i*3+1],d.q[i*3+2],d.sh[i],...(d.bi?[...d.bi.subarray(i*3,i*3+3),...d.bw.subarray(i*3,i*3+3)]:[])].join();const g=G.get(k);if(g!=null&&i-g<65536)tw[i]=i-g;G.set(k,i);}
  due(tw);const U=[];for(let i=0;i<n;i++)if(!tw[i])U.push(i);const q=d.q;
  for(let k=0;k<3;k++)due(U.map(i=>{const r=rif[i],p=r?q[r[0]*3+k]+q[r[1]*3+k]-q[r[2]*3+k]:i?q[(i-1)*3+k]:0;return zz(((q[i*3+k]-p)<<16)>>16)&0xffff;}));
  const pl=(s,c,V,segno,medio)=>{for(let k=0;k<c;k++)out.push(Buffer.from(V.map(i=>{const r=rif[i],p=r?(medio?(s[r[0]*c+k]+s[r[1]*c+k])>>1:s[r[0]*c+k]):i?s[(i-1)*c+k]:0,v=s[i*c+k];return segno?zz(((v-p)<<24)>>24)&255:(v-p)&255;})));};
  const tt=Array.from({length:n},(_,i)=>i);{const R=prevedi(d.q,d.idx,n);for(let k=0;k<3;k++)out.push(Buffer.from(tt.map(i=>zz(((d.nr[i*3+k]-R[i*3+k])<<24)>>24)&255)));}pl(d.slot,1,tt,0,0);pl(d.sh,1,U,1,1);if(d.bi){pl(d.bi,3,U,0,0);pl(d.bw,3,U,1,0);}
  return {b:Buffer.concat(out),n,t:L.map(x=>x.length/3).concat(A.length/3)};}

if(DA.endsWith('.js')){   // i modelli dentro la pagina (51a-dati-scolpiti.js): stesso formato, senza livelli ridotti
  let t=fs.readFileSync(DA,'utf8'),q=0;t=t.replace(/\[(\d+),(\d+),(\d+),'([A-Za-z0-9+\/=]+)'\]/g,(_,n,ni,no,b)=>{n=+n;ni=+ni;const B=new Uint8Array(Buffer.from(b,'base64')),o=n*6+ni*2,d={n,ni,no:+no,q:new Int16Array(B.buffer,0,n*3),idx:Uint32Array.from(new Uint16Array(B.buffer,n*6,ni)),nr:new Int8Array(B.buffer,o,n*3),slot:B.subarray(o+n*3,o+n*4),sh:B.subarray(o+n*4,o+n*5),bi:null,bw:null};q++;
    return `'${zlib.deflateRawSync(scrivi(d,1,0).b,{level:9}).toString('base64')}'`;});fs.writeFileSync(A,t);console.log(q,'pezzi,',(t.length/1e3).toFixed(0),'kB');process.exit();}
// i guardiani sono più grandi a schermo: per loro la riduzione è più prudente
const grande=f=>/^b_|^c_(drago|melma|pipistrello|fungo|gargoyle|scorpione|salamandra|occhio)-/.test(f)?.55:1;
const COL=c=>['pelle','capelli','stoffa','stoffa2','stoffa3','cuoio','cuoio2','acciaio','acciaio2','oro','scuro','bianco','iride','bocca','pelo','gemma','lana','osso'].map(k=>c[k]||0);
const tot={a:0,b:0,g:0},F=fs.readdirSync(DA).filter(f=>/-3\.json$/.test(f)&&(!FIL||new RegExp(FIL).test(f)));
for(const f of F){const raw=fs.readFileSync(path.join(DA,f)),j=JSON.parse(raw),pez=[],T={};let o=0;const add=(nome,v,pelle)=>{const g=leggi(v.m,pelle);if(j.disegno)g.col=COL(j.c);const r=scrivi(g,v.s||1,grande(f)*(j.disegno?.8:1));pez.push(r.b);const q={o,l:r.b.length};for(const k in v)if(k!=='m'&&k!=='c')q[k]=v[k];if(v.c)q.c=v.c;T[nome]=q;o+=r.b.length;return r;};
  let info='';const testa={};for(const k in j)if(k!=='r'&&k!=='m'&&k!=='disegno')testa[k]=j[k];
  if(j.r){for(const k in j.r)add(k,j.r[k],false);testa.r=T;}else{const r=add('m',j,true);delete T.m.t;delete T.m.c;testa.m=T.m;info=r.t.join('/');}
  const h=Buffer.from(JSON.stringify(testa)),H=Buffer.alloc(4);H.writeUInt32LE(h.length);const z=zlib.deflateRawSync(Buffer.concat([H,h,...pez]),{level:9,memLevel:9});
  fs.writeFileSync(path.join(A,f.replace('-3.json','-4.bin')),z);tot.a+=raw.length;tot.g+=zlib.gzipSync(raw).length;tot.b+=z.length;if(FIL)console.log(f,(raw.length/1e3).toFixed(0),'→',(z.length/1e3).toFixed(0),info);}
console.log(F.length,'file:',(tot.a/1e6).toFixed(1),'MB, compressi dal sito',(tot.g/1e6).toFixed(1),'→',(tot.b/1e6).toFixed(1),'MB');
